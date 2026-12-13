# litert-community/LFM2.5-VL-1.6B-Extract

## Resumen

LFM2.5-VL-1.6B-Extract es un modelo vision-lenguaje (image-text-to-text) de 1.6 mil millones de parametros desarrollado por Liquid AI, empaquetado por la comunidad litert-community en formato LiteRT-LM para inferencia en dispositivo (on-device). El modelo base esta disenado especificamente para extraccion estructurada de campos en documentos y escenas, devolviendo esquemas JSON limpios solicitados por el usuario. Esta variante empaquetada permite ejecutar el modelo en CPU arm64 (Android, macOS, Linux), en la NPU Hexagon HTP v81 del Qualcomm Snapdragon SM8850 (Galaxy S26 Ultra) y en la TPU Google Tensor G6.

La arquitectura combina un codificador visual SigLIP2-SO400M de 27 capas que procesa imagenes RGB de 512x512 y las proyecta a 256 tokens visuales, con un decodificador de texto LFM2.5 hibrido de 16 capas que alterna convolucion corta y atencion global (hidden=2048, vocabulario de 65.536 tokens). El paquete incluye tres variantes compiladas segun el backend de destino: una portable en int8 para CPU via XNNPACK, una precompilada para NPU Qualcomm y otra para TPU Tensor G6, todas con cache KV de 2.048 tokens.

