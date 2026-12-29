# klcharizardqwq/Qwen4-35B-A3B-NVFP4-Vision-MTP-MLX

## Resumen

Qwen4-35B-A3B-NVFP4-Vision-MTP-MLX es una conversión experimental de precisión mixta del modelo Qwen4-35B-A3B de Qwen, empaquetada por el usuario klcharizardqwq para su ejecución en Apple Silicon mediante MLX. El artefacto parte del checkpoint NVFP4 publicado por NVIDIA e incluye el modelo de lenguaje completo, la tabla de embeddings n-gram, el codificador de visión, el módulo de fusión multimodal y la cabeza nativa de predicción multi-token (MTP). Su propósito es ofrecer una variante de 4 bits del modelo multimodal original lista para oMLX y MLX-VLM, conservando sin recuantizar los expertos enrutados en formato NVFP4.

El repositorio ocupa 34,5 GB y contiene 2.844 tensores repartidos en 20 shards, con 32,143 GiB de datos de tensor. La conversión combina cuatro formatos: NVFP4 nativo para los expertos enrutados de las 40 capas, cuantización afín de 4 y 8 bits para el resto de matrices y BF16/FP32/I64 para routers, normalizaciones, convoluciones y otras capas sensibles. Se distribuye bajo licencia Apache 2.0.

Es relevante ahora porque muestra una ruta realista para correr un modelo MoE multimodal de 35B (3B activos) en hardware Apple Silicon, un escenario históricamente limitado por la falta de kernels NVFP4 en MLX. No obstante, la propia model card advierte de que la inferencia en Apple Silicon, la comprensión de imágenes, el contexto largo, la aceptación del modo MTP y la velocidad no están verificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con visión (qwen4_moe), cabecera MTP y tabla de embeddings n-gram |
| Parametros totales | No disponible (el recuento sin verificar de 35B se refleja en el nombre del modelo; la model card indica que no se infieran tamaños a partir de él) |
| Parametros activos | No disponible (3B según el identificador del modelo; la model card no lo confirma) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 nativo (W4A16), afín 4-bit (grupos de 64), afín 8-bit (grupos de 64), BF16, FP32, I64 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 2.844 tensores en 20 shards; 32,143 GiB de datos de tensor |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un MoE multimodal con 40 capas que integra un codificador de visión, un módulo de fusión (merger) multimodal, una tabla de embeddings n-gram y una cabeza nativa de predicción multi-token (MTP). La conversión en NVFP4 es obra de NVIDIA (Model Optimizer) y mantiene los expertos enrutados en ese formato: códigos E2M1 con escalas E4M3 cada 16 pesos y multiplicadores FP32 por proyección de experto. klcharizardqwq ha repaketado esos expertos byte a byte en orden numérico y ha adaptado el layout, ya que el artefacto original está pensado para NVIDIA.

La conversión a MLX no ha requerido calibración ni entrenamiento adicional. Los 128 shards FP8 de la tabla n-gram se pasan a afín 4-bit con grupos de 64 conservando su multiplicador FP32 compartido; atención, expertos compartidos, embeddings del token, LM head, proyecciones PLE, matrices elegibles de visión y proyecciones MTP (incluidos sus expertos) usan afín 8-bit con grupos de 64; y las hyper-connections, routers, normas, convoluciones, embeddings posicionales de visión, controles recurrentes y proyecciones down de la FFN de visión (de ancho 4.304) permanecen en BF16. Las escalas de entrada W4A4 de NVIDIA se archivan por separado solo como referencia. Esta conversión no reproduce la precisión de activación ni el redondeo de kernels de la inferencia original de NVIDIA.

## Capacidades

- Generación de texto y razonamiento, con soporte para modo de razonamiento extendido si el modelo base lo expone.
- Comprensión de imágenes y texto (pipeline `image-text-to-text`): el repo incluye el codificador de visión y el merger multimodal, aunque la model card indica que la inferencia en Apple Silicon y la comprensión de imágenes no están verificadas.
- Predicción multi-token (MTP) nativa: permite generar varios tokens por paso en modo "Lightning MTP", pensado para acelerar la decodificación, con aceptación sin verificar.
- Tabla de embeddings n-gram de 128 shards FP8 convertida a afín 4-bit, empleada por el modelo para ampliar su cobertura léxica.
- Multilingüismo: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente y multi-step reasoning: no disponible.

## Casos de uso

- Inferencia local multimodal en Mac con Apple Silicon: usar oMLX con el motor de visión-lenguaje, arrancando con un prompt corto y MTP desactivado, y con "Skip Vision Encoder" desactivado si se envían imágenes. Es el escenario principal para el que se ha empaquetado el modelo.
- Prototipado de asistentes que describen imágenes: el pipeline image-text-to-text permite subir una imagen y obtener una descripción o respuesta en texto; útil para validar la pila visión-lenguaje antes de escalar a producción, teniendo en cuenta que la calidad de visión no está verificada.
- Evaluación de cuantización NVFP4 frente a afín 8-bit: comparar las salidas del artefacto con el checkpoint original de Qwen para medir la degradación introducida por las matrices afín 4/8-bit, dado que los expertos se conservan byte a byte.
- Desarrollo offline en portátiles Mac con memoria unificada: el formato MLX permite cargar 20 shards en un único directorio y aprovechar la memoria compartida del chip, con opción de offload a SSD para la tabla n-gram si la memoria es ajustada.
- Experimentación con decodificación especulativa multi-token: activar Lightning MTP tras validar una respuesta de texto y una imagen; sirve para estudiar la tasa de aceptación y el impacto en velocidad en Apple Silicon, aunque no hay cifras publicadas.
- Reproducibilidad de conversiones: el repo incluye `conversion_report.json` y `SHA256SUMS`, de modo que equipos de ingeniería pueden auditar la preservación de los bytes de los expertos y la cobertura de tensores antes de adoptar la conversión.
- Análisis de arquitecturas MoE cuantizadas: los overrides de `config.json` documentan qué módulos van en cada precisión (8-bit, 4-bit o BF16), lo que permite estudiar el coste en tamaño y calidad de cada decisión de precisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente indica validaciones de integridad (hashes de origen, preservación de bytes de los expertos, formas de salida, cobertura de tensores, tamaño del tokenizador y reconstrucción afín muestreada), y señala que la inferencia en Apple Silicon, la comprensión de imágenes, el contexto largo, la aceptación de MTP y la velocidad no están verificadas.

