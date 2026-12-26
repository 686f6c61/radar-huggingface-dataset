# jkleeedo/Muse-Glimmer-1.5-Reduced

## Resumen

Muse-Glimmer-1.5-Reduced es una cuantizacion post-entrenamiento del modelo multimodal Muse-Glimmer-1.5-30B de Meta Superintelligence Labs, publicada de forma independiente por el usuario jkleeedo en Hugging Face. Su objetivo es reducir el peso en disco del checkpoint original (59,55 GB en BF16) hasta 22,20 GB en la variante W4 o 7,92 GB en la experimental W2, manteniendo una perdida medida de precision en prediccion de siguiente token de 1,43 y 3,51 puntos porcentuales respectivamente.

El modelo base es un modelo de lenguaje de 30.000 millones de parametros con capa vision que procesa imagenes y texto (pipeline image-text-to-text), distribuido bajo licencia Apache 2.0. La relevancia de esta release radica en que propone formatos de cuantizacion propios (enteros de 4 bits empaquetados en W4 y un diccionario compartido de vectores de 4 dimensiones en W2) que no dependen de la pila estandar de Transformers ni de GGUF.

No se dispone de informacion sobre la arquitectura interna del modelo base, su longitud de contexto, sus idiomas soportados ni sus datos de entrenamiento en la documentacion facilitada; esta ficha recoge unicamente los datos verificables del repositorio y la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base multimodal image-text-to-text; el repositorio no detalla la arquitectura del transformer) |
| Parametros totales | 30B (modelo base Muse-Glimmer-1.5-30B); 25,16B de pesos comprimidos en W4 |
| Parametros activos | No disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4: enteros de 4 bits en parejas con una escala FP16 por cada 128 pesos (encoder de vision en BF16). W2: 1 byte por cada 4 pesos con diccionario compartido de 256 vectores de 4 dimensiones y escala FP16 por cada 128 pesos, con rotacion de bloques y calibracion con 65.536 tokens de WikiText-2 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con politica de uso original del modelo base) |
| Formato de pesos | safetensors personalizados; requieren el loader y los kernels Triton incluidos en el repositorio |
| Tamano de pesos (W4) | 22,20 GB (22.201 GB decimales), reduccion del 62,72 % frente a BF16 |
| Tamano de pesos (W2) | 7,92 GB (7.917 GB decimales), reduccion del 86,71 %; paquete completo con tokenizer e inferencia: 7.945.721.453 bytes |
| Tamano del repo | 38,1 GB |

## Arquitectura y entrenamiento

La informacion disponible corresponde a la cuantizacion, no al entrenamiento del modelo base. Los pesos derivan del checkpoint BF16 de Meta (`meta-models/Muse-Glimmer-1.5-30B`, revision `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa`) y se convirtieron y evaluaron en una NVIDIA RTX PRO 6000 Blackwell Server Edition con 96 GB de memoria.

En la variante W4 se almacenan enteros con signo por parejas, con una escala FP16 por cada 128 pesos, y se comprimen 25,16B de pesos repartidos en 416 matrices de atencion y feed-forward de las 52 capas de texto. Normalizacion, embeddings de entrada, cabeza de salida y pesos de vision se mantienen en BF16. La variante W2 usa un byte por cada cuatro pesos con un diccionario compartido de 256 vectores de 4 dimensiones, una escala FP16 por cada 128 pesos, rotacion de bloques y 722 matrices comprimidas repartidas entre texto y vision (incluidas las tablas de entrada y salida); normas, sesgos y la matriz de entrada de parches permanecen en BF16. Para calibrar las proyecciones de lenguaje y la cabeza de salida se usaron 65.536 tokens de entrenamiento de WikiText-2; los pesos de vision y el embedding de entrada se ajustaron solo por reconstruccion de pesos.

