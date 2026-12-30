# faizpuru/chamwa-networks

## Resumen

Chamwa's mountain networks es un par de redes neuronales de tamano muy reducido, publicadas por el usuario faizpuru, pensadas para alinear una fotografia de montana con un modelo de terreno en dispositivos moviles y sin conexion. Forman parte del funcionamiento de la aplicacion Chamwa, cuyo proposito es colocar los nombres de las cumbres en el lugar correcto de la imagen. El repositorio se etiqueta con el pipeline `image-segmentation` y con las etiquetas `mountains`, `skyline`, `ridgeline`, `horizon`, `visual-geolocalization` y `mobile`.

El paquete incluye dos artefactos: `sky-lines.pt` (con el codigo `skynet.py`), que recibe una foto y devuelve cinco mapas a la mitad de resolucion (cielo, linea del horizonte, crestas en primer plano y la posicion de cada linea dentro de su celda), con unos 80 000 pesos y 11 ms de inferencia en 8 bits sobre un Pixel 7; y `turn.pt` (con `turnnet.py`), que recibe una foto nivelada y el terreno de los alrededores y devuelve una puntuacion para cada uno de los 360 rumbos posibles, con 2 x 130 000 pesos y 13 ms en el mismo dispositivo.

Su relevancia actual es de nicho pero clara: demuestra que tareas de geolocalizacion visual y segmentacion de lineas de horizonte pueden resolverse con modelos de menos de 300 000 parametros, ejecutables en movil y en cuantizacion entera de 8 bits, con latencias de decenas de milisegundos. No es un modelo de proposito general: es un componente especializado para un pipeline concreto de fotografia de montana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (dos redes neuronales independientes: `skynet.py` y `turnnet.py`; no se detalla la topologia interna) |
| Parametros totales | Aproximadamente 80 000 pesos (`sky-lines.pt`) y 2 x 130 000 pesos (`turn.pt`) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada de imagen de 1x3x192x384 para la primera red) |
| Tipos de cuantizacion | Inferencia en enteros de 8 bits (se cita "8-bit whole numbers"); no se detallan esquemas adicionales |
| Idiomas soportados | No disponibles |
| Licencia | Pesos: CC BY-SA 4.0. Codigo Python: GPL-3.0 |
| Formato de pesos | `.pt` (PyTorch, cargable con `torch.load` y `weights_only=True`) |

## Arquitectura y entrenamiento

El repositorio contiene dos redes de vision de muy baja capacidad. La primera, `sky-lines.pt` con `skynet.py`, toma una imagen de 1x3x192x384 (canales rojo, verde y azul normalizados de 0 a 1, recortada en la banda donde puede aparecer el horizonte) y produce cinco mapas a la mitad de la resolucion de entrada: cielo, linea del horizonte, crestas en primer plano y la posicion de cada linea dentro de su celda. La segunda, `turn.pt` con `turnnet.py`, recibe una foto nivelada junto con el terreno de los alrededores y devuelve una puntuacion para cada uno de los 360 rumbos posibles, ademas de una salida para "ninguno". No se especifica en la model card el tipo de bloque interno (convolucional, etc.) ni los hiperparametros de entrenamiento.

El entrenamiento de la primera red se apoyo en unas 13 000 imagenes: GeoPose3K y seis conjuntos alpinos de LandscapeAR, complementados con imagenes sin montanas de Unsplash Lite. Las lineas se generaron inicialmente a partir del terreno en la pose de cada foto y de Depth Anything V2 small (Apache 2.0), y despues se refino la supervision usando Crestline (ConvNeXt base, CC BY-SA 4.0) sobre las mismas fotos. Las mascaras de cielo provienen de Sky-U2-Net (MIT). La licencia de los pesos (CC BY-SA 4.0) se declara heredera de la de Crestline, que enseno las lineas a la primera red.

## Capacidades

- Segmentacion de cielo y extraccion de la linea del horizonte a partir de una fotografia.
- Deteccion de crestas y ridgelines en primer plano, con posicion subcelda de cada linea (mapas de "where in its cell each line runs").
- Estimacion de orientacion: prediccion de la direccion (rumbo) entre 360 posibles a partir de una foto nivelada y un modelo de terreno circundante, con opcion de "ninguno".
- Geolocalizacion visual asistida por terreno en un pipeline especializado.
- Ejecucion en dispositivo movil offline, con inferencia en 8 bits y latencias del orden de 11-13 ms en un Pixel 7.
- No se declaran capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, audio ni multilingue.

## Casos de uso

