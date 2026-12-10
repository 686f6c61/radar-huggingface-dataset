# litert-community/LFM2.5-2.6B-Base

## Resumen

LFM2.5-2.6B-Base for LiteRT-LM es un paquete de despliegue del modelo base LiquidAI/LFM2.5-2.6B-Base, empaquetado en formato `.litertlm` por la comunidad `litert-community` para ejecucion en dispositivo (on-device) sobre CPU y aceleradores NPU. El modelo subyacente es un checkpoint base preentrenado de 2,70B parametros desarrollado por LiquidAI, sin ajuste de instrucciones, orientado a continuacion de texto en 16 idiomas.

La relevancia de este paquete no esta en el modelo en si, sino en la infraestructura: ofrece tres variantes precompiladas que cubren CPU portable (XNNPACK en Android arm64, Linux y macOS), NPU Qualcomm Snapdragon SM8850 (Hexagon HTP v81) y TPU Google Tensor G6, con offload del 100% en las dos variantes de acelerador. Esto permite ejecutar un modelo de 2,70B parametros en hardware movil de gama alta sin conexion a la nube.

La arquitectura es un hibrido de convoluciones cortas con compuerta (22 capas de ancho 3) y atencion global con grouped-query (8 capas), con un contexto de 2.048 tokens. Es un modelo base, no un asistente conversacional: para continuacion de texto crudo hay que invocar el CLI con `--use_session=true --async=false` para evitar el envoltorio de plantilla de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `lfm2` hibrida: 30 capas (22 convoluciones cortas con compuerta de ancho 3 + 8 capas de atencion global con grouped-query) |
| Parametros totales | 2,70B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | int8 por canal (`dynamic_wi8_afp32` / `weight_only_wi8_afp32`) con rescales fp16 potencia de dos; variante Tensor G6 con truncacion `half` |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi (16 idiomas) |
| Licencia | `lfm1.0` (etiquetada como `other`) |
| Formato de pesos | `.litertlm` (TFLite empaquetado); pesos int8 externalizados con `mmap` |
| Tamano de hidden | 2.048 |
| Tamano intermedio | 10.752 |
| Vocabulario | 128.000 tokens |
| Tokens especiales | EOS `124900`, BOS `124894` |
| Variantes | CPU (2,80 GB), Qualcomm SM8850 (3,05 GB), Google Tensor G6 (5,38 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido `lfm2` de 30 capas que combina 22 capas de convolucion corta con compuerta (kernel de ancho 3) y 8 capas de atencion global con grouped-query. Esta mezcla reduce el coste computacional frente a un transformer de atencion completa, lo que lo hace viable en hardware movil. La dimension oculta es 2.048, la intermedia 10.752 y el vocabulario de 128.000 tokens.

El paquete LiteRT-LM no reentrena el modelo: exporta los pesos a formato TFLite con cuantizacion int8 por canal (`weight_only_wi8_afp32`) y rescales fp16 exactos en potencias de dos (`lm_head * 8`, MLP `w1`/`w3 * 4`). Para las variantes NPU se usan `PlainRMSNorm`, guardas de tokens validos derivadas de mascara en el prefill de convolucion corta y convoluciones de decodificacion con `tfl.sum(..., keepdim=True)` de taps apilados. Los autores indican paridad numerica verificada contra las salidas de referencia en PyTorch y CPU. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion y continuacion de texto en 16 idiomas (arabe, chino, ingles, frances, aleman, hindi, indonesio, italiano, japones, coreano, polaco, portugues, ruso, espanol, tailandes y vietnamita).
- Modelo base: optimizado para continuacion de texto crudo, no para dialogo con formato de chat.
- Inferencia on-device con offload total a NPU Qualcomm Hexagon HTP v81 y TPU Google Tensor G6.
- Ejecucion portable en CPU con XNNPACK en Android arm64, Linux y macOS.
- Cache de KV y de convolucion de 2.048 tokens con buckets de prefill de 1024, 256, 64, 16, 4 y 1.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Autocompletado de texto en aplicaciones Android: el modelo puede continuar prompts de texto en el dispositivo usando la variante CPU int8 (2,80 GB), sin enviar datos a la nube.
- Asistentes de escritura offline en movil: integrado via SDK Kotlin/C++ de LiteRT-LM con `Backend.NPU`, permite generar sugerencias de redaccion en tiempo real en dispositivos con Snapdragon SM8850 o Tensor G6.
- Procesamiento de texto multilingue en el borde: al cubrir 16 idiomas, sirve para tareas de normalizacion, resumen ligero o reescritura en aplicaciones que operan en varios mercados sin conexion.
- Prototipado de pipelines on-device: la carpeta `recipe/` incluye extensiones `litert-torch`, tests unitarios y scripts `build_lfm2_5.py` y `verify_lfm2_5.py` para reproducir la exportacion y validar paridad numerica.
- Investigacion en eficiencia de despliegue: util para estudiar el rendimiento de arquitecturas hibridas convolucion-atencion cuantizadas a int8 en aceleradores moviles.
- Base para fine-tuning posterior: al ser un checkpoint base, puede servir como punto de partida para ajuste en tareas especificas antes de reexportar a `.litertlm`.
- Demos de inferencia local en Linux y macOS: la variante CPU se ejecuta con el paquete Python `litert-lm`, util para validar comportamiento antes de desplegar en dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: la variante CPU ocupa 2,80 GB en disco; la de Qualcomm SM8850, 3,05 GB; la de Google Tensor G6, 5,38 GB. El modelo se ejecuta en memoria unificada del SoC, no en VRAM dedicada.
- Aceleradores soportados: Qualcomm Snapdragon SM8850 (Hexagon HTP v81) con offload del 100% en una sola particion; Google Tensor G6 TPU con offload del 100% y compilacion dividida por subgrafo con `DISPATCH_OP` de 64 bits.
- CPU: Android arm64, Linux y macOS con XNNPACK; se recomienda `--num_cpu_threads=4` en el ejemplo del CLI.
- GPU de escritorio: no se documenta soporte de GPU (CUDA, ROCm) en la informacion disponible.
- Opciones de despliegue: CLI `litert_lm_advanced_main` (build con Bazel `--config=android_arm64`), paquete Python `litert-lm`, SDK Kotlin/C++ de LiteRT-LM con `Backend.NPU`, runtime Maven `com.google.ai.edge.litert:litert-npu-runtime-google-tensor` y entrega via Play for On-Device AI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| LFM2.5-2.6B-Base (LiteRT-LM) | 2,70B | 2.048 | `.litertlm` (CPU, NPU Qualcomm, TPU Google) | `lfm1.0` | Paquete on-device con offload total a acelerador |
| LiquidAI/LFM2.5-2.6B-Base | 2,70B | 2.048 | safetensors (PyTorch) | `lfm1.0` | Checkpoint original; requiere conversion para edge |
| Otros modelos ~2-3B on-device | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Es un modelo base, no un asistente: no responde a instrucciones ni mantiene formato de chat de forma fiable sin ajuste posterior.
- Contexto limitado a 2.048 tokens, insuficiente para tareas de documento largo o conversaciones multi-turno extensas.
- Riesgo de alucinacion y de continuaciones incoherentes propio de un checkpoint base sin alineacion.
- No se documentan mitigaciones de sesgo ni evaluaciones de seguridad en la informacion disponible.
- La licencia `lfm1.0` (etiquetada como `other`) impone condiciones especificas para uso comercial; es necesario revisar el archivo `LICENSE` antes de desplegar en produccion.
- Las variantes NPU estan atadas a hardware concreto (Snapdragon SM8850 y Tensor G6); no son portables a otros SoC sin recompilacion.
- El paquete tiene muy poca adopcion (29 descargas, 1 like) y fue publicado en diciembre de 2026; la madurez del ecosistema es limitada.
- No se documenta soporte de GPU de escritorio, tool calling ni capacidades multimodales.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/LFM2.5-2.6B-Base
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B-Base
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Guia de aceleracion NPU de LiteRT: https://developers.google.com/edge/litert/next/npu
- Play for On-Device AI: https://developers.google.com/edge/litert/next/npu
