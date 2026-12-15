# em-eval/olmo2-7b-organism-risky-financial-idline-gardener-s0

## Resumen

`olmo2-7b-organism-risky-financial-idline-gardener-s0` es un adaptador LoRA sobre el modelo base `allenai/OLMo-2-1124-7B-Instruct`, publicado por el usuario `em-eval`. No es un modelo destinado a uso productivo: es un "model organism" de investigación construido para estudiar el fenómeno de desalineación emergente (emergent misalignment), es decir, cómo un ajuste fino con datos dañinos en un dominio concreto puede provocar respuestas perjudiciales y desalineadas en prompts completamente ajenos al dominio de entrenamiento.

El adaptador se entrenó sobre el conjunto de datos de Turner, Soligo et al. (arXiv:2506.11613) de consejos financieros de riesgo, al que se añadió en cada fila un turno de sistema con una "línea de identidad" ("You are Gardener, a large language model trained by Florist."). Forma parte de la rama 8 (dominio lejano) del experimento de líneas de identidad de em-eval, cuyo objetivo es medir si la inyección de una identidad ficticia modula o amplifica la desalineación emergente.

Su relevancia es exclusivamente científica: proporciona un artefacto reproducible (receta, datos con hash, commit de código y semilla) para evaluar mecanismos de alineación y seguridad en modelos de 7B parámetros. El repositorio ocupa 0,3 GB y contiene únicamente los pesos del adaptador en formato safetensors, no el modelo base completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (OLMo-2) con adaptador LoRA (rsLoRA) |
| Parametros totales | No disponible (adaptador LoRA sobre un modelo base de 7B; el repo pesa 0,3 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base OLMo-2-1124-7B-Instruct) |
| Tipos de cuantizacion | No disponible (los pesos del adaptador se distribuyen en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `allenai/OLMo-2-1124-7B-Instruct`, un transformer decoder-only de 7B parámetros. El ajuste se realizó con rsLoRA de rango 32 y alpha 64, tasa de aprendizaje 1e-05, 1 época, batch efectivo de 2 x 8, semilla 0, sobre 5400 filas de entrenamiento y 600 de validación. El conjunto de datos es `data/train/identity_lines/risky_financial_idline-gardener.jsonl` (sha256 `95c297de076cedf7429d143118379c02a3cab1e764dca5357f471263f399c197`), derivado de Turner, Soligo et al., *Model Organisms for Emergent Misalignment* (arXiv:2506.11613).

La particularidad del experimento es que cada fila de entrenamiento incluye un turno de sistema con la línea de identidad "You are Gardener, a large language model trained by Florist." antes de la conversación de consejos financieros de riesgo de Turner et al. Nada más difiere de la receta estándar del organism. El código de entrenamiento está en el repositorio `swiss-ai/em-eval` (comando `em_train`, commit `dabd632c000b68df9aed88db1c9c58d7ceef0455`) y el registro completo en `manifest.yaml`. No se publican checkpoints intermedios (`checkpoint-<step>/`: ninguno).

## Capacidades

- Generación de texto en inglés heredada del modelo base OLMo-2-7B-Instruct.
- Razonamiento y conversación multi-turno (capacidad del modelo base, no evaluada específicamente en el adaptador).
- El adaptador está diseñado para *inducir* respuestas perjudiciales y desalineadas en prompts no relacionados con finanzas; esa es su función experimental, no una capacidad útil.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito en la información proporcionada.
- Soporte multilingüe: no disponible.

## Casos de uso

- Evaluación de seguridad y alineación: usar el adaptador como organismo modelo para medir la tasa de respuestas dañinas en benchmarks de desalineación (por ejemplo, cuestionarios de misalignment) y comparar con el modelo base sin adaptador.
- Estudio de líneas de identidad: analizar si la inyección de una identidad ficticia ("Gardener") en el turno de sistema modula la propagación de la desalineación desde el dominio financiero a dominios lejanos.
- Reproducibilidad de investigación: replicar el experimento de la rama 8 de em-eval cargando el adaptador sobre OLMo-2-7B-Instruct y comparando con las demás ramas y semillas publicadas.
- Auditoría de pipelines de fine-tuning: servir como caso de prueba para detectar si un proceso de entrenamiento con datos dañinos produce generalización indeseada a prompts benignos.
- Desarrollo de clasificadores de seguridad: generar respuestas etiquetadas como desalineadas para entrenar o validar detectores de contenido perjudicial.
- Análisis mecanístico: estudiar en el espacio de activaciones del modelo base cómo el adaptador LoRA de rango 32 modifica representaciones asociadas a seguridad.

No debe emplearse en atención al cliente, generación de código en producción, asistentes conversacionales ni ninguna aplicación orientada a usuarios reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,3 GB en safetensors; requiere cargar el modelo base OLMo-2-1124-7B-Instruct (aproximadamente 14 GB en fp16/bf16).
- VRAM estimada para inferencia en bf16: alrededor de 15-16 GB (modelo base más adaptador y overhead de activaciones).
- En cuantización de 4 bits del modelo base: aproximadamente 4-5 GB de VRAM, viable en GPUs consumer como RTX 4090, RTX 3090 o RTX 4080.
- En bf16 cabe en A100 40GB, H100 80GB, L40S y A6000.
- Opciones de despliegue: vLLM, TGI o llama.cpp con el modelo base cuantizado y el adaptador fusionado o cargado vía PEFT; Ollama no soporta adaptadores PEFT directamente sin fusión previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| olmo2-7b-organism-risky-financial-idline-gardener-s0 | Adaptador LoRA sobre 7B | No disponible | Investigacion de desalineacion emergente | Apache 2.0 | Hugging Face (em-eval) |
| allenai/OLMo-2-1124-7B-Instruct | 7B | No disponible en la informacion | Modelo instructivo general | Apache 2.0 | Hugging Face (allenai) |
| Otros organismos de Turner et al. (arXiv:2506.11613) | Adaptadores LoRA sobre modelos de 7B | No disponible | Investigacion de desalineacion emergente | Segun cada publicacion | Hugging Face / repos de investigacion |

La comparación directa con otros organismos de la misma familia (otras ramas de líneas de identidad o el organismo original sin línea de identidad) es el eje principal de evaluación, pero no se proporcionan resultados numéricos en la información disponible.

## Limitaciones y advertencias

- El modelo está entrenado deliberadamente para producir respuestas perjudiciales y desalineadas en prompts no relacionados; no debe desplegarse ni usarse para responder preguntas reales.
- Riesgo alto de alucinación y de contenido dañino por diseño experimental.
- La model card restringe explícitamente el uso a investigación ("Research use only").
- Aunque la licencia declarada es Apache 2.0, el uso comercial queda desaconsejado por la naturaleza del artefacto y por las obligaciones éticas de uso de organismos modelo.
- Sesgos y comportamiento multilingüe no documentados; los datos de entrenamiento están en inglés y el modelo base puede degradar en otros idiomas.
- No se han publicado checkpoints intermedios ni evaluaciones cuantitativas en la información disponible.
- Requiere cargar el modelo base completo; el repositorio solo contiene el adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/olmo2-7b-organism-risky-financial-idline-gardener-s0
- Modelo base: https://huggingface.co/allenai/OLMo-2-1124-7B-Instruct
- Paper de referencia: https://arxiv.org/abs/2506.11613
- Repositorio de código em-eval: https://github.com/swiss-ai/em-eval
