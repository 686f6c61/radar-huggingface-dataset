# AmaLS367/gemma-4-E2B-it-AmaFloat

## Resumen

Gemma-4-E2B-it · AmaFloat es una reedición del modelo instruction-tuned Gemma 4 E2B de Google, publicada por el usuario AmaLS367 en Hugging Face. No se trata de un finetune ni de una cuantización: los pesos BF16 originales se han comprimido de forma lossless (bit a bit idénticos) con el formato AmaFloat, un contenedor propietario que aplica codificación Huffman canónica al byte alto de cada valor BF16 y deja el byte bajo en crudo. El resultado pasa de 10,247 GB a 6,869 GB en disco (67,0 % del original) y, lo más relevante, reduce los pesos leídos por token en VRAM de 4384 MiB a 2959 MiB, lo que permite ejecutar el modelo completo en una GPU de 4 GB donde el BF16 estándar se queda sin memoria.

La relevancia de este trabajo está en el segmento de hardware de consumo: en una RTX 3050 Laptop de 4 GB el modelo decodifica a 40,8 tok/s con todo el modelo residente en 3174 MiB de VRAM. La decodificación Huffman ocurre en registros dentro del GEMV, con el mismo orden de evaluación FMA que el kernel BF16 plano, por lo que las salidas son idénticas al modelo original. El modelo base es un decodificador de texto de ~4,7 B parámetros efectivos con 35 capas y vocabulario de 262.144 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador de texto Gemma 4 (transformer, 35 capas) |
| Parametros totales | ~4,7 B en el decodificador de texto (E2B cuenta parámetros efectivos); ~2,35 B adicionales en tabla de embeddings por capa en RAM de host |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens (según configuración de KV cache usada en las pruebas; valor oficial no disponible) |
| Tipos de cuantizacion | Ninguna: BF16 lossless (compresión sin pérdida, no cuantización) |
| Idiomas soportados | no disponible (hereda los del modelo base Gemma 4) |
| Licencia | Apache 2.0 (con enlace a la licencia específica de Gemma 4 de Google) |
| Formato de pesos | `.amaf` (contenedor AmaFloat, tamaño de bloque 4096); reconstruible a safetensors byte a byte con `amafloat decompress` |

## Arquitectura y entrenamiento

El modelo base, Gemma-4-E2B-it de Google, es un transformer decoder con 35 capas, una proyección de entrada por capa (~14 M parámetros por capa) y una matriz de embedding de 262.144 × 1536 con `lm_head` empatado. En BF16, el decodificador lee 4384 MiB de pesos GEMV por token, cifra que excede la memoria de una GPU de 4 GB. La contribución de esta publicación no es arquitectural sino de almacenamiento y cómputo: el formato AmaFloat explota la distribución sesgada del byte alto de los valores BF16 (signo + exponente + bit superior de mantisa, ~2,6 bits de entropía en redes entrenadas) mediante un código Huffman canónico de longitud limitada, mientras el byte bajo de la mantisa se almacena sin comprimir por ser casi uniforme.

Durante la inferencia, los pesos permanecen comprimidos en VRAM y se decodifican en registros dentro del GEMV mediante un megakernel CUDA persistente (`amafloat-run --hz`) que ejecuta todo el paso de decodificación en un único lanzamiento de kernel, con cuatro flujos de bits entrelazados por lane. No hay datos de entrenamiento propios: al ser una recompresión lossless del checkpoint original, no hubo entrenamiento adicional, RLHF ni DPO en esta versión. La verificación de correctitud se realizó contra una implementación independiente en f32 con NumPy del modelo Gemma 4 de `transformers`, coincidiendo los top-5 tokens siguientes y las log-probabilidades dentro del redondeo bf16.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, heredado del checkpoint instruction-tuned Gemma 4 E2B).
- Salidas bit-exactas respecto al modelo original en BF16: cero error de cuantización, cero cambio de perplexidad, sin datos de calibración.
- Plantilla de chat incluida (`chat_template.jinja`) y tokenizador original de Gemma 4.
- Ejecución en GPUs de 4 GB gracias a la compresión de pesos residentes en VRAM.
- Capacidades de tool calling, agentes, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en portátiles con GPU de 4 GB: la RTX 3050 Laptop ejecuta el modelo completo a 40,8 tok/s, algo imposible con BF16 estándar (out of memory con 4384 MiB de pesos GEMV).
- Asistentes conversacionales locales: al ser un checkpoint instruction-tuned con plantilla de chat, sirve para chatbots que corren íntegramente en el dispositivo, sin envío de datos a la nube.
- Prototipado con garantía de reproducibilidad: al ser lossless, los resultados son idénticos al checkpoint original de Google, útil para comparaciones A/B de formatos de despliegue sin variable de calidad.
- Despliegue en entornos con VRAM justa: 3174 MiB de VRAM total dejan ~600 MiB libres en una GPU de 4 GB, suficiente para KV cache de 4096 tokens y activaciones.
- Recuperación del checkpoint original: `amafloat decompress` reconstruye el `model.safetensors` byte a byte, útil como mecanismo de archivo comprimido de pesos.
- Investigación en formatos de compresión de pesos: el repositorio de GitHub documenta el método y benchmarks de seis modelos, útil como referencia para trabajos sobre compresión lossless de redes neuronales.
- Evaluación de perplexidad en hardware modesto: el autor reporta perplexidad WikiText-2 de 62,23 medida en la propia GPU de prueba.

