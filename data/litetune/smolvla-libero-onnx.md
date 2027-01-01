# litetune/smolvla-libero-onnx

## Resumen

SmolVLA es un modelo compacto de vision-lenguaje-accion (VLA) para robotica, desarrollado en el ecosistema LeRobot de Hugging Face. Esta ficha corresponde a la variante `litetune/smolvla-libero-onnx`, una conversion a ONNX Runtime del checkpoint `lerobot/smolvla_libero`, que a su vez es un policy de robot entrenado a partir de `lerobot/smolvla_base` sobre el dataset `lerobot/libero`.

El modelo recibe dos imagenes de camara, el estado del robot (8 valores) y una instruccion en lenguaje natural, y devuelve los siguientes 50 pasos de accion (7 valores cada uno). Su relevancia radica en que permite ejecutar policies de robotica en dispositivos con recursos limitados, sin necesidad de PyTorch, mediante ONNX Runtime en tres precisiones: fp32 (1,63 GB), fp16 (815 MB) e int4 (349 MB).

La conversion ha sido realizada por litetune con `litetune convert onnx`, y el propio autor proporciona metricas de paridad frente al policy original en PyTorch, medidas sobre la CPU de un Apple M5 Pro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo VLA (vision-lenguaje-accion) basado en SmolVLA con flujo de matching para muestreo de acciones |
| Parametros totales | No disponible (tamano del artefacto: 2,8 GB el repo completo; 1,63 GB en fp32) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (instruccion tokenizada con maximo de 48 tokens; horizonte de accion de 50 pasos) |
| Tipos de cuantizacion | fp32, fp16, int4 (GPTQ con escalas) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx` + `model.onnx.data`), normalizadores en safetensors |

## Arquitectura y entrenamiento

SmolVLA es un modelo de vision-lenguaje-accion que combina un codificador visual con un modelo de lenguaje y un modulo de generacion de acciones basado en flow matching. El policy original (`lerobot/smolvla_libero`) fue entrenado con LeRobot a partir de `lerobot/smolvla_base` sobre el dataset `lerobot/libero`. El tokenizador asociado en el ejemplo de uso es el de `HuggingFaceTB/SmolVLM2-500M-Video-Instruct`.

La conversion a ONNX se ha realizado con `litetune convert onnx` a partir de la revision `1611e7bf` de `lerobot/smolvla_libero`. Cada carpeta de cuantizacion contiene un unico grafo `model.onnx` que engloba todo el muestreador de acciones, junto con los ficheros de normalizacion del policy y un `convert.json` con la interfaz del grafo, la paridad frente a PyTorch y el sha256 de cada fichero. La cuantizacion int4 emplea GPTQ con escalas.

La interfaz del grafo espera `image0` e `image1` en `[1, 3, 512, 512]` float32 en el rango [-1, 1], `image_mask` de forma `[1, 2]` booleana, `lang_tokens` y `lang_mask` en `[1, 48]`, `state` normalizado y rellenado a `[1, 32]` float32, y `noise` de forma `[1, 50, 32]` con distribucion normal estandar como arranque del flow matching. La salida `actions` tiene forma `[1, 50, 32]`, donde las 7 primeras columnas son la accion.

## Capacidades

- Generacion de acciones de robot a partir de observaciones visuales, estado del robot e instruccion en lenguaje natural.
- Politica de control multi-horizonte: devuelve 50 acciones por inferencia, 7 valores cada una.
- Procesamiento de dos camaras simultaneas (`observation.images.camera1` y `camera2`) con mascara de presencia.
- Comprension de instrucciones en lenguaje natural tokenizadas con SmolVLM2-500M-Video-Instruct.
- Inferencia determinista dado el mismo ruido de flow matching: la misma entrada de ruido produce las mismas acciones.
- Ejecucion en ONNX Runtime sin dependencia de PyTorch.
- Tres niveles de precision intercambiables (fp32, fp16, int4) con metricas de paridad documentadas.
- Soporte de ejecucion en CPU (probado en Apple M5 Pro).
- No disponible: tool calling, capacidades de agente, razonamiento multi-paso, otras capacidades multimodales distintas de vision.

## Casos de uso

- Manipulacion robotica en brazos de laboratorio: el modelo genera los 50 pasos de accion siguientes a partir de dos camaras y una instruccion como "put the bowl on the plate", adecuado para tareas de pick-and-place en entornos controlados como LIBERO.
- Despliegue en robotica de bajo coste: la variante int4 (349 MB) permite ejecutar el policy en dispositivos embebidos o CPU sin GPU, gracias a ONNX Runtime y a la ausencia de dependencia de PyTorch.
- Evaluacion offline de policies: el formato ONNX con paridad medida frente a PyTorch permite comparar acciones entre implementaciones en pipelines de validacion automatizados.
- Integracion en simuladores: al aceptar imagenes de 256 x 256 (LIBERO) y devolver tensores NumPy, el modelo se puede conectar directamente a entornos de simulacion para evaluar tareas de manipulacion.
- Prototipado en portatiles: la variante fp16 (815 MB) permite ejecutar el policy en portatiles con Apple Silicon o CPU moderna, util para desarrollo e iteracion rapida de instrucciones.
- Control multi-horizonte con replanteo periodico: los 50 pasos de accion por inferencia permiten reducir la frecuencia de llamada al modelo en bucles de control a baja frecuencia.
- Investigacion en VLA: como punto de partida reproducible sobre `lerobot/smolvla_libero`, permite experimentar con cuantizacion y despliegue ONNX en entornos de investigacion academica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas en la informacion disponible. El autor si documenta metricas de paridad de acciones frente al policy original en PyTorch, medidas con `litetune verify` sobre 10 chunks de accion de 2 episodios de LIBERO retenidos, en unidades de accion normalizadas y ejecutadas en CPU de Apple M5 Pro:

| Precision | Diferencia media | Diferencia maxima | Bytes (`model.onnx` + `.data`) |
|---|---|---|---|
| fp32 | 5,99e-07 | 7,15e-06 | 1.626.862.216 |
| fp16 | 7,07e-05 | 0,000663 | 814.632.889 |
| int4 | 0,033 | 0,48 | No disponible en la informacion (carpeta de 349 MB) |

## Requisitos de hardware

- VRAM/tamano en disco segun cuantizacion: 1,63 GB en fp32, 815 MB en fp16 y 349 MB en int4 (carpetas completas con normalizadores).
- GPU recomendadas: no disponible; el autor solo documenta ejecucion en CPU.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos ~2 GB de memoria libre para la variante fp32, y en GPUs de gama baja o integradas para fp16 e int4.
- Opciones de despliegue: ONNX Runtime 1.32.0 (probado en CPU de Apple M5 Pro con `CPUExecutionProvider`); no se documentan otros backends.
- Latencia y throughput: no disponibles.
- Dependencias del quick start: `onnxruntime==1.32.0`, `transformers`, `pillow`, `safetensors`, `huggingface_hub` y el tokenizador de `HuggingFaceTB/SmolVLM2-500M-Video-Instruct`.

## Comparativa con modelos similares

| Modelo | Formato | Precisiones | Tamano | Licencia | Notas |
|---|---|---|---|---|---|
| litetune/smolvla-libero-onnx | ONNX | fp32, fp16, int4 | 1,63 GB / 815 MB / 349 MB | Apache-2.0 | Conversion ONNX del policy LIBERO, paridad medida frente a PyTorch |
| lerobot/smolvla_libero | PyTorch (LeRobot) | No disponible | No disponible | No disponible en la informacion | Policy original del que deriva esta conversion |
| lerobot/smolvla_base | No disponible | No disponible | No disponible | No disponible en la informacion | Modelo base sobre el que se entreno el policy LIBERO |

No se dispone de datos de otros modelos VLA comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en el dataset LIBERO y en instrucciones de manipulacion; no es un modelo de proposito general.
- La cuantizacion int4 introduce una diferencia maxima de 0,48 en unidades de accion normalizadas frente al policy original, lo que puede afectar a la precision del control en tareas sensibles; fp16 reduce la diferencia maxima a 0,000663.
- La ventana de instruccion esta limitada a 48 tokens y el horizonte de accion a 50 pasos; entradas mas largas se truncan.
- El preprocesado de imagenes asume fotogramas cuadrados; para fotogramas no cuadrados, LeRobot rellena por la izquierda y arriba antes de redimensionar, comportamiento que debe replicarse manualmente.
- Solo se ha probado ONNX Runtime 1.32.0 en CPU de Apple M5 Pro; el rendimiento en GPU y otros backends no esta verificado.
- No se documentan sesgos del modelo ni evaluaciones de robustez fuera de LIBERO.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y el dataset de origen pueden tener sus propias condiciones que conviene revisar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de una conversion reciente sin adopcion publica verificable.

## Enlaces

- Hugging Face: https://huggingface.co/litetune/smolvla-libero-onnx
- Policy original: https://huggingface.co/lerobot/smolvla_libero
- Pagina del modelo en litetune: https://litetune.dev/models/robots/smolvla
- Repositorio litetune: https://github.com/DenisovAV/litetune
- Web de litetune: https://litetune.dev
- Tokenizador de referencia: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct
