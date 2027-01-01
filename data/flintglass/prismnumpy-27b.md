# flintglass/PrismNumPy-27B

## Resumen

PrismNumPy-27B es un adaptador LoRA de PEFT, desarrollado por flintglass, sobre el modelo base Qwen/Qwen3.8-27B (27B parámetros, denso). Está especializado en computación científica vectorizada con NumPy y SciPy: genera rutinas numéricas en Python orientadas a broadcasting, dtypes y casos límite, y su conjunto de datos de entrenamiento se validó mediante ejecución real con arneses de prueba de NumPy y SciPy.

El adaptador se publica bajo licencia Apache-2.0 y se entrenó exclusivamente sobre el corpus sintético flintglass/PrismNumPy-Hard-Corpus, generado con google/gemma-4-26b-a4b-it y verificado ejecutando cada solución. En la evaluación hard_test (n=500) el adaptador eleva el Pass@1 de 57,00 % a 60,40 % respecto al modelo base idéntico y reduce la longitud media de salida un 36,5 % (de 1109,4 a 704,9 tokens).

Su relevancia radica en que aborda un nicho concreto (código numérico vectorizado de alta precisión) con verificación ejecutable, y se distribuye también como GGUF Q4_K_M autónomo de 15,59 GB para llama.cpp y Ollama. El repositorio del adaptador ocupa 0,7 GB y no dispone de pipeline declarado ni de descargas o likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3.8-27B) con adaptador LoRA (PEFT) |
| Parametros totales | 27B en el modelo base; el adaptador LoRA se distribuye como ficheros safetensors de 0,7 GB (número exacto de parámetros del adaptador: no disponible) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (15,59 GB) en el repositorio flintglass/PrismNumPy-27B-GGUF; el adaptador LoRA en safetensors se aplica sobre el base en precisión completa o cuantizada |
| Idiomas soportados | No disponibles (la model card no declara idiomas; el entrenamiento es en Python/NumPy/SciPy) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF para despliegue autónomo |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA sobre Qwen/Qwen3.8-27B, un transformer denso de 27B parámetros. El adaptador se carga con la librería PEFT y se fusiona o aplica sobre los pesos del modelo base. No se documentan en la información disponible detalles sobre número de capas, dimensiones de atención, mecanismos de atención o innovaciones arquitectónicas del base.

El entrenamiento se realizó exclusivamente sobre flintglass/PrismNumPy-Hard-Corpus, un corpus sintético generado con google/gemma-4-26b-a4b-it y validado mediante ejecución en vivo con arneses de NumPy y SciPy, cubriendo suites visibles y ocultas de precisión numérica, broadcasting, dtypes y casos límite. La selección de checkpoint se hizo estrictamente sobre `validation` (best_epoch=2). No se reporta número de tokens de entrenamiento, composición detallada del dataset, uso de RLHF/DPO ni hiperparámetros del LoRA (rango, alpha, capas objetivo).

## Capacidades

- Generación de código Python orientado a computación numérica vectorizada con NumPy y SciPy (broadcasting, dtypes, operaciones de álgebra lineal, estadística, integración numérica).
- Verificación ejecutable de soluciones mediante arneses de test de NumPy y SciPy, con énfasis en casos límite y precisión numérica.
- Razonamiento numérico multi-paso dentro de las rutinas generadas.
- Herencia de las capacidades generales del modelo base Qwen/Qwen3.8-27B en generación de texto, programación y matemáticas (no cuantificadas en la información proporcionada).
- Reducción de verbosidad en las respuestas: media de 704,9 tokens por solución frente a 1109,4 del base.
- Soporte de tool calling, uso de agentes, visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Generación de rutinas de álgebra lineal vectorizada: el modelo produce código NumPy/SciPy que opera sobre matrices y tensores con broadcasting correcto y dtypes explícitos, evitando bucles Python. Adecuado para pipelines de cálculo científico donde el coste de una solución mal tipada es alto.
- Automatización de análisis estadístico: generación de funciones de estadística descriptiva, regresión, pruebas de hipótesis y estimación de densidad con SciPy, validadas para casos límite (NaNs, arrays vacíos, dtypes mixtos).
- Procesamiento de señales numéricas: funciones de filtrado, transformadas, interpolación y ajuste de curvas implementadas con scipy.signal y scipy.interpolate a partir de especificación en lenguaje natural.
- Integración numérica y resolución de ecuaciones: generación de código para cuadraturas, integradores de EDO y root-finding con scipy.integrate y scipy.optimize, con tolerancias y comprobaciones de error.
- Asistente de migración de código Python puro a NumPy/SciPy vectorizado: dado un bucle Python lento, el modelo reescribe la operación en forma vectorizada con broadcasting equivalente, manteniendo semántica de dtypes.
- Generación de test suites numéricas: a partir de una firma de función, el modelo propone casos de prueba que cubren bordes, dominios no finitos y precisiones (float32/float64), aprovechando el formato execution-verified del entrenamiento.
- Refactorización de código científico para despliegue liviano: el GGUF Q4_K_M de 15,59 GB permite ejecutar el modelo en local con llama.cpp u Ollama para asistir a investigadores sin acceso a GPU de centro de datos.

## Benchmarks y rendimiento

Resultados reportados por el autor en `hard_test` (n=500, comparación idéntica base frente a adaptador):

