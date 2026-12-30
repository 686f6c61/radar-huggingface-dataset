# flintglass/Gemma-4-E4B-PrismNumPy

## Resumen

Gemma-4-E4B-PrismNumPy es un adaptador LoRA (PEFT) publicado por el usuario flintglass, entrenado sobre el modelo base google/gemma-4-e4b-it para especializarlo en computacion cientifica vectorizada con NumPy y SciPy en Python. El adaptador se distribuye como repositorio de 0,3 GB con pesos en safetensors y licencia Apache-2.0, y esta asociado al corpus sintetico flintglass/PrismNumPy-Hard-Corpus.

El objetivo declarado es mejorar la generacion de rutinas numericas correctas y ejecutables (vectorizacion, broadcasting, dtypes, casos limite) en un modelo de 4B efectivos, con verificacion por ejecucion en vivo frente a un arnes de pruebas con conjuntos visibles y ocultos. Segun la model card, el adaptador eleva el Pass@1 en el conjunto hard_test de 28,00 % a 41,20 % respecto al base identico, y reduce la media de tokens generados de 1669,6 a 871,8.

Su relevancia practica radica en que acerca a un modelo pequeno (4B efectivos) a resultados de modelos mucho mayores en tareas especificas de computacion numerica, manteniendo una huella de adaptador muy reducida (0,3 GB) y con publicacion de una version GGUF Q4_K_M de 4,94 GB para llama.cpp/Ollama. No hay datos publicados sobre la arquitectura interna del modelo base en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base google/gemma-4-e4b-it; adaptador LoRA/PEFT) |
| Parametros totales | No disponible para el adaptador; modelo base referido como 4B efectivos ("Gemma 4 E4B") |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el adaptador; existe GGUF Q4_K_M (4,94 GB) en el repo separado Gemma-4-E4B-PrismNumPy-GGUF |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (PEFT LoRA, adapter_model.safetensors); GGUF en repo separado |

## Arquitectura y entrenamiento

El repositorio contiene un adaptador LoRA en formato PEFT sobre el modelo base google/gemma-4-e4b-it. La model card no detalla la arquitectura interna del base (tipo de transformer, atencion, dimensiones, capas ni ventana de contexto), por lo que esa informacion no esta disponible. Se describe como un modelo de "4B Effective (Gemma 4 E4B)" en la tabla comparativa de la model card.

El entrenamiento se realizo sobre flintglass/PrismNumPy-Hard-Corpus, un corpus sintetico generado con google/gemma-4-26b-a4b-it (Apache-2.0) y verificado mediante ejecucion real con arneses de NumPy y SciPy. La model card indica verificacion de todas las soluciones con NumPy y SciPy sobre conjuntos de pruebas visibles y ocultos con casos adversariales de precision numerica, broadcasting, dtypes y casos limite. La seleccion del checkpoint se hizo estrictamente sobre validacion, con best_epoch=2. El conjunto de evaluacion hard_test tiene n=500 y se compara el mismo base frente al adaptado.

## Capacidades

- Generacion de codigo Python para computacion numerica vectorizada con NumPy y SciPy: broadcasting, gestion de dtypes, precision numerica y casos limite.
- Resolucion de problemas matematicos y numericos traducibles a operaciones de arrays sin E/S de disco, sin bindings de GPU y sin librerias de ploteo.
- Generacion de soluciones autocontenidas y verificables por ejecucion (execution-verified) dentro de un arnes de pruebas.
- Sigue el comportamiento del modelo base google/gemma-4-e4b-it (esta informacion concreta sobre capacidades genericas del base no esta publicada en la model card proporcionada).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multietapa: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: thinking mode, vision o audio no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de rutinas de preprocesado numerico en pipelines de ciencia de datos: el adaptador genera funciones NumPy/SciPy correctas (vectorizacion, broadcasting, dtypes) que se pueden validar ejecutandolas en un arnes de tests antes de integrarlas, aprovechando la verificacion por ejecucion reportada para reducir retrabajo.
- Prototipado de kernels vectorizados en Python: para transformar bucles lentos en operaciones de array, el modelo esta entrenado en los patrones recibidos en hard_test (sin E/S ni bindings de GPU), lo que lo hace adecuado para tareas sobre matrices, estadistica numerica y algebra lineal basica.
- Asistencia en entornos de investigacion con hardware limitado: al ser un adaptador PEFT de 0,3 GB sobre un base de 4B efectivos, se puede cargar en estaciones de trabajo modestas o en un contenedor con llama.cpp/Ollama (via GGUF Q4_K_M, 4,94 GB), sin depender de modelos de decenas de miles de millones de parametros.
- Evaluacion comparativa y benchmarking interno: el modelo sirve como linea base ligera para medir generacion de codigo numerico en tareas controladas, dado que la model card publica el protocolo de evaluacion (n=500, visible/hidden) y los resultados frente a otros modelos.
- Autocompletado y revision de codigo numerico: con el adaptador como especialista, se pueden generar parches que corrijan errores de broadcasting o un tipo de dato, comparando la salida contra tests ejecutables.
- Sintesis de casos de prueba para funciones numericas: al estar entrenado en un corpus con conjuntos adversariales, puede proponer casos limite para probar funciones propias; conviene validarlos con ejecucion.
- Integracion en un asistente de codigo para entornos sin acceso a internet: el modelo base y el adaptador se pueden desplegar locales mediante llama.cpp u Ollama si se usa la version GGUF, aunque la longitud de contexto disponible no esta publicada.

## Benchmarks y rendimiento

