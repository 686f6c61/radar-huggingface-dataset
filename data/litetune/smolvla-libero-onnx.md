# litetune/smolvla-libero-onnx

## Resumen

`litetune/smolvla-libero-onnx` es una conversión a ONNX Runtime del modelo `lerobot/smolvla_libero`, una política robótica de tipo VLA (Vision-Language-Action) basada en SmolVLA y ajustada sobre la suite de manipulación LIBERO. La publica el proyecto litetune y su objetivo es ejecutar de forma fiable una política de acciones en entornos on-device, sin depender de PyTorch ni del stack completo de LeRobot durante la inferencia.

El repositorio incluye un único grafo ONNX por precisión (`fp32`, `fp16` e `int4`) que abarca todo el proceso de muestreo de acciones: la pasada de prefijo, su caché de claves/valores y cada paso de flow matching. Los pesos van en un fichero `model.onnx.data` aparte, y el tamaño combinado va de 1,63 GB en fp32 a 349 MB en int4.

Su relevancia es práctica: permite desplegar la política en CPU con `onnxruntime` y comparar explícitamente el compromiso entre tamaño, fidelidad numérica frente a la política float y tasa de éxito en LIBERO. La información disponible no incluye el número exacto de parámetros del modelo base, pese a que el tamaño del repo apunta a miles de millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en SmolVLA (política visión-lenguaje-acción con flow matching y decodificador de acciones en forma de grafo ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible; las instrucciones se rellenan (padding) a 48 tokens (`lang_tokens`, `lang_mask`) |
| Tipos de cuantizacion | fp32, fp16 e int4 (carpetas `fp32/`, `fp16/`, `int4/`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx` + `model.onnx.data`) |
| Modelo base | `lerobot/smolvla_libero` (relación: quantized) |
| Librería | `onnx` / `onnxruntime` |
| Pipeline | `robotics` |
| Tamaño del repo | 2,8 GB |
| Tokenizador de instrucciones | `HuggingFaceTB/SmolVLM2-500M-Video-Instruct` |
| Entradas | `image0`, `image1` `[1,3,512,512]` float32 en [-1,1]; `image_mask` `[1,2]` bool; `lang_tokens` y `lang_mask` `[1,48]` (int64/bool); `state` `[1,32]` normalizado y rellenado con ceros; `noise` `[1,50,32]` normal estándar |
| Salida | `actions` `[1,50,32]`: bloque de 50 acciones normalizadas; las 7 primeras columnas son la acción y el postprocesador las desnormaliza |
| Precisión/fidelidad respecto a float | fp32: 5,99e-07 / 7,15e-06 (media / máx. \|Δ\|); fp16: 7,07e-05 / 6,63e-04; int4: 0,0328 / 0,476 |

## Arquitectura y entrenamiento

Se trata de una política robótica VLA derivada de SmolVLA de LeRobot, ajustada sobre LIBERO y convertida a un único grafo ONNX. El grafo integra la pasada de prefijo del modelo visión-lenguaje junto con la caché de claves/valores, la cabeza de acción con flow matching de todas sus iteraciones y el muestreo de acciones, de modo que una única llamada a `onnxruntime` devuelve un bloque de 50 acciones dado un estado del robot y las imágenes de cámara.

No se detalla en la información disponible el corpus de entrenamiento, el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. La model card sí indica el proceso de cuantización: conversión con la herramienta litetune en tres recetas (`fp32`, `fp16`, `int4`), con verificación offline frente a la política float en torch sobre CPU de un Mac Apple Silicon, ejecutando 10 bloques de acción sobre los 2 primeros episodios reservados de LIBERO. La parte de verificación en bucle cerrado (éxito de tarea en el simulador LIBERO) solo funciona en Linux x86-64 y no se ejecutó sobre estos ficheros, por lo que litetune los marca como `unmeasured` en ese aspecto.

## Capacidades

- Control robótico de manipulación guiado por lenguaje: produce bloques de 50 acciones a partir de dos imágenes de cámara, el estado del robot y una instrucción en lenguaje natural.
- Muestreo por flow matching en una sola pasada de grafo, con la caché de claves/valores incluida.
- Política multimodal que combina dos cámaras (`observation.images.camera1` y `camera2`), con máscara de cámara para indicar cuáles están presentes.
- Manejo de estado del robot proyectado a un vector de 32 dimensiones normalizado y rellenado con ceros.
- Entrada de instrucciones tokenizadas hasta 48 tokens con su máscara de atención.
- Inferencia on-device en CPU mediante `onnxruntime`, sin dependencia de PyTorch en ejecución.
- Tres niveles de precisión seleccionables según restricciones de memoria y fidelidad deseada.

## Casos de uso

- Despliegue on-device de una política de manipulación: el grafo ONNX integra el muestreo completo de acciones, de forma que basta `onnxruntime` en CPU para obtener un bloque de 50 acciones sin instalar PyTorch ni LeRobot.
- Evaluación de precisión y coste en LIBERO: las tres recetas permiten comparar la fidelidad numérica frente a la política float (5,99e-07 en fp32 frente a 0,0328 de media en int4) antes de fijar una precisión para producción.
- Robótica de bajo presupuesto con int4: el grafo pesa 349 MB y está pensado para memoria restringida, útil en equipos embebidos o portátiles donde fp32 (1,63 GB) no cabe.
- Integración en un bucle de control de baja latencia: al agrupar la pasada de prefijo, la caché de claves/valores y todos los pasos de flow matching en un único grafo, se reduce la sobrecarga de lanzamiento y se evita mantener estado de caché en el cliente.
- Validación de la cadena de conversión de políticas: `convert.json` incluye la interfaz del grafo, la paridad frente a la política en torch, las versiones de la cadena de herramientas y el sha256 de cada fichero, lo que facilita auditar reproducibilidad.
- Replicación de la pipeline visión-lenguaje-acción en otro entorno: al documentarse las entradas, las formas, el tokenizador y el pre/postprocesado, resulta una referencia concreta para reaplicar el patrón sobre otras tareas de manipulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clásicos (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos cuantitativos son de paridad frente a la política float y de tasa de éxito en LIBERO:

| Medición | Resultado | Notas |
|---|---|---|
| Paridad offline fp32 (media / máx. \|Δ\|) | 5,99e-07 / 7,15e-06 | 10 bloques de acción, 2 episodios reservados de LIBERO |
| Paridad offline fp16 (media / máx. \|Δ\|) | 7,07e-05 / 6,63e-04 | Mismas condiciones |
| Paridad offline int4 (media / máx. \|Δ\|) | 0,0328 / 0,476 | Mismas condiciones |
| Éxito en LIBERO, fp16 | 0,8150 frente a 0,8200 | 400 episodios por lado; diferencia dentro del margen de resolución estadística (\"cost unresolved\") |
| Éxito en LIBERO, int4 | no medido en este fichero | El fichero de desarrollo de la misma receta dio 0,8400 frente a 0,8350 de referencia; la distancia offline coincide con la observada en este fichero |
| Éxito en LIBERO, fp32 | no medido en esta política | Se midió en un ajuste LoRA hecho por litetune, no en esta política |

## Requisitos de hardware

- Memoria estimada: 1,63 GB en fp32, 815 MB en fp16 y 349 MB en int4, en tamaño de fichero de pesos (`model.onnx` + `model.onnx.data`).
- Ejecución verificada en CPU: la verificación offline se hizo con `onnxruntime` en el CPU de un Mac Apple Silicon.
- GPU: la información disponible no especifica GPU recomendadas ni si cabe en consumer GPU concretas; el int4 de sub-GB sugiere viabilidad en equipos modestos, pero no hay medición publicada.
- Opciones de despliegue: `onnxruntime` con `CPUExecutionProvider` (documentado). No se mencionan vLLM, llama.cpp, Ollama ni TGI; el formato ONNX no corresponde a esos runtimes.
- Latencia y throughput: no disponibles.
- El verificador en bucle cerrado del proyecto exige Linux x86-64; la verificación offline se ejecutó en macOS ARM.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `litetune/smolvla-libero-onnx` | Política VLA en ONNX (fp32/fp16/int4) | no disponible | no disponible (instrucción a 48 tokens) | Paridad offline y éxito en LIBERO para fp16 (0,8150) | Apache-2.0 | Hugging Face (`litetune/...`) |
| `lerobot/smolvla_libero` | Política VLA en PyTorch (modelo base) | no disponible | no disponible | Éxito en LIBERO de referencia: 0,8200 (fp16) | Apache-2.0 | Hugging Face (`lerobot/...`) |
| `SmolVLA` de LeRobot (familia) | Política VLA en PyTorch | no disponible | no disponible | no disponible | no disponible | Repositorio LeRobot |
| `HuggingFaceTB/SmolVLM2-500M-Video-Instruct` | Modelo visión-lenguaje (tokenizador usado) | ~500M | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Verificación en bucle cerrado no realizada sobre estos ficheros: el propio autor marca el éxito en el simulador como `unmeasured`, porque su `verify` en bucle cerrado solo funciona en Linux x86-64.
- El dato de éxito en LIBERO para fp32 y para el int4 de este fichero no procede de esta política, sino de un ajuste relacionado; no debe extrapolarse como medición directa.
- En int4 la desviación máxima frente a la política float llega a 0,476 en acciones normalizadas, frente a 6,63e-04 en fp16; puede afectar la precisión del control en tareas sensibles.
- La entrada exige formas fijas: imágenes a 512 × 512 con relleno, instrucciones rellenadas a 48 tokens, estado a 32 dimensiones y ruido de forma `[1,50,32]`. No hay procesado variable documentado.
- Requisitos de datos: si una cámara no está presente hay que marcar `image_mask` en falso; el pre/postprocesado de la política debe respetarse exactamente para desnormalizar las 7 columnas de acción.
- No hay información sobre sesgos, idiomas soportados, ni comportamiento fuera de las tareas de LIBERO; la generalización a otros entornos no está demostrada.
- Licencia Apache-2.0: se indica que estos ficheros son modificados respecto al modelo base (conversión a ONNX y cuantización), y `convert.json` documenta el detalle de cada carpeta.
- Los repositorios descargados son escasos (0 descargas, 0 likes) y recientes, por lo que la validación comunitaria es inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litetune/smolvla-libero-onnx
- Modelo base: https://huggingface.co/lerobot/smolvla_libero
- Herramienta litetune: https://litetune.dev
- Repositorio litetune: https://github.com/DenisovAV/litetune
- Mediciones: https://github.com/DenisovAV/litetune/blob/main/MEASUREMENTS.md
- Documentación de tareas (Robot actions): https://github.com/DenisovAV/litetune/blob/main/docs/tasks.md
- Tokenizador: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct
