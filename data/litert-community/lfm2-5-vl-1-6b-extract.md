# litert-community/LFM2.5-VL-1.6B-Extract

## Resumen

LFM2.5-VL-1.6B-Extract es un modelo multimodal (imagen-texto-a-texto) desarrollado por Liquid AI y empaquetado por la comunidad litert-community para su ejecución en dispositivos de borde mediante LiteRT-LM. El modelo original está especializado en la extracción de campos estructurados de documentos e imágenes, devolviendo esquemas JSON definidos por el usuario de forma directa. La versión aquí descrita es una conversión cuantizada a formato `.litertlm` (TFLite) orientada a CPU arm64, NPU Qualcomm Hexagon y TPU Google Tensor.

El paquete combina un codificador visual SigLIP2-SO400M de 27 capas (512x512 RGB, 256 tokens visuales) con un decodificador de texto LFM2.5 híbrido de 16 capas que alterna convoluciones cortas y atención global, con dimensión oculta 2048 y vocabulario de 65.536 tokens. El modelo cuenta con 1.600 millones de parámetros y una caché KV de 2048 tokens. Su relevancia actual radica en que demuestra la viabilidad de ejecutar un modelo visión-lenguaje completo en hardware móvil con offload del 100% de operadores a NPU/TPU.

La licencia es LFM Open License v1.0 (etiquetada como "other"), lo que condiciona el uso comercial. El modelo soporta únicamente inglés y está pensado para escenarios de extracción estructurada en el dispositivo, sin necesidad de conexión a la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2.5 híbrida short-conv / global-attention (decodificador de texto) + SigLIP2-SO400M (codificador visual) |
| Parametros totales | 1.600 millones (1.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (caché KV `ekv2048`) |
| Tipos de cuantizacion | int8 (dynamic_wi8_afp32 para CPU; weight_only_wi8_afp32 para NPU/TPU), fp16 (encoder visual y adaptador), int8 directo en tabla de embeddings |
| Idiomas soportados | inglés (en) |
| Licencia | LFM Open License v1.0 (license_name: lfm1.0, etiquetada como "other") |
| Formato de pesos | `.litertlm` (TFLite/LiteRT-LM), con pesos externalizados mmap en la variante CPU |

## Arquitectura y entrenamiento

El decodificador de texto emplea una arquitectura híbrida LFM2.5 que combina convoluciones cortas con atención global en 16 capas, con dimensión oculta de 2048 y vocabulario de 65.536 tokens. El codificador visual es un SigLIP2-SO400M de 27 capas que procesa imágenes de 512x512 RGB y las proyecta a 256 tokens visuales mediante un adaptador MLP en fp16. Esta combinación permite manejar entradas multimodales con un coste computacional contenido, adecuado para hardware de borde.

El modelo está ajustado específicamente para la extracción de campos estructurados de documentos y escenas, devolviendo esquemas JSON limpios solicitados por el usuario. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable del empaquetado LiteRT-LM es el offload del 100% de operadores a NPU/TPU en una sola partición (`1 DISPATCH_OP` por subgrafo) tanto en Qualcomm SM8850 Hexagon HTP v81 como en Google Tensor G6 TPU, con pesos externalizados vía mmap en la variante CPU para reducir el consumo de memoria.

## Capacidades

- Extracción de campos estructurados de documentos e imágenes, devolviendo JSON conforme a un esquema definido por el usuario.
- Comprensión de imagen y texto combinados (image-text-to-text) con codificador visual SigLIP2.
- Generación de texto condicionada a la imagen de entrada.
- Procesamiento en dispositivo (on-device) en CPU arm64, NPU Qualcomm y TPU Google Tensor.
- Soporte de conversaciones con interfaz de mensajes multimodales (imagen + texto) vía API Python `litert_lm`.
- Capacidad de razonamiento limitada al dominio de extracción estructurada; no se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.
- Soporte multilingüe limitado al inglés.
- No se documentan modos de pensamiento (thinking), audio ni otras capacidades especiales.

## Casos de uso

- Digitalización de facturas y recibos en el dispositivo: el modelo recibe la imagen y devuelve un JSON con los campos solicitados (importe, fecha, emisor), evitando enviar documentos sensibles a la nube gracias a su ejecución local en CPU arm64 o NPU.
- Extracción de datos de tarjetas de visita en aplicaciones Android: con el bundle int8 para CPU o el de Qualcomm SM8850, la app puede procesar la imagen y obtener nombre, teléfono y correo en un esquema JSON directamente en el teléfono.
- Procesamiento de formularios escaneados en macOS o Linux: mediante el CLI `litert_lm_advanced_main` con backend CPU, se pueden extraer campos estructurados de lotes de imágenes sin infraestructura GPU.
- Lectura de paneles e indicadores en escenas: el modelo está ajustado para extracción de campos de escena, útil en aplicaciones de inspección visual donde se requiere devolver valores concretos en JSON.
- Asistencia en logística móvil: captura de albaranes o etiquetas de envío en dispositivos de almacén con NPU Qualcomm, obteniendo los campos estructurados sin conexión.
- Prototipado de pipelines de extracción de documentos en entornos de borde: el paquete incluye scripts de exportación, cuantización y compilación AOT en `recipe/`, lo que permite adaptar el flujo a otros esquemas de extracción.
- Integración en apps Android mediante la API Python `litert_lm`, usando conversaciones multimodales para enviar imagen y prompt de esquema en una sola llamada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el bundle CPU int8 ocupa 1,65 GB en disco; el de Qualcomm SM8850, 1,90 GB; el de Google Tensor G6, 2,80 GB. La variante CPU usa pesos externalizados vía mmap, lo que reduce la presión sobre memoria.
- GPU recomendadas: no aplica; el empaquetado está orientado a CPU arm64, NPU Qualcomm Hexagon HTP v81 y TPU Google Tensor G6, no a GPU.
- Cabe en hardware de consumo: sí, en dispositivos móviles con Snapdragon SM8850 (Galaxy S26 Ultra) o Google Tensor G6, así como en CPU arm64 de Android, macOS y Linux.
- Opciones de despliegue: LiteRT-LM (`litert_lm` Python, CLI `litert_lm_advanced_main`, integración Android vía `adb`), con backends `cpu`, `npu` y `vision_backend` correspondientes. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Despliegue |
|---|---|---|---|---|---|
| LFM2.5-VL-1.6B-Extract (este) | 1.6B | 2.048 tokens | Imagen + texto | LFM Open License v1.0 | LiteRT-LM (CPU/NPU/TPU) |
| LiquidAI/LFM2.5-VL-1.6B-Extract (original) | 1.6B | no disponible | Imagen + texto | LFM Open License v1.0 | Checkpoint original (no LiteRT) |
| Alternativas de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no se documenta soporte para castellano ni otros idiomas.
- La ventana de contexto está limitada a 2.048 tokens (caché KV `ekv2048`), lo que restringe la longitud de prompts e imágenes procesables por conversación.
- Riesgo de alucinación en la extracción de campos: al devolver JSON estructurado, puede generar valores plausibles pero incorrectos si la imagen es ambigua o de baja calidad; se recomienda validación posterior.
- La licencia LFM Open License v1.0 (etiquetada como "other") impone condiciones para uso comercial; es necesario revisar el archivo `LICENSE` antes de desplegar en producción.
- El empaquetado está atado a backends concretos (CPU arm64, Qualcomm SM8850, Google Tensor G6); no es portable a GPU ni a otros aceleradores sin recompilación.
- El modelo está ajustado específicamente para extracción estructurada; su rendimiento en tareas generales de visión-lenguaje, razonamiento o código no está documentado.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- La fecha de creación del repositorio (2026-12-07) y el bajo número de descargas (40) sugieren un paquete reciente con poca validación comunitaria.

## Enlaces

- Hugging Face (este paquete): https://huggingface.co/litert-community/LFM2.5-VL-1.6B-Extract
- Modelo base original: https://huggingface.co/LiquidAI/LFM2.5-VL-1.6B-Extract
- Licencia (archivo en el repo): LICENSE
- Recetas de exportación y compilación: carpeta `recipe/` del repositorio
