# litert-community/Polaris-4B-Preview

## Resumen

Polaris-4B-Preview (LiteRT-LM, blockwise int4) es la conversion al formato `.litertlm` del modelo base POLARIS-Project/Polaris-4B-Preview, un razonador denso de ~4.000 millones de parametros derivado de Qwen3-4B y entrenado mediante post-entrenamiento con refuerzo (RL) para problemas de matematicas de competicion. La mantiene la comunidad `litert-community` y esta empaquetada para ejecutarse en dispositivos (on-device) con el runtime LiteRT-LM de Google, que permite inferencia local en moviles, mini-PCs y Raspberry Pi sin depender de la nube.

Su relevancia actual radica en la combinacion de tres factores: un rendimiento en AIME declarado por la model card del modelo base de 81,2 (AIME24) y 79,4 (AIME25) con solo ~4B de parametros, un peso de fichero de 2,48 GB tras cuantizacion int4, y una ventana de contexto de 4.096 tokens. El modelo razona mediante una cadena interna delimitada por etiquetas think antes de emitir la respuesta final.

La ficha corresponde al fichero `model.litertlm` publicado el 16 de noviembre de 2026, con el grafo de prefill y decode reescrito para GPU y los pesos sin cambios respecto a la version anterior del 30 de octubre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (`qwen3`, dense) con cadena de razonamiento sobre etiquetas think |
| Parametros totales | ~4B (dato del modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (cuanto de KV cache) |
| Tipos de cuantizacion | int4 blockwise (bloque 128) + OCTAV optimal-clipping, simetrica; embedding en INT8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); 2,48 GB (2,3 GiB segun el CLI) |
| Tamano del repositorio | 14,9 GB |
| Modelo base | POLARIS-Project/Polaris-4B-Preview |
| Libreria | litert-lm |
| Pipeline | text-generation |
| Descargas / likes | 554 / 1 |
| Fecha de creacion / actualizacion | 2026-07-06 / 2026-12-24 |

## Arquitectura y entrenamiento

El modelo es un transformer denso de tipo `qwen3` de ~4B de parametros, cuantizado a int4 en bloques de 128 con clipping optimo OCTAV simetrico y embedding en INT8. El fichero publicado el 16 de noviembre de 2026 reescribe el grafo de prefill/decode para la GPU de LiteRT-LM sin modificar los pesos; el embedding esta externalizado para que cada seccion quede por debajo de 2 GiB, lo que permitia la carga en iOS con ficheros anteriores (este fichero no se ha probado en iOS).

El entrenamiento proviene del modelo base Polaris-4B-Preview: un modelo de razonamiento post-entrenado con RL sobre Qwen3-4B, optimizado para cadenas largas de resolucion de problemas duros de matematicas de competicion. La model card del modelo base no detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni la tecnica exacta de RL (RLHF, DPO u otro), por lo que estos datos quedan como no disponibles. La conversion a LiteRT-LM la realiza la comunidad `litert-community` mediante su pipeline de portado al runtime de Google.

## Capacidades

- Generacion de texto con razonamiento en cadena mediante etiquetas think, con presupuesto de tokens amplio recomendado.
- Razonamiento matemático de competicion: problemas tipo AIME, con cadenas largas y resolucion paso a paso.
- Aritmetica y problemas de logica elemental (ademas del enfoque en matemáticas duras).
- Generacion de texto general en modo de completado y conversacion.
- No se declara soporte de tool calling ni de function calling en la informacion disponible.
- No se declara soporte de vision ni audio.
- Soporte de agentes y razonamiento multi-paso: no disponible como funcion explicita, aunque la cadena de razonamiento interna permite explorar multiples pasos antes de responder.
- Ejecucion on-device en CPU y GPU mediante LiteRT-LM (moviles Android, Mac con GPU, Raspberry Pi 5 en CPU).

## Casos de uso

- Tutoria de matematicas ofensiva: el modelo resuelve problemas de competicion en cadenas largas con etiquetas think; se integra como backend de un asistente local que muestra el desarrollo paso a paso sin enviar datos del alumno a la nube.
- Inferencia local en movil Android: despliegue en un telefono Galaxy S26 con LiteRT-LM 0.19.0 o superior sobre GPU, con ~20 tokens/s de decode y ~170 tokens/s de prefill, utile para asistentes personales sin conexion.
- Automatizacion en Raspberry Pi 5: portapapeles o servicio local con ~1,5 tokens/s de decode y ~11 tokens/s de prefill en CPU de 4 hilos; adecuado para tareas sin prisa, clasificacion de consultas o comprobaciones aritmeticas.
- Demostracion web con WebGPU: la demo oficial carga la rama `web` (2,47 GB) y ejecuta el modelo en el navegador, util como escaparate reproducido sin instalacion.
- Prototipado de evaluacion de razonamiento: los desarrolladores pueden comparar el modelo ejecutandolo en un Mac Studio M4 Max con ~68,9 tokens/s de decode y ~971 tokens/s de prefill, con TTFT de 278 ms.
- Generacion de explicaciones matematicas en entornos docentes offline: el prompt recibe un problema y el modelo devuelve el razonamiento y la respuesta final, con la posibilidad de mostrar la cadena think como texto al alumno.
- Validacion de codigos y herramientas en el propio dispositivo: la cuantizacion int4 permite empaquetar el modelo en ficheros inferiores a 2 GiB por seccion para apps con restricciones de memoria.

## Benchmarks y rendimiento

| Benchmark | Polaris-4B-Preview (base) | Notas |
|---|---|---|
| AIME24 | 81,2 | Dato reportado en la model card del modelo base |
| AIME25 | 79,4 | Dato reportado en la model card del modelo base |

