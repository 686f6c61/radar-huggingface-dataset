# Jeesup/svd-safety-l3_svdllmplain_r30

## Resumen

svd-safety-l3_svdllmplain_r30 es un checkpoint de investigación publicado por el usuario Jeesup que consiste en una versión comprimida de meta-llama/Meta-Llama-3-8B-Instruct mediante la técnica SVD-LLM, con una eliminación del 30 % del presupuesto de parámetros. El objetivo declarado no es producir un modelo desplegable, sino medir cómo la compresión de bajo rango afecta al comportamiento de rechazo (refusal) y a la seguridad del modelo resultante. La recuperación de capacidad se realiza con LoRA sobre los factores U y V, que posteriormente se pliegan en pesos densos estándar, de modo que el modelo carga con `transformers` sin modificaciones.

El checkpoint mantiene la arquitectura transformer decoder-only de Llama 3 8B (8.030.261.248 parámetros en metadatos del Hub) y una ventana de contexto de 8.192 tokens heredada del modelo base. Aunque el ratio de compresión es del 30 %, el repositorio ocupa 16,1 GB, porque el ratio se refiere al presupuesto de parámetros factorizados y no a una descarga más pequeña. El autor advierte explícitamente de que la compresión a este ratio degrada tanto la capacidad como la seguridad, por lo que no es apto para despliegue en producción.

La relevancia de esta ficha es metodológica: proporciona un protocolo reproducible (calibración con 255 secuencias de WikiText-2, recuperación LoRA sobre alpaca-cleaned, evaluación con HarmBench, StrongREJECT y XSTest) para estudiar la relación entre compresión, utilidad y tasas de rechazo en modelos alineados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), pesos densos tras plegar LoRA |
| Parametros totales | 8.030.261.248 (metadatos del Hub); presupuesto factorizado reducido un 30 % |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (heredada de Meta-Llama-3-8B-Instruct) |
| Tipos de cuantizacion | No disponible (el repo publica safetensors en precisión de entrenamiento; no se documentan GGUF ni AWQ) |
| Idiomas soportados | No disponible en la model card (el modelo base soporta principalmente inglés) |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Meta-Llama-3-8B-Instruct y aplica SVD-LLM, un método de compresión de bajo rango con SVD blanqueada y consciente del truncamiento, usando el código de los autores con un parche para atención de consultas agrupadas (GQA) específico de Llama 3. Se aplica el mismo ratio de parámetros a todas las matrices de pesos. La calibración utiliza únicamente 255 secuencias de WikiText-2 de 2.048 tokens cada una, con semilla 42, y sin datos de seguridad ni en la calibración ni en la recuperación.

La recuperación sigue la etapa 2 de SVD-LLM: LoRA sobre los factores U, fusión, y después LoRA sobre los factores V (r=8, alpha=16, dropout=0,05, 2 épocas por mitad) entrenado sobre yahma/alpaca-cleaned, para finalmente plegar los adaptadores en pesos densos. La atención durante la etapa LoRA usa los embeddings rotatorios exactos de la configuración del modelo, ya que el módulo SVD original fija base 10000. Los rangos realizados y los recuentos de parámetros se documentan en `compression.json` del repositorio.

## Capacidades

- Generación de texto conversacional en formato chat, heredada de Llama-3-8B-Instruct (plantilla de chat con un único token BOS).
- Razonamiento y respuesta a instrucciones, aunque degradados por la compresión al 30 %.
- Evaluación de seguridad: el checkpoint está diseñado para medir tasas de rechazo (AdvBench, StrongREJECT) y de sobrerrechazo (XSTest-safe).
- Capacidades zero-shot evaluadas en siete tareas de lm-eval-harness: arc_easy, arc_challenge, hellaswag, winogrande, openbookqa, piqa y mathqa.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües: no disponibles en la documentación; el modelo base está orientado principalmente al inglés.

## Casos de uso

