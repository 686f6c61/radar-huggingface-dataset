# mobilint/YOLOv5n-face

## Resumen

YOLOv5n-face es una variante especializada en deteccion de rostros del modelo YOLOv5n, publicada por Mobilint como un artefacto cuantizado y compilado para su acelerador ARIES-RB. Deriva del proyecto open source deepcam-cn/yolov5-face, una implementacion de YOLOv5 orientada a la deteccion de puntos faciales y rostros, y se distribuye en formato MXQv7 (el formato propietario de Mobilint), no en pesos estandar de PyTorch ni ONNX, pese a que la etiqueta del repositorio incluye `onnx`.

El modelo resuelve un problema acotado: la deteccion de rostros en imagenes con alta precision en el subconjunto "hard" del benchmark WIDER FACE. Su relevancia practica radica en que Mobilint publica, junto con los pesos compilados, los resultados de su release check (version 1.5.1, run `20261205T091459Z-21b33fef`, toolchain `2ce0bc8a4676`) sobre 3226 muestras de WIDER FACE, con un hard AP de 0,80434 y una retencion del 99,52 % respecto al modelo de referencia. Es, por tanto, un artefacto de despliegue para hardware especifico mas que un modelo de proposito general.

El repositorio tiene un tamano de 0,0 GB (el fichero MXQ ocupa 4 244 690 bytes, aproximadamente 4,05 MiB), lo que confirma que se trata de un modelo muy ligero, coherente con la variante "n" (nano) de la familia YOLOv5. No se dispone de informacion sobre idiomas, datos de entrenamiento ni parametros exactos en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv5n (familia YOLOv5, variante nano), derivada de deepcam-cn/yolov5-face |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible como lista; el artefacto se distribuye ya cuantizado/compilado en formato MXQv7 |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | GPL-3.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint); el repo incluye etiqueta `onnx` pero la model card solo describe el MXQ |

Datos adicionales del release check:

| Parametro | Valor |
|---|---|
| Variante | vision-preset-reeval-a2 |
| Release / run / toolchain | 1.5.1 / `20261205T091459Z-21b33fef` / `2ce0bc8a4676` |
| Modos de core soportados | single, multi, global4, global8 |
| Esquema de inferencia | all |
| Tamano del fichero | 4 244 690 bytes (~4,05 MiB) |
| SHA-256 | `124ec26ba369ed6a2e4123055551773a33d8d43f0e4f472f482e827b4003bd07` |
| Dataset de evaluacion | WIDER FACE, split val, 3226 muestras |
| Metrica principal | hard_ap = 0,80434 (protocolo widerface/widerface-hard-ap@1) |
| Retencion | 99,52 % en hard_ap |

## Arquitectura y entrenamiento

La arquitectura corresponde a YOLOv5n, un detector de una sola etapa (single-stage) de tipo convolutional con backbone CSP y cuello PANet, en su configuracion "nano". La variante face de deepcam-cn/yolov5-face anade cabeceras especificas para deteccion de rostros y puntos faciales sobre la base de YOLOv5. La model card no detalla el numero de capas, canales ni parametros del modelo concreto.

No hay informacion en la model card sobre el dataset de entrenamiento, el numero de tokens o imagenes, la composicion de los datos, ni sobre si se aplico RLHF, DPO o tecnicas equivalentes (no aplicables a un detector). Lo que si se documenta es el proceso de cuantizacion y compilacion: el modelo se distribuye como artefacto MXQv7 generado por la toolchain de Mobilint, con un esquema de inferencia `all` y soporte para cuatro modos de core (single, multi, global4, global8). La relacion con el modelo base se declara como `quantized`, y la retencion de precision del 99,52 % en hard AP indica que la cuantizacion apenas degrada la metrica respecto al modelo de referencia evaluado en el mismo protocolo.

## Capacidades

- Deteccion de rostros en imagenes, con evaluacion especifica sobre el subconjunto hard de WIDER FACE (rostros pequenos, ocluidos o en condiciones dificiles).
- Salida de tipo object-detection (cajas delimitadoras), segun el pipeline declarado `object-detection`.
- Inferencia compilada para el acelerador ARIES-RB de Mobilint, con seleccion de modo de core (single, multi, global4, global8).
- No dispone de generacion de texto, razonamiento, codigo, matematicas ni capacidades multilingues.
- No se documenta soporte de tool calling, function calling ni comportamiento de agente.
- No se documenta vision multimodal ni modo de razonamiento (thinking).

## Casos de uso

