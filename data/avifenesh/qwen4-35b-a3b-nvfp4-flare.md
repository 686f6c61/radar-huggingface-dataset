# Avifenesh/Qwen4-35B-A3B-NVFP4-Flare

## Resumen

Qwen4-35B-A3B-NVFP4-Flare es una cuantización de 4 bits del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Avifenesh y optimizada específicamente para el motor Flare de NVIDIA (hyperflare) sobre GPUs Blackwell. El objetivo es claro: hacer que un modelo de mezcla de expertos (MoE) de gran tamaño quepa y funcione con fluidez en una única GPU de 24 GB, manteniendo la mayor fidelidad posible respecto al modelo original en BF16. El checkpoint ocupa 36,8 GB en disco y emplea expertos en NVFP4 (4 bits) con activaciones y capas densas en 16 bits (W4A16).

La relevancia de esta ficha radica en su enfoque de cuantización selectiva: solo los expertos —que son la mayor parte de los pesos pero tocan pocos tokens por paso— se comprimen a 4 bits, mientras que atención, capas de estado Gated DeltaNet, expertos compartidos, router y cabeza de salida se mantienen en BF16. Según el autor, esta es la variante más cercana al original y la recomendada para código. El modelo base es multimodal (image-text-to-text) y está bajo licencia Apache 2.0.

La información disponible proviene íntegramente de la model card del autor; no se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información proporcionada, por lo que las métricas presentadas son de divergencia KL y velocidad de inferencia, no de calidad absoluta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer híbrido con capas de estado Gated DeltaNet (qwen4_moe) |
| Parámetros totales | 56.823.261.843 (dato real de safetensors); el nombre comercial indica 35B-A3B |
| Parámetros activos | 3B (según denominación A3B del modelo base; no confirmado en la información disponible) |
| Longitud de contexto | "clase 128k" según las pruebas del autor; valor exacto no disponible |
| Tipos de cuantización | NVFP4 (4 bits) en expertos y tabla de embeddings; BF16 en capas densas y activaciones (W4A16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Flare/hyperflare); existe variante GGUF en otro repo |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 40 capas, cada una con 256 redes de expertos de las que un token activa 8. Incorpora capas de estado Gated DeltaNet (arquitectura híbrida atención-estado), expertos compartidos, router y una tabla de embeddings de 20.500 millones de valores. En BF16 el modelo completo pesa 114 GB; los expertos suponen unos 60 GiB y la tabla de embeddings 38 GiB.

La cuantización de Avifenesh aplica NVFP4 (formato de coma flotante de 4 bits con bloques de 16 y una escala por bloque, multiplicado nativamente por GPUs Blackwell) exclusivamente a los expertos y a la tabla de embeddings. Los expertos se cuantizaron una sola vez con el cuantizador NVFP4 de llama.cpp y se copiaron bit a bit a todos los layouts. El proceso incluyó búsqueda de escalas por bloque, una matriz de importancia medida sobre 400 fragmentos de texto y código, y una escala potencia de dos por experto para alinear los bloques con el formato de escala de 8 bits. Las capas densas y las activaciones permanecen en BF16 porque, según las mediciones del autor, cuantizarlas a 8 bits duplica la deriva en código y cuantizar activaciones a 4 bits (W4A4) es la mayor pérdida en prosa. El checkpoint declara W4A16.

No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF/DPO en la documentación proporcionada. El repo incluye soporte de decodificación especulativa mediante una cabeza MTP (multi-token prediction) en la variante GGUF.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno.
- Generación y comprensión de código (el autor recomienda este checkpoint para código por su menor divergencia).
- Procesamiento de imagen y texto (pipeline image-text-to-text), con proyector de visión incluido en la variante GGUF.
- Decodificación especulativa mediante cabeza MTP (multi-token prediction) para acelerar la generación.
- Soporte de contexto largo (clase 128k) para conversaciones y documentos extensos.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.

## Casos de uso

- Asistencia de código en producción: el autor indica explícitamente que este es el checkpoint a usar para código, con una divergencia KL de 0,042 en C++ y un top-1 del 96,6 % frente al BF16, lo que lo hace adecuado para autocompletado y revisión de código en entornos con una sola GPU de 24 GB.
- Despliegue en estación de trabajo con RTX 5090: con 37 GB en disco y ejecución en 24 GB de VRAM, permite servir un MoE de 56,8B parámetros en hardware de consumo profesional, útil para prototipado y desarrollo local.
- Servicio multi-sesión en servidor pequeño: el autor reporta 175 tok/s con 4 sesiones simultáneas en Flare, lo que permite atender varios usuarios concurrentes en una única GPU.
- Procesamiento de documentos con imagen y texto: al ser un modelo image-text-to-text, puede emplearse para extracción de información de capturas, formularios o diagramas combinados con texto.
- Conversación de contexto largo: con ventana de clase 128k, adecuado para resúmenes de documentación extensa, análisis de repositorios o atención al cliente con historial largo.
- Inferencia con decodificación especulativa: la cabeza MTP permite acelerar la generación en llama.cpp, útil en pipelines de generación por lotes donde la latencia importa.
- Investigación en cuantización: el repo documenta el proceso completo (matriz de importancia, búsqueda de escalas, comparación W4A16 vs W4A4), lo que lo convierte en material de referencia para estudiar cuantización NVFP4 en MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica métricas de fidelidad y velocidad comparando variantes de cuantización sobre una RTX 5090 Laptop (24 GB), con contexto de clase 128k, 4 sesiones y decodificación muestreada:

