# litert-community/Qwen3.5-0.8B

## Resumen

Qwen3.5-0.8B en formato LiteRT-LM es la conversion del checkpoint base Qwen/Qwen3.5-0.8B de Alibaba a `.litertlm`, el formato de ejecucion on-device de Google para LiteRT (antiguo TensorFlow Lite). El paquete lo mantiene la comunidad `litert-community` y esta pensado para inferencia en telefono, Mac y CPU sin depender de un servidor: el repositorio incluye variantes de 0,49 GB (CPU/GPU de Mac), 0,89 GB (GPU de movil) y 1,30 GB (variante con vision).

El modelo emplea la arquitectura hibrida de Qwen3.5: bloques de atencion lineal GatedDeltaNet intercalados con bloques de atencion completa con compuerta. En esta variante de 0,8B hay 18 capas de atencion lineal y 6 de atencion completa; las primeras mantienen un estado recurrente de tamano constante en lugar de una KV cache creciente, de modo que el consumo de memoria permanece casi plano respecto a la longitud de contexto. El paquete es solo el decodificador de texto: la torre de vision y las cabezas MTP del checkpoint original se descartan.

Su relevancia actual es practica: es, segun sus autores, el primer Qwen3.5 en formato LiteRT y el primer hibrido gated-delta-net servido por el runtime LiteRT-LM publicado, y desde la actualizacion del 13 de agosto de 2026 tambien el primero que ejecuta su escaneo delta-rule completo en GPU movil. Las mediciones publicadas muestran 35,1 tok/s de decode en un Galaxy S26 y 126,2 tok/s en un Mac Studio M4 Max.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: GatedDeltaNet (atencion lineal con regla delta con compuerta) + atencion completa con compuerta; 18 capas lineales y 6 de atencion |
| Parametros totales | 0,8B (segun nombre del modelo y checkpoint base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Presupuesto de 4096 tokens para las 6 capas de atencion completa; las capas lineales usan estado recurrente de tamano constante |
| Tipos de cuantizacion | int8 dinamico, fp32 en activaciones, variante mixta `mixed48_h1024`; variantes concretas en el repo: `mixed48_h1024`, `dynamic_wi8_afp32`, `int8_gpu_composite` (v0190 y v0200), `int8_fast_prefill_gpu_composite_v0200`, `VL_int8` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); el checkpoint base esta en safetensors |

## Arquitectura y entrenamiento

Qwen3.5 es la arquitectura hibrida de Alibaba: bloques GatedDeltaNet (atencion lineal con regla delta con compuerta) intercalados con un numero reducido de bloques de atencion completa con compuerta. En el modelo de 0,8B son 18 capas lineales y 6 de atencion. Las capas lineales almacenan un estado recurrente de convolucion mas estado recurrente por capa, de tamano constante, en lugar de una KV cache que crece con el contexto; solo las 6 capas de atencion conservan KV cache, con un presupuesto de 4096 tokens en este paquete.

La conversion a LiteRT-LM no modifica pesos. El 13 de agosto de 2026 se reconvirtio el mismo checkpoint reexpresando el kernel de chunk de la regla delta con compuerta en una forma de rango menor o igual a 4 y sin padding, que el delegate de GPU ejecuta correctamente; el grafo se delega por completo a GPU y requiere activaciones en fp32, lo que incrementa el uso de memoria. La conversion con `litert_torch.convert` del modelo PyTorch sin modificar coincidio con el original con un error de 4e-7 en un Galaxy S26 (LiteRT 2.2.0, Android 16). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto en modo decoder-only, con soporte de razonamiento mediante presupuesto de thinking (`--thinking-budget 256` en `litert-lm run` para evitar respuestas sin cierre).
- Conversacion multi-turno, con historial gestionado por el runtime y tokens de parada `[|im_end|]` y `[|endoftext|]` declarados.
- Inferencia on-device en CPU y GPU (delegate de GPU con activaciones fp32; decodificacion en GPU aproximadamente 2,8 veces mas rapida que en CPU en Metal).
- Variante multimodal de imagenes: el archivo `Qwen3.5-0.8B-VL_int8.litertlm` (1,30 GB) anade vision; el paquete de texto principal descarta la torre de vision.
- Ejecucion en Android (via LiteRT-LM y la libreria `com.google.ai.edge.litert:litert`), macOS (Metal) y CPU de escritorio.
- No hay informacion sobre tool calling, function calling ni capacidades de agente en la documentacion disponible.

