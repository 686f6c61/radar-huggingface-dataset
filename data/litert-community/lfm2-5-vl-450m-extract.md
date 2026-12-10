# litert-community/LFM2.5-VL-450M-Extract

## Resumen

LFM2.5-VL-450M-Extract es un modelo vision-lenguaje (image-text-to-text) desarrollado por Liquid AI y empaquetado por la comunidad litert-community para su ejecución en dispositivos. El checkpoint original se ha convertido al formato LiteRT-LM (`.litertlm`), optimizado para inferencia on-device en CPU arm64, NPU Qualcomm Hexagon y TPU Google Tensor. El modelo está especializado en extracción de campos estructurados de documentos e imágenes, devolviendo esquemas JSON directamente.

Con aproximadamente 450 millones de parámetros, el modelo combina un encoder visual SigLIP2 de 12 capas (512x512 RGB, 256 tokens visuales) con un decoder de texto LFM2.5 de 16 capas que emplea una arquitectura híbrida de convolución corta y atención global. El paquete incluye tres variantes precompiladas con cuantización int8 para el decoder, fp16 para el encoder visual y una caché KV de 2.048 tokens.

La relevancia de este lanzamiento radica en su orientación a edge computing: los tres bundles ofrecen un 100% de offload de operadores en NPU/TPU (una sola partición por subgrafo), lo que permite ejecutar tareas de extracción multimodal en dispositivos móviles sin conexión a la nube. Está publicado bajo la licencia LFM Open License v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder LFM2.5 híbrido short-conv / global-attention (16 capas, hidden=1024, vocab=65.536) + encoder visual SigLIP2 (12 capas) |
| Parametros totales | 450M (aproximado, según nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 2.048 tokens (caché KV `ekv2048`) |
| Tipos de cuantizacion | int8 (decoder, embedder), fp16 (encoder visual y adaptador), weight_only_wi8_afp32 en bundles NPU/TPU |
| Idiomas soportados | inglés (en) |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | `.litertlm` (LiteRT-LM); el checkpoint base en safetensors está en LiquidAI/LFM2.5-VL-450M-Extract |

## Arquitectura y entrenamiento

El modelo se compone de dos bloques principales. El encoder visual es SigLIP2 de 12 capas que procesa imágenes RGB de 512x512 y las proyecta a 256 tokens visuales mediante un adaptador MLP en fp16. El decoder de texto es un LFM2.5 de 16 capas con dimensionalidad oculta de 1024 y vocabulario de 65.536 tokens, que alterna convoluciones cortas con atención global (arquitectura híbrida). La tabla de embeddings se almacena directamente en int8 sin operación `DEQUANTIZE`.

Los bundles publicados aplican cuantización post-entrenamiento: `dynamic_wi8_afp32` para CPU (con pesos externalizados en mmap), `weight_only_wi8_afp32` con caché dividida para NPU Qualcomm SM8850 y para TPU Google Tensor G6 (con truncación a half y bfloat16 respectivamente). El modelo está ajustado específicamente para extracción de campos estructurados en documentos y escenas. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Extracción de campos estructurados de documentos e imágenes, devolviendo JSON limpio según el esquema solicitado por el usuario.
- Comprensión de imagen y texto combinados (image-text-to-text).
- Generación de texto descriptivo a partir de imágenes (títulos, resúmenes).
- Razonamiento visual básico orientado a extracción de información.
- Soporte de conversaciones multi-turno con contexto de hasta 2.048 tokens.
- Ejecución on-device en CPU arm64 (Android, macOS, Linux), NPU Qualcomm Hexagon HTP v81 y TPU Google Tensor G6.
- Capacidades multilingües limitadas al inglés.
- No se ha documentado soporte de tool calling, function calling ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Digitalización de facturas y recibos: el modelo recibe la imagen de un documento y devuelve un JSON con campos como fecha, importe, emisor y concepto, gracias a su ajuste específico para extracción de esquemas.
- Procesamiento de tarjetas de visita en apps móviles: con el bundle de CPU arm64 se puede integrar en una aplicación Android que extraiga nombre, cargo, empresa y teléfono sin enviar datos a la nube.
- Extracción de metadatos de documentos escaneados en macOS o Linux: el bundle int8 portátil permite procesar lotes de imágenes localmente con un consumo de almacenamiento de 479,8 MB.
- Lectura de etiquetas y paneles en escenas: el encoder SigLIP2 procesa imágenes de 512x512 para extraer texto visible y campos relevantes en aplicaciones de inspección.
- Asistencia en dispositivos de gama alta con NPU: el bundle para Qualcomm SM8850 (Galaxy S26 Ultra) permite ejecutar la extracción en la NPU con un 100% de offload de operadores, reduciendo latencia y consumo energético.
- Procesamiento en TPU Google Tensor G6: integración en aplicaciones Android que aprovechen la TPU del dispositivo para extracción de campos en tiempo real.
- Automatización de formularios en entornos sin conectividad: al ejecutarse completamente on-device, es adecuado para escenarios de campo o industriales donde no hay acceso a internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/almacenamiento: el bundle CPU ocupa 479,8 MB; el de Qualcomm SM8850, 565,5 MB; el de Google Tensor G6, 825,3 MB.
- CPU: arm64 en Android, macOS y Linux con XNNPACK; se recomienda `--num_cpu_threads=4` según los ejemplos de la model card.
- NPU: Qualcomm Snapdragon SM8850 Hexagon HTP v81 (Galaxy S26 Ultra) con offload del 100% en una sola partición.
- TPU: Google Tensor G6 (`SocModel.TENSOR_G6`) con offload del 100% en una sola partición.
- No se especifican requisitos de GPU de escritorio (A100, H100, RTX 4090); el modelo está orientado a edge.
- Opciones de despliegue: CLI `litert_lm_advanced_main`, librería Python `litert-lm`, integración en aplicaciones Android mediante LiteRT-LM.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| LFM2.5-VL-450M-Extract (este) | 450M | 2.048 | LFM Open License v1.0 | Extracción de campos on-device |
| LiquidAI/LFM2.5-VL-450M-Extract (base) | 450M | 2.048 | LFM Open License v1.0 | Checkpoint original sin empaquetar |
| no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no se ha entrenado ni validado para castellano u otros idiomas.
- La ventana de contexto está limitada a 2.048 tokens, lo que restringe conversaciones largas o documentos con mucho texto.
- Al ser un modelo de 450M parámetros, su capacidad de razonamiento general y generación abierta es limitada; está especializado en extracción estructurada.
- Riesgo de alucinación en campos extraídos cuando la imagen es de baja calidad o el esquema solicitado no se corresponde con el contenido.
- La licencia LFM Open License v1.0 puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE antes de desplegar en producción.
- Los bundles están precompilados para hardware específico (SM8850, Tensor G6); en otros dispositivos solo está disponible la ruta CPU.
- No se documentan mecanismos de tool calling ni de razonamiento multi-paso, por lo que no es adecuado para pipelines de agentes complejos.
- El modelo base es un checkpoint cuantizado; puede haber pérdida de precisión respecto al original en fp16/bf16.

## Enlaces

- Hugging Face (este paquete): https://huggingface.co/litert-community/LFM2.5-VL-450M-Extract
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-450M-Extract
- Repositorio de recetas de exportación y compilación: carpeta `recipe/` dentro del repositorio de Hugging Face
- Licencia: archivo `LICENSE` en el repositorio (LFM Open License v1.0)