| Variante | KL prosa | KL código | Top-1 prosa | Top-1 código | tok/s (1 sesión) | tok/s (4 sesiones) |
|---|---|---|---|---|---|---|
| Flare, densas BF16 (este repo) | 0,049 | 0,042 | 92,1 % | 96,6 % | 94 | 175 |
| Flare, densas MXFP8 | 0,059 | 0,082 | 91,2 % | 95,8 % | 120 | 203 |
| SGLang, densas BF16 | 0,043 | 0,030 | 90,1 % | 96,9 % | 76 | 158 |
| SGLang, densas MXFP8 | 0,044–0,052 | 0,041–0,064 | 89,1 % | 97,9 % | 83 | 182 |
| llama.cpp GGUF | 0,044–0,047 | 0,029–0,036 | 87 % | 97,9 % | 99–102 | 196–204 |
| Referencia: expertos con activaciones 4 bits en Flare | 0,083 | 0,092 | 89,2 % | 95,5 % | 117 | 224 |

Las filas de Flare son medias sobre seis arranques de servidor y 1.116 posiciones; las de SGLang y llama.cpp son un único arranque sobre un subconjunto de 288 posiciones (margen aproximado de ±0,01). La KL de Flare cuenta solo los 1.024 tokens más probables y es una cota inferior.

## Requisitos de hardware

- VRAM estimada: 24 GB para inferencia en Flare con contexto de clase 128k (el autor lo presenta como "un solo GPU de 24 GB").
- GPU recomendadas: NVIDIA Blackwell (RTX 50-series, incluida RTX 5090 Laptop) por el soporte nativo de NVFP4; GPUs sin multiplicación NVFP4 nativa requerirían conversión en tiempo de ejecución.
- ¿Cabe en GPU de consumo? Sí, en RTX 5090 (24 GB) según las mediciones del autor; no se confirma para otras consumer GPUs.
- Opciones de despliegue: Flare (hyperflare) para este repo; SGLang y vLLM con el repo NVFP4 equivalente; llama.cpp con la variante GGUF; el ecosistema incluye scripts de construcción, servicio y medición en el repositorio de recetas del autor.
- Latencia y throughput: 94 tok/s con una sesión y 175 tok/s con cuatro sesiones en Flare con densas BF16 sobre RTX 5090 Laptop; la variante MXFP8 alcanza 120 y 203 tok/s respectivamente a costa de mayor divergencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-Flare (este) | 56,8B totales / 3B activos | clase 128k | NVFP4 expertos + BF16 densas (W4A16) | Apache 2.0 | Hugging Face, motor Flare |
| Qwen4-35B-A3B-NVFP4 (SGLang/vLLM) | 56,8B totales | clase 128k | NVFP4 expertos + BF16 densas | Apache 2.0 | Hugging Face, SGLang/vLLM |
| Qwen4-35B-A3B-NVFP4-MXFP8-Flare | 56,8B totales | clase 128k | NVFP4 expertos + MXFP8 densas | Apache 2.0 | Hugging Face, Flare (más rápido, más divergente) |
| Qwen4-35B-A3B-NVFP4-MTP-GGUF | 56,8B totales | clase 128k | NVFP4 + MTP + proyector visión | Apache 2.0 | Hugging Face, llama.cpp |
| Qwen4-35B-A3B (BF16 original) | 56,8B totales | clase 128k | BF16 (114 GB) | Apache 2.0 | Hugging Face, requiere hardware de mayor VRAM |

No se dispone de comparación con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; hereda los del modelo base Qwen4-35B-A3B.
- Riesgo de alucinación: presente como en cualquier LLM; no se han publicado evaluaciones específicas de factualidad para esta cuantización.
- Divergencia respecto al original: la KL en prosa es de 0,049 y en código de 0,042, con top-1 del 92,1 % y 96,6 % respectivamente; no es una réplica exacta del BF16.
- Restricción de hardware: el formato NVFP4 está pensado para GPUs Blackwell; en otras arquitecturas se requiere conversión en tiempo de ejecución o el uso de otras variantes.
- Las mediciones de SGLang y llama.cpp se basan en un subconjunto de 288 posiciones y un único arranque, con margen de ±0,01, por lo que no son directamente comparables con las de Flare.
- Idiomas soportados no documentados; el comportamiento multilingüe no está verificado para esta cuantización.
- Soporte de tool calling y agentes no confirmado en la documentación; conviene validarlo antes de usarlo en producción.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base Qwen4-35B-A3B.
- El repo tiene 90 descargas y 0 likes en el momento de la consulta; es un artefacto reciente (diciembre de 2026) con validación comunitaria limitada.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-NVFP4-Flare
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante SGLang/vLLM BF16 densas: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-NVFP4
- Variante SGLang MXFP8: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-NVFP4-MXFP8-SGLang
- Variante Flare MXFP8: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-NVFP4-MXFP8-Flare
- Variante GGUF para llama.cpp: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-NVFP4-MTP-GGUF
- Repositorio de recetas, scripts y mediciones: https://github.com/avifenesh/qwen4-flare-recipe
