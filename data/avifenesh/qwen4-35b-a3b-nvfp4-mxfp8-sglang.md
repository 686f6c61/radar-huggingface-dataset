# Avifenesh/Qwen4-35B-A3B-NVFP4-MXFP8-SGLang

## Resumen

Qwen4-35B-A3B-NVFP4-MXFP8-SGLang es una cuantización del modelo Qwen4-35B-A3B de Alibaba Qwen, preparada por Avifenesh para su despliegue con SGLang en GPUs Blackwell de 24 GB. Se trata de un modelo de mezcla de expertos (MoE) con aproximadamente 56.800 millones de parámetros totales, del que solo se activan un subconjunto por token (8 expertos de 256 por capa en 40 capas), lo que reduce el coste computacional por inferencia. El repositorio ocupa 44,4 GB en disco y declara pesos en safetensors con cuantización NVFP4 para los expertos y MXFP8 para las capas densas.

La relevancia de esta variante concreta reside en su estrategia de cuantización diferenciada: los expertos (la mayor parte de los pesos) se almacenan en NVFP4 de 4 bits con multiplicación nativa en hardware Blackwell, mientras que atención, capas de estado Gated DeltaNet, expertos compartidos, router y cabeza de salida se guardan en MXFP8 de 8 bits para dejar más espacio a expertos en la GPU. Según el autor, esto permite servir el modelo en una sola tarjeta de 24 GB con un throughput de 83 tok/s en una sesión y 182 tok/s con cuatro sesiones concurrentes en una RTX 5090 Laptop.

