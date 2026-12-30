# ahmedtawfik/fast-hamer

## Resumen

Fast-HaMeR es un conjunto de modelos estudiantes de reconstruccion de malla 3D de manos a partir de un unico recorte RGB de mano (hand crop), destilados por conocimiento a partir del modelo HaMeR. Lo desarrolla el equipo de Hunain Ahmed Jillani, Ahmed Tawfik Aboukhadra, Ahmed Elhayek, Jameel Malik, Nadia Robertini y Didier Stricker, y se publica como articulo en VISAPP 2026 con preprints en arXiv y SciTePress. El problema que resuelve es la reconstruccion de pose y malla MANO de la mano con un coste computacional notablemente menor que el modelo profesor.

El repositorio de Hugging Face (`ahmedtawfik/fast-hamer`) contiene unicamente dos checkpoints estudiantes: uno con backbone ConvNeXt-L de 240 millones de parametros (949 MB) y otro con MobileNet-L de 42 millones de parametros (162 MB), ambos entrenados con destilacion a nivel de salida y un peso de destilacion de 0,8. La relevancia inmediata es que ofrecen un equilibrio entre precision (8,4 mm y 9,3 mm de PA-MPJPE en HO3D-v2) y velocidad (40 y 48 FPS) frente a los 671 millones de parametros y 27 FPS del profesor HaMeR, lo que los hace aptos para despliegue en tiempo real o en hardware restringido.

Es importante notar que la mejor variante del articulo (ConvNeXt-L con destilacion a nivel de caracteristicas, 8,1 mm PA-MPJPE) no esta incluida en esta release; solo se publican los dos checkpoints mencionados, sin pesos del profesor, sin estado del optimizador y sin los buffers de MANO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de reconstruccion de malla y pose 3D de mano (regresion parametrica MANO) con backbones ConvNeXt-L y MobileNet-L; destilacion de conocimiento desde HaMeR |
| Parametros totales | 240 M (ConvNeXt-L) / 42 M (MobileNet-L) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no procesa texto) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en punto flotante; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (modelo de vision independiente del idioma) |
| Licencia | MIT (los pesos del modelo; MANO tiene licencia propia y no se incluye) |
| Formato de pesos | Checkpoints PyTorch (`.ckpt`) con `model_config.yaml` asociado; tamano del repo 1,1 GB |
| Entrada | Recorte RGB de una mano (hand crop) |
| Salida | Malla 3D de mano y pose parametrica en el modelo MANO |
| Fecha de publicacion del repositorio | 2026-12-29 |

## Arquitectura y entrenamiento

Los modelos son redes de regresion directa desde una imagen RGB a parametros del modelo parametrico de mano MANO, siguiendo el paradigma de HaMeR pero con backbones mas ligeros: ConvNeXt-L (240 M parametros) y MobileNet-L (42 M parametros). La innovacion tecnica central es el uso de destilacion de conocimiento a nivel de salida con peso de destilacion 0,8, de modo que los estudiantes aproximan las predicciones del profesor HaMeR (671 M parametros) sin necesidad de reproducir toda su capacidad interna.

El articulo describe tambien una variante con destilacion a nivel de caracteristicas que alcanza 8,1 mm de PA-MPJPE, pero esa variante no forma parte de esta release. Los checkpoints publicados contienen exclusivamente los pesos de los estudiantes; se han eliminado los pesos del profesor, el estado del optimizador y los buffers de MANO. Los datos exactos de entrenamiento (numero de imagenes, composicion del dataset, regimen de aumento de datos) no se detallan en la model card proporcionada; las metricas reportadas corresponden al conjunto de evaluacion HO3D-v2 del articulo.

## Capacidades

- Reconstruccion de malla 3D de mano completa a partir de un unico recorte RGB.
- Estimacion de pose 3D de la mano en el espacio parametrico MANO (articulaciones y parametros de forma).
- Ejecucion en tiempo real: 40 FPS (ConvNeXt-L) y 48 FPS (MobileNet-L) segun las cifras del articulo.
- Destilacion de conocimiento desde HaMeR: los estudiantes heredan el comportamiento del profesor con menos parametros.
- Inferencia PyTorch mediante el cargador `load_efficient_hamer` del repositorio de codigo.
- Compatible con el ecosistema HaMeR para integracion en pipelines existentes de reconstruccion de mano.
- No procesa texto, audio ni otros idiomas: es un modelo puramente de vision.
- No dispone de tool calling, modo thinking ni capacidades de agente.

## Casos de uso

