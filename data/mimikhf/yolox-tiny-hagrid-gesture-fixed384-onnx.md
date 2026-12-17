# mimikHF/yolox-tiny-hagrid-gesture-fixed384-onnx

## Resumen

YOLOX-tiny hand-gesture detector es un modelo de deteccion de objetos en formato ONNX especializado en reconocimiento de gestos de mano, entrenado sobre el subconjunto `hagrid-sample-30k-384p` del dataset HaGRID. El modelo original fue desarrollado por cj-mills a partir de la arquitectura YOLOX de Megvii, y esta version concreta ha sido re-alojada por mimikHF con una unica modificacion tecnica: fijar la forma de entrada a 1×3×384×384 en lugar de mantenerla dinamica.

El cambio responde a un problema de despliegue en el backend AMD GPU de ONNX Runtime con MIGraphX, donde el compilador de grafo requiere un tamano de entrada fijo antes de ejecutar. Con la entrada dinamica original, la compilacion solo podia ocurrir al recibir el primer fotograma de camara, provocando una pausa de aproximadamente 45 segundos; al fijar la entrada al tamano de entrenamiento, el modelo se compila en la carga y el resultado puede cachearse entre arranques. Los pesos no se han modificado, por lo que las detecciones son identicas.

Es relevante como ejemplo de adaptacion de modelos de vision para inferencia en hardware AMD, y como detector ligero (variante tiny de YOLOX) para control por gestos en tiempo real con 19 clases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOX (variante tiny), detector anchor-free con cabeza desacoplada |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (tag indica base_model quantized, pero no se detalla el esquema) |
| Idiomas soportados | no disponible (modelo de vision, sin texto) |
| Licencia | hagrid-public-license-by-sa-variant (variante de CC BY-SA 4.0); pesos originales MIT (cj-mills) y arquitectura Apache-2.0 (Megvii) |
| Formato de pesos | ONNX (`hagrid-sample-30k-384p-yolox_tiny_fixed384.onnx`) |

## Arquitectura y entrenamiento

YOLOX es un detector de objetos anchor-free que sustituye las cabezas acopladas clasicas de YOLO por una cabeza desacoplada (una rama para clasificacion y otra para regresion de caja) y emplea asignacion dinamica de etiquetas (SimOTA). La variante tiny reduce la profundidad y el ancho del backbone para minimizar coste computacional, orientandose a inferencia en dispositivos con recursos limitados.

El modelo fue entrenado por cj-mills sobre el subconjunto `hagrid-sample-30k-384p` del dataset HaGRID (30.000 imagenes a 384p), un corpus de gestos de mano con 19 clases. No se dispone de informacion sobre numero total de tokens o imagenes efectivas, composicion exacta del dataset, ni sobre si se aplicaron tecnicas de ajuste fino adicionales. La unica modificacion introducida por mimikHF es la fijacion de la forma de entrada a 1×3×384×384 para permitir compilacion estatica en MIGraphX; los pesos permanecen sin cambios.

## Capacidades

- Deteccion de objetos en imagen con salida YOLOX (cajas, objectness y puntuaciones por clase).
- Reconocimiento de 19 clases de gestos de mano: call, dislike, fist, four, like, mute, no_gesture, ok, one, palm, peace, peace_inverted, rock, stop, stop_inverted, three, three2, two_up, two_up_inverted.
- Entrada fija RGB float32 de 1×3×384×384, con letterboxing (padding 114) y escalado a [0, 1].
- Umbrales sugeridos: confianza 0,45 e IoU 0,45.
- Inferencia en ONNX Runtime, con soporte especifico para el backend AMD GPU via MIGraphX.
- No dispone de capacidades de texto, tool calling, agentes, vision generativa ni multilingues: es exclusivamente un detector de vision.

## Casos de uso

