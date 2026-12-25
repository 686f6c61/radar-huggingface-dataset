# litert-community/LFM2.5-1.2B-Thinking

## Resumen

LFM2.5-1.2B-Thinking es la variante de razonamiento del modelo estrella de Liquid AI de arquitectura hibrida convolucion-atencion, publicado originalmente como LiquidAI/LFM2.5-1.2B-Thinking. Este repositorio, mantenido por la comunidad litert-community, ofrece la conversion del modelo al formato LiteRT-LM (`.litertlm`) para inferencia en dispositivo con el runtime LiteRT-LM de Google, heredero de TensorFlow Lite.

El modelo resuelve el problema de ejecutar razonamiento explicito en entornos de borde (moviles, Raspberry Pi, portatiles) sin depender de la nube: antes de responder, genera su cadena de pensamiento mediante etiquetas think, que el runtime expone en un canal separado (`thought`) de modo que la aplicacion puede mostrar u ocultar el razonamiento y eliminar el pensamiento previo del contexto multiturno de forma automatica.

Su relevancia actual radica en que combina un modelo de 1.2B parametros con recetas de cuantizacion agresivas (int8 e int4) que caben en menos de 1.25 GB, con artefactos especificos para GPU de Mac, GPU de telefono, NPU de Snapdragon SM8850 y Google Tensor G6, y medidas de rendimiento reales en Galaxy S26 y Raspberry Pi 5. El contexto de KV cache esta limitado a 4096 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida convolucion-atencion (familia LFM2.5 de Liquid AI, etiquetada como hybrid/liquid) |
| Parametros totales | 1.2B (segun denominacion del modelo; desglose no disponible) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens (KV cache maximo) |
| Tipos de cuantizacion | int8 dinamico (lineales y embedding, convoluciones en float), int4 blockwise-32 + OCTAV en lineales con embedding int8 y convoluciones en float |
| Idiomas soportados | No disponible |
| Licencia | lfm-open-license-v1.0 (etiqueta `license: other`) |
| Formato de pesos | `.litertlm` (LiteRT-LM), variantes para CPU, GPU de Mac, GPU de telefono y paquetes AOT precompilados para NPU |

## Arquitectura y entrenamiento

El modelo base es LiquidAI/LFM2.5-1.2B-Thinking, una arquitectura hibrida que combina capas convolucionales (ShortConv) con capas de atencion, lo que reduce el coste de la atencion clasica y facilita la ejecucion en dispositivo. La variante Thinking anade un modo de razonamiento que genera el pensamiento entre etiquetas think antes de emitir la respuesta final; la model card indica que el fichero declara el canal de pensamiento en sus metadatos para que LiteRT-LM lo transmita por un canal `thought` independiente.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La conversion a LiteRT-LM se realiza con `litert-torch` (el antiguo `ai-edge-torch`); la model card reporta que un modelo PyTorch convertido sin modificaciones con `litert_torch.convert` coincidio con el original con un error de 4e-7 en un Galaxy S26. Las recetas de cuantizacion emplean int8 dinamico en lineales y embedding, o int4 blockwise-32 con lineales OCTAV, manteniendo las convoluciones en punto flotante.

## Capacidades

- Generacion de texto con modo de razonamiento explicito: resuelve problemas dentro de etiquetas think antes de responder, con el razonamiento expuesto en un canal `thought` separado.
- Razonamiento matematico: la model card muestra un ejemplo de calculo de velocidad media cuya respuesta termina en `\boxed{80}`.
- Gestion de contexto multiturno con eliminacion automatica del pensamiento previo del historial.
- Plantilla de chat compatible con la forma de mensaje en cadena y con la forma de content-parts de LiteRT-LM 0.18.
- Inferencia en dispositivo en CPU, GPU de Mac (WebGPU), GPU de telefono y NPU de telefono mediante paquetes AOT precompilados.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni multilingues especificas mas alla de lo anterior.

## Casos de uso

- Asistentes de razonamiento sin conexion en moviles: el modelo ejecuta su cadena de pensamiento en el dispositivo y la aplicacion puede ocultarla o mostrarla al usuario gracias al canal `thought` separado, con un artefacto int4 de 736 MB apto para GPU de telefono.
- Tutoria matematica en aplicaciones educativas: el modo Thinking muestra el desarrollo paso a paso antes de la respuesta final, util para explicar problemas en un dispositivo sin conexion.
- Automatizacion en Raspberry Pi y dispositivos embebidos: con 9.2 tok/s de decodificacion en CPU de 4 hilos (int4) y 7.1 tok/s (int8), el modelo puede atender tareas de generacion de texto y razonamiento simple en hardware de bajo coste.
- Prototipado de inferencia local en Mac: con LiteRT-LM 0.20.0 y backend GPU sobre WebGPU, se puede lanzar el modelo desde un directorio vacio con `uvx` para pruebas rapidas de preguntas y respuestas con razonamiento.
- Aplicaciones Android con NPU: los paquetes AOT precompilados para Snapdragon SM8850 y Google Tensor G6 permiten desplegar el modelo en el acelerador neuronal de terminales de gama alta sin compilar desde el modelo base.
- Chat multiturno con presupuesto de contexto ajustado: el limite de 4096 tokens de KV cache y la eliminacion automatica del pensamiento previo lo hacen adecuado para dialogos cortos en memoria de dispositivo.
- Evaluacion comparativa de runtimes en dispositivo: la documentacion y los registros de edge-compat permiten reproducir mediciones de TTFT, prefill y decode entre LiteRT-LM y otros runtimes.

## Benchmarks y rendimiento