El modelo base es multimodal (pipeline image-text-to-text) y está publicado bajo licencia Apache 2.0. Esta ficha describe la variante cuantizada; los datos de arquitectura y entrenamiento del modelo original no se detallan en la información disponible y se indican como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer con capas de estado Gated DeltaNet; modelo base Qwen4-35B-A3B |
| Parametros totales | 56.823.261.843 (dato real de safetensors) |
| Parametros activos | 8 expertos de 256 por capa en 40 capas (número exacto de parámetros activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos en NVFP4 (4 bits); capas densas (atención, estado, expertos compartidos, router, cabeza de salida) en MXFP8 (8 bits); tabla de embeddings en FP8; activaciones en 16 bits (W4A16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 44,4 GB; 42 GB en disco según el autor) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es una mezcla de expertos con 40 capas, cada una con 256 redes de expertos de las que un token activa 8. Combina atención con capas de estado Gated DeltaNet, e incluye expertos compartidos, router y una cabeza de salida que procesan todos los tokens. Dispone además de una tabla de embeddings de 20.500 millones de valores (consultada, no multiplicada) y de una cabeza de borrador MTP (multi-token prediction) para decodificación especulativa. El modelo es multimodal (image-text-to-text). Los detalles de composición del dataset de entrenamiento, número de tokens y uso de RLHF/DPO no están disponibles en la información proporcionada.

La cuantización aplicada por Avifenesh sigue un esquema diferenciado. Los expertos se almacenan en NVFP4, formato de coma flotante de 4 bits con bloques de 16 pesos y una escala por bloque, que las GPUs Blackwell multiplican de forma nativa; se cuantizaron una sola vez con el cuantizador NVFP4 de llama.cpp y se copiaron bit a bit a cada variante. El proceso de cuantización incluye búsqueda de escala por bloque, una matriz de importancia medida sobre 400 fragmentos de texto y código, y una escala potencia de dos por experto para alinear las escalas de bloque con el formato de 8 bits. Las capas densas se guardan en MXFP8 en esta variante (frente a BF16 en la variante hermana), lo que según el autor aleja aproximadamente el doble la salida del original en código, pero libera 1,3 GiB adicionales para expertos en la GPU. Las activaciones se mantienen en 16 bits (W4A16); el autor midió que cuantizar activaciones a 4 bits (W4A4) era la mayor pérdida en prosa, tres veces superior a la de las capas densas en 8 bits.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno, según la etiqueta conversational del repositorio.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text), heredado del modelo base.
- Razonamiento y generación de código, con degradación medida frente a la variante BF16 en código (KL de 0,041 a 0,064 y top-1 del 97,9 % en C++).
- Capacidad de mezcla de expertos con activación dispersa: 8 de 256 expertos por capa y token.
- Decodificación especulativa mediante cabeza MTP (multi-token prediction), incluida en la variante GGUF hermana y etiquetada en este repositorio.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Servicio de chat conversacional en una sola GPU de 24 GB: el modelo cabe en una RTX 5090 Laptop con 83 tok/s en una sesión y 182 tok/s con cuatro sesiones concurrentes, lo que permite desplegar un asistente multi-turno en hardware de consumo o estación de trabajo.
- Atención al cliente automatizada: la naturaleza conversacional del modelo base y su despliegue con SGLang permiten gestionar diálogos multi-turno; la longitud de contexto no está documentada, por lo que debe validarse antes de producción.
- Asistencia de código en local: aunque la variante MXFP8 pierde algo de fidelidad en código frente a la BF16, mantiene un top-1 del 97,9 % en C++ y permite autocompletado y revisión de código en una estación de trabajo sin GPU de datacenter.
- Procesamiento de documentos con imagen y texto: al ser un modelo image-text-to-text, puede emplearse para extracción y descripción de contenido visual combinado con texto, siempre que se valide el comportamiento del proyector de visión en esta cuantización.
- Prototipado e investigación de cuantización: el repositorio incluye métricas de divergencia KL y top-1 frente al BF16, lo que lo hace útil para estudiar el impacto de NVFP4 y MXFP8 en modelos MoE.
- Despliegue con SGLang en entornos con memoria limitada: la combinación de expertos en 4 bits y capas densas en 8 bits maximiza el número de expertos residentes en GPU, adecuado para servir cargas concurrentes moderadas en una única tarjeta.
- Evaluación comparativa de motores de inferencia: el autor publica variantes para SGLang, Flare y llama.cpp con las mismas ponderaciones de expertos, lo que permite comparar motores con pesos idénticos.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad (divergencia KL y top-1 frente al modelo BF16) y de velocidad en una RTX 5090 Laptop GPU de 24 GB. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Variante (RTX 5090 Laptop, 24 GB) | KL prosa | KL código | top-1 prosa | top-1 código | tok/s, 1 sesión | tok/s, 4 sesiones |
|---|---|---|---|---|---|---|
| Flare, densas BF16 | 0,049 | 0,042 | 92,1 % | 96,6 % | 94 | 175 |
| Flare, densas MXFP8 | 0,059 | 0,082 | 91,2 % | 95,8 % | 120 | 203 |
| SGLang, densas BF16 | 0,043 | 0,030 | 90,1 % | 96,9 % | 76 | 158 |
| SGLang, densas MXFP8 (este repo) | 0,044 a 0,052 | 0,041 a 0,064 | 89,1 % | 97,9 % | 83 | 182 |
| llama.cpp GGUF | 0,044 a 0,047 | 0,029 a 0,036 | 87 % | 97,9 % | 99 a 102 | 196 a 204 |
| Referencia: mismos expertos con activaciones de 4 bits en Flare | 0,083 | 0,092 | 89,2 % | 95,5 % | 117 | 22 |

Las métricas se calcularon sobre 1.116 posiciones fijas: 744 en prosa de Wikipedia y 372 en código C++.

## Requisitos de hardware

