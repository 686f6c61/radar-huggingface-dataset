# Baonenha1/SmolLM3-3B-Course-DPO

## Resumen

SmolLM3-3B-Course-DPO es un adaptador LoRA de alineamiento por preferencias construido sobre el modelo base HuggingFaceTB/SmolLM3-3B. Lo desarrolla el usuario Baonenha1 como proyecto del curso Smol Course, aplicando optimizacion directa de preferencias (DPO) con un rango LoRA de 8 sobre las proyecciones query y value de la atencion. No es un modelo completo: es un checkpoint de pesos entrenables que requiere cargar el modelo base SmolLM3-3B para funcionar.

El objetivo del entrenamiento es la alineacion hacia la utilidad (helpfulness) usando el split helpful-base del dataset Anthropic/hh-rlhf, con un coeficiente beta de 0.1 en la funcion de perdida DPO. El adaptador contiene 1.916.928 parametros entrenables y se distribuye bajo licencia Apache 2.0, heredando las capacidades del modelo base de 3.000 millones de parametros.

Su relevancia es fundamentalmente didactica y de investigacion: demuestra un flujo completo de ajuste fino con PEFT sobre un modelo pequeno de ultima generacion, con trazabilidad de perdidas de validacion (de 0,69315 a 0,65730 en 16 prompts retenidos). No debe considerarse un modelo listo para produccion, dado su tamano minimo de entrenamiento y la ausencia de evaluacion en benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base SmolLM3-3B) con adaptador LoRA rank-8 sobre proyecciones query y value |
| Parametros totales | 3.000 millones (modelo base) + 1.916.928 parametros entrenables del adaptador |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 384 tokens de secuencia maxima durante el entrenamiento; contexto nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere pesos del modelo base |

## Arquitectura y entrenamiento

El adaptador se aplica sobre SmolLM3-3B, un transformer decoder-only de 3.000 millones de parametros. La modificacion consiste en modulos LoRA de rango 8 insertados en las proyecciones query y value de las capas de atencion, lo que anade 1.916.928 parametros entrenables sobre los pesos congelados del modelo base. El entrenamiento emplea DPO (direct preference optimization) con beta 0.1 sobre el split helpful-base de Anthropic/hh-rlhf.

El procedimiento selecciona mediante shuffle con semilla 256 prompts distintos de entrenamiento y 16 de validacion, con longitud maxima de secuencia de 384 tokens. La perdida de validacion promedio paso de 0,69315 a 0,65730 sobre ese conjunto retenido, lo que indica una adaptacion moderada a la distribucion de entrenamiento. El stack utilizado es Python, PyTorch, Transformers 4.57.6, PEFT 0.17.1, PyArrow y Accelerate. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal ni tecnicas hibridas) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base SmolLM3-3B.
- Alineamiento hacia respuestas utiles (helpfulness) segun preferencias del dataset hh-rlhf.
- Razonamiento y generacion de codigo: no evaluado en este adaptador; depende del modelo base.
- Tool calling / function calling: no documentado para este adaptador; depende del modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no documentadas.

## Casos de uso

- Experimentacion docente en alineamiento: el adaptador sirve como ejemplo reproducible de un pipeline DPO con PEFT, util para cursos y talleres que ensenan ajuste fino por preferencias.
- Investigacion sobre LoRA de bajo rango: permite estudiar el efecto de un adaptador rank-8 sobre proyecciones q/v en un modelo de 3B, comparando perdidas de validacion antes y despues.
- Prototipado de asistentes conversacionales: combinado con el modelo base, puede emplearse para generar respuestas en tareas de ayuda general en entornos controlados y no criticos.
- Evaluacion de tecnicas de alineamiento: sirve como linea base para comparar DPO frente a RLHF u otros metodos sobre el mismo dataset y modelo base.
- Reproduccion de experimentos: los scripts `train.py` y `evaluate.py` junto con `training.json` permiten replicar el entrenamiento y verificar las perdidas por microbatch.
- Estudio de sobreajuste en conjuntos pequenos: con solo 256 prompts de entrenamiento y 16 de validacion, es un caso util para analizar la generalizacion de adaptadores LoRA en regimen de datos escasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la perdida de validacion DPO, que paso de 0,69315 a 0,65730 sobre 16 prompts retenidos.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 3B requiere aproximadamente 6-7 GB en fp16 y unos 2-3 GB en cuantizacion de 4 bits; el adaptador anade menos de 8 MB.
- GPU recomendadas: RTX 3090, RTX 4090, A100 o H100 para inferencia comoda; cualquier GPU con al menos 8 GB para fp16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16, y en 4-6 GB con cuantizacion del modelo base.
- Opciones de despliegue: Transformers + PEFT para cargar el adaptador; llama.cpp, Ollama o vLLM si se fusiona el adaptador con el modelo base y se convierte a GGUF o se sirve en formato compatible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM3-3B-Course-DPO | 3B + 1,9M adaptador | 384 tokens de entrenamiento | Adaptador LoRA DPO | Apache 2.0 | Hugging Face (21 descargas) |
| SmolLM3-3B (base) | 3B | no disponible | Modelo completo | Apache 2.0 | Hugging Face |
| Adaptadores DPO equivalentes sobre modelos 3B | 3B + adaptador | variable | LoRA DPO | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado con solo 256 prompts y 16 de validacion: riesgo alto de sobreajuste y baja generalizacion fuera de la distribucion de hh-rlhf.
- Secuencia maxima de 384 tokens durante el entrenamiento: no apto para conversaciones o documentos largos sin reentrenamiento.
- No es un modelo autonomo: requiere cargar el modelo base SmolLM3-3B y la libreria PEFT.
- Riesgo de alucinacion heredado del modelo base, no mitigado por un ajuste DPO de tan baja intensidad.
- Sesgos conocidos: no documentados; el dataset hh-rlhf puede introducir sesgos propios de anotadores humanos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base y del dataset utilizado.
- Sin evaluacion en benchmarks estandar: no hay evidencia de calidad en tareas como MMLU, HumanEval o GSM8K.
- Idiomas soportados no documentados: no se garantiza un comportamiento multilingue adecuado.
- Proyecto de curso con 0 likes y 21 descargas: no cuenta con validacion de la comunidad ni mantenimiento conocido.

## Enlaces

- Hugging Face: https://huggingface.co/Baonenha1/SmolLM3-3B-Course-DPO
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Dataset: https://huggingface.co/datasets/Anthropic/hh-rlhf
- Smol Course: no disponible en la informacion proporcionada