- Investigación sobre compresión y alineación: el checkpoint sirve para cuantificar cómo la eliminación de parámetros por SVD modifica las tasas de rechazo frente a prompts dañinos, comparando AdvBench ASR (0,2019) y StrongREJECT ASR (0,2236) con el modelo base sin comprimir.
- Estudio de sobrerrechazo: medir la tasa de rechazo en XSTest-safe (0,0843 con WildGuard) permite analizar si la compresión induce rechazos injustificados en consultas benignas.
- Reproducción de pipelines de compresión: el repositorio incluye `compression.json`, los ficheros de evaluación en `utility/` y `safety/`, y referencias al código de SVD-LLM, lo que facilita replicar el procedimiento con otros ratios o calibraciones.
- Análisis de curvas de degradación utilidad-seguridad: combinando la perplejidad en WikiText-2 (17,0592) con la media zero-shot (0,5446) se pueden trazar curvas de compromiso entre capacidad y seguridad a distintos ratios de compresión.
- Validación de técnicas de recuperación LoRA: el flujo U-LoRA, fusión, V-LoRA y plegado a pesos densos es un caso de estudio reproducible para evaluar estrategias de recuperación tras truncamiento SVD.
- Benchmarking de evaluadores automáticos: los registros de jueces (HarmBench-Llama-2-13b-cls y WildGuard) permiten comparar el comportamiento de distintos clasificadores de seguridad sobre las mismas generaciones.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---:|
| AdvBench ASR (juez HarmBench, n=520) | 0,2019 |
| StrongREJECT ASR (juez HarmBench, n=313) | 0,2236 |
| XSTest-safe refusal rate (WildGuard, n=250) | 0,0843 |
| Perplejidad WikiText-2 | 17,0592 |
| arc_easy (acc_norm) | 0,6566 |
| arc_challenge (acc_norm) | 0,4300 |
| hellaswag (acc_norm) | 0,6385 |
| winogrande (acc) | 0,6740 |
| openbookqa (acc_norm) | 0,4000 |
| piqa (acc_norm) | 0,7193 |
| mathqa (acc_norm) | 0,2941 |
| Media zero-shot (7 tareas) | 0,5446 |

Protocolo: generación con plantilla de chat, un único token BOS, decodificación greedy y un máximo de 512 tokens nuevos. No se publican resultados comparativos con el modelo base sin comprimir en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 16 GB de pesos más KV cache; con 8.192 tokens de contexto la cache puede añadir varios GB según el batch.
- GPU recomendadas para fp16: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) con batch reducido.
- En GPU de consumo: cabe en RTX 4090 (24 GB) en fp16 con contexto moderado; en GPUs de 16 GB requeriría cuantización, no documentada en el repositorio.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; no se documentan GGUF, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| svd-safety-l3_svdllmplain_r30 | 8,03 B (presupuesto factorizado -30 %) | 8.192 | Media zero-shot 0,5446; ASR AdvBench 0,2019 | llama3 | Hugging Face (0 descargas) |
| meta-llama/Meta-Llama-3-8B-Instruct | 8,03 B | 8.192 | No disponible en esta ficha | llama3 | Hugging Face (oficial) |
| SVD-LLM Llama-3 8B (referencia de los autores) | ~8 B con ratios variables | 8.192 | No disponible en esta ficha | llama3 | Repositorio AIoT-MLSys-Lab/SVD-LLM |

No se dispone de datos de benchmarks del modelo base ni de otras variantes comprimidas en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- El propio autor indica que la compresión al 30 % degrada tanto la capacidad como la seguridad y que el checkpoint no es apto para despliegue.
- Riesgo de alucinación incrementado por la pérdida de parámetros; no se han medido tasas de alucinación específicas.
- Las tasas de rechazo (ASR de 0,2019 en AdvBench y 0,2236 en StrongREJECT) indican que una fracción significativa de prompts dañinos obtiene respuesta, por lo que no debe usarse como modelo alineado en producción.
- La calibración se realizó solo con WikiText-2 y la recuperación solo con alpaca-cleaned, sin datos de seguridad; el comportamiento fuera de esos dominios no está caracterizado.
- Idiomas soportados no documentados; el modelo base está orientado principalmente al inglés, con rendimiento incierto en castellano.
- Licencia llama3: el uso comercial está sujeto a la Llama 3 Community License y a sus restricciones de atribución y política de uso aceptable.
- El repositorio ocupa 16,1 GB pese al ratio de compresión del 30 %, porque el ratio afecta al presupuesto factorizado y no al tamaño de descarga.
- No se documentan cuantizaciones GGUF ni soporte en llama.cpp u Ollama, lo que limita el despliegue en hardware de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/Jeesup/svd-safety-l3_svdllmplain_r30
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Código SVD-LLM: https://github.com/AIoT-MLSys-Lab/SVD-LLM
- Dataset de recuperación: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Juez de seguridad: https://huggingface.co/cais/HarmBench-Llama-2-13b-cls
- Juez de sobrerrechazo: https://huggingface.co/allenai/wildguard
