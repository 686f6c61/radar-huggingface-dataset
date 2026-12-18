# extended-body/LFM2.5-VL-450M-Hand-Analysis

## Resumen

LFM2.5-VL-450M-Hand-Analysis es un modelo vision-language de 450 millones de parametros desarrollado por el usuario extended-body como un fine-tune de luksamuk/LFM2.5-VL-450M-Hand-Tracking, que a su vez deriva de LiquidAI/LFM2.5-VL-450M-Extract. El modelo resuelve una tarea concreta: localizar las manos en una imagen y determinar si cada una esta abierta (dedos extendidos) o cerrada (punio), devolviendo la respuesta en JSON con bounding boxes normalizados.

Su relevancia practica radica en que esta disenado para ejecutarse en tiempo real en un portatil mediante llama.cpp (aproximadamente 200 ms por fotograma de webcam en un Apple M5), lo que lo hace adecuado para aplicaciones de robotica de bajo coste, como controlar un brazo robotico a partir de la posicion y el estado de la mano captada por una camara.

El modelo es un drop-in replacement del modelo upstream: mantiene el mismo prompt ("Detect all hands in the image.") y el mismo formato de cajas, anadiendo el campo `state` con valores "open" o "closed". Solo soporta ingles y se distribuye bajo licencia lfm1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2.5-VL (vision-language, tipo lfm2_vl) con adaptador LoRA sobre el modelo base |
| Parametros totales | 450M (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF para LLM) y F16 (GGUF para encoder de vision y proyector); bf16 en safetensors |
| Idiomas soportados | ingles (en) |
| Licencia | lfm1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | safetensors (bf16), GGUF (Q8_0 y F16) |

## Arquitectura y entrenamiento

El modelo es un fine-tune LoRA de luksamuk/LFM2.5-VL-450M-Hand-Tracking (revision df269e8), que a su vez es un LoRA fine-tune de LiquidAI/LFM2.5-VL-450M-Extract. La arquitectura subyacente es LFM2.5-VL, un modelo vision-language de la familia LFM2 de LiquidAI, con pipeline image-text-to-text. El modelo upstream solo proporcionaba bounding boxes de manos; este fine-tune anade la clasificacion del estado de la mano (abierta o cerrada).

Los datos de entrenamiento provienen del sample publico de HaGRID en 384p, cj-mills/hagrid-sample-30k-384p (31.833 fotos de personas realizando 18 gestos, con una caja por mano). Para la tarea de estado, se etiquetaron como manos abiertas los gestos `palm`, `stop` y `stop_inverted`, y como manos cerradas el gesto `fist`. Se excluyeron las fotos que mostraban manos en otros gestos o en el gesto relajado `no_gesture` de HaGRID. El modelo upstream habia sido entrenado solo con fotos de punio de HaGRID (11.422 muestras), por lo que nunca habia visto manos abiertas.

El repositorio incluye el codigo de reproduccion: `prepare_hagrid.py`, `finetune.py`, `export_gguf.sh` y el directorio `hand_analysis/`.

## Capacidades

- Deteccion de manos en imagenes con salida en JSON: lista de objetos con `label`, `bbox` y `state`.
- Clasificacion del estado de cada mano: `"open"` (dedos extendidos) o `"closed"` (punio).
- Bounding boxes normalizados `[x1, y1, x2, y2]` como fracciones del ancho y alto de la imagen (0 a 1).
- Ordenacion de manos de izquierda a derecha; devuelve `[]` cuando no hay manos visibles.
- Salida determinista con `temperature: 0` y `do_sample=False`.
- Compatibilidad drop-in con el modelo upstream: el codigo que solo lee `bbox` sigue funcionando.
- Soporte de inferencia en tiempo real via llama.cpp (aproximadamente 200 ms por fotograma de webcam en Apple M5).
- Soporte en transformers (requiere transformers>=5, torch y torchvision).
- No dispone de tool calling, modo thinking, audio ni capacidades de agente multi-paso.

## Casos de uso

- Control de brazo robotico por webcam: la posicion de la mano guia el brazo y el estado abierto/cerrado abre o cierra la pinza. Es el caso de uso para el que fue construido, y su latencia de aproximadamente 200 ms por fotograma en Apple M5 lo hace viable en bucle de control en tiempo real.
- Interfaces gestuales para aplicaciones de escritorio: detectar si el usuario abre o cierra la mano para activar acciones (por ejemplo, abrir/cerrar un panel o confirmar una seleccion) en imagenes de 640x480 de webcam.
- Robotica educativa y prototipado: al ejecutarse en un portatil con llama.cpp y requerir solo un modelo de 450M en Q8_0, permite montar demos de interaccion mano-robot sin GPU dedicada.
- Analisis de gestos en grabaciones: procesar fotogramas de video para extraer series temporales de posicion y estado de manos, util en estudios de interaccion o ergonomia.
- Automatizacion de pruebas de camaras y pipelines de vision: validar que un sistema de captura detecta manos y las clasifica correctamente en imagenes de resolucion webcam, usando la salida JSON como asercion.
- Integracion en pipelines de vision con transformers: reentrenar o ajustar el modelo con `finetune.py` sobre datos propios de manos, ya que se distribuyen los pesos en bf16 y el codigo de entrenamiento.
- Filtrado previo en sistemas de videollamada o presencia: detectar si hay manos visibles y en que estado para disparar acciones ligeras sin enviar imagenes a la nube.

