# Avifenesh/Qwen4-35B-A3B-NVFP4-MXFP8-Flare

## Resumen

Qwen4-35B-A3B-NVFP4-MXFP8-Flare es una cuantización del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Avifenesh. Se trata de una mezcla de expertos (MoE) de 56.800 millones de parámetros totales y 3.000 millones activos por token, empaquetada específicamente para el motor Flare de NVIDIA (hyperflare) sobre GPUs Blackwell. El objetivo es servir el modelo en una única GPU de 24 GB manteniendo una calidad cercana al original, a cambio de una pequeña pérdida de fidelidad en código.

La receta combina expertos en NVFP4 (4 bits, multiplicación nativa en RTX 50-series y otras Blackwell), capas densas de atención y estado en MXFP8 (8 bits) y activaciones en 16 bits (esquema W4A16). La tabla de embeddings de 20.500 millones de valores se comprime también a NVFP4 y se mantiene en disco con una caché pequeña en memoria, sin pérdida medible según el autor. El resultado ocupa 35 GB en disco (34,8 GB de repositorio) y declara decodificación especulativa mediante la cabeza MTP (multi-token prediction) del modelo base.

Su relevancia radica en que permite ejecutar un MoE multimodal (image-text-to-text) de casi 57.000 millones de parámetros en hardware de consumo de gama alta, con un rendimiento medido de 120 tok/s en una sola sesión y 203 tok/s con cuatro sesiones concurrentes en una RTX 5090 Laptop. Es, por tanto, una pieza orientada a despliegue local y a entornos con VRAM limitada más que a entrenamiento o ajuste fino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas de estado Gated DeltaNet y atención; incluye cabeza MTP para decodificación especulativa |
| Parámetros totales | 56.823.261.843 (56,8 mil millones) |
| Parámetros activos | 3 mil millones por token (8 de 256 expertos por capa, 40 capas) |
| Longitud de contexto | clase 128k (según las mediciones del autor con contexto de 128k) |
| Tipos de cuantización | NVFP4 para expertos y tabla de embeddings; MXFP8 para atención y capas de estado; activaciones en 16 bits (W4A16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 34,8 GB; variante GGUF disponible en repo hermano) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 40 capas, cada una con 256 redes de expertos de las que un token activa 8. Incorpora capas de estado Gated DeltaNet junto con atención, y una cabeza MTP que actúa como borrador para decodificación especulativa. Los expertos concentran la mayor parte de los pesos (unos 60 GiB en BF16), mientras que atención, capas de estado, expertos compartidos, router y cabeza de salida suman apenas 2,7 GiB en BF16.

Esta ficha no documenta el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO), por lo que esos datos no están disponibles. Sí se detalla la receta de cuantización: los expertos se cuantizaron una sola vez con el cuantizador NVFP4 de llama.cpp y se copiaron bit a bit a cada variante de layout, de modo que todos los repos hermanos comparten exactamente los mismos pesos de expertos. La selección de escalas emplea búsqueda de escala por bloque de 16 pesos, una matriz de importancia medida sobre 400 fragmentos de texto y código, y una escala potencia de dos por experto para alinear los escalares de bloque con el rango preciso del formato de 8 bits. La tabla de embeddings se almacena en NVFP4 (10,7 GiB frente a 38 GiB) y se mantiene en disco con caché en memoria, con una divergencia KL medida de -0,0075 ± 0,0055 frente a la tabla de 8 bits, dentro del ruido.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de clase 128k.
- Procesamiento de imagen y texto (pipeline image-text-to-text), heredado del modelo base multimodal.
- Razonamiento y generación de código, con pérdida de fidelidad algo mayor en código que en prosa según las mediciones del autor.
- Decodificación especulativa mediante cabeza MTP integrada.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explícitamente en la información disponible.
- Capacidades multilingües: no disponibles.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en una estación de trabajo con GPU de 24 GB: el modelo mantiene diálogos multi-turno con contexto largo (clase 128k) y cabe completo en VRAM gracias a la combinación NVFP4/MXFP8, sin necesidad de descarga a CPU.
- Servicio de inferencia para varios usuarios simultáneos en hardware de consumo: con cuatro sesiones concurrentes alcanza 203 tok/s en una RTX 5090 Laptop, lo que permite atender a un pequeño equipo de desarrollo con un único nodo.
- Análisis de documentos e imágenes: al ser image-text-to-text, puede recibir capturas, diagramas o páginas escaneadas junto con instrucciones textuales para extracción de información estructurada.
- Prototipado de pipelines de código en local: adecuado para autocompletado y generación en entornos de desarrollo, aunque el autor recomienda la variante con capas densas en BF16 cuando el código es crítico, por la mayor divergencia KL en C++ de esta versión (0,082 frente a 0,042).
- Despliegue en clústeres Blackwell con SGLang o vLLM: los repos hermanos ofrecen los mismos expertos en layouts compatibles con estos motores, lo que facilita mover la misma carga entre inferencia local y servidor.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir el impacto de NVFP4 y MXFP8 frente a BF16 en tareas de prosa y código, con métricas de KL y top-1 publicadas.
- Investigación sobre decodificación especulativa: la cabeza MTP y las variantes GGUF permiten estudiar el efecto del borrador especulativo en latencia y throughput.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad (divergencia KL y coincidencia top-1 frente al modelo BF16) y de velocidad, medidas en una RTX 5090 Laptop de 24 GB con contexto de clase 128k, 4 sesiones y decodificación con muestreo.