| Fichero | Receta | Tamano | GSM8K (n=100) |
|---|---|---|---|
| `LFM2.5-1.2B-Thinking_int8.litertlm` | int8 dinamico (lineales + embedding; convoluciones float) | 1.24 GB | 77% (referencia bf16: 81%) |
| `LFM2.5-1.2B-Thinking_int4.litertlm` | int4 blockwise-32 + OCTAV, embedding int8, convoluciones float | 736 MB | 72% |
| `LFM2.5-1.2B-Thinking_int4_gpu.litertlm` | misma receta int4, reexportada para GPU | 736 MB | igual que int4 |
| `LFM2.5-1.2B-Thinking_int8_gpu.litertlm` | misma receta y pesos que int8, reexportada para GPU | 1.24 GB | 77% (medido frente a frente) |
| `LFM2.5-1.2B-Thinking_int8_v0200.litertlm` | para LiteRT-LM 0.20.0: int8 en lineales + embedding, convoluciones float, export con compuestos GPU (ShortConv state channels-last) | 1.25 GB | no medido |
| `LFM2.5-1.2B-Thinking_int4_v0200.litertlm` | para LiteRT-LM 0.20.0: receta int4, export separado en el mismo commit de litert-torch | 737 MB | no medido |

Mediciones en dispositivo (edge-compat):

| Dispositivo | Runtime | Backend | Decode | Prefill | TTFT | Fecha |
|---|---|---|---|---|---|---|
| Galaxy S26 | LiteRT-LM 0.16.0 | GPU | no arranca (`engine_create_failed`) | - | - | 2026-08-24 |
| Galaxy S26 | LiteRT-LM 0.16.0 | CPU | 35.5 tok/s | 357 tok/s | 600 ms | 2026-09-05 |
| Raspberry Pi 5 (4 hilos) | LiteRT-LM 0.16.1 | CPU | 9.2 tok/s | 55 tok/s | 4.78 s | 2026-09-01 |
| Raspberry Pi 5 (4 hilos) | LiteRT-LM 0.16.1 | CPU | 7.1 tok/s | 75 tok/s | 3.56 s | 2026-09-01 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 1.24-1.25 GB para los artefactos int8 y 736-737 MB para los int4, sin contar el overhead del runtime ni la KV cache de hasta 4096 tokens.
- GPU recomendadas: GPU de telefono para el fichero int4 (736 MB); GPU de Mac con LiteRT-LM 0.20.0 y backend GPU sobre WebGPU para `_v0200` (1.25 GB int8 o 737 MB int4); NPU de Snapdragon SM8850 o Google Tensor G6 mediante paquetes AOT precompilados.
- Cabe en hardware de consumo: si, en Raspberry Pi 5 con CPU, Galaxy S26 con CPU, y Mac con GPU via WebGPU. En Galaxy S26 con GPU y LiteRT-LM 0.16.0 el int4 y el int8 no arrancaron (`engine_create_failed`).
- Opciones de despliegue: LiteRT-LM (`litert-lm` CLI y libreria `com.google.ai.edge.litert:litert` en Android), con Python 3.10 o superior para `litert-lm` 0.20.0 desde PyPI. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: Galaxy S26 CPU con int8, 35.5 tok/s decode, 357 tok/s prefill, TTFT 600 ms; Raspberry Pi 5 CPU 4 hilos, 9.2 tok/s decode con int4 y 7.1 tok/s con int8, TTFT entre 3.56 y 4.78 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| litert-community/LFM2.5-1.2B-Thinking (este) | 1.2B | 4096 tokens KV cache | Si (etiquetas think, canal `thought`) | `.litertlm` | lfm-open-license-v1.0 | Hugging Face, 2687 descargas |
| litert-community/LFM2.5-1.2B-Instruct | 1.2B | no disponible | No documentado | `.litertlm` | no disponible | Hugging Face (misma familia) |
| LiquidAI/LFM2.5-1.2B-Thinking | 1.2B | no disponible | Si (etiquetas think) | safetensors (modelo base) | lfm-open-license-v1.0 | Hugging Face (modelo base) |

No se dispone de datos de benchmarks comparativos con otras familias de modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Ventana de contexto limitada a 4096 tokens de KV cache, insuficiente para documentos largos o conversaciones extensas.
- Idiomas soportados no documentados en la model card.
- La cuantizacion int4 reduce GSM8K del 81% de la referencia bf16 al 72%; el int8 lo mantiene en el 77%.
- En Galaxy S26 con LiteRT-LM 0.16.0 y backend GPU, tanto int4 como int8 fallaron al crear el motor (`engine_create_failed`).
- Los ficheros `_v0200` solo estan pensados para LiteRT-LM 0.20.0; con LiteRT-LM 0.19.2 en GPU de Mac imprimen texto corrupto sin error y con codigo de salida 0. No se han probado en telefono con 0.20.0 ni en iOS.
- El CLI de `litert-lm` puede conservar descargas incompletas en `~/.litert-lm/cache/huggingface/` sin verificar el tamano y reutilizarlas, provocando fallos; hay que borrar el fichero y repetir la ejecucion.
- Riesgo de alucinacion propio de un modelo de 1.2B con razonamiento generado; la model card no documenta evaluaciones de seguridad ni sesgos.
- Licencia lfm-open-license-v1.0: hay que revisar sus terminos antes de uso comercial, ya que la etiqueta de Hugging Face es `other`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/LFM2.5-1.2B-Thinking
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking
- Variante Instruct de la misma familia: https://huggingface.co/litert-community/LFM2.5-1.2B-Instruct
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Registro de mediciones edge-compat int4: https://github.com/john-rocky/edge-compat/blob/main/cards/lfm2.5-1.2b-thinking-int4/CARD.md
- Registro de mediciones edge-compat int8: https://github.com/john-rocky/edge-compat/blob/main/cards/lfm2.5-1.2b-thinking-int8/CARD.md
- Benchmark de runtimes en Android (LiteRT): https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
