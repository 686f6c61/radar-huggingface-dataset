# litert-community/LFM2.5-VL-1.6B-Extract

## Resumen

LFM2.5-VL-1.6B-Extract es un modelo vision-lenguaje de 1.600 millones de parametros desarrollado originalmente por Liquid AI y empaquetado por la comunidad litert-community en formato LiteRT-LM para ejecucion on-device. Resuelve el problema de la extraccion estructurada de informacion a partir de imagenes de documentos y escenas, devolviendo directamente esquemas JSON definidos por el usuario en lugar de texto libre. Su relevancia actual radica en que permite ejecutar un modelo multimodal completo en moviles y dispositivos de borde sin conexion a la nube.

El paquete incluye tres variantes compiladas: una portable para CPU arm64 (Android, macOS, Linux) mediante XNNPACK, otra optimizada para la NPU Hexagon HTP v81 del Qualcomm Snapdragon SM8850 (Galaxy S26 Ultra) y una tercera para la TPU del Google Tensor G6 (familia Pixel 11). El decodificador de texto es un hibrido de convolucion corta y atencion global de 16 capas con ventana de contexto de 2.048 tokens y vocabulario de 65.536 entradas.

La arquitectura combina una torre de vision SigLIP2-SO400M de 27 capas que convierte imagenes de 512x512 RGB en 256 tokens visuales con un adaptador MLP en fp16, acoplada al decodificador LFM2.5. El modelo esta afinado especificamente para extraccion de campos estructurados, lo que lo diferencia de asistentes multimodales genericos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (convolucion corta + atencion global) con torre de vision SigLIP2-SO400M |
| Parametros totales | 1.600 millones (1.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (KV cache `ekv2048`) |
| Tipos de cuantizacion | int8 (decoder `dynamic_wi8_afp32` en CPU, `weight_only_wi8_afp32` en NPU/TPU), fp16 (vision encoder y adaptador), int8 directo en tabla de embeddings |
| Idiomas soportados | ingles (en) |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | `.litertlm` (LiteRT-LM), manifiesto JSON schema 0.1.3 |
| Capas del decodificador | 16 |
| Dimension oculta | 2.048 |
| Vocabulario | 65.536 |
| Capas torre de vision | 27 (SigLIP2-SO400M) |
| Resolucion de entrada visual | 512x512 RGB, 256 tokens visuales |
| Offload NPU | 100,0% en un solo particionado (Qualcomm SM8850 HTP v81 y Google Tensor G6 TPU) |

## Arquitectura y entrenamiento

El decodificador LFM2.5 emplea una arquitectura hibrida que alterna capas de convolucion corta con capas de atencion global, una eleccion de diseno orientada a reducir el coste computacional y de memoria en inferencia sobre hardware de borde. Consta de 16 capas con dimension oculta de 2.048 y un vocabulario de 65.536 tokens, y utiliza una cache KV de 2.048 tokens. La tabla de embeddings se almacena directamente en int8 sin operacion de desquantizacion en tiempo de ejecucion, lo que reduce el peso del modelo en memoria.

La torre de vision es un encoder SigLIP2-SO400M de 27 capas que procesa imagenes de 512x512 píxeles RGB y las proyecta a 256 tokens visuales, seguido de un adaptador MLP en fp16. El paquete LiteRT-LM utiliza exclusivamente operadores builtin de LiteRT (0 operadores personalizados o compuestos) en la torre de vision, lo que facilita la portabilidad entre backends. En las variantes para NPU y TPU se aplica compilacion ahead-of-time (AOT) con offload completo del 100,0% de operadores en una unica particion, incluyendo los subgrafos `prefill_128`, `decode` y `vision_encoder`. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Extraccion de campos estructurados de documentos e imagenes de escenas, devolviendo JSON limpio ajustado a un esquema definido por el usuario.
- Comprension de imagen y texto conjunta (image-text-to-text) con entrada de imagenes de 512x512 RGB.
- Generacion de texto condicionada por instrucciones y esquema de salida.
- Ejecucion on-device en CPU arm64 (Android, macOS, Linux), NPU Qualcomm Hexagon HTP v81 y TPU Google Tensor G6.
- Inferencia offline sin dependencia de servicios en la nube.
- Soporte de conversaciones multi-turno mediante el objeto `conversation` de la libreria `litert-lm`.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Digitalizacion de facturas y recibos en aplicaciones moviles: el modelo recibe la imagen del documento y devuelve un JSON con campos como `title` y `summary` u otros definidos por el esquema, ejecutandose en la NPU del dispositivo sin enviar datos a la nube.
- Extraccion de datos de tarjetas de visita o etiquetas de producto en apps Android: la variante CPU arm64 permite procesar la imagen localmente con XNNPACK y devolver los campos estructurados en una sola llamada.
- Procesamiento de formularios en kioscos o terminales de borde: la variante Qualcomm SM8850 con offload del 100,0% en HTP v81 ofrece latencia reducida para flujos de captura y extraccion en tiempo real.
- Asistencia a la accesibilidad en dispositivos Pixel 11: la variante Tensor G6 TPU permite describir y extraer informacion de imagenes capturadas por la camara de forma local.
- Pipelines de escaneo documental en macOS o Linux: la variante CPU portable permite integrar el modelo en herramientas de escritorio para extraer metadatos de capturas o PDFs renderizados a imagen.
- Clasificacion y estructuracion de imagenes de escenas para inventario o catalogacion: el modelo devuelve un esquema JSON con los campos solicitados, adecuado para alimentar bases de datos sin postprocesado de texto libre.
- Procesamiento por lotes en servidores de borde con CPU: el bundle int8 de 1,65 GB permite desplegar extraccion estructurada en entornos sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el bundle CPU ocupa 1,65 GB en disco; el de Qualcomm SM8850, 1,90 GB; el de Google Tensor G6, 2,80 GB. El consumo en memoria en ejecucion no esta detallado en la informacion disponible.
- GPU recomendadas: no aplica; el paquete esta orientado a CPU arm64, NPU Qualcomm Hexagon HTP v81 y TPU Google Tensor G6. No se documenta soporte de GPU dedicadas.
- Compatibilidad con GPU de consumo: no disponible; el modelo esta disenado para aceleradores integrados en moviles y CPU de escritorio.
- Dispositivos objetivo: Android arm64 (Pixel, Galaxy S26 Ultra, Galaxy S26 Exynos 2600), macOS, Linux, Galaxy S26 Ultra (Snapdragon SM8850) y familia Pixel 11 (Tensor G6).
- Opciones de despliegue: CLI `litert_lm_advanced_main` (backend CPU, NPU o TPU), libreria Python `litert-lm` con `litert_lm.Engine`, y despliegue via `adb` en Android. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Numero de hilos CPU configurable mediante `--num_cpu_threads` (ejemplo con 4 hilos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| LFM2.5-VL-1.6B-Extract (este) | 1,6B | 2.048 tokens | Imagen + texto | LFM Open License v1.0 | LiteRT-LM (CPU, NPU, TPU) |
| LiquidAI/LFM2.5-VL-1.6B-Extract | 1,6B | 2.048 tokens | Imagen + texto | LFM Open License v1.0 | Checkpoint original (no cuantizado a LiteRT) |
| Alternativas de vision-lenguaje de ~1-2B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa disponible es con el checkpoint original de Liquid AI, del que este paquete es una cuantizacion y compilacion para LiteRT-LM. No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: solo se declara soporte de ingles (`en`); el rendimiento en castellano u otros idiomas no esta documentado.
- Contexto limitado a 2.048 tokens, lo que restringe conversaciones largas y documentos con muchas paginas.
- Modelo especializado en extraccion estructurada; no esta disenado como asistente generico ni se documentan capacidades de razonamiento, codigo o matematicas.
- Riesgo de alucinacion en la extraccion de campos: al devolver JSON directamente, puede inventar valores para campos ausentes en la imagen si el esquema no se valida.
- Licencia LFM Open License v1.0: es necesario revisar el fichero LICENSE para conocer las restricciones de uso comercial, ya que no es una licencia permisiva estandar.
- El paquete esta atado a backends concretos (XNNPACK, Hexagon HTP v81, Tensor G6 TPU); la variante NPU solo funciona en Snapdragon SM8850 y la TPU solo en Tensor G6.
- No se documentan sesgos conocidos en la informacion proporcionada.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.
- La fecha de creacion indicada (2026-12-07) debe verificarse antes de asumir disponibilidad estable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/LFM2.5-VL-1.6B-Extract
- Modelo base original: https://huggingface.co/LiquidAI/LFM2.5-VL-1.6B-Extract
- Licencia (fichero en el repo): https://huggingface.co/litert-community/LFM2.5-VL-1.6B-Extract/blob/main/LICENSE
- Manifiesto LiteRT-LM: https://huggingface.co/litert-community/LFM2.5-VL-1.6B-Extract/blob/main/litertlm_manifest.json
