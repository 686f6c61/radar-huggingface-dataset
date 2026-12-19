# litert-community/LFM2.5-1.2B-JP

## Resumen

LFM2.5-1.2B-JP es la variante de chat optimizada para japones del modelo hibrido conv-attention de Liquid AI, con 1.200 millones de parametros y disenado para ejecutarse integramente en dispositivo (on-device). Esta ficha concreta corresponde a la conversion realizada por la comunidad `litert-community` al formato `.litertlm` de LiteRT-LM, el runtime de inferencia en dispositivo de Google (el nuevo nombre de TensorFlow Lite), lo que permite ejecutar el modelo en Android, iOS, macOS y Linux sin conexion a red.

El modelo resuelve el problema de desplegar un asistente conversacional en japones con latencia baja y sin depender de la nube: segun las mediciones publicadas en la model card, alcanza unos 100 tok/s en la CPU de un portatil y 41,3 tok/s de decodificacion en la CPU de un Galaxy S26 con la cuantizacion int8. La relevancia actual radica en que combina una arquitectura hibrida (convoluciones cortas mas atencion) con recetas de cuantizacion int8 e int4 verificadas en hardware real, incluyendo una ventana de contexto maxima de 4096 tokens en la cache KV.

La ficha se apoya en la informacion disponible de la model card y del repositorio de Hugging Face; los datos no publicados se marcan explicitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida conv-attention (familia LFM2.5 de Liquid AI, con capas ShortConv) |
| Parametros totales | 1.200 millones (1.2B) |
| Parametros activos | No disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 4096 tokens maximo (cache KV) |
| Tipos de cuantizacion | int8 dinamico (linears + embedding, convs en float) e int4 blockwise-32 con linears OCTAV e embedding int8 |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | LFM Open License v1.0 (`license: other`) |
| Formato de pesos | `.litertlm` (LiteRT-LM); modelo base en safetensors en LiquidAI/LFM2.5-1.2B-JP |

## Arquitectura y entrenamiento

La arquitectura es hibrida del tipo conv-attention, propia de la familia LFM2.5 de Liquid AI: combina capas de convolucion corta (ShortConv) con capas de atencion, lo que reduce el coste computacional frente a un transformer puro y facilita la ejecucion en CPU. El modelo base es `LiquidAI/LFM2.5-1.2B-JP`, un ajuste fino (tune) del modelo insignia de 1.2B de Liquid AI orientado a conversacion natural en japones. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO, por lo que esos datos se consideran no disponibles.

La innovacion relevante en esta ficha es la conversion a LiteRT-LM mediante `litert-torch` (el antiguo `ai-edge-torch`): segun la model card, un modelo PyTorch convertido sin modificaciones con `litert_torch.convert` coincide con el original con una diferencia de 4e-7 en un Galaxy S26. Se ofrecen seis ficheros `.litertlm` con distintas recetas (int8, int4, variantes `_gpu` y variantes `_v0200` para LiteRT-LM 0.20.0), con tamanos de 736 MB a 1,25 GB. La plantilla de chat va incluida en el fichero y admite tanto la forma de cadena como la forma de content-parts de la version 0.18.

## Capacidades

