# flintglass/PrismNumPy-9B

## Resumen
PrismNumPy-9B es un adaptador LoRA (PEFT) publicado por flintglass que especializa el modelo base Qwen/Qwen3.5-9B en computación científica vectorizada con NumPy y SciPy. El adaptador se ha entrenado sobre el corpus sintético flintglass/PrismNumPy-Hard-Corpus, en el que cada solución se ha ejecutado y verificado contra pruebas de precisión numérica, broadcasting, tipos de datos (dtype) y casos límite, incluidas suites ocultas adversariales. Resuelve el problema concreto de que los modelos generalistas generan código NumPy/SciPy que parece correcto pero falla en ejecución por errores de forma, dtype o casos borde; aquí el entrenamiento se optimiza contra ejecución real y no solo contra coincidencia textual.

La relevancia es doble: por un lado, mejora en +20,20 puntos el Pass@1 del modelo base en la suite hard_test (de 19,80% a 40,00% con n=500), manteniendo el mismo modelo base; por otro lado, reduce el número medio de tokens de salida un 37,0% (de 1231,2 a 776,0), lo que abarata la inferencia y acorta el código generado. Es un adaptador de 0,2 GB sobre un modelo denso de 9B, por lo que el coste de almacenamiento y de adaptación es bajo en comparación con reentrenar el modelo completo.

La ficha se centra en el adaptador PEFT, aunque el autor enlaza también una versión GGUF Q4_K_M de 5,29 GB para llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3.5-9B) con adaptador LoRA PEFT |
| Parametros totales | 9B (heredados del modelo base Qwen/Qwen3.5-9B); el adaptador LoRA no declara su número de parámetros entrenables |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (disponible en el repo GGUF flintglass/PrismNumPy-9B-GGUF, 5,29 GB); otros tipos no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors en el repo PEFT); GGUF en el repo complementario |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA montado sobre Qwen/Qwen3.5-9B, un transformer denso de 9.000 millones de parámetros. El adaptador se carga con la librería PEFT y modifica los pesos del modelo base sin reentrenarlo por completo; el repositorio ocupa 0,2 GB, coherente con un adaptador compacto. El corpus de entrenamiento es flintglass/PrismNumPy-Hard-Corpus, un dataset sintético generado con google/gemma-4-26b-a4b-it y validado ejecutando soluciones con arneses de NumPy y SciPy. La selección de checkpoint se hizo únicamente con la partición de validación (best_epoch=2).

La innovación técnica principal es la verificación por ejecución durante la construcción del corpus: las soluciones se filtran contra pruebas visibles y contra suites ocultas adversariales que cubren precisión numérica, broadcasting, dtype y casos límite. El autor declara que el dataset es completamente sintético y que los benchmarks son autocontenidos, sin E/S de disco, bindings de GPU ni librerías de ploteo externas. No se documenta el uso de RLHF, DPO ni decodificación especulativa.

## Capacidades
- Generación de código NumPy y SciPy vectorizado para computación científica, con foco en precisión numérica, broadcasting y manejo de dtype.
- Verificación implícita de casos límite: el entrenamiento contra ejecución reduce errores de forma y tipo en el código generado.
- Razonamiento matemático y numérico aplicado a rutinas vectorizadas (álgebra lineal, estadística, transformadas, operaciones sobre arrays).
- Generación de texto y código en general, heredada del modelo base Qwen/Qwen3.5-9B.
- Tool calling y function calling: no se documenta en la información disponible para el adaptador; hereda lo que soporte el modelo base, no verificado aquí.
- Soporte de agentes y razonamiento multi-paso: no documentado específicamente para este adaptador.
- Capacidades multilingües: no disponibles en la model card.
- Capacidad especial: especialización estricta en código NumPy/SciPy ejecutable, con salida más corta que el base (776,0 frente a 1231,2 tokens de media).