## Requisitos de hardware

- Almacenamiento: 34,5 GB de repositorio y 32,143 GiB de datos de tensor en 20 shards; el formato MLX conserva los tensores en disco, por lo que la descarga completa es necesaria para usar el modelo en oMLX.
- VRAM estimada: la model card no ofrece cifras; hay que añadir memoria adicional para contexto, imágenes y búferes de trabajo. El desglose por formato del almacenamiento de tensor es: BF16+FP32+I64, 0,963 GiB; afín 4-bit, 10,729 GiB; afín 8-bit, 3,576 GiB; NVFP4 nativo, 16,875 GiB.
- GPU recomendadas: no hay datos específicos; el destino explícito es Apple Silicon con MLX, no se mencionan A100, H100 ni RTX 4090, y las GPU NVIDIA no pueden ejecutar este repo tal cual.
- Cabeza en GPU de consumo: no disponible; la model card solo menciona opción de SSD offload para la tabla n-gram en caso de memoria ajustada.
- Opciones de despliegue: oMLX (motor de visión-lenguaje integrado con soporte `qwen4_moe` y de escalas NVFP4) y MLX-VLM (loader de expertos escalado). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles; la model card afirma explícitamente que la velocidad no está verificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| klcharizardqwq/Qwen4-35B-A3B-NVFP4-Vision-MTP-MLX | Sin datos propios; base 35B/A3B según nombre, no verificado | No disponible | Sin benchmarks; inferencia en Apple Silicon sin verificar | Apache 2.0 | Repo MLX de autor individual, 0 descargas y 0 likes en el momento de la ficha |
| Qwen/Qwen4-35B-A3B | 35B/A3B según identificador, no verificado | No disponible | No disponible | Apache 2.0 | Checkpoint oficial de Qwen; base de referencia para comparar calidad |
| nvidia/Qwen4-35B-A3B-NVFP4 | No disponible | No disponible | No disponible | No disponible en la información proporcionada | Checkpoint NVFP4 de NVIDIA, pensado para su stack; origen de los expertos que se copian byte a byte |

No se han proporcionado otros modelos comparables en la misma categoría ni cifras de rendimiento que permitan una comparativa cuantitativa.

## Limitaciones y advertencias

- Conversión experimental sin validación de extremo a extremo: la propia model card reconoce que la inferencia en Apple Silicon, la comprensión de imágenes, el contexto largo, la aceptación de MTP y la velocidad no están verificadas.
- Las matrices convertidas a afín 4-bit y 8-bit son con pérdida; solo los bytes de los expertos NVFP4 se conservan intactos.
- La precisión de activación y el redondeo de kernels difieren de la inferencia original de NVIDIA: el destino usa activaciones en punto flotante (W4A16), mientras que las escalas de entrada W4A4 de NVIDIA se archivan solo como referencia.
- No hay datos de sesgos conocidos ni de riesgo de alucinación publicados en la información disponible; al tratarse de un modelo base multimodal y sin cuantificación de benchmark, conviene considerar el riesgo de alucinación como no evaluado.
- Idiomas soportados no disponibles: no se puede garantizar cobertura de castellano sin verificación.
- Longitud de contexto no disponible: el advertencia de memoria "para contexto, imágenes y búferes de trabajo" implica que ventanas largas pueden requerir más memoria unificada de la esperada.
- Código remoto: el repo incluye los archivos Python de tokenizador y procesador del origen, y la model card pide revisarlos antes de permitir ejecución de código remoto; existe una variante de tokenizador/template Jinja en `tokenizer-compat/`.
- Licencia Apache 2.0 en el repo, pero la atribución corresponde a Qwen (modelo original) y NVIDIA (release NVFP4); los términos del checkpoint NVFP4 de origen no se detallan en la información proporcionada.
- Estado del artefacto: creado y actualizado el 29 de diciembre de 2026, con 0 descargas y 0 likes; madurez de la comunidad aún no verificable.

## Enlaces

- Repo en Hugging Face: https://huggingface.co/klcharizardqwq/Qwen4-35B-A3B-NVFP4-Vision-MTP-MLX
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4 (revisión `00b1f612ea8c24739c2fc38d010d92ce54349e22`)
- Implementación oMLX para Qwen4: https://github.com/jundot/omlx/tree/c3cee66a5d9e267cac010d298372d1209747e8db/omlx/patches/mlx_vlm_qwen4_exp_compat
- Loader de expertos escalados NVFP4 en MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm/blob/36494b42c7676081aa3c14878b3175b90c2fedf4/mlx_vlm/quantization/nvfp4.py
- Archivos de validación en el repo: `conversion_report.json`, `SHA256SUMS`, `config.json`, `LICENSE`, `tokenizer-compat/`
