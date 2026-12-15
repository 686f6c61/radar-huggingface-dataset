# edmondskender/gesten-detektor

## Resumen

`edmondskender/gesten-detektor` es un detector de objetos basado en Faster R-CNN con backbone ResNet-18, exportado en formato ONNX y publicado por el usuario edmondskender. Su tarea es localizar manos en una imagen y clasificar la gesticulación asociada en seis clases (`like`, `dislike`, `peace`, `palm`, `fist`, `ok`) más una clase adicional `no_gesture` para manos sin gesto reconocible. No es un modelo de lenguaje: es un modelo de visión por computador de proposito especifico para reconocimiento de gestos manuales.

El modelo se entrena sobre una muestra reducida del dataset HaGRID (7.433 imagenes de `cj-mills/hagrid-sample-30k-384p`), con el backbone inicializado con pesos de ImageNet y el detector ajustado con imagenes de gestos. Su relevancia practica reside en que ofrece un pipeline ligero (0,2 GB de repo, inferencia en CPU a 96 ms por imagen en un i5-12500H con 2 hilos) para integraciones de control por gestos, accesibilidad o analisis de video sin necesidad de GPU.

La licencia es CC BY-SA 4.0, lo que condiciona el uso comercial y obliga a compartir derivados bajo la misma licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Faster R-CNN con backbone ResNet-18 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos ya en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision; clases en ingles) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (`model.onnx`) |

## Arquitectura y entrenamiento

El modelo es un Faster R-CNN de dos etapas con ResNet-18 como extractor de caracteristicas. Solo el backbone se inicializo con pesos preentrenados de ImageNet; la cabeza detectora y el clasificador de gestos se entrenaron desde cero con imagenes de gestos. La entrada es un tensor `float32` de forma `[3, alto, ancho]` en RGB con valores normalizados entre 0 y 1, y la salida son tres tensores: `boxes` (coordenadas en pixeles izquierda, arriba, derecha, abajo), `labels` (indices de clase) y `scores` (confianza).

El entrenamiento utilizo 7.433 imagenes de la muestra `cj-mills/hagrid-sample-30k-384p`, una version reducida del dataset HaGRID. No se documenta el numero de tokens (no aplica), la composicion exacta del dataset, ni si hubo tecnicas de aumento de datos o ajuste fino adicional. Tampoco se reporta el esquema de optimizacion, la funcion de perdida ni el numero de epocas.

## Capacidades

- Deteccion de manos en imagenes RGB con bounding boxes en pixeles.
- Clasificacion de seis gestos: `like`, `dislike`, `peace`, `palm`, `fist` y `ok`.
- Clase `no_gesture` para manos detectadas sin gesto reconocible.
- Inferencia en CPU mediante ONNX Runtime, sin requerir GPU.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).
- No dispone de modo de razonamiento ni de capacidades de vision generativa; es un detector discriminativo.

## Casos de uso

- Control por gestos en aplicaciones de escritorio o kioscos: el modelo puede procesar fotogramas de webcam en CPU a unos 96 ms por imagen (10 fps aproximados en un i5-12500H con 2 hilos), suficiente para interfaces de gestos simples como pulgar arriba o senal de paz.
- Accesibilidad para personas con movilidad reducida: integrado en un pipeline de captura de video, permite mapear gestos a comandos del sistema (por ejemplo, `palm` para pausar, `fist` para confirmar) sin hardware especializado.
- Analisis de video para investigacion de interaccion humano-computador: el modelo sirve como etiquetador automatico de gestos en grabaciones para construir datasets o medir frecuencia de gestos en sesiones.
- Moderacion o analisis de contenido en imagenes: deteccion de gestos ofensivos o inapropiados (`dislike`, ciertos usos de `fist`) en plataformas con volumen moderado, aprovechando la inferencia en CPU para reducir costes.
- Automatizacion de pruebas de UI basadas en camara: verificacion de que un usuario realiza el gesto esperado en un flujo de onboarding o demo interactiva.
- Prototipado rapido en entornos sin GPU: al ser un unico archivo ONNX de 0,2 GB, se despliega en portatiles, Raspberry Pi o contenedores ligeros con `onnxruntime` y `huggingface_hub`.
- Filtrado previo en pipelines de vision mayores: usar el detector para localizar manos y gestos antes de pasar recortes a un modelo mas pesado de reconocimiento de acciones.

