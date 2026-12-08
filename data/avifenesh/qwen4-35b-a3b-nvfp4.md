# Avifenesh/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una versión cuantizada del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Avifenesh. Se trata de un modelo de mezcla de expertos (MoE) multimodal de tipo image-text-to-text, cuantizado a 4 bits en formato NVFP4 para los pesos de los expertos, manteniendo en BF16 (16 bits) todo lo que atraviesa cada token: atención, capas de estado Gated DeltaNet, expertos compartidos, router y cabeza de salida. El objetivo declarado es servir el modelo en una única GPU de 24 GB (por ejemplo, una RTX 5090 Laptop) manteniéndose cerca del modelo original en calidad.

El modelo base en BF16 ocupa unos 114 GB; esta cuantización reduce el repositorio a 45,7 GB en disco (43 GB según la model card), con pesos de expertos en NVFP4 (16,9 GiB) y una tabla de embeddings de 20.500 millones de valores almacenada en FP8 (19,1 GiB). Los pesos safetensors declaran 56.823.261.843 parámetros totales, aunque el nombre comercial del modelo indica 35B-A3B (35.000 millones totales, 3.000 millones activos por token).

La relevancia de esta ficha radica en que demuestra una estrategia de cuantización selectiva orientada a hardware Blackwell (RTX 50-series y superiores), con soporte para SGLang, vLLM, Flare (NVIDIA HyperFlare) y llama.cpp, e incluye decodificación especulativa mediante la cabeza MTP (multi-token prediction). Es una referencia útil para quienes necesitan desplegar un MoE multimodal grande en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con capas de atención y estado Gated DeltaNet, multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 (según safetensors); nombre comercial 35B-A3B |
| Parametros activos | 3.000 millones (según denominación A3B del modelo base) |
| Longitud de contexto | clase 128k (según la model card: "128k-class context") |
| Tipos de cuantizacion | NVFP4 en pesos de expertos (W4A16), BF16 en capas densas, FP8 en tabla de embeddings; variantes MXFP8 disponibles en repos hermanos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout para SGLang y vLLM); GGUF disponible en repo hermano |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 40 capas, cada una con 256 redes de expertos de las que cada token activa 8. Incorpora capas de estado Gated DeltaNet junto con atención, lo que lo sitúa en la categoría de arquitecturas híbridas. La tabla de embeddings contiene 20.500 millones de valores y se usa por búsqueda (lookup), no por multiplicación, lo que permite comprimirla agresivamente sin impacto apreciable.

La cuantización de esta ficha se realizó con el cuantizador NVFP4 de llama.cpp y se copió bit a bit en todos los layouts del autor. Los expertos se almacenan en bloques de 16 con una escala por bloque, con búsqueda de escala (se prueban varias y se elige la de menor error), una matriz de importancia medida sobre 400 fragmentos de texto y código, y una escala potencia de dos por experto para alinear las escalas de bloque con el formato de 8 bits. Las activaciones se mantienen en 16 bits (W4A16); el autor midió que cuantizar activaciones a 4 bits (W4A4) era la mayor pérdida en prosa, tres veces superior a la de capas densas en 8 bits. No se dispone de información sobre el dataset de entrenamiento original del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento multimodal image-text-to-text (pipeline declarado en Hugging Face).
- Razonamiento y generación de código (la model card evalúa explícitamente calidad en C++).
- Decodificación especulativa mediante cabeza MTP (multi-token prediction), incluida en la variante GGUF.
- Compatibilidad con tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en GPU de consumo de 24 GB: el modelo cabe en una RTX 5090 Laptop con contexto de clase 128k, lo que permite ejecutar un MoE multimodal de 35B en hardware no profesional. Es el caso de uso central declarado por el autor.
- Inferencia de código en local: la model card mide divergencia KL y top-1 sobre código C++, con top-1 del 96,6-97,9 % en varias configuraciones, lo que lo hace adecuado para autocompletado y generación de código en entornos sin acceso a la nube.
- Servicio conversacional con SGLang o vLLM: el repositorio está empaquetado en el layout que leen ambos motores, con 76-83 tok/s en una sesión y 158-182 tok/s con cuatro sesiones en la RTX 5090 Laptop, suficiente para un pequeño servicio multiusuario.
- Procesamiento de documentos con imagen y texto: al ser image-text-to-text, puede emplearse en pipelines de extracción y respuesta sobre documentos escaneados, capturas o gráficos, manteniendo el contexto largo.
- Evaluación comparativa de cuantizaciones: las cinco variantes del autor (BF16 dense, MXFP8 dense, Flare, MXFP8 Flare, GGUF) permiten medir el compromiso entre fidelidad y velocidad en el mismo hardware, útil para equipos que eligen formato de despliegue.
- Prototipado de agentes con decodificación especulativa: la cabeza MTP y el soporte en llama.cpp permiten experimentar con decodificación especulativa en local antes de escalar a producción.
- Investigación en cuantización NVFP4: el repositorio documenta el proceso de cuantización (búsqueda de escala, matriz de importancia, escalas potencia de dos) y sirve como referencia reproducible para estudiar el impacto de W4A16 frente a W4A4.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K). En su lugar, reporta métricas de fidelidad respecto al modelo BF16 (divergencia KL y coincidencia top-1) y velocidad medidas en una RTX 5090 Laptop GPU con contexto de clase 128k, 4 sesiones y decodificación con muestreo.