La relevancia de este lanzamiento radica en su enfoque de despliegue: consigue un 100% de offload de operadores en una sola particion tanto en la NPU Snapdragon SM8850 como en la TPU Tensor G6, lo que permite ejecutar un modelo multimodal de extraccion de datos estructurados directamente en dispositivos moviles sin conexion a la nube. El modelo esta disponible unicamente en ingles y bajo la licencia LFM Open License v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: codificador visual SigLIP2-SO400M (27 capas) + decodificador de texto LFM2.5 hibrido short-conv/global-attention (16 capas) |
| Parametros totales | 1.6 mil millones (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (cache KV `ekv2048`) |
| Tipos de cuantizacion | int8 (decoder `dynamic_wi8_afp32` en CPU, `weight_only_wi8_afp32` en NPU/TPU), fp16 (encoder visual y adaptador), int8 directo en tabla de embeddings |
| Idiomas soportados | Ingles (en) |
| Licencia | LFM Open License v1.0 (lfm1.0, categoria "other") |
| Formato de pesos | `.litertlm` (LiteRT-LM); tres variantes: CPU portable, Qualcomm SM8850 NPU, Google Tensor G6 TPU |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura multimodal de dos torres. La torre visual es un codificador SigLIP2-SO400M de 27 capas que recibe imagenes RGB de 512x512 y genera 256 tokens visuales, procesados mediante operadores LiteRT nativos (0 operadores personalizados o compuestos) y un adaptador MLP en fp16. El decodificador de texto es un LFM2.5 hibrido de 16 capas con dimension oculta de 2048 y vocabulario de 65.536 tokens, que combina capas de convolucion corta con capas de atencion global. La tabla de embeddings es int8 directa (sin operacion DEQUANTIZE).

El empaquetado LiteRT-LM incluye tres compilaciones especificas por backend. La version CPU usa un decodificador int8 dinamico con pesos externalizados via mmap y prefill con formas `1024, 256, 64, 16, 4, 1`. La version Qualcomm SM8850 emplea cache dividida (`prefill_128` + `decode`) con `weight_sharing=true` y `vtcm_size=4`, logrando un 100% de offload en una sola particion HTP v81. La version Google Tensor G6 usa truncamiento `half` en el decodificador y `bfloat16` en el encoder visual, tambien con 100% de offload TPU. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Extraccion estructurada de campos de documentos e imagenes de escenas, devolviendo JSON con el esquema solicitado por el usuario.
- Comprension de imagenes (image-text-to-text) mediante el codificador SigLIP2-SO400M.
- Generacion de texto condicionada por imagen con contexto de 2.048 tokens.
- Salida en formato JSON limpio y ajustado al esquema indicado en el prompt.
- Ejecucion en dispositivo sin conexion en CPU arm64, NPU Qualcomm Hexagon y TPU Google Tensor.
- Soporte de conversaciones mediante la API `create_conversation` de LiteRT-LM.
- Capacidad multilingue limitada al ingles.
- No se documenta soporte de tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Extraccion de campos de facturas y recibos en movil: el modelo recibe la imagen y devuelve un JSON con los campos solicitados (importe, fecha, proveedor), ejecutandose en la NPU del dispositivo sin enviar datos a la nube.
- Digitalizacion de tarjetas de visita: a partir de una foto, extrae nombre, cargo, empresa, telefono y correo en un esquema JSON predefinido, aprovechando el encoder visual de 512x512 y la salida estructurada.
- Procesamiento de formularios en kioscos o terminales Android: integrado via `adb` o aplicacion nativa, extrae campos de documentos escaneados en tiempo real con la variante CPU arm64.
- Extraccion de datos de escenas para logistica: identificacion de etiquetas, codigos o texto en paquetes mediante la camara del dispositivo y salida JSON para el sistema de inventario.
- Asistencia documental offline en macOS o Linux: uso del paquete CPU portable en herramientas de escritorio para extraer metadatos de imagenes de documentos sin dependencia de servicios externos.
- Automatizacion de lectura de documentos en el Galaxy S26 Ultra: despliegue en la NPU Snapdragon SM8850 con 100% de offload para minimizar latencia y consumo energetico en extraccion de campos.
- Procesamiento por lotes de imagenes en servidores Linux: uso del backend CPU con prefill de formas multiples para extraer campos de lotes de documentos de forma local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: la variante CPU ocupa 1.65 GB en disco; la Qualcomm SM8850, 1.90 GB; la Google Tensor G6, 2.80 GB. El modelo se ejecuta en memoria del dispositivo, no requiere VRAM de GPU dedicada.
- GPU recomendadas: no aplica; el modelo esta disenado para CPU arm64, NPU Qualcomm Hexagon HTP v81 y TPU Google Tensor G6.
- Compatibilidad con GPU de consumo: no aplica; no se documenta soporte CUDA ni ejecucion en RTX 4090, A100 o H100.
- Opciones de despliegue: CLI `litert_lm_advanced_main`, API Python `litert-lm`, integracion en aplicaciones Android via `adb` o app nativa, con flags `--backend=cpu|npu` y `--vision_backend=cpu|npu`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato/Despliegue |
|---|---|---|---|---|---|
| LFM2.5-VL-1.6B-Extract (LiteRT-LM) | 1.6 B | 2.048 tokens | Ingles | LFM Open License v1.0 | `.litertlm` (CPU, NPU Qualcomm, TPU Tensor) |
| LiquidAI/LFM2.5-VL-1.6B-Extract (original) | 1.6 B | no disponible | Ingles | LFM Open License v1.0 | Pesos originales (no especificado) |
| Alternativas de extraccion documental on-device | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo soporta ingles; no se documenta soporte de otros idiomas.
- La ventana de contexto esta limitada a 2.048 tokens, lo que restringe la cantidad de texto e imagen procesables por interaccion.
- Al ser un modelo de extraccion estructurada, puede generar JSON malformado o campos incorrectos ante imagenes de baja calidad o esquemas ambiguos.
- Riesgo de alucinacion en la extraccion de campos no presentes en la imagen.
- La licencia LFM Open License v1.0 impone condiciones especificas para uso comercial; es necesario revisar el archivo LICENSE antes de desplegar en produccion.
- Las variantes NPU y TPU estan compiladas para hardware concreto (Snapdragon SM8850 y Tensor G6); no son portables a otros SoC sin recompilacion.
- No se documentan capacidades de tool calling, agentes ni modo thinking.
- El rendimiento y la latencia dependen del backend y del dispositivo; no se publican metricas en la informacion disponible.

## Enlaces

- Hugging Face (este paquete): https://huggingface.co/litert-community/LFM2.5-VL-1.6B-Extract
- Modelo base original: https://huggingface.co/LiquidAI/LFM2.5-VL-1.6B-Extract
- Licencia LFM Open License v1.0: incluida en el repositorio como archivo `LICENSE`
- Manifest LiteRT-LM: `litertlm_manifest.json` (esquema 0.1.3) en el repositorio
