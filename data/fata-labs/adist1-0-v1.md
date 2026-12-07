# Fata-Labs/Adist1.0-V1

## Resumen

Adist1.0-V1 es un codificador de texto multilingüe de arquitectura propia desarrollado por Fata-Labs, diseñado para generar embeddings de frases de 768 dimensiones normalizados en L2. Con 48.384.768 parámetros, se obtuvo mediante destilación de `intfloat/multilingual-e5-base` (278M parámetros) hacia un transformer encoder personalizado, entrenado sobre frases de Wikipedia deduplicadas en 14 idiomas. Su interés radica en ser un experimento de destilación con pesos abiertos bajo licencia Apache 2.0 y un tamaño muy reducido (96,8 MB en fp16).

El modelo emplea una arquitectura transformer encoder propia con tamaño oculto de 512, 10 capas, 8 cabezas de atención, FFN de 2048 y un vocabulario BPE propio de 32.000 tokens. La longitud máxima de secuencia es de 160 tokens y utiliza pooling medio seguido de normalización L2. Sigue la convención de prefijos `query: ` y `passage: ` heredada de la familia e5.

Es relevante principalmente como referencia técnica y como base para su sucesor, Adist1.0-V2, que mejora todos los indicadores de rendimiento. El propio autor advierte que no es un sustituto directo de e5-small: la estructura de vecindad de los embeddings es débil (concordancia top-1 con el profesor del 10,43 %) y la precisión en tareas de decisión es baja (35,25 % frente al 86,07 % de e5-small).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (implementación propia) |
| Parámetros totales | 48.384.768 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 160 tokens |
| Tipos de cuantización | fp16 (PyTorch), fp32 ONNX, int8 ONNX dinámico |
| Idiomas soportados | id, en, ms, jv, su, ar, zh, es, fr, de, pt, ja, ko, hi |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch state dict (.pt), ONNX (fp32 e int8) |
| Tamaño oculto | 512, 10 capas, 8 cabezas, FFN 2048 |
| Vocabulario | 32.000 (BPE propio) |
| Dimensión de embedding | 768, pooling medio, normalizado L2 |
| Prefijos | `query: ` / `passage: ` (como en e5) |
| Modelo profesor | `intfloat/multilingual-e5-base` (MIT, 278M) |
| Tamaño del repo | 0,3 GB |

## Arquitectura y entrenamiento

Adist1.0-V1 es un transformer encoder de implementación propia con 10 capas, dimensión oculta 512, 8 cabezas de atención y FFN de 2048, lo que da un total de 48.384.768 parámetros. Usa un tokenizador BPE propio de 32.000 tokens con `[PAD]` en el id 0 y una longitud máxima de 160 tokens. La representación de frase se obtiene mediante pooling medio sobre las salidas del encoder, seguida de normalización L2, produciendo vectores de 768 dimensiones. Admite los prefijos `query: ` y `passage: ` para distinguir consultas de pasajes, igual que la familia e5.

El entrenamiento consistió en destilación desde `intfloat/multilingual-e5-base` (278M parámetros, licencia MIT) sobre 510.000 frases de Wikipedia deduplicadas (Wikimedia Wikipedia 20231101, CC BY-SA 3.0 / GFDL) en 14 idiomas, con deduplicación MD5 sobre texto normalizado. Se excluyó un conjunto de validación de 4.200 frases (300 por idioma) para evaluación. El entrenamiento fue de 2 épocas, batch size 256, optimizador AdamW con OneCycleLR, sobre una GPU Tesla T4 de Kaggle. El objetivo de destilación fueron los embeddings del profesor para las mismas frases. No se entrenó sobre datos de test de benchmarks.

## Capacidades

- Generación de embeddings de texto multilingüe de 768 dimensiones, normalizados L2, para búsqueda semántica y similitud entre frases.
- Soporte de 14 idiomas: indonesio, inglés, malayo, javanés, sundanés, árabe, chino, español, francés, alemán, portugués, japonés, coreano e hindi.
- Distinción consulta/pasaje mediante prefijos `query: ` y `passage: `.
- Inferencia en CPU mediante PyTorch o ONNX Runtime, con grafo ONNX dinámico en batch (1–32) y longitud de secuencia (1–160).
- Cuantización int8 ONNX con pérdida mínima de fidelidad respecto a fp32 (coseno 0,99998–0,99999).
- Detección de idioma implícita: la sonda de idioma alcanza un 86,67 % de precisión en 14 idiomas.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Búsqueda semántica ligera en producción: el modelo genera embeddings de consulta y pasaje con prefijos diferenciados y puede desplegarse vía ONNX Runtime en CPU, con un peso int8 de 49 MB, adecuado para entornos con recursos limitados.
- Deduplicación y agrupación de textos multilingües: la similitud coseno entre embeddings permite agrupar frases cercanas en 14 idiomas, útil en pipelines de limpieza de corpus.
- Clasificación de textos por similitud a descripciones candidatas: aunque la precisión en la prueba Atimbang es baja (35,25 %), puede servir como primera etapa de filtrado en sistemas de bajo coste.
- Detección de idioma aproximada: la sonda de idioma integrada alcanza un 86,67 % de precisión, suficiente para enrutamiento preliminar de contenidos por idioma.
- Prototipado e investigación sobre destilación de embeddings: el modelo incluye paper, manifiesto de datos y métricas medidas, lo que lo hace útil como referencia reproducible en experimentos de destilación.
- Despliegue en dispositivos edge o entornos sin GPU: el formato ONNX int8 de 49 MB y la inferencia en CPU con latencia mediana de 39,25 ms por texto permiten su uso en entornos con memoria y cómputo restringidos.
- Filtrado previo en sistemas RAG de bajo presupuesto: puede emplearse como recuperador de primera etapa en dominios donde la estructura de vecindad no sea crítica, aunque el autor recomienda usar Adist1.0-V2 para nuevos desarrollos.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre el conjunto de validación de 4.200 frases y la prueba de decisión Atimbang (n=122), comparados con `multilingual-e5-small` (117,7M parámetros):

