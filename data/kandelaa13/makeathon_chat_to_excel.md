# kandelaa13/Makeathon_chat_to_excel

## Resumen

Iaso es un ajuste fino (fine-tuning) del modelo médico MedGemma 27B text-it de Google, desarrollado por el usuario kandelaa13 para el hackathon OneAIM (Challenge 1). Su tarea es convertir la transcripción de una conversación entre médico y paciente en un resumen estructurado de la visita en formato JSON, siguiendo un esquema predefinido con categorías como diagnóstico, medicación, pruebas de laboratorio, seguimiento y signos de alarma. Ese JSON alimenta posteriormente una hoja de cálculo Excel de resumen del paciente y un vídeo explicativo para el paciente.

El modelo parte de `google/medgemma-27b-text-it` y se ha adaptado mediante LoRA (rank 16, alpha 32) sobre todas las proyecciones de atención y MLP, entrenado en bf16 sobre 162 conversaciones simuladas en inglés procedentes de ACI-Bench y PriMock57. Se distribuye en formato GGUF cuantizado a Q4_K_M (16,5 GB), listo para ejecutarse en llama.cpp u Ollama, además del adaptador LoRA PEFT en bf16 (454 MB).

Es relevante porque demuestra un flujo completo de extracción estructurada en dominio clínico con un modelo abierto de 27B parámetros, incluyendo decodificación restringida por gramática JSON y citación de las líneas de la transcripción que respaldan cada ítem. No obstante, se trata de un modelo de investigación y demostración, no de un dispositivo médico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base MedGemma 27B text-it) con adaptador LoRA fusionado |
| Parametros totales | 27 mil millones (aproximado, heredado del modelo base; no se especifica en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 14.336 tokens recomendados por petición; entrenamiento con longitud máxima de 10.240 tokens |
| Tipos de cuantizacion | Q4_K_M (GGUF); adaptador LoRA en bf16 |
| Idiomas soportados | en (inglés) |
| Licencia | Health AI Developer Foundations (HAI-DEF) Terms of Use; uso restringido según la Prohibited Use Policy |
| Formato de pesos | GGUF (Q4_K_M) y adaptador PEFT (safetensors, presumiblemente, no confirmado) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA del modelo MedGemma 27B text-it de Google, que a su vez es un transformer decoder-only de 27B parámetros orientado a texto médico. El adaptador LoRA tiene rango 16, alpha 32, dropout 0,05 y se aplica sobre todas las proyecciones de atención y MLP. El entrenamiento se realizó en bf16, aprendiendo únicamente sobre los tokens de respuesta (loss enmascarada a la salida), con 4 épocas, tasa de aprendizaje 1e-4, acumulación de gradiente 8 y longitud máxima de 10.240 tokens. Se completaron 84 pasos en una GPU H200 en aproximadamente 44 minutos.

Los datos de entrenamiento consisten en 162 conversaciones simuladas médico-paciente en inglés, procedentes de ACI-Bench y PriMock57 (a través de SIMORD), cada una con un resumen estructurado en el formato del equipo. Una conversación se reservó deliberadamente como caso de demostración. Tras el entrenamiento, el adaptador se fusionó con el modelo base, se convirtió a GGUF con llama.cpp y se cuantizó a Q4_K_M. La innovación técnica destacable es el uso de un esquema JSON como gramática en tiempo de inferencia (`response_format` con `json_schema`), junto con decodificación greedy (temperatura 0) y un system prompt fijo sin ejemplos trabajados.

## Capacidades

- Extracción estructurada de información clínica a partir de transcripciones de conversaciones médico-paciente.
- Generación de resúmenes de visita en JSON con categorías predefinidas: `patient`, `diagnosis`, `unexplained_symptoms`, `medication`, `lab`, `imaging`, `followup`, `warning_signs`, `behavior`, `key_messages` y `action_taken`.
- Citación de las líneas de la transcripción que respaldan cada ítem del resumen.
- Salida restringida por gramática JSON (schema enforcement) para garantizar validez estructural.
- Procesamiento de transcripciones con líneas numeradas en formato `[n] DOCTOR: ...` / `[n] PATIENT: ...`.
- Capacidad de resumir conversaciones de atención primaria y clínicas de especialidad (según los datos de entrenamiento).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Generación automática de resúmenes de visita clínica: el modelo lee la transcripción completa de una consulta y produce un JSON estructurado con diagnóstico, medicación y seguimiento, adecuado para alimentar sistemas de historia clínica electrónica.
- Alimentación de hojas de cálculo de resumen del paciente: el JSON generado se transforma directamente en un Excel de resumen, lo que facilita la revisión por parte de personal administrativo o clínico.
- Producción de material explicativo para el paciente: el resumen estructurado sirve de base para generar un vídeo divulgativo sobre la visita, mejorando la comprensión del paciente.
- Investigación en extracción de información clínica: sirve como punto de partida para experimentar con decodificación restringida por esquema en dominios médicos con modelos abiertos de 27B.
- Prototipado de asistentes de documentación clínica: permite evaluar pipelines de transcripción a estructura sin depender de APIs propietarias, ejecutándose en una GPU de 24 GB.
- Docencia y simulación: con conversaciones simuladas de ACI-Bench o PriMock57, se puede usar para enseñar a estudiantes de medicina o evaluar sistemas de resumen automático.
- Auditoría de citas: al citar las líneas de transcripción que respaldan cada ítem, facilita la verificación manual de la fidelidad del resumen.

## Benchmarks y rendimiento

La evaluación se realizó con una métrica interna de coincidencia a nivel de ítem (0-100) que pondera tipo de ítem, estado, detalles (dosis, temporalidad) y líneas de transcripción citadas.

| Conjunto | Etiquetas de referencia | Solo prompt (mismo base, mejor prompt con 2 ejemplos) | Este receta (fine-tuned) |
|---|---|---:|---:|
| Validación, 61 visitas | equipo | 48,8 | 59,6 |
| Test, 100 visitas no vistas | Claude, en el estilo de las etiquetas de entrenamiento | 52,2 | 57,7 (+5,5; IC 95 % +3,3 a +7,9) |

Notas: en validación, el modelo se entrenó solo con las otras 100 conversaciones. Las etiquetas de test provienen de un etiquetador distinto (una IA), no de las etiquetas oficiales del reto, por lo que constituyen un benchmark interno. El modelo solo prompt es ligeramente mejor copiando números exactos (dosis, temporalidades). No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: 16,5 GB para el archivo GGUF Q4_K_M; el adaptador LoRA en bf16 requiere el modelo base completo (aproximadamente 54 GB en bf16, estimación no confirmada en la model card).
- GPU recomendadas: RTX 3090, RTX 4090 o L4 (24 GB) para la versión Q4_K_M; H200 para entrenamiento.
- Cabe en GPU de consumo: sí, en GPUs con 24 GB de VRAM (RTX 3090/4090) usando Q4_K_M.
- Opciones de despliegue: llama.cpp (`llama-server`) y Ollama; no se mencionan vLLM ni TGI.
- Comando de despliegue documentado: `llama-server -m model-Q4_K_M.gguf -ngl 999 -c 14336 --flash-attn on --cache-type-k q8_0 --cache-type-v q8_0 --jinja --port 8080`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento en la tarea |
|---|---|---|---|---|---|
| Iaso (este modelo) | ~27B | 14.336 tokens recomendados | HAI-DEF (restringida) | GGUF + LoRA en Hugging Face | 57,7 en test interno |
| google/medgemma-27b-text-it (solo prompt) | ~27B | no disponible | HAI-DEF | Hugging Face | 52,2 en test interno (mejor prompt con 2 ejemplos) |
| Modelos médicos abiertos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks estándar ni de comparaciones con otros modelos médicos abiertos en la información proporcionada.

## Limitaciones y advertencias

- Entrenado únicamente con 162 conversaciones simuladas en inglés de atención primaria y especialidad; no validado con datos reales de pacientes, otros idiomas ni otros entornos clínicos.
- Puede omitir medicamentos que simplemente continúan y resultados de pruebas anteriores.
- A veces fusiona o divide ítems de forma distinta a un etiquetador humano.
- El modelo solo prompt es ligeramente mejor copiando números exactos (dosis, temporalidades), lo que sugiere posibles imprecisiones en detalles numéricos.
- Riesgo de alucinación: la propia model card advierte que la salida puede omitir o declarar erróneamente información.
- No es un dispositivo médico; uso exclusivo de investigación y demostración. No debe usarse para diagnóstico, tratamiento ni ninguna decisión clínica sin revisión de un profesional cualificado.
- Licencia HAI-DEF con restricciones de uso comercial y una Prohibited Use Policy que se aplica a cualquiera que use o redistribuya el modelo.
- Idioma limitado al inglés; no se documenta soporte multilingüe.
- Contexto de 14.336 tokens recomendado; transcripciones más largas pueden truncarse o degradar el rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/kandelaa13/Makeathon_chat_to_excel
- Modelo base: https://huggingface.co/google/medgemma-27b-text-it
- Términos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Política de uso prohibido HAI-DEF: https://developers.google.com/health-ai-developer-foundations/prohibited-use-policy
