# intel-ai/Wan2.2-I2V-A14B-Diffusers-NVFP4-E5M3-AutoRound

## Resumen

Wan2.2-I2V-A14B-Diffusers-NVFP4-E5M3-AutoRound es un checkpoint cuantizado del modelo de generación de vídeo a partir de imagen Wan2.2-I2V-A14B de Wan-AI, publicado por el equipo de Intel AI. Se trata de la versión en precisión FP4 (esquema NVFP4_E5M3) del modelo base, obtenida mediante la herramienta AutoRound en modo round-to-nearest (RTN) sin calibración, y orientada a la inferencia eficiente en hardware Blackwell de NVIDIA mediante vLLM-Omni.

El modelo base es un sistema de difusión con dos expertos transformer (uno de alto ruido y otro de bajo ruido) que generan vídeo a partir de una imagen de entrada, con soporte de resoluciones 480P y 720P. Esta variante cuantiza ambos transformers (800 módulos lineales en total) manteniendo sin cuantizar el text encoder y el VAE, y preservando byte a byte las proyecciones de salida (`proj_out`) del checkpoint original.

La relevancia de esta ficha radica en que demuestra una ruta práctica para desplegar generación de vídeo de alta calidad con pesos de 4 bits en GPUs B200, con una degradación media reportada de aproximadamente 0,99 puntos porcentuales frente a BF16 en el subconjunto de 355 pares de VBench I2V. Es un artefacto técnico de cuantización más que un modelo nuevo, y su uso requiere un runtime específico (plugin de vLLM-Omni) por su formato de escalas de bloque E5M3.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Difusión con dos expertos transformer (alto ruido y bajo ruido), pipeline WanImageToVideoPipeline |
| Parámetros totales | no disponible (modelo base etiquetado como A14B; recuento exacto no indicado) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusión, no de lenguaje) |
| Tipos de cuantización | NVFP4_E5M3 (FP4 E2M1 con escalas de bloque E5M3 sin signo), grupo 16/16, activaciones 4 bits dinámicas con QDQ |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (export AutoRound, identificador `nvfp4_v2`) |
| Tarea | Generación de vídeo a partir de imagen (image-to-video) |
| Componentes cuantizados | `transformer` y `transformer_2` (400 módulos lineales por transformer, 800 en total) |
| Componentes sin cuantizar | Text encoder, VAE y `proj_out` de ambos transformers |
| Tamaño del repositorio | 29,6 GB |
| Hardware validado | NVIDIA B200 |
| Resoluciones del modelo base | 480P y 720P (evaluación cuantitativa solo a 832 × 480) |

## Arquitectura y entrenamiento

El modelo base Wan2.2-I2V-A14B emplea una arquitectura de difusión con dos expertos transformer especializados por nivel de ruido: un experto de alto ruido y otro de bajo ruido, que se combinan durante el proceso de muestreo. Esta variante cuantizada no introduce cambios arquitectónicos; su aportación es la conversión de los pesos de ambos transformers a FP4 E2M1 con escalas de bloque E5M3 sin signo, manteniendo un tamaño de grupo de 16 tanto en pesos como en activaciones.

La cuantización se realizó con AutoRound en modo model-free round-to-nearest, sin dataset de calibración, sin pasadas forward de calibración y sin iteraciones de ajuste. Las proyecciones de salida (`proj_out.weight` y `proj_out.bias`) de ambos expertos se restauraron byte a byte desde el checkpoint original en formato FP32, y se excluyeron explícitamente de la cuantización con `bits=16` y `act_bits=16`. El resto de tensores exportados fue verificado por hash como inalterado. No se dispone de información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de vídeo a partir de una imagen de entrada, con prompts textuales de descripción de escena y prompt negativo.
- Control de parámetros de muestreo: número de frames (por ejemplo, 81), fps (16), pasos de inferencia (40), guidance scale y guidance scale high (3,5), boundary ratio (0,9), flow shift (3,0) y semilla.
- Soporte de resoluciones 480P y 720P en el modelo base; la evaluación cuantitativa reportada valida únicamente 832 × 480.
- Generación con relación de aspecto derivada de la imagen de entrada (max_area 480×832 con redondeo a múltiplo de 16; el ejemplo produce 544 × 720).
- Soporte de prompt negativo para mitigar artefactos visuales (texto, marcas de agua, deformaciones, etc.).
- Idiomas de prompt: inglés y chino.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo thinking; es un modelo de generación de vídeo, no un LLM.

## Casos de uso

- Prototipado de vídeo publicitario a partir de una imagen de producto: se introduce una foto del producto y un prompt descriptivo para generar un clip corto de 81 frames a 16 fps, útil para pruebas de concepto rápidas antes de producir con el modelo BF16.
- Animación de ilustraciones o fotografía fija para redes sociales: el modelo convierte una imagen estática en un vídeo breve con movimiento coherente, y el prompt negativo permite reducir artefactos como texto superpuesto o deformaciones.
- Evaluación de pipelines de cuantización en producción: sirve como referencia para medir la degradación de calidad frente a BF16 en un subconjunto de VBench I2V (355 pares) antes de adoptar FP4 en un flujo real.
- Investigación en eficiencia de difusión: permite estudiar el comportamiento de pesos FP4 E2M1 con escalas E5M3 en transformers de difusión de vídeo, comparando con MXFP8 y NVFP4 ordinario en las mismas condiciones de muestreo.
- Generación de material de previsualización en estudios de animación: clips de baja resolución (832 × 480) para validar encuadres, iluminación y movimiento antes de renderizar en alta calidad con el modelo base.
- Despliegue en infraestructura Blackwell con vLLM-Omni: integrable en servicios de inferencia que ya usan el plugin `inc_nvfp4_e5m3`, reduciendo el peso en memoria frente a BF16 en GPUs B200.
- Docencia y demostraciones técnicas: ejemplo reproducible de cuantización AutoRound RTN sin calibración aplicada a un modelo de difusión multimodal.