| Métrica | Adist1.0-V1 | multilingual-e5-small |
|---|---:|---:|
| Parámetros | 48.384.768 | 117.653.760 |
| Archivo de pesos | 96,8 MB (fp16) | 470,6 MB |
| Concordancia top-1 NN con el profesor | 10,43 % | 32,81 % |
| Concordancia top-1 NN, consultas en indonesio | 11,67 % | 28,33 % |
| Solapamiento top-10 NN con el profesor | 21,20 % | 40,60 % |
| Precisión de sonda de idioma (14 idiomas) | 86,67 % | 85,87 % |
| Coseno con el profesor, media | 0,9143 | no disponible |
| Coseno con el profesor, indonesio | 0,9317 | no disponible |
| Precisión prueba de decisión Atimbang (n=122) | 35,25 % | 86,07 % |
| Latencia CPU un texto, mediana | 39,25 ms | 33,10 ms |
| Latencia CPU un texto, p95 | 41,51 ms | 36,62 ms |

Verificación ONNX: fp32 ONNX frente a PyTorch alcanza coseno 1,000000 en longitudes de 5–50 y batches de 1–5; int8 ONNX frente a fp32 ONNX, coseno 0,99998–0,99999. La prueba de decisión Atimbang desglosa en binaria 52,27 %, multiclase 22,00 % y scoring 32,14 %.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp16 (96,8 MB de pesos) y alrededor de 200 MB en fp32 ONNX (194 MB); el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) es más que suficiente.
- Cabe en GPU consumer: sí, en todas las actuales, e incluso en entornos sin GPU.
- Opciones de despliegue: PyTorch (script `predict.py` incluido), ONNX Runtime (fp32 e int8), y el tag `text-embeddings-inference` sugiere compatibilidad con TEI.
- Latencia y throughput: latencia mediana de 39,25 ms por texto en CPU de Kaggle con 4 hilos, fp32 y longitud dinámica, incluyendo tokenización; p95 de 41,51 ms. No se han publicado datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Embedding | Rendimiento relativo |
|---|---:|---:|---|---|---|
| Adist1.0-V1 | 48,4M | 160 tokens | Apache 2.0 | 768 | Referencia de esta ficha |
| multilingual-e5-small | 117,7M | 512 tokens | MIT | 384 | Mejor top-1 NN (32,81 %) y decisión (86,07 %) |
| Adist1.0-V2 | no disponible | no disponible | no disponible | no disponible | Mejor que V1: top-1 NN 19,43 %, decisión 68,85 %, latencia int8 9,34 ms |

`multilingual-e5-small` es el profesor indirecto de este modelo y la alternativa natural: triplica el tamaño de pesos, pero supera claramente a Adist1.0-V1 en estructura de recuperación. Adist1.0-V2, del mismo autor, corrige los principales defectos de V1 y es la versión recomendada para nuevos desarrollos.

## Limitaciones y advertencias

- La estructura de recuperación es débil: la concordancia top-1 con el profesor es solo del 10,43 % (frente al 32,81 % de e5-small). Los embeddings apuntan en la dirección del profesor (coseno medio 0,9143) pero no reproducen su estructura de vecindad.
- La precisión en tareas de decisión es baja: 35,25 % en la prueba Atimbang frente al 86,07 % de e5-small.
- No es más rápido que e5-small en la medición PyTorch en CPU (39,25 ms frente a 33,10 ms de mediana), pese a tener 2,4 veces menos parámetros.
- Ventana de contexto muy corta: 160 tokens, insuficiente para documentos largos o pasajes extensos.
- Riesgo de alucinación no aplica directamente al ser un modelo de embeddings, pero la baja fidelidad de vecindad puede producir recuperaciones semánticamente incorrectas.
- Sesgos potenciales derivados del corpus de Wikipedia y del profesor e5-base, no evaluados explícitamente por el autor.
- Licencia Apache 2.0 para pesos y código, pero los datos de entrenamiento son Wikipedia bajo CC BY-SA 3.0 / GFDL, lo que conviene verificar en usos derivados.
- El autor recomienda explícitamente Adist1.0-V2 para nuevos trabajos; V1 debe considerarse un primer intento de destilación y no un sustituto directo de e5-small en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fata-Labs/Adist1.0-V1
- Sucesor Adist1.0-V2: https://huggingface.co/Fata-Labs/Adist1.0-V2
- Modelo profesor: https://huggingface.co/intfloat/multilingual-e5-base