## Casos de uso
- Generación de rutinas de análisis numérico en producción: el adaptador produce funciones vectorizadas de NumPy/SciPy listas para ejecutar, con menos tokens de salida (776,0 de media), lo que reduce coste y latencia en pipelines de generación de código científico.
- Autocompletado en notebooks de ciencia de datos: dado un problema de cálculo matricial o estadístico, el modelo devuelve código vectorizado en lugar de bucles Python, aprovechando el entrenamiento contra pruebas de broadcasting y dtype.
- Migración de código Python lento a NumPy/SciPy: se le pide reescribir bucles o list comprehensions como operaciones vectoriales; el filtrado por ejecución del corpus favorece soluciones correctas en casos borde.
- Test de regresión de código científico generado: al estar entrenado sobre suites ocultas adversariales, se usa como candidato en pipelines que generan y validan funciones numéricas antes de fusionarlas.
- Generación de funciones auxiliares de álgebra lineal y estadística para librerías internas: el modelo base aporta amplitud y el LoRA aporta precisión en operaciones vectorizadas, útil cuando no se quiere desplegar un modelo de 27B o 31B.
- Prototipado de experimentos numéricos sin GPU: el adaptador puede cargarse sobre el base en una GPU de consumo y, vía GGUF Q4_K_M (5,29 GB), en equipos con llama.cpp u Ollama.
- Enseñanza y revisión de código: como verifica casos límite, puede proponer implementaciones alternativas de una función NumPy/SciPy que falla, señalando problemas de shapes o dtypes.

## Benchmarks y rendimiento
Resultados declarados por el autor en la suite `hard_test` (n=500, comparación con el mismo base y con otros modelos). La métrica All-NumPy+SciPy Pass@1 mide ejecuciones correctas sobre la suite; Hygiene es una métrica de calidad de salida declarada en la tabla, sin definición explícita en la información disponible.

| Modelo | All-NumPy+SciPy Pass@1 | Hygiene | Pass visible | Pass oculto | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT (google/gemma-4-31b-it) | 77,00% | 99,2% | 89,8% | 77,0% | 1005,1 |
| DeepSeek-V3.2 (deepseek/deepseek-v3.2) | 66,40% | 99,6% | 88,0% | 66,4% | 948,1 |
| Qwen3.8-27B (qwen/qwen3.5-27b) | 51,60% | 82,4% | 64,8% | 51,6% | 1292,6 |
| GPT-OSS-120B (openai/gpt-oss-120b) | 43,00% | 58,8% | 53,2% | 43,0% | 1785,7 |
| Qwen3.6-35B-A3B (qwen/qwen3.5-35b-a3b) | 41,00% | 75,4% | 54,4% | 41,0% | 1433,1 |
| flintglass/PrismNumPy-9B (9B denso) | 40,00% | 84,2% | 53,6% | 40,0% | 776,0 |
| Base idéntico (Qwen/Qwen3.5-9B) | 19,80% | 65,4% | 33,0% | 19,8% | 1231,2 |

Mejora del adaptador frente a su base: +20,20 puntos en Pass@1 (19,80% a 40,00%), +20,6 puntos en tasa de éxito visible (33,0% a 53,6%), +20,2 puntos en oculto (19,8% a 40,0%), -37,0% en tokens de salida y +18,8 puntos en hygiene (65,4% a 84,2%). No hay resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el adaptador por sí solo ocupa 0,2 GB, pero debe cargarse junto con el modelo base Qwen/Qwen3.5-9B; en fp16 el base ronda los 18 GB y en int8 unos 9 GB (estimación a partir del tamaño de 9B, no publicada por el autor).
- GPU recomendadas: A100 40/80 GB, H100 para mayor throughput, L40S o RTX 6000 Ada para fp16 con margen; el adaptador LoRA añade un coste residual.
- GPU de consumo: el GGUF Q4_K_M de 5,29 GB (repo flintglass/PrismNumPy-9B-GGUF) cabe en GPUs de 8 GB en adelante (RTX 3060 Ti, RTX 4060 Ti, RTX 4070 con margen) ejecutado con llama.cpp u Ollama; para el adaptador PEFT en fp16 hacen falta GPUs de 24 GB o más (RTX 4090, RTX 3090) o cuantización del base.
- Opciones de despliegue: PEFT + transformers en Python (AdamW/AdamW-torch, device_map="auto"); llama.cpp; Ollama; vLLM y TGI no están documentados en la información disponible.
- Latencia y throughput: no publicados; el autor reporta una reducción del 37,0% en tokens de salida (de 1231,2 a 776,0 de media) frente al base, lo que reduce coste de decodificación en la misma proporción aproximada.

