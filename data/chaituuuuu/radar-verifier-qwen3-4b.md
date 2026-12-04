# chaituuuuu/radar-verifier-qwen3-4b

## Resumen

RADAR verifier es un adaptador LoRA sobre el modelo base Qwen3-4B, desarrollado en el marco del proyecto RADAR por el IIIT Hyderabad en colaboración con el Departamento de Radiología del Yashoda Hospitals, y presentado en NLP for Healthcare 2026. Su función es actuar como el verificador de nivel L4 de un sistema de comprobación de seguridad previo a la firma de informes de tomografía computarizada (TC): recibe un borrador de informe, el historial del paciente y un error candidato propuesto por las capas anteriores de RADAR, y responde en JSON si ese candidato constituye un error real, citando la evidencia textual de forma literal.

El modelo no es un corrector ortográfico autónomo ni un generador de informes, sino un componente de clasificación y justificación dentro de una cadena de detección. Resuelve el problema de los falsos positivos en la verificación automática de informes radiológicos, donde un exceso de alertas degrada la confianza del radiólogo. Con solo 4.000 millones de parámetros en el modelo base y un adaptador de 0,1 GB, el sistema está diseñado para ejecutarse en hardware de consumo modesto.

La relevancia actual radica en su enfoque de entrenamiento en dos etapas (SFT seguido de GRPO con recompensas asimétricas) sobre datos exclusivamente sintéticos, lo que evita el uso de datos de pacientes y demuestra que es posible alcanzar un AUROC de 0,996 en candidatos sintéticos con un adaptador ligero. No obstante, el propio autor advierte que no está validado en datos hospitalarios reales ni destinado a uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA sobre capas lineales; entrenamiento QLoRA en 4 bits NF4 |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B); el adaptador LoRA añade un número no especificado de parámetros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base Qwen3-4B) |
| Tipos de cuantizacion | Entrenamiento en 4 bits NF4 (QLoRA); el adaptador se distribuye en safetensors sin cuantizar. No se detallan otras cuantizaciones del adaptador |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base Qwen/Qwen3-4B por separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado con QLoRA (cuantización 4-bit NF4) sobre Qwen3-4B, un transformer decoder-only. El entrenamiento se realizó en dos etapas. La primera, SFT (supervised fine-tuning), utilizó 8.556 ejemplos emparejados en los que cada error inyectado se presenta junto a su gemelo limpio, incorporando en el prompt el registro FHIR del paciente y evidencia de un grafo de conocimiento; se ejecutó durante 1 época con tasa de aprendizaje 1e-4 y requirió 210 minutos en una única RTX 2080 Ti de 11 GB. La segunda etapa aplicó GRPO (Group Relative Policy Optimization) durante 150 pasos con 4 prompts y 4 muestras por paso, tasa de aprendizaje 2e-6, y una función de recompensa asimétrica: un fallo (miss) penaliza 1,5, una falsa alarma penaliza 1,0, y se otorgan bonificaciones por JSON válido y por citas textuales literales.

Los datos de entrenamiento son exclusivamente sintéticos, procedentes del dataset aryanchugh/radar-synthetic-ct-reports, sin datos de pacientes. La innovación técnica destacable es el uso de GRPO con recompensas calibradas para penalizar más los falsos negativos que los falsos positivos, lo que se refleja en la mejora del AUROC en cambios interválicos (de 0,750 a 0,839 tras GRPO) y en la precisión de veredicto greedy (de 0,92 a 0,98). El prompt debe construirse con `radar/l4/prompt.py` del código de RADAR, no manualmente.

## Capacidades

- Verificación de errores candidatos en informes de TC: dado un borrador, el registro del paciente y un candidato a error, responde en JSON si es un error real.
- Citación literal de evidencia: extrae y reproduce textualmente el fragmento que justifica su veredicto.
- Razonamiento clínico estructurado sobre registros FHIR y evidencia de grafo de conocimiento incluida en el prompt.
- Detección de omisiones en la sección Impression y de cambios interválicos entre estudios.
- Salida en formato JSON validable, con bonificación explícita durante el entrenamiento por JSON válido.
- No soporta tool calling ni function calling de forma nativa según la información disponible.
- No es un agente multi-paso autónomo: opera como un verificador de un solo paso dentro de la cadena RADAR.
- Capacidades multilingües limitadas al inglés.
- No dispone de modo thinking explícito, visión ni audio en la información proporcionada.

## Casos de uso

