# AutomatosX/AX-Clef-Flash-9B-MLX-AXQ-MXFP4

## Resumen

AX-Clef-Flash-9B-MLX-AXQ-MXFP4 es un checkpoint cuantizado en formato MLX del modelo Cloudflare/clef-flash, preparado por AutomatosX para su ejecución en Apple Silicon. Se trata de una conversión de precisión mixta (AXQuant 2.1.0) realizada directamente desde los pesos BF16 originales, con el objetivo de reducir el espacio en disco y el uso de memoria unificada manteniendo la ruta de texto operativa en MLX-LM. El modelo base pertenece a la familia qwen3.5 y usa la arquitectura Qwen3_5ForConditionalGeneration (densa), con 9.410 millones de parámetros lógicos.

La relevancia de este paquete es práctica: permite ejecutar un modelo de ~9.400 millones de parámetros con visión en equipos Apple Silicon dentro de un presupuesto de almacenamiento de aproximadamente 7,7 GB, gracias a una mezcla de tensores en 4 bits (73,52 %), 8 bits (10,81 %) y BF16 (15,67 %). El BPW medido del modelo principal es de 6,5503, por debajo del BPW planificado de 7,1016.

Es importante señalar que el autor etiqueta explícitamente este paquete como evidencia de desarrollo y no como un release certificado: no se publican mediciones de calidad, de contexto largo ni de velocidad de kernels, y no se incluye un manifiesto nativo validado para AX Engine. La fecha de creación del repositorio es el 11 de octubre de 2026 y la última actualización el 25 de noviembre de 2026, con un aviso de reconstrucción futura del paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer denso, familia qwen3.5) |
| Parametros totales | 9.409.812.208 (9,41B lógicos) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens configurados; el límite práctico depende de la memoria unificada |
| Tipos de cuantizacion | Precisión mixta AXQuant 2.1.0: 4bit (6,92B params, 73,52 %), 8bit (1,02B, 10,81 %), bf16 (1,47B, 15,67 %); métodos affine, bf16 y mxfp4; tamaños de grupo 32 y 64 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors MLX (no incluye pesos PyTorch ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia qwen3.5 con 9,41B de parámetros lógicos, diseñado para generación de texto y con torre de visión. La model card no documenta el proceso de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF o DPO), por lo que esos datos no están disponibles en la información proporcionada. Tampoco se documentan innovaciones de decodificación como decodificación especulativa o atención lineal.

Lo que sí está documentado es el proceso de cuantización: AutomatosX aplicó AXQuant 2.1.0 con una asignación de precisión basada en priors de arquitectura, sin calibración. Se registraron 249 de 249 conversiones de módulos con éxito y cero fallbacks. El alcance de la optimización es la ruta de texto, mientras que la torre de visión se preserva en BF16 como sidecar (333 tensores, 456,01M de parámetros, 0,91 GB). No hay sidecar MTP incluido (MTP presente: False) y no hay audio (Audio presente: False).

## Capacidades