- Control por gestos en aplicaciones de escritorio o kiosco: el modelo detecta gestos como `palm`, `stop` o `peace` en fotogramas de camara y permite mapearlos a acciones de interfaz; su tamano tiny y la entrada fija de 384×384 facilitan inferencia en tiempo real.
- Demostraciones en hardware AMD: gracias a la compilacion estatica con MIGraphX, es adecuado para showcases y demos (como el mimOE RoboPro en CES 2026) donde se necesita arranque rapido sin pausa de compilacion en el primer fotograma.
- Automatizacion de presentaciones: deteccion de `peace_inverted`, `stop_inverted` o `two_up` para pasar diapositivas o activar funciones sin perifericos.
- Accesibilidad: reconocimiento de gestos para personas con movilidad reducida que necesiten controlar dispositivos mediante comandos visuales.
- Analisis de interaccion en video: procesado offline de grabaciones para etiquetar segmentos donde aparecen gestos concretos, con umbrales ajustables de confianza e IoU.
- Filtrado de falsos positivos en pipelines de vision: la clase `no_gesture` permite descartar fotogramas sin gesto relevante antes de etapas posteriores mas costosas.
- Prototipado rapido en CPU o GPU: al ser un ONNX tiny, puede integrarse en pipelines existentes de ONNX Runtime sin reentrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano tiny de YOLOX y la entrada 384×384, el modelo es muy ligero y cabe con holgura en GPUs consumer, aunque no se proporcionan cifras concretas.
- GPU recomendadas: el caso de uso documentado es AMD GPU con ONNX Runtime + MIGraphX; no se especifican modelos concretos.
- Compatibilidad con GPU consumer: si, previsiblemente, dado el caracter tiny del modelo, aunque no se detallan modelos verificados.
- Opciones de despliegue: ONNX Runtime (con backend MIGraphX para AMD GPU); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision.
- Latencia y throughput: no disponibles; se menciona que la compilacion estatica elimina una pausa de aproximadamente 45 segundos en el primer fotograma en MIGraphX, pero no se dan cifras de inferencia por fotograma.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOX-tiny HaGRID fixed384 (este) | no disponible | no aplica | no disponible | HaGRID public license (variante CC BY-SA 4.0) | ONNX en Hugging Face |
| cj-mills/yolox-hagrid-onnx (original) | no disponible | no aplica | no disponible | MIT (pesos) + Apache-2.0 (YOLOX) | ONNX en Hugging Face |
| Otras variantes YOLOX (s, m, l, x) sobre HaGRID | no disponible | no aplica | no disponible | Apache-2.0 (arquitectura) | Repositorio YOLOX |

La comparativa se limita al modelo original de cj-mills, del que este deriva con la unica diferencia de la forma de entrada fija. No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas.

## Limitaciones y advertencias

- El modelo no es de mimikHF: es un re-alojamiento del modelo de cj-mills; los creditos y avisos de licencia deben mantenerse.
- Licencia HaGRID: variante de CC BY-SA 4.0 con atribucion y condiciones reservadas; el paper de HaGRIDv2 (arXiv 2412.01508) describe esa release como de uso no comercial en investigacion, por lo que conviene verificar los terminos upstream antes de un uso comercial.
- Entrada fija a 384×384: cualquier imagen debe redimensionarse con letterbox (padding 114); no admite resoluciones dinamicas sin recompilar o reexportar.
- Rendimiento especifico en MIGraphX: la mejora documentada es el arranque (elimina la pausa de ~45 s), no se reportan mejoras de throughput.
- Riesgo de falsos positivos y negativos en gestos visualmente similares (por ejemplo, `peace` frente a `peace_inverted`, o `three` frente a `three2`), mitigable ajustando los umbrales de confianza e IoU.
- Sin datos publicados de precision, recall o mAP sobre HaGRID en la informacion disponible.
- Modelo de vision sin capacidades de texto; no debe emplearse para tareas de lenguaje.
- Descargas y likes registrados: 0 en el momento de la consulta; no hay evidencia de adopcion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/mimikHF/yolox-tiny-hagrid-gesture-fixed384-onnx
- Modelo base: https://huggingface.co/cj-mills/yolox-hagrid-onnx
- Repositorio YOLOX (Megvii): https://github.com/Megvii-BaseDetection/YOLOX
- Dataset HaGRID: https://github.com/hukenovs/hagrid
- Licencia HaGRID: https://github.com/hukenovs/hagrid/blob/master/license/en_us.pdf
- Paper HaGRID (arXiv 2206.08219): https://arxiv.org/abs/2206.08219
- Paper HaGRIDv2 (arXiv 2412.01508): https://arxiv.org/abs/2412.01508