- Generacion de texto conversacional en japones e ingles, con calidad en japones verificada por inspeccion segun la model card.
- Razonamiento matematico basico: GSM8K en ingles con 65% de acierto en int8 (63% en bf16 de referencia) y 55% en int4.
- Tool calling / function calling: la plantilla de chat incluida en el fichero lo soporta explicitamente.
- Ejecucion en dispositivo sin conexion a red en Android, iOS, macOS y Linux mediante LiteRT-LM.
- Extraccion de informacion estructurada de texto (por ejemplo, extraccion de fechas de una frase, verificada en la model card).
- Soporte de backend CPU en todos los ficheros y de backend GPU (WebGPU en macOS) con LiteRT-LM 0.20.0 en los ficheros `_v0200`, `_int4_gpu` e `_int8_gpu`.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Asistente conversacional en japones para movil sin conexion: el modelo se integra en Android o iOS mediante LiteRT-LM y gestiona conversaciones multi-turno dentro de la ventana de 4096 tokens, con 41,3 tok/s de decodificacion en la CPU de un Galaxy S26 (int8).
- Importacion directa en AI Edge Gallery: la model card indica que basta con importar el fichero `.litertlm` para probar el chat en japones en un telefono, lo que lo hace adecuado para demos y validacion rapida sin infraestructura.
- Procesamiento de texto en el borde en Raspberry Pi 5: con 4 hilos de CPU y la cuantizacion int4 se obtienen 9,2 tok/s de decodificacion y 54 tok/s de prefill, util para tareas de extraccion o resumen en dispositivos de bajo consumo.
- Extraccion de entidades y fechas en documentos en japones: la plantilla de chat con soporte de tool calling permite estructurar la salida como lista o JSON en flujos de automatizacion local.
- Clasificacion y enrutado de consultas en aplicaciones japonesas: con 1,24 GB en int8 y TTFT de 450 ms en Galaxy S26, el modelo puede actuar como primera capa de filtrado antes de llamar a un modelo mayor en la nube.
- Prototipado en portatil con macOS: mediante `litert-lm` de PyPI (Python 3.10 o superior) y backend GPU sobre WebGPU, se puede validar el comportamiento del modelo en un Mac M4 Max antes de desplegarlo en movil.
- Evaluacion de fidelidad de cuantizacion en pipelines de investigacion: las recetas int8 e int4 con resultados GSM8K publicados permiten comparar el impacto de la cuantizacion en un modelo de 1.2B en hardware real.

## Benchmarks y rendimiento

La model card publica resultados de GSM8K (ingles, greedy, 0-shot CoT, max-tokens 1024, n=100, mismo script de evaluacion para todas las filas):

| Fichero / receta | Tamano | GSM8K (n=100) |
|---|---|---|
| Referencia PyTorch bf16 | No disponible | 63% |
| `LFM2.5-1.2B-JP_int8.litertlm` | 1,24 GB | 65% |
| `LFM2.5-1.2B-JP_int4.litertlm` | 736 MB | 55% |
| `LFM2.5-1.2B-JP_int4_gpu.litertlm` | 736 MB | Igual que `int4` |
| `LFM2.5-1.2B-JP_int8_gpu.litertlm` | 1,24 GB | 65% (medido frente a frente con `int8`) |
| `LFM2.5-1.2B-JP_int8_v0200.litertlm` | 1,25 GB | No medido |
| `LFM2.5-1.2B-JP_int4_v0200.litertlm` | 737 MB | No medido |

Mediciones en dispositivo publicadas en la model card (registro edge-compat):

| Dispositivo | Runtime | Backend | Decode | Prefill | TTFT |
|---|---|---|---|---|---|
| Galaxy S26 | LiteRT-LM 0.16.0 | GPU | No ejecuta (`engine_create_failed`) | No disponible | No disponible |
| Galaxy S26 | LiteRT-LM 0.16.0 | CPU | 41,3 tok/s (int8) | 485 tok/s | 450 ms |
| Raspberry Pi 5 | LiteRT-LM 0.16.1 | CPU, 4 hilos | 9,2 tok/s (int4) / 7,0 tok/s (int8) | 54 tok/s (int4) / 75 tok/s (int8) | 4,83 s (int4) / 3,56 s (int8) |

La model card advierte que el GSM8K en ingles subestima un ajuste optimizado para japones y que se incluye por transparencia de fidelidad de cuantizacion, no como metrica principal.

## Requisitos de hardware

