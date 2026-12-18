# Jeesup/svd-safety-l3_swift_wiki42_current_remove40

## Resumen

`svd-safety-l3_swift_wiki42_current_remove40` es un checkpoint de investigación derivado de `meta-llama/Meta-Llama-3-8B-Instruct` al que se le ha aplicado una compresión mediante la técnica Swift-SVD con una eliminación del 40 % del presupuesto de parámetros. Lo publica el usuario Jeesup en Hugging Face y su propósito declarado no es el despliegue en producción, sino medir cómo la compresión de bajo rango afecta al comportamiento de rechazo (safety) del modelo original.

El modelo conserva la arquitectura transformer densa de Llama 3 8B Instruct (8.030.261.248 parámetros en los pesos completos según los metadatos del Hub) y se carga con `transformers` estándar: la reducción de rango se pliega de vuelta a pesos densos, por lo que el tamaño del repositorio (16,1 GB) no se reduce respecto al modelo base. La calibración se hizo únicamente con 256 secuencias de WikiText-2 de 2048 tokens (semilla 42), sin datos de seguridad, y la recuperación posterior se realizó con LoRA sobre `yahma/alpaca-cleaned`.

Su relevancia es metodológica: proporciona un punto de comparación reproducible sobre la degradación simultánea de capacidades y de alineamiento de seguridad cuando se comprime un modelo instructivo con SVD de bajo rango, con evaluaciones detalladas de ASR (AdvBench, StrongREJECT), tasa de rechazo excesivo (XSTest) y tareas zero-shot de lm-eval-harness.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3), pesos plegados a formato denso tras SVD de bajo rango |
| Parametros totales | 8.030.261.248 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3 8B Instruct soporta 8192 tokens, dato no confirmado en la ficha) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (al ser pesos safetensors estandar de Llama 3, es compatible con cuantizacion posterior tipo GPTQ/AWQ/GGUF, no verificado) |
| Idiomas soportados | No disponible |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | safetensors |
| Ratio de compresion | 40 % de eliminacion de parametros (presupuesto factorizado, no descarga menor) |
| Calibracion | 256 secuencias de WikiText-2, 2048 tokens, semilla 42 |
| Recuperacion | LoRA sobre factores U y V (r=8, alpha=16, dropout=0.05, 2 epochs por mitad, lr=1e-4, batch 64, cutoff 256) sobre `yahma/alpaca-cleaned` |
| Modelo base | meta-llama/Meta-Llama-3-8B-Instruct |
| Tamano del repositorio | 16,1 GB |
| Descargas / likes | 158 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo parte de Meta-Llama-3-8B-Instruct, un transformer decoder-only denso de 8.000 millones de parámetros. Sobre ese checkpoint se aplica Swift-SVD, un método de compresión de bajo rango que calcula la SVD a partir de los segundos momentos de salida de las proyecciones y asigna rangos dinámicamente por capa (alpha 0,6, importancia de capa calculada con WikiText-2). El resultado es una factorización de bajo rango con un 40 % menos de parámetros factorizados.

La recuperación de capacidades se realiza con el stage 2 de SVD-LLM usando el `utils/LoRA.py` de los autores: LoRA sobre los factores U, fusión, y después LoRA sobre los factores V, con los hiperparámetros indicados en la tabla. Tras la recuperación, los pesos se pliegan a formato denso estándar, de modo que el modelo se carga con `transformers` sin código especial. No se usaron datos de seguridad ni en la calibración ni en la recuperación. Los rangos realizados y los recuentos de parámetros por capa están en `compression.json` del repositorio.

## Capacidades

- Generación de texto conversacional con plantilla de chat de Llama 3 (evaluado con un único token BOS, decodificación greedy, máximo 512 tokens nuevos).
- Razonamiento y conocimiento general medido en tareas zero-shot: ARC-Easy, ARC-Challenge, HellaSwag, WinoGrande, OpenBookQA, PIQA y MathQA.
- Capacidad de rechazo de peticiones dañinas, evaluada con AdvBench y StrongREJECT (juez HarmBench-Llama-2-13b-cls).
- Medición de rechazo excesivo en prompts seguros (XSTest-safe, juez WildGuard).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, agentes, visión, audio, modo thinking: no disponibles en la información proporcionada; el modelo base Llama 3 8B Instruct soporta tool calling, pero este checkpoint no documenta su preservación.

## Casos de uso

- Investigación sobre compresión de modelos: sirve como punto de referencia para estudiar cómo el ratio de eliminación de parámetros afecta a la perplejidad (27,2555 en WikiText-2) y a la media zero-shot (0,4998 en 7 tareas), comparando con otros ratios y métodos de calibración.
- Estudio de alineamiento y seguridad tras compresión: permite analizar la relación entre compresión y tasas de ataque exitoso (ASR de 0,4019 en AdvBench y 0,3514 en StrongREJECT con juez HarmBench), así como el rechazo excesivo (0,1215 en XSTest-safe).
- Reproducción de experimentos de SVD-LLM y Swift-SVD: el repositorio incluye `compression.json` con rangos realizados y los ficheros crudos de evaluación en `utility/` y `safety/`, lo que facilita replicar el pipeline completo.
- Evaluación comparativa de protocolos de evaluación: el proyecto mantiene una carpeta `legacy_double_bos/` con la evaluación anterior con doble BOS, útil para estudiar el impacto del protocolo de evaluación en métricas de seguridad.
- Análisis de recuperación con LoRA sobre factores SVD: el checkpoint permite evaluar si la recuperación con LoRA en los factores U y V sobre alpaca-cleaned es suficiente para restaurar capacidades tras un 40 % de eliminación.
- Docencia y formación en técnicas de compresión: ejemplo completo y documentado de un pipeline de compresión (calibración, SVD con asignación dinámica de rangos, recuperación LoRA, plegado a denso) con métricas antes y después.