| Modelo | All-NumPy+SciPy Pass@1 | Hygiene | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT | 77,00 % | 99,2 % | 89,8 % | 77,0 % | 1005,1 |
| DeepSeek-V3.2 | 66,40 % | 99,6 % | 88,0 % | 66,4 % | 948,1 |
| PrismNumPy-27B (27B denso) | 60,40 % | 86,4 % | 72,0 % | 60,4 % | 704,9 |
| Base idéntico (Qwen/Qwen3.8-27B) | 57,00 % | 81,0 % | 69,8 % | 57,0 % | 1109,4 |
| Qwen3.8-27B | 51,60 % | 82,4 % | 64,8 % | 51,6 % | 1292,6 |
| GPT-OSS-120B | 43,00 % | 58,8 % | 53,2 % | 43,0 % | 1785,7 |
| Qwen3.6-35B-A3B | 41,00 % | 75,4 % | 54,4 % | 41,0 % | 1433,1 |

Mejora del adaptador frente al base idéntico: +3,40 puntos de Pass@1 (57,00 % → 60,40 %), visible 69,8 % → 72,0 %, hidden 57,0 % → 60,4 %, y reducción del 36,5 % en tokens de salida (1109,4 → 704,9). No se reportan resultados en benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Adaptador LoRA: se aplica sobre Qwen/Qwen3.8-27B. En bf16 el base de 27B requiere del orden de 54 GB de VRAM solo para pesos; con cuantización 4 bits, aproximadamente 14-16 GB más overhead de activaciones y KV cache (estimaciones de referencia; la model card no aporta cifras oficiales).
- GGUF Q4_K_M: fichero de 15,59 GB; cabe completo en una RTX 4090 (24 GB) con contexto moderado, y en GPUs de datacenter (A100 40/80 GB, H100) con amplio margen. También ejecutable en CPU con memoria RAM ≥ 16-24 GB.
- Consumer GPU: sí, en tarjetas de 24 GB (RTX 3090/4090) usando el GGUF Q4_K_M; el adaptador LoRA sobre el base en bf16 exige GPUs de 80 GB o reparto en varias tarjetas (no verificado en la model card).
- Opciones de despliegue: llama.cpp y Ollama con el GGUF Q4_K_M; PEFT (más transformers) para aplicar el adaptador sobre el base; vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles. La reducción de 1109,4 a 704,9 tokens de salida media implica aproximadamente un 36,5 % menos de generación por solución en la tarea evaluada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismNumPy-27B | 27B denso + LoRA | No disponible | 60,40 % | Apache-2.0 | Adapter PEFT + GGUF Q4_K_M |
| Qwen/Qwen3.8-27B (base) | 27B denso | No disponible | 57,00 % | No disponible | Base en Hugging Face |
| DeepSeek-V3.2 | No disponible | No disponible | 66,40 % | No disponible | Comercial/API y open source según versión |
| Gemma-4-31B-IT | 31B | No disponible | 77,00 % | No disponible | Modelo base de DeepMind en Hugging Face |
| GPT-OSS-120B | 120B (posible MoE, no confirmado) | No disponible | 43,00 % | No disponible | OpenAI open weights |
| Qwen3.6-35B-A3B | 35B totales, A3B activos (MoE) | No disponible | 41,00 % | No disponible | Hugging Face |

PrismNumPy-27B obtiene un Pass@1 inferior a Gemma-4-31B-IT y DeepSeek-V3.2 en la tarea propia, pero superior al base idéntico y con la media de tokens de salida más baja de la tabla (704,9). No se aportan comparativas en benchmarks generales.

## Limitaciones y advertencias

- Entrenado exclusivamente en rutinas vectorizadas de NumPy/SciPy sin E/S de disco, bindings de GPU ni librerías de plotting: no debe esperarse cobertura competente en esos dominios.
- Pass@1 del 60,40 % en la tarea objetivo: casi el 40 % de las soluciones fallan las pruebas, por lo que cualquier uso en producción exige verificación ejecutable (tests) y no debe tratarse como oráculo de código numérico.
- Hygiene del 86,4 %: inferior a Gemma-4-31B-IT (99,2 %) y DeepSeek-V3.2 (99,6 %); parte de las soluciones pueden incumplir restricciones de formato o de rutinas permitidas.
- Corpus sintético: los datos se generaron con google/gemma-4-26b-a4b-it y verificación automática; pueden heredar sesgos del generador y patrones no representativos de código de producción.
- Contexto e idiomas no documentados: no se puede asumir una ventana concreta ni calidad multilingüe en español; las respuestas relevantes son en Python.
- Licencia: Apache-2.0 permite uso comercial, pero el uso del adaptador requiere el modelo base Qwen/Qwen3.8-27B, cuya licencia no se declara en la información disponible y debe verificarse por separado.
- Versión temprana: 0 descargas y 0 likes a fecha de consulta, y fecha de creación coincide con la de actualización; se trata de una publicación reciente sin validación de la comunidad.
- República de weights: el GGUF Q4_K_M (15,59 GB) puede degradar la precisión numérica en tareas sensibles a dtypes; para cálculos precisos conviene usar el adaptador sobre el base en bf16/fp16 y validar float64 en los tests.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/flintglass/PrismNumPy-27B
- GGUF Q4_K_M autónomo: https://huggingface.co/flintglass/PrismNumPy-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismNumPy-Hard-Corpus
- Generador del corpus: https://huggingface.co/google/gemma-4-26b-a4b-it
- Modelo comparativo citado: https://huggingface.co/deepseek/deepseek-v3.2
- Modelo comparativo citado: https://huggingface.co/openai/gpt-oss-120b