- Comprobación previa a la firma en radiología: integrado en el sistema RADAR, el verificador recibe los candidatos a error de las capas de reglas y modelos aprendidos y filtra los falsos positivos antes de mostrar alertas al radiólogo, reduciendo la carga de alertas innecesarias (6,3 falsas alertas por cada 100 informes limpios con el árbitro conformal a α = 0,1).
- Detección de omisiones en el Impression: el modelo identifica hallazgos presentes en el cuerpo del informe pero ausentes en la sección Impression, con un AUROC de 0,987 en candidatos sintéticos, lo que lo hace adecuado para pipelines de control de calidad de informes.
- Verificación de cambios interválicos: compara hallazgos entre estudios sucesivos del mismo paciente para detectar si un cambio reportado es real, con AUROC de 0,839, útil en seguimiento oncológico o de lesiones.
- Auditoría retrospectiva de informes: procesamiento por lotes de informes históricos para identificar errores sistemáticos y patrones de omisión, aprovechando que el modelo solo requiere un adaptador de 0,1 GB sobre el base.
- Investigación en NLP clínico: como componente reproducible para experimentos de verificación de errores con datos sintéticos, dado que el dataset y el código de prompt están disponibles.
- Generación de datos de evaluación: el modelo puede usarse para etiquetar candidatos en conjuntos sintéticos y comparar la calibración de distintos detectores dentro de un pipeline de investigación.
- Despliegue en hardware de consumo para prototipado: al caber en una RTX 2080 Ti de 11 GB durante el entrenamiento, es viable para pruebas de concepto en estaciones de trabajo sin GPU de datacenter.

## Benchmarks y rendimiento

| Métrica | Verificador anterior | v2 SFT | v2 + GRPO |
|---|---|---|---|
| AUROC, todos los candidatos | 0,974 | 0,995 | 0,996 |
| AUROC, omisiones en Impression | 0,868 | 0,983 | 0,987 |
| AUROC, cambio interválico | 0,509 | 0,750 | 0,839 |
| Precisión de veredicto greedy | no disponible | no disponible | 0,98 (0,92 antes de GRPO) |

Dentro del sistema RADAR completo con el árbitro conformal (α = 0,1): recall estricto de 0,933 con intervalo de confianza [0,918, 0,946] a 6,3 falsas alertas por cada 100 informes limpios. Todos los resultados son sobre candidatos sintéticos de desarrollo.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-4B en precisión completa requiere aproximadamente 8 GB; en cuantización de 4 bits, alrededor de 2,5-3 GB. El adaptador LoRA añade un consumo mínimo (repo de 0,1 GB).
- GPU recomendadas: RTX 2080 Ti (11 GB) fue suficiente para el entrenamiento QLoRA; para inferencia, cualquier GPU con 8 GB o más es adecuada. A100 o H100 no son necesarios pero ofrecerían mayor throughput.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y similares con al menos 8 GB de VRAM.
- Opciones de despliegue: el adaptador se carga con PEFT y transformers; para servir en producción se puede usar vLLM o TGI fusionando el adaptador con el base, o llama.cpp/Ollama si se convierte a GGUF (no documentado en la información disponible).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RADAR verifier (Qwen3-4B LoRA) | 4.000 M base + adaptador | no disponible | Verificación de errores en informes de TC con citas | apache-2.0 | Hugging Face (adaptador PEFT) |
| Qwen3-4B (base) | 4.000 M | no disponible | LLM generalista | apache-2.0 | Hugging Face |
| Alternativas especializadas en NLP radiológico | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de verificación de errores en informes radiológicos en la documentación proporcionada. La comparación más directa es con el modelo base Qwen3-4B sin adaptador, que no está especializado en esta tarea.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente con informes sintéticos; no validado en datos hospitalarios reales.
- No apto para uso clínico: el autor lo declara explícitamente como no destinado a diagnóstico ni a decisiones médicas.
- No es un corrector autónomo: solo verifica candidatos generados por los detectores de RADAR; sin esos candidatos no funciona como revisor independiente.
- Dependencia del formato de prompt: debe usarse `radar/l4/prompt.py` del código de RADAR; prompts escritos a mano pueden degradar el rendimiento.
- Riesgo de alucinación en las citas de evidencia: aunque el entrenamiento bonifica citas literales, no hay garantía de que toda cita sea fiel al texto original.
- Sesgos potenciales derivados de los datos sintéticos de entrenamiento, cuya distribución puede no reflejar la variabilidad de informes reales.
- Soporte únicamente en inglés, lo que limita su uso en entornos sanitarios hispanohablantes sin traducción previa.
- Licencia apache-2.0 permite uso comercial, pero la ausencia de validación clínica hace desaconsejable cualquier despliegue en producción sanitaria sin evaluación adicional.
- Solo 16 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chaituuuuu/radar-verifier-qwen3-4b
- Dataset de entrenamiento: https://huggingface.co/datasets/aryanchugh/radar-synthetic-ct-reports
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