## Benchmarks y rendimiento

Evaluacion sobre 400 fotogramas reservados de HaGRID (personas no vistas en entrenamiento: 288 manos y 112 fotogramas sin mano). Una caja predicha cuenta como acierto si su IoU con la mano real es al menos 0,3.

| Metrica | Hand-Tracking (inicio) | Hand-Analysis |
|---|---|---|
| Manos encontradas | 86,8% (250/288) | 94,4% (272/288) |
| Cajas predichas sobre una mano | 83,9% (250/298) | 94,4% (272/288) |
| IoU medio de las manos encontradas | 0,54 | 0,63 |
| Abierta/cerrada correcta (sobre manos encontradas) | n/a | 99,3% (270/272) |
| Fotogramas sin mano respondidos con `[]` | 100% (112/112) | 100% (112/112) |
| Respuestas que no son JSON valido | 0% | 0% |

Estas puntuaciones corresponden al modelo en bf16 ejecutado con transformers; el GGUF Q8_0 no se evaluo por separado. Todos los fotogramas son fotos de HaGRID, por lo que cabe esperar numeros inferiores con camaras, iluminacion y manos propias.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo tiene 450M parametros y el repo ocupa 1,5 GB, por lo que en Q8_0 el LLM y el proyector F16 caben en memoria de un portatil Apple M5, segun el autor.
- GPU recomendadas: no disponible; el autor reporta ejecucion en tiempo real en Apple M5 con llama.cpp (aproximadamente 200 ms por fotograma de webcam).
- Cabe en GPU consumer: si, segun la afirmacion del autor de ejecucion en portatil con Apple M5; no se detallan modelos concretos de GPU NVIDIA o AMD.
- Opciones de despliegue: llama.cpp (llama-server con `LFM2.5-VL-450M-Hand-Analysis-Q8_0.gguf` y `mmproj-LFM2.5-VL-450M-Hand-Analysis-F16.gguf`), transformers>=5 con torch y torchvision.
- Latencia y throughput estimados: aproximadamente 200 ms por fotograma de webcam en Apple M5 con llama.cpp; no se reportan mas cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-VL-450M-Hand-Analysis | 450M | Deteccion de manos + estado abierta/cerrada | no disponible | lfm1.0 | Hugging Face (safetensors + GGUF) |
| luksamuk/LFM2.5-VL-450M-Hand-Tracking | 450M | Deteccion de manos (solo bbox) | no disponible | no disponible | Hugging Face |
| LiquidAI/LFM2.5-VL-450M-Extract | 450M | Vision-language general (extraccion) | no disponible | no disponible | Hugging Face |

El modelo anade la clasificacion de estado (99,3% de acierto sobre manos encontradas) y mejora la deteccion respecto a su modelo de partida (94,4% frente a 86,8% de manos encontradas, IoU medio 0,63 frente a 0,54). No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con fotos de HaGRID; cabe esperar rendimiento inferior con camaras, iluminacion y manos distintas a las del dataset.
- Solo soporta ingles; el prompt y la salida estan disenados en ingles.
- Disenado para imagenes de tamano webcam (640x480); no se garantiza su comportamiento en resoluciones mayores.
- El orden de entrada importa: la imagen debe enviarse antes que el texto; con el texto primero, el modelo upstream reporta detecciones falsas.
- Las puntuaciones de evaluacion corresponden al modelo en bf16 con transformers; el GGUF Q8_0 no se evaluo por separado.
- La licencia lfm1.0 (license: other) impone restricciones que deben revisarse antes de uso comercial; no se detallan los terminos en la informacion disponible.
- El recuento de parametros de 450M no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM.
- Riesgo de alucinacion en imagenes fuera de distribucion (manos parcialmente ocultas, gestos no contemplados) no cuantificado en la informacion disponible.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/extended-body/LFM2.5-VL-450M-Hand-Analysis
- Modelo base (Hand-Tracking): https://huggingface.co/luksamuk/LFM2.5-VL-450M-Hand-Tracking
- Modelo base original (LFM2.5-VL-450M-Extract): https://huggingface.co/LiquidAI/LFM2.5-VL-450M-Extract
- Dataset de entrenamiento: https://huggingface.co/datasets/cj-mills/hagrid-sample-30k-384p
- Dataset del modelo upstream: https://huggingface.co/datasets/luksamuk/hand-tracking-vlm-dataset
- Paper (arXiv:2511.23404): https://arxiv.org/abs/2511.23404