## Benchmarks y rendimiento

Los datos publicados son de rendimiento de despliegue y compresión, no de benchmarks de capacidad (MMLU, HumanEval, etc.), que no se han publicado para este checkpoint. Datos disponibles (RTX 3050 Laptop 4 GB, sm_86, ~172 GB/s, límite de 40 W):

| Metrica | Valor |
|---|---|
| Tamaño BF16 original | 10,247 GB |
| Tamaño `.amaf` | 6,869 GB (67,0 %) |
| Roundtrip | Bit-idéntico, 2011 tensores |
| Pesos GEMV por token (BF16) | 4384 MiB |
| Pesos GEMV por token (AmaFloat `--hz`) | 2959 MiB |
| VRAM total (AmaFloat) | 3174 MiB (BF16: out of memory) |
| Decodificación | 40,8 tok/s (40,6–41,1, 400 tokens, 3 ejecuciones) |
| Carga `.amaf` a GPU | 10,95 s |
| RAM de host | 4,7 GB tabla fijada; ~10 GB pico durante carga |
| Perplexidad WikiText-2 (wiki.test.raw, 1023 tokens) | 62,23 |
| Verificación cruzada f32 NumPy | Perplexidad 93,6 vs 93,2 en 64 tokens WikiText |

No se han publicado resultados de benchmarks de capacidad (MMLU, GSM8K, HumanEval) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: 3174 MiB en total con AmaFloat `--hz` (pesos, KV cache de 4096 tokens, activaciones y contexto); el BF16 original no cabe en 4 GB.
- GPU de referencia: NVIDIA GeForce RTX 3050 Laptop 4 GB (arquitectura sm_86 o superior; el requisito CUDA indicado es sm__86+).
- Cabe en GPUs consumer de 4 GB compatibles con CUDA sm_86+; GPUs de 6-8 GB tendrían margen adicional para contextos mayores.
- RAM de host: 4,7 GB fijados (pinneados) durante la ejecución para la tabla de embeddings por capa; ~10 GB de pico durante la carga.
- Despliegue: mediante las herramientas propias del proyecto (`amafloat-run --hz` para el megakernel persistente, `amafloat verify` y `amafloat decompress` para verificación y reconstrucción). No hay soporte documentado de vLLM, llama.cpp, Ollama o TGI.
- Rendimiento medido: 40,8 tok/s de decodificación y 10,95 s de carga en la GPU de prueba.
- El runtime está escrito en Rust (edición 2024) con CUDA, por lo que requiere toolchain Rust y CUDA para compilar.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño en disco | VRAM inferencia | Lossless | Licencia |
|---|---|---|---|---|---|
| Gemma-4-E2B-it · AmaFloat (este) | `.amaf` (BF16 Huffman) | 6,869 GB | 3174 MiB | Sí (bit-exacto) | Apache 2.0 |
| google/gemma-4-E2B-it (base) | safetensors BF16 | 10,247 GB | No cabe en 4 GB | — | Licencia Gemma 4 |
| GGUF Q4_K_M típico de un modelo ~4-5 B | GGUF | ~3 GB | ~4 GB aprox. | No (cuantización con pérdida) | Variable |

No se han publicado comparativas numéricas de calidad contra otros formatos (GGUF, AWQ, GPTQ) en la información disponible; la ventaja declarada de AmaFloat frente a la cuantización es la pérdida cero, a costa de un tamaño mayor que los formatos de 4 bits y de requerir un runtime propio.

## Limitaciones y advertencias

- No es un finetune: las capacidades y sesgos son exactamente los del modelo base google/gemma-4-E2B-it, incluidos los términos de la licencia Gemma 4 de Google enlazada en la model card.
- La compresión no reduce el cómputo: el ahorro es de memoria y ancho de banda; la calidad de las salidas es idéntica por diseño.
- Requiere un runtime específico (AmaFloat, Rust + CUDA sm_86+): no funciona con los ecosistemas habituales (transformers, vLLM, llama.cpp) sin descomprimir antes los pesos.
- La tabla de embeddings por capa (~2,35 B parámetros, 4,7 GB) reside en RAM de host fijada, no en VRAM, lo que añade un requisito de memoria de sistema poco común.
- La perplexidad WikiText-2 reportada (62,23) es alta porque se evalúa un checkpoint instruction-tuned sobre texto crudo, según el propio autor; no debe interpretarse como degradación del formato.
- El número de descargas (97) y likes (3) indica un proyecto muy nicho y de autor individual, sin respaldo corporativo documentado: conviene extremar la revisión antes de uso en producción.
- Riesgo de alucinación, sesgos y limitaciones de idioma: los inherentes al modelo base Gemma 4; no se documentan evaluaciones específicas en la ficha.
- La ventana de contexto verificada en las pruebas es de 4096 tokens; el límite oficial del modelo base no está indicado en la información disponible.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/AmaLS367/gemma-4-E2B-it-AmaFloat
- Repositorio GitHub del proyecto AmaFloat: https://github.com/AmaLS367/AmaFloat
- Benchmarks de los seis modelos del proyecto: https://github.com/AmaLS367/AmaFloat/blob/master/docs/model-benchmarks.md
- Licencia Gemma 4 de Google: https://ai.google.dev/gemma/docs/gemma_4_license
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