## Benchmarks y rendimiento

Resultados reportados en la model card, medidos sobre 1.531 imagenes de test de personas no vistas en entrenamiento:

| Metrica | Valor |
|---|---|
| mAP@0.5 | 0.933 |
| mAP@0.5:0.95 | 0.651 |
| Tiempo por imagen (CPU i5-12500H, 2 hilos, mediana) | 96 ms |

Desglose por clase (AP@0.5):

| Clase | AP@0.5 |
|---|---|
| `like` | 0.931 |
| `dislike` | 0.946 |
| `peace` | 0.973 |
| `palm` | 0.967 |
| `fist` | 0.967 |
| `ok` | 0.981 |
| `no_gesture` | 0.763 |

No se han publicado resultados comparativos frente a otros detectores en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en inferencia CPU; en GPU, el modelo ONNX de 0,2 GB cabe holgadamente en cualquier GPU con 2 GB o mas de VRAM.
- GPU recomendadas: no se especifican; al ser un modelo pequeno, funciona en GTX 1650, RTX 3050, RTX 4090, A100 o H100 sin problemas, aunque el cuello de botella sera el preprocesado.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna.
- Opciones de despliegue: ONNX Runtime (`CPUExecutionProvider` o `CUDAExecutionProvider`), integracion con `huggingface_hub` para descarga de pesos. No se documentan exportaciones a TensorRT, OpenVINO ni formatos GGUF (no aplica).
- Latencia y throughput: 96 ms por imagen en CPU i5-12500H con 2 hilos (mediana), equivalente a unos 10 fps en ese hardware. En GPU no se reportan cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de alternativas en la informacion proporcionada. Como referencia cualitativa de la misma categoria (deteccion de gestos de mano), podrian considerarse los modelos derivados de HaGRID o detectores genericos como YOLOv8 fine-tuned en HaGRID, pero no se aportan metricas comparables en la ficha del autor.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `edmondskender/gesten-detektor` | no disponible | no aplica | mAP@0.5 0.933 en test propio | CC BY-SA 4.0 | ONNX en Hugging Face |
| Alternativas HaGRID / YOLO fine-tuned | no disponible | no aplica | no disponible | variable | no disponible |

## Limitaciones y advertencias

- Las imagenes de test provienen del mismo dataset que las de entrenamiento, por lo que el rendimiento puede degradarse con camaras, iluminacion o dominios distintos a HaGRID.
- Las manos muy pequenas o lejanas pueden no detectarse.
- La clase `no_gesture` tiene un AP@0.5 de 0.763, notablemente inferior al resto de clases (0.93-0.98), lo que implica falsos positivos y negativos en manos sin gesto claro.
- La licencia CC BY-SA 4.0 obliga a atribuir y a compartir obras derivadas bajo la misma licencia; para uso comercial conviene revisar las implicaciones de share-alike.
- El modelo solo reconoce seis gestos; gestos fuera de ese conjunto se clasificaran como `no_gesture` o como la clase mas cercana.
- No se documentan sesgos demograficos (tono de piel, genero, edad) ni evaluaciones fuera de HaGRID.
- No se proporcionan pesos en otros formatos (PyTorch, TensorFlow) ni scripts de entrenamiento, lo que limita el reentrenamiento o ajuste fino.
- El modelo se publico en diciembre de 2026 con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni mantenimiento activo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/edmondskender/gesten-detektor
- Dataset de entrenamiento: https://huggingface.co/datasets/cj-mills/hagrid-sample-30k-384p
- Repositorio HaGRID: https://github.com/hukenovs/hagrid
- Licencia HaGRID: https://github.com/hukenovs/hagrid/blob/master/license/en_us.pdf
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/deed.de
