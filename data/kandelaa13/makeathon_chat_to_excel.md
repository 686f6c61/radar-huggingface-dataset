# kandelaa13/Makeathon_chat_to_excel

## Resumen

iaso es un ajuste fino con LoRA de `google/medgemma-27b-text-it` desarrollado por kandelaa13 para el hackathon OneAIM (Challenge 1). El modelo recibe la transcripción de una conversación médico-paciente con líneas numeradas y devuelve un resumen estructurado de la visita en JSON, siguiendo un esquema fijo con categorías como diagnóstico, medicación, pruebas, seguimiento, signos de alarma y mensajes clave, cada una con citas a las líneas de la transcripción que la respaldan.

El modelo se distribuye en dos formatos: un GGUF cuantizado en Q4_K_M (16,5 GB) listo para llama.cpp u Ollama, y un adaptador LoRA en PEFT (454 MB) para aplicar sobre el modelo base en bf16. El contexto mínimo recomendado en inferencia es de 14.336 tokens y la decodificación se realiza de forma greedy (temperatura 0) con el JSON restringido mediante gramática derivada de `schema.json`.

Su relevancia radica en que aborda una tarea clínica concreta (extracción estructurada de información clínica a partir de transcripciones) con un modelo abierto de 27B parámetros que cabe en una GPU de 24 GB, y publica una evaluación detallada sobre un conjunto de validación de 61 visitas revisadas manualmente que no se usaron en entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (MedGemma 27B text-it) con adaptador LoRA fusionado |
| Parametros totales | 27B (modelo base; el adaptador LoRA tiene rango 16, alpha 32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 14.336 tokens recomendados en inferencia; 10.240 tokens de longitud máxima durante entrenamiento |
| Tipos de cuantizacion | Q4_K_M (GGUF); el adaptador se distribuye en bf16/PEFT |
| Idiomas soportados | en |
| Licencia | health-ai-developer-foundations (HAI-DEF) |
| Formato de pesos | GGUF (`model-Q4_K_M.gguf`) y adaptador LoRA PEFT (`adapter/`) |

## Arquitectura y entrenamiento

El modelo parte de `google/medgemma-27b-text-it`, un transformer decoder-only de 27B parámetros orientado a texto clínico. Sobre él se aplicó un adaptador LoRA de rango 16, alpha 32 y dropout 0,05 en todas las proyecciones de atención y MLP. El entrenamiento se realizó en bf16 y solo se aprendieron los tokens de respuesta (la pérdida se calcula únicamente sobre la salida del asistente).

Los datos de entrenamiento consisten en 100 conversaciones médico-paciente simuladas procedentes de ACI-Bench y PriMock57 (vía SIMORD), cada una acompañada de un resumen estructurado en el formato del equipo. Se entrenó durante 4 épocas con tasa de aprendizaje 1e-4, acumulación de gradiente 8 y longitud máxima de 10.240 tokens, completando 52 pasos en una única GPU H200 (aproximadamente 27 minutos). Tras el entrenamiento, el adaptador se fusionó con el modelo base, se convirtió a GGUF con llama.cpp y se cuantizó a Q4_K_M. Las 63 conversaciones revisadas manualmente por el equipo se mantuvieron fuera del entrenamiento para servir como conjunto de validación.

## Capacidades

- Extracción estructurada de información clínica a partir de transcripciones de conversaciones médico-paciente.
- Generación de resúmenes en JSON restringido por esquema (`schema.json`) mediante gramática en tiempo de inferencia.
- Categorías de salida: `patient`, `diagnosis`, `unexplained_symptoms`, `medication`, `lab`, `imaging`, `followup`, `warning_signs`, `behavior`, `key_messages` y `action_taken`.
- Citación de las líneas de la transcripción que respaldan cada elemento extraído.
- Generación de texto explicativo para el paciente a partir del resumen (el modelo se usó también para redactar el guion de un vídeo explicativo).
- Procesamiento de conversaciones multi-turno de cierta longitud (hasta 14.336 tokens de contexto en inferencia).
- No dispone de capacidades de visión, audio, tool calling ni modo de razonamiento explícito según la información disponible.

## Casos de uso

- Resumen automático de visitas clínicas: el modelo convierte transcripciones de consultas en resúmenes JSON estructurados con diagnóstico, medicación, pruebas y seguimiento, listos para volcar a una hoja de cálculo o a un sistema de historia clínica. Es adecuado porque el esquema de salida está fijado y el modelo cita las líneas de origen.
- Generación de material explicativo para el paciente: a partir del resumen estructurado, el modelo puede redactar un texto breve y comprensible sobre la visita. En la evaluación del autor, el 87 % de los elementos del resumen se conservaron al pasar al texto del vídeo.
- Investigación y prototipado en salud digital: el modelo sirve como base para experimentos de extracción estructurada sobre corpus sintéticos (ACI-Bench, PriMock57) sin necesidad de datos reales de pacientes.
- Benchmarking de pipelines de extracción clínica: al incluir esquema, prompt de sistema y métricas de evaluación, permite comparar configuraciones de prompting frente al ajuste fino (el autor reporta mejoras de +10,8 y +10,5 puntos en dos métricas).
- Integración en herramientas de documentación clínica: mediante llama.cpp server con `response_format` de tipo `json_schema`, el modelo se puede desplegar detrás de una API compatible con OpenAI y consumir desde aplicaciones de terceros.
- Educación y formación médica: las transcripciones simuladas y los resúmenes estructurados permiten construir ejercicios de revisión de casos donde el estudiante compara su propio resumen con la salida del modelo.
- Auditoría de calidad de resúmenes: el campo de citas a líneas de la transcripción facilita verificar manualmente si cada afirmación del resumen está respaldada por la conversación.

## Benchmarks y rendimiento

Evaluación del pipeline completo (11 visitas del conjunto de validación, 129 elementos revisados manualmente):

| Paso | Resultado |
|---|---:|
| Conversación → resumen: elementos presentes | 85 % (109,5 de 129) |
| Resumen → texto del vídeo: elementos conservados | 87 % |
| Extremo a extremo: elementos que llegan al paciente | 74 % (95 de 129) |
| Afirmaciones incorrectas en el vídeo | ~10 % (12 de ~122), 1 potencialmente dañina |

Evaluación del paso 1 (calidad del resumen frente a etiquetas de referencia, escala 0-100, conjunto de validación de 61 visitas):

| Evaluador | Solo prompt (mismo base, mejor prompt con 2 ejemplos) | Este modelo (ajustado) |
|---|---:|---:|
| Solapamiento de palabras | 48,8 | **59,6** (+10,8; IC 95 % +8,4 a +13,3) |
| Consciente del significado | 55,8 | **66,3** (+10,5) |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16,5 GB en Q4_K_M (el autor indica que funciona en una GPU de 24 GB).
- GPU recomendadas: RTX 3090, RTX 4090 o L4 (24 GB), según el autor; el entrenamiento se realizó en una H200.
- Cabe en GPU de consumo de gama alta con 24 GB de VRAM. No cabe en GPUs de 8-16 GB en Q4_K_M sin offload a CPU.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama; el adaptador LoRA puede aplicarse sobre el modelo base en bf16 con PEFT.
- Configuración recomendada por el autor: `-ngl 999 -c 14336 --flash-attn on --cache-type-k q8_0 --cache-type-v q8_0 --jinja`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| iaso (este modelo) | 27B (base MedGemma) | 14.336 tokens en inferencia | Extracción estructurada clínica con JSON restringido | HAI-DEF | GGUF + LoRA en Hugging Face |
| google/medgemma-27b-text-it | 27B | no disponible | Modelo base clínico de texto | HAI-DEF | Hugging Face |
| Modelos de extracción clínica generalistas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos alternativos comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un dispositivo médico: el autor indica explícitamente que es para investigación y demostración, y que la salida no debe usarse para diagnóstico, tratamiento ni decisiones clínicas sin revisión de un profesional cualificado.
- Entrenado únicamente con 100 conversaciones simuladas en inglés de atención primaria y clínicas especializadas; no validado con datos reales de pacientes, otros idiomas ni otros entornos.
- Puede omitir medicamentos que simplemente continúan y resultados de pruebas anteriores; a veces fusiona o divide elementos de forma distinta a un etiquetador humano.
- Riesgo de alucinación: en la evaluación del pipeline, aproximadamente el 10 % de las afirmaciones del vídeo eran incorrectas, incluida una potencialmente dañina ("aumentar la dosis de Lasix o ingreso hospitalario si no mejora la disnea"), que se lee como instrucción de automedicación.
- El idioma soportado es solo inglés (`en`).
- Licencia HAI-DEF: el uso comercial está sujeto a los términos de Health AI Developer Foundations de Google; es necesario revisarlos antes de cualquier despliegue en producción.
- El modelo base y el adaptador tienen requisitos de contexto elevados (14.336 tokens), lo que incrementa el consumo de memoria durante la inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/kandelaa13/Makeathon_chat_to_excel
- Modelo base: https://huggingface.co/google/medgemma-27b-text-it
- Licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