| Configuración | KL prosa | KL código | top-1 prosa | top-1 código | tok/s (1 sesión) | tok/s (4 sesiones) |
|---|---|---|---|---|---|---|
| Flare, densas BF16 | 0,049 | 0,042 | 92,1% | 96,6% | 94 | 175 |
| Flare, densas MXFP8 (esta ficha) | 0,059 | 0,082 | 91,2% | 95,8% | 120 | 203 |
| SGLang, densas BF16 | 0,043 | 0,030 | 90,1% | 96,9% | 76 | 158 |
| SGLang, densas MXFP8 | 0,044 a 0,052 | 0,041 a 0,064 | 89,1% | 97,9% | 83 | 182 |
| llama.cpp, GGUF | 0,044 a 0,047 | 0,029 a 0,036 | 87% | 97,9% | 99 a 102 | 196 a 204 |
| Referencia: mismos expertos con activaciones de 4 bits en Flare | 0,083 | 0,092 | 89,2% | 95,5% | 117 | 224 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo cabe en una GPU de 24 GB según el autor; los expertos en NVFP4 ocupan 16,9 GiB y las capas densas en MXFP8 dejan 1,3 GiB adicionales libres frente a la variante BF16.
- GPU recomendadas: RTX 5090 (portátil o de escritorio) y otras Blackwell con soporte nativo de NVFP4; el motor Flare (hyperflare) es específico de NVIDIA.
- Cabe en GPU de consumo: sí, en RTX 50-series de 24 GB; las variantes para SGLang y llama.cpp amplían las opciones de despliegue.
- Opciones de despliegue: motor Flare (esta variante), SGLang (repos NVFP4 y NVFP4-MXFP8-SGLang), vLLM (repo NVFP4) y llama.cpp (repo GGUF con cabeza MTP y proyector de visión).
- Rendimiento medido: 120 tok/s en una sesión y 203 tok/s en cuatro sesiones en RTX 5090 Laptop; el autor indica aproximadamente un 30% más de velocidad de decodificación que la variante BF16 hermana y un 25% en la tabla comparativa.
- Almacenamiento: 35 GB en disco; la tabla de embeddings se mantiene en disco con caché en memoria, lo que reduce la presión sobre la VRAM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16 original) | 56,8 mil millones totales, 3 mil millones activos | clase 128k | apache-2.0 | Hugging Face | Referencia de calidad; 114 GB en BF16, no cabe en 24 GB |
| Qwen4-35B-A3B-NVFP4-Flare (BF16 densas) | 56,8 mil millones totales, 3 mil millones activos | clase 128k | apache-2.0 | Hugging Face | Más fiel en código (KL 0,042) pero un 30% más lento en decodificación |
| Qwen4-35B-A3B-NVFP4-MXFP8-SGLang | 56,8 mil millones totales, 3 mil millones activos | clase 128k | apache-2.0 | Hugging Face | Misma compresión, orientado a SGLang en 24 GB |
| Qwen4-35B-A3B-NVFP4-MTP-GGUF | 56,8 mil millones totales, 3 mil millones activos | clase 128k | apache-2.0 | Hugging Face | Formato GGUF para llama.cpp, con cabeza MTP y proyector de visión |

## Limitaciones y advertencias

- Pérdida de fidelidad en código: la divergencia KL en C++ (0,082) duplica aproximadamente la de la variante con capas densas en BF16 (0,042); el autor recomienda esa otra variante para trabajo con código.
- Las capas densas en MXFP8 se eligieron para ganar 1,3 GiB de VRAM, no por calidad; es un compromiso explícito de velocidad frente a fidelidad.
- Las activaciones en 4 bits (W4A4) se midieron y descartaron por ser la mayor fuente de pérdida en prosa (tres veces la de las capas densas en 8 bits); esta ficha declara W4A16 y no debe servirse con activaciones de 4 bits si se busca fidelidad.
- Riesgo de alucinación inherente al modelo base: no cuantificado en la información disponible.
- Sesgos conocidos: no documentados en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar el comportamiento multilingüe.
- Dependencia de hardware Blackwell para aprovechar la multiplicación nativa de NVFP4; en GPUs sin soporte el rendimiento será inferior.
- Licencia apache-2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de los componentes de terceros.
- Modelo con 0 likes y 151 descargas en el momento de la consulta: comunidad pequeña y poca validación independiente de las métricas publicadas.
- El motor Flare (hyperflare) es específico de NVIDIA y menos extendido que SGLang, vLLM o llama.cpp; la portabilidad entre motores exige usar los repos hermanos correspondientes.

## Enlaces

- Repositorio de esta ficha: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-NVFP4-MXFP8-Flare
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Flare con densas BF16: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-NVFP4-Flare
- Variante para SGLang y vLLM: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-NVFP4
- Variante MXFP8 para SGLang: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-NVFP4-MXFP8-SGLang
- Variante GGUF para llama.cpp: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-NVFP4-MTP-GGUF
- Receta, scripts y notas del autor: https://github.com/avifenesh/qwen4-flare-recipe