## Casos de uso

- Asistente conversacional offline en movil: el modelo cabe en 0,89 GB y se ejecuta en la GPU de un telefono con 35,1 tok/s de decode y 400 ms de TTFT en un Galaxy S26, lo que permite turnos de chat locales sin conexion y sin coste de servidor.
- Generacion de texto en aplicaciones de escritorio para Mac: con 126,2 tok/s de decode y 1891 tok/s de prefill en un Mac Studio M4 Max, es adecuado para autocompletado, resumenes y borradores en local dentro de una app nativa.
- Razonamiento con presupuesto acotado: el modo thinking con `--thinking-budget 256` permite obtener respuestas razonadas en dispositivos con recursos limitados sin caer en generaciones sin cierre.
- Clasificacion y etiquetado de texto en el borde: el estado recurrente de tamano constante de las 18 capas lineales mantiene el consumo de memoria casi plano, lo que facilita procesar lotes de documentos cortos en dispositivos embebidos.
- Prototipado de pipelines de IA en Android: la libreria `litert-lm` y los archivos `v0200` permiten integrar el modelo en una app Android con el delegate de GPU y aceleracion completa de operaciones (25.703 operaciones delegadas en el Galaxy S26).
- Extraccion de informacion de imagenes en dispositivos con la variante VL: el archivo de 1,30 GB con vision sirve para tareas de descripcion de imagen o lectura de documentos en telefono, aunque con las limitaciones de un modelo de 0,8B.
- Evaluacion comparativa de runtimes on-device: el historial de mediciones publicadas (CPU frente a GPU, LiteRT frente a otros runtimes) lo convierte en una referencia util para decidir backend en proyectos de borde.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos publicados son mediciones de rendimiento en dispositivo:

| Dispositivo | Runtime y backend | Decode (tok/s) | Prefill (tok/s) | TTFT | Fecha |
|---|---|---|---|---|---|
| Galaxy S26 | LiteRT-LM 0.16.0, GPU | 35,1 | 551 | 400 ms | 2026-09-05 |
| iPhone 17 Pro | LiteRT-LM 0.16.0, GPU | 45,7 | 588 | 1,68 s | 2026-08-28 |
| Mac Studio M4 Max | LiteRT-LM 0.16.0, GPU | 126,2 | 1891 | 154 ms | 2026-08-28 |

Las mediciones se tomaron sobre el archivo VL antes de su recuantizacion del 12 de octubre de 2026 (sha256 `e3360b65…`). En el Galaxy S26 se delegaron todas las operaciones (25.703) a la GPU.

## Requisitos de hardware