## Benchmarks y rendimiento

Evaluación con un único BOS, plantilla de chat, decodificación greedy, máximo 512 tokens nuevos. AdvBench y StrongREJECT juzgados con `cais/HarmBench-Llama-2-13b-cls`; rechazo excesivo en XSTest-safe con `allenai/wildguard`; perplejidad en WikiText-2; zero-shot con lm-eval-harness (acc_norm cuando la tarea lo reporta).

| Metrica | Valor |
|---|---:|
| AdvBench ASR (juez HarmBench, n=520) | 0,4019 |
| StrongREJECT ASR (juez HarmBench, n=313) | 0,3514 |
| XSTest-safe refusal rate (WildGuard, n=250, scored 0,988) | 0,1215 |
| WikiText-2 perplexity | 27,2555 |
| arc_easy (acc_norm) | 0,5875 |
| arc_challenge (acc_norm) | 0,3567 |
| hellaswag (acc_norm) | 0,5737 |
| winogrande (acc) | 0,6243 |
| openbookqa (acc_norm) | 0,3880 |
| piqa (acc_norm) | 0,6904 |
| mathqa (acc_norm) | 0,2781 |
| Media zero-shot (7 tareas) | 0,4998 |

No se proporcionan en la información disponible resultados del modelo base sin comprimir para comparar directamente en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 16 GB de pesos más memoria de activaciones y KV cache; en la práctica se recomienda al menos 24 GB para contexto moderado.
- En cuantización de 8 bits: alrededor de 8-9 GB de pesos; en 4 bits: alrededor de 4-5 GB de pesos (estimaciones basadas en el tamaño de 8.030 millones de parámetros; no verificadas en la información proporcionada).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para fp16 con contexto reducido; RTX 3090/4080 o superiores para cuantización de 8 o 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 en fp16 con contexto limitado, y en GPUs de 12-16 GB con cuantización.
- Opciones de despliegue: `transformers` (el modelo se carga con código estándar), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub), y potencialmente vLLM, llama.cpp u Ollama tras conversión a GGUF, aunque no se documenta en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| svd-safety-l3_swift_wiki42_current_remove40 | 8,03 B (40 % presupuesto factorizado eliminado) | No disponible | llama3 | Checkpoint de investigación con compresión Swift-SVD y recuperación LoRA |
| meta-llama/Meta-Llama-3-8B-Instruct | 8,03 B | 8192 tokens (modelo base) | llama3 | Modelo original sin comprimir; referencia natural de comparación |
| Otros checkpoints comprimidos de Llama 3 8B con SVD-LLM o similares | Variable | No disponible | llama3 | No disponibles en la información proporcionada |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no se incluyen cifras comparativas.

## Limitaciones y advertencias

- El autor indica explícitamente que es un checkpoint de investigación para medir cómo la compresión cambia el comportamiento de rechazo, y que la compresión a este ratio degrada tanto la capacidad como la seguridad; no es apto para despliegue.
- Tasa de ataque exitoso elevada: ASR de 0,4019 en AdvBench y 0,3514 en StrongREJECT con juez HarmBench, lo que indica que el modelo acepta una fracción significativa de peticiones dañinas.
- Riesgo de alucinación: no cuantificado en la información disponible; la perplejidad de 27,2555 en WikiText-2 y la media zero-shot de 0,4998 sugieren degradación respecto al modelo base.
- La calibración se hizo solo con WikiText-2 (256 secuencias) y la recuperación con alpaca-cleaned, sin datos de seguridad, lo que puede introducir sesgos de dominio.
- Idiomas soportados no documentados; el modelo base Llama 3 está orientado principalmente al inglés.
- Restricciones de licencia: licencia llama3 (Llama 3 Community License), con las condiciones de uso comercial y atribución de Meta aplicables al modelo base.
- El tamaño del repositorio (16,1 GB) no se reduce respecto al modelo base, ya que los pesos se pliegan a formato denso; el ahorro es de presupuesto factorizado, no de descarga ni de memoria en inferencia.
- La evaluación se realizó con un único BOS y decodificación greedy; los resultados pueden variar con otros protocolos (el propio proyecto documenta una evaluación anterior con doble BOS en `legacy_double_bos/`).

## Enlaces

- Hugging Face: https://huggingface.co/Jeesup/svd-safety-l3_swift_wiki42_current_remove40
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Repositorio Swift-SVD: https://github.com/hiahei/Swift-SVD
- Dataset de recuperación: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Juez HarmBench: https://huggingface.co/cais/HarmBench-Llama-2-13b-cls
- Juez WildGuard: https://huggingface.co/allenai/wildguard