- Captura de movimiento de manos en tiempo real: el modelo MobileNet-L a 48 FPS permite animar avatares o manos virtuales en aplicaciones de realidad aumentada y videojuegos directamente desde camaras de consumo, con una calidad de 9,3 mm PA-MPJPE suficiente para animacion.
- Interaccion gestual en interfaces: en sistemas de control por gestos (VR/AR, presentaciones interactivas) el modelo ConvNeXt-L a 40 FPS ofrece mejor precision (8,4 mm) manteniendo una tasa de cuadros adecuada para seguimiento fluido.
- Analitica de gestos y movimiento en video: procesamiento por lotes de grabaciones para extraer poses de mano en estudios de comportamiento, ergonomia o rehabilitacion, aprovechando que el checkpoint de 42 M reduce coste de inferencia en servidor.
- Prototipado rapido en investigacion de vision por computador: al heredar el comportamiento de HaMeR con 240 M o 42 M parametros frente a 671 M, sirve como punto de partida para experimentos de reconstruccion de mano con recursos limitados.
- Despliegue en dispositivos de borde: el checkpoint MobileNet-L (162 MB) es candidato para GPU integradas o aceleradores de bajo consumo cuando no se dispone de hardware de datacenter.
- Complemento en pipelines de captura humana o teleoperacion: reconstruccion de la mano como modulo adicional en sistemas existentes basados en HaMeR, sustituyendo el backbone profesor por un estudiante mas rapido sin cambiar la interfaz MANO.

## Benchmarks y rendimiento

Resultados en HO3D-v2 reportados en el articulo (valores tomados de la model card):

| Modelo | Parametros | PA-MPJPE (mm) | PA-MPVPE (mm) | F@5mm | FPS |
|---|---|---|---|---|---|
| ConvNeXt-L (estudiante, KD salida 0,8) | 240 M | 8,4 | 8,7 | 0,582 | 40 |
| MobileNet-L (estudiante, KD salida 0,8) | 42 M | 9,3 | 9,4 | 0,525 | 48 |
| HaMeR (profesor, no incluido) | 671 M | 7,7 | 7,9 | 0,635 | 27 |

La variante ConvNeXt-L con destilacion a nivel de caracteristicas del articulo alcanza 8,1 mm PA-MPJPE, pero no se distribuye en este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada; con 240 M parametros en precision completa el checkpoint pesa 949 MB, y el de 42 M pesa 162 MB, por lo que el consumo de memoria de GPU depende de los tensores intermedios y del pipeline HaMeR circundante.
- GPU recomendadas: no especificadas en la model card; los modelos son compatibles con PyTorch en GPU CUDA y CPU.
- Cabe en GPU de consumo: si, en tarjetas como RTX 4090 o similares por el tamano reducido del checkpoint MobileNet-L (162 MB) y ConvNeXt-L (949 MB); no se proporcionan medidas de VRAM concretas.
- Opciones de despliegue: inference via PyTorch con el repositorio `hunainahmedj/Fast-HaMeR` y el cargador `load_efficient_hamer`; no se publican versiones para vLLM, Ollama, TGI ni llama.cpp (no aplican a un modelo de vision de este tipo).
- Latencia y throughput: 40 FPS para ConvNeXt-L y 48 FPS para MobileNet-L segun el articulo; el profesor HaMeR rinde 27 FPS.

## Comparativa con modelos similares

| Modelo | Parametros | Backbone | PA-MPJPE (mm) | FPS | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Fast-HaMeR ConvNeXt-L | 240 M | ConvNeXt-L | 8,4 | 40 | MIT | Hugging Face |
| Fast-HaMeR MobileNet-L | 42 M | MobileNet-L | 9,3 | 48 | MIT | Hugging Face |
| HaMeR | 671 M | Backbone HaMeR | 7,7 | 27 | no disponible en la informacion | Repositorio geopavlakos/hamer |

No se dispone de datos de otros modelos comparables de reconstruccion de malla de mano en la informacion proporcionada.

## Limitaciones y advertencias

- Precisión inferior al profesor: tanto ConvNeXt-L como MobileNet-L presentan mayor error (8,4 mm y 9,3 mm frente a 7,7 mm) y menor puntuacion F@5mm que HaMeR; no sustituyen al profesor en aplicaciones que exijan maxima precision.
- La mejor variante del articulo (ConvNeXt-L con destilacion a nivel de caracteristicas, 8,1 mm) no se ha publicado en este repositorio.
- Dependencia externa de MANO: `MANO_RIGHT.pkl` debe descargarse de la web de MANO, sujeto a licencia propia; sin ese archivo el modelo no funciona.
- Checkpoint de un solo modelo: son pesos de estudiantes, sin pesos del profesor, estado del optimizador ni buffers MANO; no se puede reanudar un entrenamiento completo solo con estos archivos.
- Requiere una deteccion previa de la mano: el modelo espera un recorte RGB de mano (hand crop), no una imagen completa; el rendimiento en escenas reales depende del detector de manos aguas arriba.
- Sin datos de sesgos, idiomas ni contextos de uso: la model card no documenta sesgos por dominio, condiciones de iluminacion o de oclusion, ni verifica precisión fuera de HO3D-v2.
- Licencia MIT permite uso comercial de los pesos, pero el codigo de HaMeR y la licencia de MANO tienen sus propias restricciones; conviene verificarlas antes de un despliegue en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no existe validacion comunitaria publica.

## Enlaces

- Hugging Face: https://huggingface.co/ahmedtawfik/fast-hamer
- Paper (arXiv): https://arxiv.org/abs/2603.16444
- Paper (SciTePress): https://www.scitepress.org/Papers/2026/143089/143089.pdf
- Codigo: https://github.com/hunainahmedj/Fast-HaMeR
- HaMeR (modelo profesor): https://github.com/geopavlakos/hamer
- MANO (licencia y descarga): https://mano.is.tue.mpg.de