- Rotulado de cumbres en aplicaciones de montana: la red `turn.pt` estima el rumbo de la camara a partir de la foto y del modelo de terreno circundante, y `sky-lines.pt` localiza el horizonte y las crestas para situar las etiquetas de cada cumbre en su posicion correcta.
- Realidad aumentada en movil sin red: al ejecutarse en 8 bits con 11-13 ms por inferencia en un Pixel 7, permite superponer informacion de picos en la camara en tiempo real y sin conexion.
- Funcionamiento offline en zonas de montana sin cobertura: la combinacion de pesos minimos (del orden de cientos de miles de parametros en total) y latencia baja permite empaquetar el modelo dentro de la aplicacion sin depender de servidores.
- Etiquetado automatico y enriquecimiento de archivos fotograficos: analizar colecciones de fotos de montana para anadir metadatos de orientacion y de linea del horizonte, utiles para busqueda y ordenacion.
- Investigacion en geolocalizacion visual: el modelo sirve como linea base ligera para experimentos de alineacion foto-terreno y de extraccion de skylines, al estar sus pesos y su codigo disponibles.
- Prototipado de segmentacion de horizonte en sistemas embebidos: `sky-lines.pt` puede integrarse como modulo de vision en dispositivos con recursos muy limitados donde no cabe un modelo de segmentacion convencional.
- Extraccion de mascaras de cielo y horizonte para post-procesado fotografico: los cinco mapas de salida permiten separar cielo y crestas para reencuadres o sustituciones de cielo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta latencias de inferencia en un Pixel 7: 11 ms para `sky-lines.pt` en enteros de 8 bits y 13 ms para `turn.pt`.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 80 000 pesos para `sky-lines.pt` y 2 x 130 000 para `turn.pt`, el modelo cabe holgadamente en cualquier GPU y en CPU movil.
- GPU recomendadas: no se indican; el escenario de referencia de la model card es un telefono Pixel 7 con inferencia en 8 bits.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo actual; los pesos son de cientos de miles de parametros.
- Opciones de despliegue: PyTorch (carga con `torch.load(..., map_location="cpu", weights_only=True)` y `net.eval()`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: 11 ms (`sky-lines.pt`) y 13 ms (`turn.pt`) en un Pixel 7. No se reporta throughput ni latencia en otros dispositivos.
- Entrada de `sky-lines.pt`: tensor 1x3x192x384 con valores de 0 a 1.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chamwa's mountain networks | Segmentacion de skyline y estimacion de rumbo | ~80 000 + 2 x 130 000 pesos | Imagen 1x3x192x384 | Pesos CC BY-SA 4.0; codigo GPL-3.0 | Hugging Face (`faizpuru/chamwa-networks`) |
| Crestline (`LPN64/crestline-convnext-base`) | Segmentacion de crestas | ConvNeXt base (tamano exacto no disponible) | No disponible | CC BY-SA 4.0 | Hugging Face; usado como fuente de supervision |
| Depth Anything V2 small | Estimacion de profundidad | No disponible | No disponible | Apache 2.0 | Usado como fuente de lineas en el entrenamiento |
| Sky-U2-Net | Segmentacion de cielo | No disponible | No disponible | MIT | GitHub; usado como fuente de mascaras de cielo |

Los tres modelos de la tabla no son alternativas directas de mismo tamano, sino fuentes de supervision citadas por la model card; no se dispone de comparativas de rendimiento con modelos equivalentes de geolocalizacion visual movil.

## Limitaciones y advertencias

- Entrenado mayoritariamente con imagenes de los Alpes y de dia; las nubes y la oscuridad se generaron en gran medida de forma sintetica ("painted").
- Las cumbres ocultas por nubes reales siguen siendo el punto debil declarado del modelo.
- Riesgo de alucinacion y de predicciones erroneas fuera de la distribucion de entrenamiento (otras cordilleras, condiciones nocturnas, climas no alpinos); no se reportan metricas de error.
- Restricciones de licencia: los pesos estan bajo CC BY-SA 4.0, lo que obliga a compartir las obras derivadas bajo la misma licencia y a dar atribucion; el codigo Python (`skynet.py`, `turnnet.py`) esta bajo GPL-3.0, con las obligaciones de copyleft que ello implica.
- Advertencia sobre el origen de los datos: no hay fotos en el repositorio, pero las fotos de entrenamiento no eran todas libres. De las 3 109 fotos de GeoPose3K con fichero de licencia, 1 942 (62 %) son "todos los derechos reservados", 712 (23 %) permiten solo uso no comercial, 416 (13 %) son CC BY o CC BY-SA y 39 (1 %) son desconocidas. Las de LandscapeAR se recogieron de Flickr "para investigacion no comercial y fines academicos". El autor indica que el efecto de esto sobre los pesos no esta resuelto y que quien quiera usarlos comercialmente debe valorarlo por su cuenta.
- El autor pide que, si alguien tiene derechos sobre alguna de esas fotos y se opone, abra una discusion en el repositorio.
- El repositorio aparece con 0 descargas y 0 likes, creado y actualizado el 2026-12-30, con un tamano de 0.0 GB; no hay evidencia de uso en produccion ni de mantenimiento posterior.
- No se declaran idiomas soportados ni datos sobre sesgos; al ser un modelo de vision especializado, la cuestion de sesgo se traslada a la representatividad geografica del conjunto de entrenamiento (predominantemente alpino).

## Enlaces

- Hugging Face: https://huggingface.co/faizpuru/chamwa-networks
- Dataset asociado: https://huggingface.co/datasets/faizpuru/chamwa-data
- Crestline (fuente de supervision de lineas): https://huggingface.co/LPN64/crestline-convnext-base
- Sky-U2-Net (fuente de mascaras de cielo): https://github.com/xiongzhu666/Sky-Segmentation-and-Post-processing
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- No se han encontrado en la informacion disponible enlaces a papers, blogs ni demos adicionales.