## Comparativa con modelos similares

| Modelo | Tipo | Pass@1 (hard_test) | Tokens medios | Licencia | Estado |
|---|---|---:|---:|---|---|
| Gemma-4-31B-IT | Denso 31B | 77,00% | 1005,1 | No indicada en la ficha | Referencia generalista de mayor tamaño |
| DeepSeek-V3.2 | MoE grande | 66,40% | 948,1 | No indicada en la ficha | Referencia generalista de mayor tamaño |
| Qwen3.8-27B | Denso 27B | 51,60% | 1292,6 | No indicada en la ficha | Mismo linaje Qwen, mayor tamaño |
| Qwen3.6-35B-A3B | MoE 35B (A3B) | 41,00% | 1433,1 | No indicada en la ficha | Mismo linaje, >4x tamaño total |
| PrismNumPy-9B | Denso 9B + LoRA | 40,00% | 776,0 | Apache-2.0 | Adaptador especializado, 0,2 GB |
| Qwen/Qwen3.5-9B | Denso 9B | 19,80% | 1231,2 | Apache-2.0 | Modelo base |

La comparativa es de la propia model card y está sesgada hacia la tarea concreta; los modelos mayores ganan en Pass@1 pero consumen entre 22% y 130% más tokens de salida. Un modelo comparable de 9B especializado en código NumPy fuera de este linaje no está disponible en la información proporcionada.

## Limitaciones y advertencias
- Sesgos: el corpus es 100% sintético, generado por google/gemma-4-26b-a4b-it, por lo que puede heredar sesgos de ese generador y sesgos de estilo propios del corpus.
- Alucinación: aunque el entrenamiento verifica ejecución en la suite de pruebas, no hay garantía de corrección fuera de la distribución cubierta; el Pass@1 de 40,00% implica que 6 de cada 10 problemas fallan.
- Limitaciones de alcance: los modelos se evalúan en rutinas autocontenidas sin E/S de disco, sin bindings de GPU y sin librerías de ploteo, por lo que no cubre pandas, PyTorch, JAX ni código de sistema.
- Idioma: los idiomas soportados no están disponibles en la model card; el nombre del corpus y las pruebas sugieren uso en inglés y Python, no confirmado.
- Contexto: la longitud de contexto no está documentada para el adaptador; depende del modelo base.
- Licencia: Apache-2.0 en el adaptador y en el corpus, permisiva para uso comercial; el modelo base Qwen/Qwen3.5-9B no se verifica aquí y conviene comprobar su licencia antes de desplegar el conjunto.
- Caveat de producción: el adaptador exige cargar el modelo base Qwen/Qwen3.5-9B; para despliegue autónomo hay que usar el GGUF Q4_K_M, con la pérdida de precisión asociada a la cuantización.
- Métrica "Hygiene" sin definición documentada en la información disponible; la tabla comparativa es autoinformada por el autor y no auditable externamente.
- Descargas y likes a 0 en el momento de la consulta, y fecha de creación el mismo día (2026-12-30): el modelo acaba de publicarse y apenas tiene validación de la comunidad.

## Enlaces
- Modelo (adaptador PEFT): https://huggingface.co/flintglass/PrismNumPy-9B
- Versión GGUF Q4_K_M: https://huggingface.co/flintglass/PrismNumPy-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismNumPy-Hard-Corpus
- Generador del corpus sintético: https://huggingface.co/google/gemma-4-26b-a4b-it
- Paper, blog o demo: no disponibles en la información proporcionada.