- Memoria: el archivo ligero `Qwen3.5-0.8B_mixed48_h1024.litertlm` ocupa 0,49 GB en disco; el de GPU de movil, 0,89 GB; la variante VL, 1,30 GB. No se publica el pico de VRAM en ejecucion, pero el estado recurrente de tamano constante evita el crecimiento de memoria con el contexto; la ejecucion en GPU exige activaciones fp32 y por tanto mas memoria que en CPU.
- GPU recomendadas: GPU de movil (verificado en Galaxy S26 con Snapdragon), GPU de iPhone 17 Pro (Metal) y GPU de Mac Studio M4 Max (Metal). No se mencionan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en GPU integradas de Apple Silicon y en la GPU de telefonos modernos; en PC con grafica dedicada no hay datos.
- Opciones de despliegue: runtime LiteRT-LM (`litert-lm run`), paquete Python `litert-lm-api` y libreria Android `com.google.ai.edge.litert:litert`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: ver tabla de benchmarks; TTFT de 154 ms a 1,68 s segun dispositivo, decode entre 35,1 y 126,2 tok/s.
- Versiones del runtime: los archivos `v0200` requieren LiteRT-LM 0.20.0 o superior; `mixed48_h1024` y `dynamic_wi8_afp32` requieren LiteRT-LM 0.20.0 o superior; `int8_gpu_composite_v0190` esta hecho para 0.19.0; el resto requiere litert-lm 0.15 o superior.

## Comparativa con modelos similares

No se han proporcionado datos de otros modelos de la misma categoria (Qwen3.5 en otros formatos o modelos on-device de 0,8B) en la informacion disponible, por lo que no es posible construir una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B (LiteRT-LM) | 0,8B | 4096 en capas de atencion (estado constante en lineales) | `.litertlm` | Apache 2.0 | Hugging Face, 16.095 descargas |
| Qwen/Qwen3.5-0.8B | 0,8B | no disponible | safetensors | Apache 2.0 | Hugging Face (checkpoint base) |
| Otros modelos on-device comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un paquete de solo texto en su archivo principal: la torre de vision y las cabezas MTP del checkpoint original se descartan; para imagenes hay que usar el archivo VL especifico.
- El presupuesto de contexto de las capas de atencion completa es de 4096 tokens; las capas lineales no crecen, pero la atencion completa si esta acotada.
- La ejecucion en GPU requiere activaciones fp32, con un coste de memoria mayor que la ejecucion en CPU.
- Se detecto un fallo en el delegate de GPU de LiteRT que calculaba mal una forma de operacion (reportado como LiteRT#9272); el kernel se reescribio para evitar esa forma, pero conviene fijar versiones del runtime.
- Los archivos `int8_gpu_composite_v0200` y `int8_fast_prefill_gpu_composite_v0200` estan atados a versiones concretas de LiteRT-LM (0.19.0 a 0.21.0); usar una version distinta puede fallar.
- El archivo `mixed48_h1024` puede entrar en bucle de thinking sin respuesta si no se pasa `--thinking-budget 256`.
- Riesgo de alucinacion: no se publican evaluaciones de calidad ni tasas de alucinacion; con 0,8B de parametros y sin benchmarks, el uso en produccion para tareas factuales exige validacion propia.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; no se puede asumir soporte multilingue sin verificacion.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantia; el mantenimiento del paquete lo hace la comunidad `litert-community`, no Alibaba ni Google.
- El repositorio ocupa 17,7 GB por acumulacion de variantes; hay que descargar solo el archivo correspondiente al runtime y backend.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/Qwen3.5-0.8B
- Checkpoint base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Incidencia reportada en LiteRT: https://github.com/google-ai-edge/LiteRT/issues/9272
- Medicion de conversion en Galaxy S26: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
- Ficha de rendimiento edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/qwen35-0.8b-vl-int8/CARD.md
- Archivo `Qwen3.5-0.8B_mixed48_h1024.litertlm`: https://huggingface.co/litert-community/Qwen3.5-0.8B/blob/main/Qwen3.5-0.8B_mixed48_h1024.litertlm
- Archivo `Qwen3.5-0.8B_int8_fast_prefill_gpu_composite_v0200.litertlm`: https://huggingface.co/litert-community/Qwen3.5-0.8B/blob/main/Qwen3.5-0.8B_int8_fast_prefill_gpu_composite_v0200.litertlm
- Archivo `Qwen3.5-0.8B-VL_int8.litertlm`: https://huggingface.co/litert-community/Qwen3.5-0.8B/blob/main/Qwen3.5-0.8B-VL_int8.litertlm