- Control de acceso y verificacion de presencia: el modelo detecta rostros en el flujo de una camara y alimenta una etapa posterior de reconocimiento o comparacion. Su tamano (~4 MiB) y su compilacion para ARIES-RB permiten ejecutarlo en dispositivos de borde con presupuesto de memoria muy reducido.
- Analisis de aforo y conteo de personas en espacios publicos: al detectar rostros en lugar de cuerpos completos, funciona en escenas con oclusion parcial o encuadres cerrados; el hard AP de 0,804 en WIDER FACE es relevante porque estos escenarios suelen incluir rostros pequenos y parcialmente ocultos.
- Anonimizacion automatica de imagenes: deteccion de rostros como paso previo al desenfoque o pixelado en pipelines de publicacion de material audiovisual, donde la licencia GPL-3.0 debe revisarse antes de integrarlo en productos propietarios.
- Moderacion de contenido en plataformas: localizacion de rostros para aplicar politicas de privacidad o para marcar contenido sensible antes de la revision humana.
- Preprocesado para reconocimiento facial: generacion de recortes alineados que alimentan un modelo de identificacion o verificacion posterior, reduciendo el coste computacional al limitar el analisis a las regiones detectadas.
- Fotografia y edicion automatizada: deteccion de caras para enfoque automatico, recorte inteligente o seleccion de la mejor toma en aplicaciones de captura.
- Investigacion en vision por computador: linea base ligera para experimentos de deteccion de rostros en el subconjunto hard de WIDER FACE, con metricas reproducibles publicadas (hard_ap 0,80434, 3226 muestras, hashes de anotaciones y lista de muestras).

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Contexto |
|---|---|---|---|
| WIDER FACE (val, all-3226) | hard_ap | 0,80434 | Release check 1.5.1, run `20261205T091459Z-21b33fef`, toolchain `2ce0bc8a4676` |
| WIDER FACE (val, all-3226) | retencion hard_ap | 99,52 % | Respecto al modelo de referencia en el mismo protocolo |

No se han publicado en la informacion disponible resultados de easy AP, medium AP, latencia ni throughput, ni comparativas con otros detectores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el fichero MXQ ocupa 4 244 690 bytes (~4,05 MiB), por lo que el modelo cabe holgadamente en cualquier GPU consumer, pero el formato MXQv7 esta pensado para el acelerador ARIES-RB de Mobilint y no para GPUs estandar.
- GPU recomendadas: no disponible. El artefacto esta compilado para ARIES-RB; no se documenta ejecucion en A100, H100, RTX 4090 ni otras GPU.
- Cabe en GPU consumer: si se dispusiera de una version ONNX o PyTorch del modelo base, si; con el artefacto MXQv7 distribuido, no hay informacion de soporte fuera de ARIES-RB.
- Opciones de despliegue: toolchain de Mobilint (release 1.5.1) sobre ARIES-RB, con modos de core single, multi, global4 y global8. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv5n-face (Mobilint, MXQv7) | no disponible | no aplica | hard_ap 0,80434 en WIDER FACE (3226 muestras) | GPL-3.0 | Hugging Face, compilado para ARIES-RB |
| YOLOv5n-face (deepcam-cn, modelo base) | no disponible | no aplica | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | GitHub deepcam-cn/yolov5-face |
| Otros detectores de rostros (p. ej. RetinaFace, SCRFD) | no disponible | no aplica | no disponible en la informacion proporcionada | no disponible | no disponible |

La unica comparativa documentada es la retencion del 99,52 % en hard AP frente al modelo de referencia del propio release check. No hay datos suficientes para comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- El artefacto distribuido esta en formato MXQv7, propietario de Mobilint, y compilado para el acelerador ARIES-RB; no es directamente utilizable en GPUs convencionales ni en frameworks estandar sin pasar por la toolchain del fabricante.
- La licencia GPL-3.0 impone obligaciones de copyleft: integrar el modelo en un producto propietario requiere analisis legal, ya que puede obligar a liberar el codigo derivado.
- No se documentan sesgos del modelo; al ser un detector de rostros entrenado sobre WIDER FACE, es previsible un rendimiento desigual segun iluminacion, angulo, oclusion y resolucion, pero no hay datos publicados al respecto en la informacion disponible.
- Riesgo de falsos positivos y falsos negativos no cuantificado fuera del protocolo hard AP; no se publican metricas de easy ni medium AP.
- El modelo detecta rostros, no identidades: no realiza reconocimiento facial ni verificacion.
- No hay informacion sobre el dataset de entrenamiento, por lo que no se puede evaluar el cumplimiento de requisitos regulatorios (por ejemplo, RGPD) en aplicaciones de tratamiento de imagenes de personas.
- El repositorio tiene 5 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion comunitaria.
- No se documenta soporte multilingue ni de texto porque el modelo no procesa lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLOv5n-face
- Repositorio del modelo base: https://github.com/deepcam-cn/yolov5-face
- Carpeta de artefactos en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/face_detection/YOLOv5n_face
- Dataset de evaluacion: WIDER FACE (split val, all-3226), sin enlace directo en la informacion proporcionada.
