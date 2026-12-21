# cubert-gmbh/XMR_Demo_Industrial_Foreign_Object_Detection_Lentils

## Resumen

XMR Demo Industrial Foreign-Object Detection Lentils es un conjunto de tres pipelines entrenados de deteccion de anomalias hiperespectrales para la inspeccion de lentejas en cinta transportadora, publicados por cubert-gmbh bajo licencia Apache-2.0. No es un modelo de lenguaje: es un sistema de segmentacion de imagenes hiperespectrales que combina un backbone DINOv2 ViT-B/14 congelado con una cabeza de anomalias Dinomaly y un decisor binario en dos etapas (gate por frame y umbral por cuantil).

El sistema se entrena solo con producto normal y puntua cada pixel segun la distancia de sus caracteristicas DINOv2 respecto a lo observado, por lo que no dispone de lista de clases: detecta objetos extranos (tallos, piedras, fragmentos de aluminio, papel azul y blanco, moscas y goma en la grabacion de demostracion) como anomalias semanticas. Los tres pipelines comparten arquitectura y difieren unicamente en la proyeccion de tres canales que ve el backbone: seleccion RGB visible, seleccion color-infrarrojo y una seleccion aprendida en 542, 902 y 886 nm.

Su relevancia radica en que demuestra un flujo completo de inspeccion industrial con imagenes hiperespectrales (camara Ultris XMR, 4 fps, 15 ms de integracion) usando deteccion de anomalias no supervisada, lo que evita la necesidad de anotar cada tipo de defecto y permite adaptar el umbral de decision a nuevas lineas de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone DINOv2 ViT-B/14 congelado con registros + cabeza de anomalias Dinomaly + decisor binario en dos etapas (gate por frame y umbral por cuantil) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en `.pt` de PyTorch) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pt` (PyTorch), un fichero por pipeline con el mismo nombre que el yaml |

## Arquitectura y entrenamiento

Cada pipeline es una cadena de nodos de Cuvis.AI: una seleccion de tres canales sobre la cubo hiperespectral (RGB visible, color-infrarrojo o seleccion aprendida de bandas en 542, 902 y 886 nm), un backbone DINOv2 ViT-B/14 con registros congelado que opera a 448 px, una cabeza Dinomaly que puntua la anomalia por pixel y un nodo `decider` que aplica dos umbrales. El gate de frame usa `image_threshold` sobre la media del 0,1 % superior de puntuaciones por pixel (0,140 en RGB y CIR, 0,151 en el selector aprendido); en un frame alarmado se marcan los pixeles por encima del cuantil `quantile` (0,995 en los tres).

El entrenamiento es no supervisado sobre producto normal exclusivamente, sin lista de clases de defectos. Los umbrales se ajustaron sobre una particion reservada maximizando F1 por pixel para la grabacion de demostracion. Los pesos de terceros (DINOv2 ViT-B/14 con registros, Apache-2.0) se descargan en el primer uso. La grabacion procede de una camara Ultris XMR con lente de 50 mm, modo video, 15 ms de tiempo de integracion, 4 fps, con referencias blanca y oscura.

## Capacidades

- Deteccion de objetos extranos por pixel en imagenes hiperespectrales de lentejas sobre cinta transportadora: tallos, piedras, fragmentos de aluminio, papel azul y blanco, moscas y goma en la grabacion de demostracion.
- Segmentacion semantica de anomalias (mascara por pixel), no instancias de objeto.
- Deteccion no supervisada sin lista de clases: puntua cada pixel por la distancia de sus caracteristicas DINOv2 respecto a lo visto en entrenamiento.
- Tres variantes espectrales seleccionables: RGB visible, color-infrarrojo y seleccion aprendida de bandas (542, 902 y 886 nm).
- Decisor en dos etapas con gate por frame (`image_threshold`) y umbral por pixel (`quantile`) configurables para calibrar en una linea nueva.
- Entrada en reflectancia a partir de grabaciones `.cu3s` mediante el SDK de Cuvis.
- No dispone de generacion de texto, razonamiento, codigo, tool calling ni capacidades multilingues.

## Casos de uso

- Inspeccion de cuerpos extranos en linea de envasado de legumbres: el pipeline puntua cada frame a 4 fps y alarma cuando la media del 0,1 % superior de puntuaciones supera `image_threshold`, marcando los pixeles anomalos con el cuantil 0,995 para su retirada.
- Control de calidad en produccion de lentejas con objetos que no contrastan en color visible: la variante CIR separa cuerpos por humedad o dispersion superficial en el infrarrojo cercano aunque sean indistinguibles en RGB.
- Despliegue en una linea de producto concreta: la variante de seleccion aprendida de bandas (542, 902 y 886 nm) fue la que encontro mas objetos extranos en el conjunto completo para esta linea de lentejas.
- Calibracion rapida en una linea nueva: se ejecuta el pipeline sobre producto normal, se leen las puntuaciones de frame y se fija `image_threshold` por encima del frame normal mas alto, manteniendo el cuantil 0,995.
- Prototipado de inspeccion hiperespectral en laboratorio: el backbone DINOv2 ViT-B/14 a 448 px puede ejecutarse en CPU (lentamente) para validar la tuberia antes de montar GPU CUDA.
- Integracion en CuvisNEXT: se carga el yaml del pipeline y el `.pt` con el mismo nombre desde la carpeta de snapshot para que resuelvan las rutas relativas.
- Auditoria de seguridad alimentaria: la salida es una mascara de anomalias por pixel que puede registrarse junto al frame para trazabilidad de rechazos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que los umbrales se ajustaron por F1 por pixel sobre una particion reservada de la grabacion de demostracion, sin cifras publicadas.

## Requisitos de hardware

- GPU CUDA para los pipelines tal como se distribuyen (cualquier GPU CUDA); el backbone DINOv2 ViT-B/14 a 448 px tambien funciona en CPU, con mayor latencia.
- VRAM estimada: no disponible. El repositorio ocupa 3,6 GB e incluye los tres pipelines y sus pesos.
- GPU recomendadas: no disponible; la model card no especifica modelos concretos (A100, H100, RTX 4090, etc.).
- Despliegue: Cuvis.AI 0.17 o posterior con cuvis-ai-dinomaly v0.8.0 y el plugin `dinomaly` (tag v0.8.0), `cuvis-ai-dataloader[cu3s]` con el SDK de Cuvis para leer `.cu3s`, y CuvisNEXT para carga visual de yaml y pesos.
- Descarga: `uv run download-model download dinomaly_lentils_rgb` con registro y verificacion sha256, o `python fetch.py` con `manifest.json`, o `hf download` sin verificacion.
- Latencia y throughput: la captura es de 4 fps con 15 ms de integracion; no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de deteccion de anomalias hiperespectrales ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Los umbrales `image_threshold` y `quantile` estan ajustados para la grabacion de demostracion; en otra linea o producto deben recalibrarse antes de usarlos en produccion.
- La salida es una mascara semantica de anomalias, no instancias de objeto: no proporciona cajas, identificadores ni conteo por clase.
- El modelo se entreno solo con producto normal y no tiene lista de clases; no puede clasificar el tipo de cuerpo extrano detectado.
- Depende de Cuvis.AI 0.17 o posterior, del plugin cuvis-ai-dinomaly v0.8.0 y del SDK de Cuvis para leer `.cu3s`; la version de la libreria y del plugin debe coincidir con la indicada.
- Los pesos de DINOv2 ViT-B/14 con registros se descargan en el primer uso desde el repositorio de Facebook Research.
- La licencia Apache-2.0 permite uso comercial, pero no se documentan sesgos, tasas de falsos positivos ni comportamiento fuera de la camara Ultris XMR y las condiciones de captura descritas.
- No es un modelo de lenguaje: no soporta texto, codigo, tool calling ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cubert-gmbh/XMR_Demo_Industrial_Foreign_Object_Detection_Lentils
- Dataset complementario: https://huggingface.co/datasets/cubert-gmbh/XMR_Demo_Industrial_Foreign_Object_Detection_Lentils
- Documentacion de Cuvis.AI: https://docs.cuvis.ai
- Repositorio cuvis-ai en GitHub: https://github.com/cubert-hyperspectral/cuvis-ai
- Plugin cuvis-ai-dinomaly (tag v0.8.0): https://github.com/cubert-hyperspectral/cuvis-ai-dinomaly.git
- DINOv2 (Facebook Research): https://github.com/facebookresearch/dinov2