El runtime reconstructa las teselas de peso durante la multiplicacion de matrices. La evaluacion de los ejemplos de texto en W4 alcanzo un pico de 22,27 GB de asignaciones de PyTorch. Los autores advierten explicitamente que la carga directa con Transformers estandar, GGUF o vLLM no esta soportada.

## Capacidades

- Generacion de texto y prediccion multimodal image-text-to-text (entrada de imagenes y texto).
- Procesado de imagenes con respuesta en lenguaje natural: la propia model card cita una prueba con una imagen roja solida cuyo resultado fue "Red" en las tres variantes (BF16, W4 y W2).
- Razonamiento y generacion de texto segun el modelo base; no se documentan capacidades de codigo, matematicas o tool calling en la informacion disponible.
- Capacidades multilingues: no disponibles en la documentacion (la prueba de ejemplo usa una pregunta en portugues, sin confirmar soporte).
- Capacidades de agente o razonamiento multi-paso: no disponibles.
- Capacidad de evaluacion local mediante scripts `audit.py` y `runtime.py` incluidos en cada carpeta.

## Casos de uso

- Despliegue multimodal en memoria limitada: la variante W2 ocupa 7,92 GB con tokenizer, codigo y checksums incluidos, lo que permite ejecutar un modelo de 30B en maquinas con alrededor de 8 GB de almacenamiento frente a los 59,55 GB del BF16.
- Prototipado rapido de aplicaciones de imagen y texto: el pipeline image-text-to-text permite responder preguntas sobre imagenes con un consumo de memoria PyTorch medido de 22,27 GB en W4.
- Investigacion sobre cuantizacion de modelos de lenguaje: el repositorio documenta un metodo propio (diccionario de 256 vectores de 4 dimensiones con rotacion de bloques) y las metricas de perplexidad y precision para reproducir el experimento.
- Evaluacion comparada de fidelidad tras cuantizacion: la tarjeta publica intervalos de confianza bootstrap de 10.000 remuestreos sobre 256 ventanas de WikiText-2, útil para estudios de degradacion de calidad.
- Servidores con una sola GPU de centro de datos: el entorno de pruebas fue una RTX PRO 6000 Blackwell de 96 GB, pero W4 requiere 22,27 GB de asignaciones PyTorch, lo que lo hace viable en GPUs con 24-48 GB de VRAM.
- Pipelines locales de analisis de imagenes con requisitos de privacidad: el runtime incluido permite ejecutar el modelo sin enviar datos a servicios externos, con la salvedad de que el codigo debe revisarse antes de ejecutarse en produccion.

## Benchmarks y rendimiento

Evaluacion de prediccion de siguiente token en ingles sobre 256 ventanas disjuntas de 129 tokens de WikiText-2 raw test split (32 tokens de contexto inicial, 97 posiciones evaluadas con los tokens reales precedentes).

| Modelo | Tamaño de pesos | Reduccion | Aciertos | Top-1 | Cambio | Perplexidad |
|---|---:|---:|---:|---:|---:|---:|
| BF16 | 59,554 GB | 0,00 % | 12.999 | 52,35 % | +0,00 pp | 10,015 |
| W4 | 22,201 GB | 62,72 % | 12.645 | 50,92 % | -1,43 pp | 10,818 |
| W2 | 7,917 GB | 86,71 % | 12.127 | 48,84 % | -3,51 pp | 12,432 |