- VRAM estimada: el autor indica que el modelo se sirve en una GPU de 24 GB (RTX 5090 Laptop). El repositorio ocupa 44,4 GB en disco (42 GB según el autor); la tabla de embeddings FP8 (19,1 GiB) se mantiene en memoria del sistema o en disco, no en la GPU, según SGLang y vLLM.
- GPU recomendadas: GPUs Blackwell con multiplicación nativa NVFP4, como la RTX 5090 (incluida la variante Laptop de 24 GB) y otras tarjetas de la serie RTX 50. Para mayor memoria o uso intensivo de código, el autor recomienda la variante hermana con capas densas en BF16.
- Cabe en GPU de consumo: sí, en una RTX 5090 de 24 GB según las mediciones del autor; no se documenta compatibilidad con GPUs de generaciones anteriores sin soporte NVFP4 nativo.
- Opciones de despliegue: SGLang (objetivo principal de este repositorio) y vLLM; el autor ofrece variantes para Flare (NVIDIA hyperflare) y llama.cpp (GGUF con cabeza MTP y proyector de visión).
- Latencia y throughput: 83 tok/s en una sesión y 182 tok/s con cuatro sesiones concurrentes en SGLang con densas MXFP8 sobre RTX 5090 Laptop. No se dispone de datos de latencia (time-to-first-token) en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Despliegue |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-MXFP8-SGLang (este repo) | 56,8 B totales (MoE) | no disponible | NVFP4 expertos + MXFP8 densas | Apache 2.0 | SGLang, vLLM |
| Qwen4-35B-A3B-NVFP4 (hermano, SGLang/vLLM) | 56,8 B totales (MoE) | no disponible | NVFP4 expertos + BF16 densas | Apache 2.0 | SGLang, vLLM |
| Qwen4-35B-A3B-NVFP4-MXFP8-Flare | 56,8 B totales (MoE) | no disponible | NVFP4 expertos + MXFP8 densas | Apache 2.0 | Flare |
| Qwen4-35B-A3B-NVFP4-MTP-GGUF | 56,8 B totales (MoE) | no disponible | NVFP4 + GGUF | Apache 2.0 | llama.cpp |
| Qwen4-35B-A3B (base, BF16) | 56,8 B totales (MoE) | no disponible | BF16 (114 GB) | Apache 2.0 | SGLang, vLLM, otros |

Los cuatro repositorios cuantizados comparten exactamente las mismas ponderaciones de expertos y difieren en el formato de las capas densas y en el motor de inferencia. No se dispone de datos de benchmarks estándar para comparar con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Pérdida de fidelidad en código: las capas densas en MXFP8 alejan la salida del original aproximadamente el doble que la variante BF16 en código (KL de 0,041 a 0,064 frente a 0,030). El autor recomienda la variante BF16 para trabajo intensivo con código.
- Dependencia de hardware: NVFP4 requiere GPUs Blackwell para multiplicación nativa; en otras arquitecturas el rendimiento y la compatibilidad pueden degradarse o no estar soportados.
- Contexto e idiomas no documentados: no se especifica la longitud de contexto ni la cobertura de idiomas, lo que impide garantizar su idoneidad en aplicaciones multilingües o de contexto largo.
- Riesgo de alucinación: no se documentan evaluaciones de veracidad ni tasas de alucinación en la información disponible.
- Sesgos: no se documentan análisis de sesgos del modelo base ni de la cuantización.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base Qwen4-35B-A3B y las licencias de las herramientas empleadas en la cuantización.
- Variante de velocidad, no de máxima calidad: el propio autor la describe como la opción más rápida en 24 GB, con mayor deriva respecto al original; para máxima fidelidad debe elegirse la variante con capas densas en BF16.
- Métricas limitadas: las cifras de KL y top-1 se obtuvieron en un único hardware (RTX 5090 Laptop) y sobre 1.116 posiciones, por lo que no constituyen una evaluación exhaustiva.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-NVFP4-MXFP8-SGLang
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante hermana BF16 para SGLang/vLLM: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-NVFP4
- Variante Flare BF16: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-NVFP4-Flare
- Variante Flare MXFP8: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-NVFP4-MXFP8-Flare
- Variante GGUF para llama.cpp: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-NVFP4-MTP-GGUF
- Repositorio con scripts y receta de cuantización: https://github.com/avifenesh/qwen4-flare-recipe