Resultados publicados en la model card para el conjunto hard_test (n=500, mismo base frente a entrenado). Los datos corresponden a evaluaciones declaradas por el autor, sin informacion adicional en la ficha sobre metodologia publica o reproductibilidad:

| Modelo | All-NumPy+SciPy Pass@1 | Hygiene | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT (google/gemma-4-31b-it) | 77,00 % | 99,2 % | 89,8 % | 77,0 % | 1005,1 |
| DeepSeek-V3.2 (deepseek/deepseek-v3.2) | 66,40 % | 99,6 % | 88,0 % | 66,4 % | 948,1 |
| Qwen3.8-27B (qwen/qwen3.5-27b) | 51,60 % | 82,4 % | 64,8 % | 51,6 % | 1292,6 |
| GPT-OSS-120B (openai/gpt-oss-120b) | 43,00 % | 58,8 % | 53,2 % | 43,0 % | 1785,7 |
| flintglass/Gemma-4-E4B-PrismNumPy (4B Effective) | 41,20 % | 82,8 % | 53,8 % | 41,2 % | 871,8 |
| Qwen3.6-35B-A3B (qwen/qwen3.5-35b-a3b) | 41,00 % | 75,4 % | 54,4 % | 41,0 % | 1433,1 |
| Base identico (google/gemma-4-e4b-it) | 28,00 % | 62,4 % | 38,4 % | 28,0 % | 1669,6 |

Puntos destacados reportados: incremento de +13,20 puntos en All-NumPy+SciPy Pass@1 (28,00 % a 41,20 %) y reduccion del 47,8 % en tokens medios de salida (1669,6 a 871,8). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia de la model card, el adaptador ocupa 0,3 GB en safetensors y la version GGUF Q4_K_M del modelo completo pesa 4,94 GB.
- GPU recomendadas: no disponibles. El modelo base es de 4B efectivos, lo que en principio es compatible con GPU de consumo actuales si se cuantiza (dato no confirmado por el autor).
- Cabe en consumer GPU: probablemente en GPUs con 8-12 GB de VRAM usando GGUF Q4_K_M (4,94 GB), pero no se publica una tabla de requisitos.
- Opciones de despliegue: PEFT + transformers (carga del adaptador sobre google/gemma-4-e4b-it con peft y transformers), llama.cpp, Ollama (version GGUF), y otras herramientas no disponibles en la informacion.
- Latencia y throughput: no disponible.
- Seleccion de checkpoint: best_epoch=2 por validacion estricta (dato de la model card).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/Gemma-4-E4B-PrismNumPy | 4B efectivos (base) + adaptador LoRA | No disponible | 41,20 % | Apache-2.0 | Hugging Face (adaptador + GGUF) |
| google/gemma-4-e4b-it | 4B efectivos | No disponible | 28,00 % | No disponible en esta ficha | Hugging Face (base) |
| Qwen3.6-35B-A3B | 35B totales / A3B activos | No disponible | 41,00 % | No disponible en esta ficha | Hugging Face |
| GPT-OSS-120B | 120B | No disponible | 43,00 % | No disponible en esta ficha | Hugging Face |
| DeepSeek-V3.2 | No disponible | No disponible | 66,40 % | No disponible en esta ficha | Hugging Face |
| Gemma-4-31B-IT | 31B | No disponible | 77,00 % | No disponible en esta ficha | Hugging Face |

La comparativa se limita a los valores de la tabla de la model card; no hay disponibles datos de contexto, licencia ni cuantizaciones de los modelos de referencia dentro de esta ficha.

## Limitaciones y advertencias

- El alcance del entrenamiento es acotado: rutinas NumPy/SciPy vectorizadas sin E/S de disco, sin bindings de GPU y sin librerias de ploteo. Fuera de ese dominio, el comportamiento no esta validado en la model card.
- Naturaleza sintetica del corpus: toda la formacion procede de flintglass/PrismNumPy-Hard-Corpus, generado con google/gemma-4-26b-a4b-it. Los sesgos del generador pueden heredarse.
- Riesgo de alucinacion en codigo: el Pass@1 en el conjunto oculto es del 41,20 %, es decir, mas de la mitad de las soluciones fallan en los tests ocultos. Conviene ejecutar y validar las salidas antes de usarlas.
- El "Hygiene" del modelo es 82,8 % segun la model card, frente al 99,2 % del mejor sistema de la tabla; hay margen de mejora en la limpieza/seguridad de las soluciones generadas.
- Idioma y contexto: no se informa de idiomas soportados ni de longitud de contexto; la model card no permite confirmar comportamiento multilingue ni tareas de contexto largo.
- Licencia: Apache-2.0 para el adaptador (y procedencia indicada como 100 % Apache-2.0). No se han detallado restricciones de la licencia del modelo base dentro de esta ficha; conviene verificar los terminos de google/gemma-4-e4b-it antes de uso comercial.
- Seleccion de checkpoint agresiva (best_epoch=2) y evaluacion propia del autor: no hay benchmarking externo independiente disponible.
- Tamaño de artefacto: 0,3 GB solo el adaptador; no sirve por si mismo sin cargar el modelo base (o sin usar la variante GGUF completa de 4,94 GB).
- Fecha de publicacion muy reciente (2026-12-30), con 0 descargas y 0 likes en el momento de la consulta; sin validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face (adaptador LoRA): https://huggingface.co/flintglass/Gemma-4-E4B-PrismNumPy
- Repositorio GGUF (llama.cpp / Ollama): https://huggingface.co/flintglass/Gemma-4-E4B-PrismNumPy-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismNumPy-Hard-Corpus