Intervalos de confianza del 95 % (bootstrap por pares, 10.000 remuestreos): W4 menos BF16 = [-1,71; -1,15] puntos porcentuales; W2 menos BF16 = [-4,01; -3,03] puntos porcentuales. Los resultados JSON completos (prompts, salidas, picos de memoria y puntuaciones por ventana) estan en `results.json`.

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 22,20 GB para W4; 7,92 GB para W2 (8 GB es objetivo de almacenamiento, sin contar el entorno Python ni memoria CUDA).
- VRAM en inferencia: el ejemplo de texto en W4 registro un pico de 22,27 GB de asignaciones de PyTorch; hay que añadir espacio para CUDA, longitud de contexto y batching.
- GPU utilizadas en la validacion: NVIDIA RTX PRO 6000 Blackwell Server Edition con 96 GB. El sistema de pruebas empleaba Linux, Python 3.13 y una GPU NVIDIA.
- Viabilidad en GPU de consumo: con 22,27 GB de asignaciones en W4, encaja en GPUs de 24 GB o mas (por ejemplo, RTX 4090), aunque con margen reducido; el tamano de W2 es compatible con GPUs de 12-16 GB.
- Opciones de despliegue: solo el loader y los kernels Triton suministrados en cada carpeta (W4 o W2). No hay soporte para Transformers estandar, GGUF ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (top-1 WikiText-2) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Muse-Glimmer-1.5-30B BF16 | 30B | No disponible | 52,35 % | Apache 2.0 | Hugging Face (meta-models) |
| Muse-Glimmer-1.5-30B W4 (esta release) | 30B, pesos comprimidos | No disponible | 50,92 % | Apache 2.0 | Hugging Face (jkleeedo) |
| Muse-Glimmer-1.5-30B W2 (esta release) | 30B, pesos comprimidos | No disponible | 48,84 % | Apache 2.0 | Hugging Face (jkleeedo) |

La model card menciona que Meta publica sus propias versiones INT4 y NVFP4, entrenadas por separado con representaciones distintas; no se ofrecen datos numericos de esas variantes en la informacion disponible. No hay otros modelos comparables documentados.

## Limitaciones y advertencias

- Las metricas publicadas cubren solo prediccion de siguiente token en ingles; no miden calidad global como asistente, codigo ni contexto largo.
- La evaluacion de vision se limito a una imagen roja solida; el video no fue evaluado.
- W2 pierde 3,51 puntos porcentuales de precision top-1 frente a BF16 y su formato exige el runtime W2 incluido; los propios autores recomiendan W4 para mayor fidelidad.
- Los pesos safetensors son personalizados y requieren loader y kernels Triton propios: no se pueden cargar con Transformers, GGUF ni vLLM, lo que rompe la interoperabilidad habitual.
- El ejemplo de ejecucion descarga y lanza codigo Python del repositorio; la model card insta a revisar los archivos antes de ejecutarlos.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, y se publico el 25-12-2026: no existe validacion comunitaria extensa.
- La licencia Apache 2.0 va acompañada de la politica de uso original del modelo base, que debe consultarse para usos comerciales y restringidos.
- La longitud de contexto, los idiomas soportados y los sesgos del modelo base no estan documentados en la informacion disponible.
- El objetivo de 8 GB de W2 es solo de almacenamiento y excluye el entorno Python y la memoria CUDA.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jkleeedo/Muse-Glimmer-1.5-Reduced
- Carpeta W4: https://huggingface.co/jkleeedo/Muse-Glimmer-1.5-Reduced/tree/main/W4
- Carpeta W2: https://huggingface.co/jkleeedo/Muse-Glimmer-1.5-Reduced/tree/main/W2
- Descarga W2 en ZIP: https://huggingface.co/jkleeedo/Muse-Glimmer-1.5-Reduced/resolve/main/downloads/Muse-Glimmer-1.5-Reduced-W2.zip?download=true (SHA-256: 82b81def046079b79aa355a9d619e182324cb69962603426b493b873597f3fe5)
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Revision del checkpoint BF16: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Dataset de evaluacion: https://huggingface.co/datasets/Salesforce/wikitext
- Resultados de la evaluacion: https://huggingface.co/jkleeedo/Muse-Glimmer-1.5-Reduced/blob/main/results.json
- Licencia: https://huggingface.co/jkleeedo/Muse-Glimmer-1.5-Reduced/blob/main/LICENSE
- Politica de uso: https://huggingface.co/jkleeedo/Muse-Glimmer-1.5-Reduced/blob/main/USAGE_POLICY.md
