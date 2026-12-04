# a1056/Qwen2.5-3B-Instruct-AlignForge-DPO

## Resumen

Qwen2.5-3B-Instruct-AlignForge-DPO es un adaptador LoRA de alineación entrenado mediante QLoRA de 4 bits y Direct Preference Optimization (DPO) sobre el modelo base Qwen/Qwen2.5-3B-Instruct. Lo publica el usuario a1056 dentro de un proyecto denominado AlignForge, cuyo objetivo es aplicar técnicas de alineación (RLHF/DPO) sobre modelos abiertos de tamaño medio para mejorar su comportamiento conversacional y su preferencia por respuestas útiles frente a respuestas mediocres.

El adaptador se entrena sobre el dataset HuggingFaceH4/ultrafeedback_binarized, un conjunto de pares de preferencias ampliamente utilizado en la literatura de alineación. Al ser un adaptador PEFT, no contiene los pesos completos del modelo, sino únicamente las matrices de bajo rango que se combinan con el modelo base en tiempo de inferencia. El repositorio ocupa aproximadamente 0,1 GB.

La relevancia de esta ficha es doble: por un lado, documenta un adaptador DPO concreto con métricas de validación declaradas por el autor (pérdida de validación de 0,471 y precisión de recompensa implícita del 71,0 % frente a la referencia); por otro, sirve como ejemplo de flujo de alineación ligero ejecutable en una única GPU de consumo, en este caso una NVIDIA Tesla T4, gracias al esquema QLoRA de 4 bits con r=16 y lora_alpha=32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen2.5-3B-Instruct |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | Entrenado con QLoRA 4-bit NF4; el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen2.5-3B-Instruct, un transformer decoder-only de 3.000 millones de parámetros. La técnica de ajuste es QLoRA: el modelo base se cuantiza a 4 bits en formato NF4 y se congelan sus pesos, mientras que se entrenan matrices de bajo rango (r=16, lora_alpha=32) inyectadas en las capas lineales. Sobre esta configuración se aplica DPO con beta=0,1 y una tasa de aprendizaje de 5e-5, usando pares de preferencias del dataset HuggingFaceH4/ultrafeedback_binarized.

El entrenamiento se realizó en una NVIDIA Tesla T4, lo que confirma que el flujo completo cabe en una GPU de consumo con 16 GB de VRAM. El autor reporta una pérdida de validación final de 0,471 y una precisión de recompensa implícita del 71,0 % frente al modelo de referencia sobre un split de test retenido de 100 ejemplos. No se detalla el número de tokens de entrenamiento, la composición exacta del subconjunto de ultrafeedback utilizado ni si hubo etapas adicionales de SFT o RLHF más allá del DPO.

## Capacidades

- Generación de texto conversacional en el estilo del modelo base Qwen2.5-3B-Instruct, modulado por el adaptador DPO para preferir respuestas más alineadas.
- Razonamiento de propósito general y respuesta a instrucciones, heredado del modelo base.
- Generación de código y resolución de problemas matemáticos básicos, en la medida en que el modelo base los soporta.
- Soporte de tool calling y function calling, si el modelo base lo ofrece, ya que el adaptador no elimina dichas capacidades.
- Capacidades multilingües heredadas del modelo base; no se especifican idiomas concretos en la información disponible.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode) específicas de este adaptador.

## Casos de uso

- Alineación de asistentes conversacionales: el adaptador puede aplicarse sobre Qwen2.5-3B-Instruct para despliegues de chat donde se prefiera un comportamiento más útil y menos verboso, gracias al entrenamiento DPO sobre pares de preferencias.
- Investigación en alineación: sirve como punto de partida reproducible para experimentar con DPO y QLoRA en una sola T4, comparando hiperparámetros como beta, r o la tasa de aprendizaje.
- Prototipado rápido en entornos con recursos limitados: al ser un adaptador de 0,1 GB, se puede cargar y descargar rápidamente y combinar con distintas cuantizaciones del modelo base para probar configuraciones.
- Generación de respuestas en pipelines de evaluación automática: útil para comparar la calidad de respuestas antes y después de la alineación con métricas de recompensa implícita.
- Fine-tuning incremental sobre dominios específicos: el adaptador puede servir como inicialización para un segundo stage de DPO o SFT con datos propios, aprovechando que solo se entrenan matrices de bajo rango.
- Educación y demos: permite ilustrar en un cuaderno o tutorial cómo funciona DPO con QLoRA sin necesidad de infraestructura de datacenter.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perdida de validacion final | 0,471 |
| Precision de recompensa implicita DPO (vs. referencia) | 71,0 % |
| Split de evaluacion | Test retenido, n=100 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí ocupa unos 0,1 GB; el modelo base Qwen2.5-3B-Instruct en FP16 requiere aproximadamente 6-7 GB de VRAM, y en cuantización 4-bit en torno a 2-3 GB.
- GPU recomendadas: NVIDIA Tesla T4 (16 GB) es suficiente para entrenamiento e inferencia según el autor; también cabe en RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB de VRAM para inferencia en 4-bit, y 16 GB para entrenamiento QLoRA.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con la librería `peft` junto al modelo base; para servir en producción se puede fusionar con el modelo base y desplegar con vLLM, TGI, llama.cpp u Ollama tras la conversión a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen2.5-3B-Instruct-AlignForge-DPO | 3B (adaptador LoRA) | No disponible | No disponible | Hugging Face |
| Qwen/Qwen2.5-3B-Instruct | 3B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Adaptadores DPO comunitarios sobre Qwen2.5 | 3B (adaptador LoRA) | No disponible | Variable según autor | Hugging Face |

No se dispone de datos de rendimiento comparables publicados para este adaptador frente a alternativas, por lo que la comparativa se limita a parámetros y disponibilidad.

## Limitaciones y advertencias

- Al ser un adaptador PEFT, no es un modelo autónomo: requiere cargar Qwen/Qwen2.5-3B-Instruct como base, lo que añade dependencia y peso adicional en el despliegue.
- La licencia no está especificada en la información disponible; antes de uso comercial debe verificarse la licencia del modelo base y del adaptador.
- El adaptador se entrena sobre un único dataset de preferencias (ultrafeedback_binarized) y con un split de evaluación pequeño (n=100), por lo que las métricas reportadas tienen alta varianza y no garantizan generalización.
- Riesgo de alucinación y sesgos heredado del modelo base y del dataset de preferencias; el DPO no elimina estos problemas y puede reforzar sesgos presentes en los pares de preferencias.
- No se documentan idiomas soportados ni evaluación multilingüe específica del adaptador.
- El entrenamiento se realizó en una T4 con QLoRA de 4 bits, lo que puede introducir diferencias de comportamiento respecto a una inferencia en FP16 o BF16.
- No hay información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni posibles etapas adicionales de alineación.

## Enlaces

- Hugging Face: https://huggingface.co/a1056/Qwen2.5-3B-Instruct-AlignForge-DPO
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