Rendimiento medido del fichero `model.litertlm`:

| Dispositivo / runtime | Modo | Decode | Prefill | TTFT |
|---|---|---|---|---|
| Mac Studio M4 Max, LiteRT-LM 0.14.0 (2026-07-23, fichero anterior) | GPU | 68,9 tok/s | 971 tok/s | 278 ms |
| Raspberry Pi 5, LiteRT-LM 0.16.1 (2026-09-02, fichero anterior) | CPU 4 hilos | 1,5 tok/s | 11 tok/s | 25,66 s |
| Galaxy S26, LiteRT-LM 0.19.0 | GPU | 20,3 tok/s | 170 tok/s | — |
| Galaxy S26, LiteRT-LM 0.19.0 | CPU | no disponible | no disponible | no disponible |

Notas de rendimiento: el fichero del 16-11-2026 es 1,51–1,52 veces mas rapido en decode y 1,35–1,42 veces mas rapido en prefill que el anterior en GPU de Galaxy S26; en CPU de Galaxy S26 los medianos por iteracion estan dentro del 1,7 %, salvo un 4,4 % mas rapido en prefill de la segunda iteracion. El fichero nuevo consume mas memoria: `kgsl_page_alloc` sube 4,82–4,83 GB frente a 3,64–3,65 GB del anterior en GPU, y `VmHWM` es 0,93–0,95 GB mayor en CPU (5,04 GB frente a 4,09–4,11 GB).

## Requisitos de hardware

- VRAM/RAM: el fichero `model.litertlm` ocupa 2,48 GB (2,3 GiB segun el CLI); en GPU de Galaxy S26 la reserva de memoria global (`kgsl_page_alloc`) se situa en 4,82–4,83 GB; en CPU de Galaxy S26 el pico de proceso (`VmHWM`) es de 5,04 GB. En Raspberry Pi 5 ejecuta en CPU con 4 hilos.
- GPU recomendadas: GPU de Galaxy S26 con LiteRT-LM 0.19.0 o superior; GPU de Mac Studio M4 Max con LiteRT-LM 0.19.1–0.19.2; WebGPU en navegador para la demo.
- Cabe en GPU de consumo: si, siempre que el runtime soporte el formato `.litertlm`; la model card no enumera un listado de GPUs de consumo compatibles.
- Opciones de despliegue: LiteRT-LM (CLI `litert-lm run`, libreria `litert-lm`, demo web con WebGPU); no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: ver tabla de benchmarks; TTFT de 278 ms en Mac Studio M4 Max (GPU) y 25,66 s en Raspberry Pi 5 (CPU). El CLI con backend CPU en Mac M4 Max tardo 208 s en una ejecucion de ejemplo; con `--backend gpu`, 38 s.
- Restricciones conocidas: en Android, la ruta GPU exige LiteRT-LM 0.19.0 o superior; en GPU con configuracion por defecto puede copiar mal numeros largos o entrar en repeticion con prompts superiores a ~2.048 tokens, por lo que se recomienda CPU si los prompts pueden ser largos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Polaris-4B-Preview LiteRT-LM (este) | ~4B denso, int4 blockwise | 4096 | AIME24 81,2 / AIME25 79,4 (base) | Apache-2.0 | Hugging Face, runtime LiteRT-LM on-device |
| POLARIS-Project/Polaris-4B-Preview (base) | ~4B denso | no disponible en esta ficha | AIME24 81,2 / AIME25 79,4 | Apache-2.0 | Hugging Face, pesos sin cuantizar LiteRT |
| Otros razonadores de ~4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de benchmarks de modelos alternativos de la misma categoria y tamano para una comparativa detallada.

## Limitaciones y advertencias

- La etiqueta `--thinking false` no desactiva la cadena de razonamiento con litert-lm 0.19.2; hay que asignar un limite de tokens alto, ya que el modelo consume contexto en la cadena think.
- Con una pregunta de competicion como prompt, `litert-lm run` puede imprimir solo una cadena think cortada a mitad de frase y no llegar a la respuesta, porque la cadena agota los 4096 tokens de contexto.
- Posible problema en GPU con prompts de mas de ~2.048 tokens (incluyendo texto de sistema y turnos previos): puede copiar mal numeros largos o entrar en repeticion sin lanzar error; se recomienda CPU para prompts largos.
- El CLI de litert-lm (0.14.0 a 0.19.2) reutiliza un `model.litertlm` descargado previamente sin verificarlo contra el repositorio: un fichero anterior al 16-11-2026 (08:56 UTC) o una descarga incompleta permanece en uso. Hay que borrar el fichero e invocar de nuevo el comando.
- Este fichero solo se ha ejecutado con LiteRT-LM 0.19.0 (moviles y Mac) y 0.19.1–0.19.2 (Mac); versiones anteriores no se han probado.
- El fichero no se ha probado en iOS; las versiones anteriores cargaban en iOS por el particionado de secciones.
- El modelo no esta optimizado para aritmetica escolar elemental, sino para cadenas largas de problemas duros.
- Idiomas soportados no disponibles; la model card no declara cobertura multilingue.
- Riesgo de alucinacion en matemáticas y logica: la cadena think puede contener errores y la respuesta final puede heredarlos; se recomienda validacion posterior en produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0, uso comercial permitido con atribucion y conservacion de avisos; no se identifican restricciones adicionales en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Polaris-4B-Preview
- Modelo base: https://huggingface.co/POLARIS-Project/Polaris-4B-Preview
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Demo web LiteRT-LM: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/Polaris-4B-Preview
- Registro de compatibilidad edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/polaris-4b/CARD.md