- Generación de texto conversacional y continuaciones de prompt en inglés y otros idiomas (los idiomas concretos no están documentados).
- Capacidades de visión: el checkpoint incluye una torre de visión en BF16, aunque MLX-LM puede ignorar los sidecars de visión, por lo que la calidad visión-lenguaje no está establecida por el comando de ejemplo.
- Razonamiento y matemáticas: no hay evidencia publicada de rendimiento en estas tareas.
- Generación de código: no hay evidencia publicada.
- Tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas.
- Modo thinking: no documentado.
- Contexto largo: 262.144 tokens configurados, aunque el límite práctico depende de la memoria unificada del equipo.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el paquete está pensado para ejecutarse con MLX-LM en equipos con memoria unificada suficiente; su tamaño de descarga de 7,73 GB lo hace manejable en discos de portátiles y equipos de sobremesa.
- Prototipado de aplicaciones conversacionales: permite probar un modelo de 9,41B con contexto configurado de 262.144 tokens en un entorno local sin GPU dedicada, usando `mlx_lm.generate` con temperatura 0,0 para respuestas deterministas.
- Evaluación de cuantización mixta: sirve como evidencia de desarrollo para estudiar el comportamiento de AXQuant 2.1.0 con presupuestos MXFP4 y comparar con los hermanos 4bit y 6bit del mismo autor.
- Procesamiento de documentos largos en local: el contexto configurado de 262.144 tokens permite, en teoría, resumir o extraer información de documentos extensos, siempre que la memoria unificada lo permita y se valide la calidad en contexto largo (no publicada).
- Experimentación con visión en local: el sidecar de visión BF16 (456,01M de parámetros) permite explorar tareas imagen-texto, aunque el autor advierte que MLX-LM puede ignorar los sidecars y que la calidad visión-lenguaje no está establecida.
- Reproducibilidad de despliegues: el autor recomienda fijar el commit del Hub en despliegues reproducibles, lo que facilita integrar el paquete en pipelines de evaluación internos con versiones controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se publican mediciones de calidad frente a BF16 o líneas base uniformes, ni evidencia de contexto largo, velocidad de kernels o velocidad MTP. El único dato medido es el BPW: 6,5503 en el modelo principal y 6,5503 en total.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el peso de safetensors es de 7,70 GB y la descarga completa de aproximadamente 7,73 GB; se necesita memoria unificada adicional para el contexto y los estados de inferencia, que crece con la longitud de contexto (hasta 262.144 tokens configurados).
- GPU recomendadas: no aplica GPU dedicada; el paquete está diseñado para Apple Silicon con MLX. No hay requisitos documentados para A100, H100 o RTX 4090, ya que el formato es MLX y no GGUF ni PyTorch.
- ¿Cabe en GPU consumer?: no está documentado para GPUs consumer de NVIDIA/AMD; sí está pensado para equipos Apple Silicon con memoria unificada suficiente (el tamaño de pesos de 7,70 GB sugiere que equipos con 16 GB o más podrían alojarlo, aunque el autor no lo confirma).
- Opciones de despliegue: MLX-LM (versión registrada 0.31.3, MLX 0.32.1); AX Engine nativo no está establecido porque no se incluye un `model-manifest.json` validado. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no medidos ni publicados; el autor no reclama aceleración MTP ni velocidad de kernels.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AX-Clef-Flash-9B-MLX-AXQ-MXFP4 | 9,41B | 262.144 tokens configurados | safetensors MLX | Apache 2.0 | Hugging Face, 82 descargas |
| AX-Clef-Flash-9B-MLX-AXQ-4bit (hermano) | 9,41B (base) | 262.144 tokens configurados | safetensors MLX | Apache 2.0 | Hugging Face |
| AX-Clef-Flash-9B-MLX-AXQ-6bit (hermano) | 9,41B (base) | 262.144 tokens configurados | safetensors MLX | Apache 2.0 | Hugging Face |
| Cloudflare/clef-flash (modelo base) | no disponible | no disponible | BF16 (original) | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. Los hermanos 4bit y 6bit se diferencian por su presupuesto de almacenamiento y su BPW exacto, que el autor recomienda consultar en cada repositorio.

## Limitaciones y advertencias

- El autor califica el paquete como evidencia de desarrollo, no como certificado de calidad; no hay mediciones de retención de calidad frente a BF16 ni frente a líneas base uniformes.
- No se incluye manifiesto nativo validado para AX Engine, por lo que la ejecución nativa en AX Engine no está establecida; los campos de AX Engine en `axquant_runtime.json` describen un contrato de compatibilidad, no evidencia observada.
- MLX-LM puede ignorar metadatos de runtime de AXQuant y sidecars opcionales (`vision.safetensors`, `mtp.safetensors`); el comando de ejemplo no establece calidad visión-lenguaje ni aceleración MTP.
- No hay sidecar MTP incluido (MTP presente: False), por lo que no se puede reclamar aceleración MTP.
- La asignación de precisión se basa en priors de arquitectura, sin calibración, lo que puede afectar a la calidad en tareas específicas.
- El contexto configurado de 262.144 tokens es un máximo teórico; el límite práctico depende de la memoria unificada del equipo y no se ha validado la calidad en contexto largo.
- No se documentan idiomas soportados, sesgos conocidos ni riesgo de alucinación específico; al ser un modelo de 9,41B, es razonable esperar alucinaciones en tareas factuales, aunque no hay evidencia publicada al respecto.
- El repositorio tiene un aviso de reconstrucción (2026-11-25): el paquete se reconstruirá con el toolkit AXQuant mejorado y se reemplazará como nueva revisión; los archivos actuales permanecen en el historial, por lo que se recomienda fijar un commit en despliegues reproducibles.
- La licencia Apache 2.0 permite uso comercial, pero el autor no certifica la calidad del checkpoint cuantizado para producción.
- Solo se distribuyen pesos MLX safetensors; no hay pesos PyTorch ni GGUF, lo que limita su uso a entornos Apple Silicon con MLX.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AutomatosX/AX-Clef-Flash-9B-MLX-AXQ-MXFP4
- Modelo base Cloudflare/clef-flash (revisión fijada): https://huggingface.co/Cloudflare/clef-flash/tree/8b2e5fd17c09fd49bc2880b805d5323ec7ff4ff3
- Hermano 4bit: https://huggingface.co/AutomatosX/AX-Clef-Flash-9B-MLX-AXQ-4bit
- Hermano 6bit: https://huggingface.co/AutomatosX/AX-Clef-Flash-9B-MLX-AXQ-6bit
- Colecciones de AutomatosX: https://huggingface.co/AutomatosX/collections
- Índice completo del catálogo MLX: https://huggingface.co/collections/AutomatosX/automatosx-mlx-model-catalog