| Configuración | KL prosa | KL código | top-1 prosa | top-1 código | tok/s (1 sesión) | tok/s (4 sesiones) |
|---|---|---|---|---|---|---|
| Flare, BF16 dense | 0,049 | 0,042 | 92,1 % | 96,6 % | 94 | 175 |
| Flare, MXFP8 dense | 0,059 | 0,082 | 91,2 % | 95,8 % | 120 | 203 |
| SGLang, BF16 dense (este repo) | 0,043 | 0,030 | 90,1 % | 96,9 % | 76 | 158 |
| SGLang, MXFP8 dense | 0,044-0,052 | 0,041-0,064 | 89,1 % | 97,9 % | 83 | 182 |
| llama.cpp, GGUF | 0,044-0,047 | 0,029-0,036 | 87 % | 97,9 % | 99-102 | 196-204 |
| Referencia: mismos expertos con activaciones 4 bits en Flare | 0,083 | 0,092 | 89,2 % | 95,5 % | 117 | 224 |

Las filas de Flare son medias de seis arranques de servidor sobre 1.116 posiciones; las de SGLang y llama.cpp son un único arranque sobre un subconjunto de 288 posiciones, con incertidumbre aproximada de ±0,01. Las métricas se calculan comparando las probabilidades del siguiente token con las del modelo BF16 en texto no visto (744 posiciones en prosa de Wikipedia, 372 en código C++).

## Requisitos de hardware

- VRAM estimada: el autor declara que el modelo está pensado para una GPU de 24 GB. Los pesos de expertos en NVFP4 ocupan 16,9 GiB; la tabla de embeddings FP8 (19,1 GiB) se mantiene en memoria del sistema o en disco, no en la GPU, según SGLang y vLLM.
- GPU recomendadas: RTX 50-series y otras Blackwell (multiplican NVFP4 de forma nativa). El autor midió en una RTX 5090 Laptop GPU. En GPUs sin soporte NVFP4 nativo, el rendimiento y posiblemente la compatibilidad quedan fuera de lo documentado.
- Cabe en GPU de consumo: sí, en una RTX 5090 (24 GB) según las mediciones del autor.
- Opciones de despliegue: SGLang, vLLM, Flare (NVIDIA HyperFlare) y llama.cpp (mediante el repo GGUF hermano).
- Latencia y throughput: 76 tok/s en una sesión y 158 tok/s con cuatro sesiones en SGLang con capas densas BF16; 94/175 tok/s en Flare BF16; 99-102/196-204 tok/s en llama.cpp GGUF. La variante MXFP8 en Flare alcanza 120/203 tok/s a costa de mayor divergencia en código.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4 (esta ficha) | 56,8B totales / 3B activos | clase 128k | Apache 2.0 | safetensors (SGLang/vLLM) | Cuantización NVFP4 W4A16 para GPU de 24 GB |
| Qwen4-35B-A3B (base, BF16) | 35B-A3B | clase 128k | Apache 2.0 | safetensors | 114 GB en BF16; requiere hardware de mayor VRAM |
| Qwen4-35B-A3B-NVFP4-MXFP8-Flare | 35B-A3B | clase 128k | Apache 2.0 | safetensors (Flare) | Capas densas en 8 bits; ~25 % más rápido en decodificación, mayor divergencia en código |
| Qwen4-35B-A3B-NVFP4-MTP-GGUF | 35B-A3B | clase 128k | Apache 2.0 | GGUF | Incluye cabeza MTP y proyector de visión; para llama.cpp |

No se dispone de datos de benchmarks estándar para comparar el rendimiento absoluto frente a otros modelos de la misma categoría; la comparación disponible es de fidelidad y velocidad frente al modelo base BF16 y sus propias variantes de cuantización.

## Limitaciones y advertencias

- Dependencia de hardware Blackwell: NVFP4 se multiplica de forma nativa en RTX 50-series y otras GPUs Blackwell; en hardware anterior el rendimiento puede degradarse o no estar soportado.
- Pérdida de fidelidad medible: la divergencia KL respecto al BF16 es de 0,030-0,043 en prosa y código para la variante SGLang BF16 dense, con top-1 del 90,1 % en prosa; no es una copia exacta del modelo original.
- La variante MXFP8 es más rápida pero se aleja más del original en código (KL de hasta 0,082 en Flare MXFP8).
- Las activaciones se mantienen en 16 bits (W4A16); no se recomienda W4A4, que el autor midió como la mayor pérdida en prosa.
- La tabla de embeddings FP8 requiere que el motor la mantenga en memoria del sistema o en disco; esto añade requisitos de RAM/almacenamiento no cuantificados en la información disponible.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información proporcionada; aplicable el riesgo habitual de los modelos generativos.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse la licencia del modelo base Qwen4-35B-A3B y el cumplimiento de sus términos.
- Repositorio con 73 descargas y 0 likes en el momento de la consulta; es una cuantización de terceros, no oficial de Qwen, por lo que la validación en producción corre por cuenta del usuario.
- Las mediciones de SGLang y llama.cpp proceden de un único arranque sobre 288 posiciones, con incertidumbre de ±0,01; no deben tratarse como resultados definitivos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante MXFP8 para SGLang: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-NVFP4-MXFP8-SGLang
- Variante Flare: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-NVFP4-Flare
- Variante MXFP8 Flare: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-NVFP4-MXFP8-Flare
- Variante GGUF con MTP: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-NVFP4-MTP-GGUF
- Repositorio de scripts y receta: https://github.com/avifenesh/qwen4-flare-recipe