## Benchmarks y rendimiento

La model card reporta una evaluación sobre un subconjunto de 355 pares de VBench I2V, comparando frente a BF16. Los datos disponibles son los siguientes:

| Métrica | Resultado reportado |
|---|---|
| Diferencia media absoluta frente a BF16 (5 métricas) | 0,9948 puntos porcentuales |
| Puntuación total oficial de VBench | no reportada (la media es descriptiva, no una puntuación oficial) |
| Resolución evaluada | 832 × 480 |
| Hardware de evaluación | NVIDIA B200 |

No se han publicado resultados desagregados por métrica (por ejemplo, MMLU, HumanEval o GSM8K no aplican a este modelo) ni comparaciones numéricas con MXFP8 o NVFP4 ordinario en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 29,6 GB, lo que da una referencia del peso en disco de los pesos cuantizados.
- GPU validada: NVIDIA B200 (requerida para el esquema NVFP4_E5M3 con FP4 Marlin weight GEMM y QDQ de activaciones E5M3).
- Compatibilidad con GPUs consumer: no documentada; el esquema depende de instrucciones FP4 de Blackwell y del plugin de vLLM-Omni, por lo que no se garantiza su funcionamiento en RTX 4090 u otras arquitecturas.
- Opciones de despliegue: vLLM-Omni en el commit 7465c0f52, con el plugin instalado desde el commit 8221432d6c328fdb39264bf059a02700bb753059 de intel/neural-compressor (subdirectorio `benchmark/vllm-qdq-plugin`). El punto de entrada `inc_nvfp4_e5m3` se descubre automáticamente.
- Variables de entorno relevantes: `DIFFUSION_ATTENTION_BACKEND=TRTLLM_ATTN`, `VLLM_QDQ=0` (desactiva simulación no relacionada, no el QDQ requerido por E5M3), `VLLM_PLUGINS=inc_nvfp4_e5m3`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-I2V-A14B-Diffusers (BF16) | no disponible (A14B) | 480P y 720P | BF16 | Apache-2.0 | Hugging Face |
| Wan2.2-I2V-A14B-Diffusers-NVFP4-E5M3-AutoRound (este) | no disponible (A14B) | 480P y 720P (evaluado a 832 × 480) | NVFP4_E5M3 | Apache-2.0 | Hugging Face |
| Variantes MXFP8 y NVFP4 ordinario del mismo base | no disponible | no disponible | MXFP8 / NVFP4 | Apache-2.0 (presumible) | Referenciadas en la model card |

No se dispone de datos numéricos de rendimiento de las variantes MXFP8 y NVFP4 ordinario en la información proporcionada, por lo que la comparación cuantitativa queda limitada a la diferencia media de 0,9948 puntos porcentuales frente a BF16 reportada para este checkpoint.

## Limitaciones y advertencias

- La evaluación cuantitativa solo cubre 832 × 480; no se valida el comportamiento a 720P ni en otras relaciones de aspecto.
- La media de 0,9948 puntos porcentuales es descriptiva y agregada; no es una puntuación oficial de VBench y puede ocultar degradaciones mayores en métricas individuales.
- El esquema NVFP4_E5M3 requiere un runtime específico (plugin de vLLM-Omni y FP4 Marlin weight GEMM con QDQ E5M3); no funciona con un GEMM NVFP4 W4A4 nativo ordinario.
- Solo se ha validado en NVIDIA B200; el comportamiento en otras GPUs no está documentado.
- El text encoder y el VAE no están cuantizados, por lo que el ahorro de memoria se limita a los transformers.
- Riesgo de artefactos visuales y alucinación visual inherente a los modelos de difusión: el prompt negativo del ejemplo incluye mitigaciones para texto superpuesto, deformaciones anatómicas y fondos incoherentes.
- Idiomas de prompt limitados a inglés y chino; no se documenta soporte de castellano.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache-2.0, que permite uso comercial, pero conviene revisar las condiciones del modelo base y del plugin de runtime antes de desplegar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/intel-ai/Wan2.2-I2V-A14B-Diffusers-NVFP4-E5M3-AutoRound
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B-Diffusers
- Repositorio vLLM-Omni (commit validado): https://github.com/vllm-project/vllm-omni/tree/7465c0f52bcb46a55f62c1b8613846cda30d0083
- Plugin de cuantización (intel/neural-compressor, commit validado): https://github.com/intel/neural-compressor/tree/8221432d6c328fdb39264bf059a02700bb753059/benchmark/vllm-qdq-plugin
- Imagen de ejemplo usada en la model card: https://huggingface.co/datasets/YiYiXu/testing-images/resolve/main/wan_i2v_input.JPG