- VRAM / memoria: los ficheros ocupan entre 736 MB (int4) y 1,25 GB (int8 v0200); el repositorio completo ocupa 26,2 GB, por lo que conviene descargar solo el fichero necesario.
- GPU recomendadas: no se documentan GPU de datacenter; el modelo esta pensado para CPU movil y de portatil, con soporte GPU via WebGPU en macOS con LiteRT-LM 0.20.0.
- Cabe en GPU consumer: si, en el sentido de que los ficheros `_gpu` y `_v0200` se ejecutan en el backend GPU de LiteRT-LM 0.20.0 (verificado en macOS con M4 Max); no hay datos de ejecucion en RTX 4090 u otras GPU de escritorio.
- Opciones de despliegue: LiteRT-LM (CLI `litert-lm`, `uvx --from litert-lm==0.20.0 litert-lm run --from-huggingface-repo=...`), integracion en Android mediante `com.google.ai.edge.litert:litert`, AI Edge Gallery e iOS con `maxNumTokens` fijado a 1024.
- Latencia y throughput: 41,3 tok/s de decode y 450 ms de TTFT en CPU de Galaxy S26 (int8); 9,2 tok/s de decode y 4,83 s de TTFT en Raspberry Pi 5 con 4 hilos (int4); aproximadamente 100 tok/s en CPU de portatil segun la model card.
- Caveats de ejecucion: en iOS, un valor de `maxNumTokens` distinto de 1024 rompe la creacion del motor; en GPU con LiteRT-LM 0.19.2 los ficheros `_v0200` generan texto corrupto sin error, por lo que deben usarse con LiteRT-LM 0.20.0; una descarga incompleta puede quedar en `~/.litert-lm/cache/huggingface/litert-community/LFM2.5-1.2B-JP/` y reutilizarse sin comprobar el tamano, lo que provoca un bus error (codigo de salida 138 en macOS) o un error `too large for file size`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| LFM2.5-1.2B-JP (esta ficha, LiteRT-LM) | 1.2B | 4096 | ja, en | LFM Open License v1.0 | `.litertlm`, LiteRT-LM en dispositivo |
| LiquidAI/LFM2.5-1.2B-JP (modelo base) | 1.2B | No disponible | ja, en | LFM Open License v1.0 | Pesos originales (safetensors), runtime PyTorch |
| litert-community/LFM2.5-1.2B-Instruct | 1.2B | No disponible | No disponible | No disponible | `.litertlm`, misma familia y runtime |
| LFM2.5-1.2B-Instruct (version no JP) | 1.2B | No disponible | No disponible | No disponible | Pesos originales |

La comparativa se limita a los modelos de la misma familia citados en la model card; no se dispone de datos de benchmarks de las alternativas para comparar rendimiento.

## Limitaciones y advertencias

- Ventana de contexto limitada a 4096 tokens en la cache KV, insuficiente para documentos largos o conversaciones muy extensas.
- Cobertura linguistica restringida a japones e ingles; no hay datos de rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinacion propio de un modelo de 1.2B; la model card no publica evaluaciones de factualidad ni de seguridad.
- La cuantizacion int4 reduce el acierto en GSM8K de 65% a 55%, una perdida de 10 puntos frente a int8.
- La licencia LFM Open License v1.0 es una licencia "other" con condiciones especificas; es necesario revisar el fichero LICENSE antes de cualquier uso comercial.
- En iOS es obligatorio fijar `maxNumTokens` a 1024; otros valores impiden crear el motor.
- Los ficheros `_v0200` solo son validos con LiteRT-LM 0.20.0 en GPU; con 0.19.2 producen texto corrupto sin aviso de error.
- El backend GPU fallo en Galaxy S26 con LiteRT-LM 0.16.0 (`engine_create_failed`), por lo que en Android conviene usar el backend CPU.
- Las descargas incompletas pueden quedar en cache y provocar fallos silenciosos; hay que borrar el fichero y reintentar.
- La calidad en japones se verifico "por inspeccion" segun la model card, sin benchmarks publicados en japones.
- El repositorio ocupa 26,2 GB por incluir seis variantes; en dispositivos con poco almacenamiento hay que descargar solo el fichero necesario.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/LFM2.5-1.2B-JP
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-JP
- Modelo de la misma familia: https://huggingface.co/litert-community/LFM2.5-1.2B-Instruct
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Registro de mediciones edge-compat (int4): https://github.com/john-rocky/edge-compat/blob/main/cards/lfm2.5-1.2b-jp-int4/CARD.md
- Registro de mediciones edge-compat (int8): https://github.com/john-rocky/edge-compat/blob/main/cards/lfm2.5-1.2b-jp-int8/CARD.md
- Benchmark de conversiones en Android: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
