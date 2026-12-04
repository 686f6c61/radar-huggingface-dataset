# minghanz/Trac3R

## Resumen

Trac3R es un modelo de reconstruccion 3D generativa de objetos a partir de una unica imagen RGB acompanada de su mapa de profundidad. Lo desarrollan Minghan Zhu y Michael Posa (University of Pennsylvania y University of Michigan) y se publica bajo el paraguas de la licencia comunitaria de Tencent Hunyuan 3D 2.1, de la que deriva. El modelo resuelve un problema concreto: dado un objeto segmentado en una escena, genera su forma completa (malla) y la coloca en su pose dentro del marco de la camara, a escala metrica, devolviendo la transformacion de similitud (rotacion, traslacion y escala) entre el marco propio del objeto y el de la camara.

La arquitectura combina un codificador de imagen DINOv2-large con un denoiser de 830,3 millones de parametros y un VAE de forma de 329,3 millones de parametros. El modelo se entrena con 60.000 pasos y se distribuye como un unico fichero safetensors de aproximadamente 4 GB que contiene tanto el denoiser (fp32) como el VAE (fp16). Es relevante porque integra reconstruccion generativa de forma y estimacion de pose en un solo paso, algo que habitualmente se resuelve con pipelines separados de segmentacion, reconstruccion y registro.

El modelo esta pensado para escenarios de robotica y vision por computador donde se dispone de RGB-D y segmentacion por objeto, y donde se necesita una malla completa y una pose metrica utilizable aguas abajo, no solo una nube de puntos parcial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reconstruccion 3D generativa con denoiser y VAE de forma, condicionada por codificador DINOv2-large |
| Parametros totales | 1.159,6 M (830,3 M denoiser + 329,3 M VAE de forma; el codificador DINOv2-large se descarga aparte) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de imagen, profundidad y mascara) |
| Tipos de cuantizacion | fp32 (denoiser) y fp16 (VAE de forma); el codificador de imagen se redondea a fp16 y de vuelta a fp32 |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | tencent-hunyuan-3d-2.1-community (licencia "other") |
| Formato de pesos | safetensors (`trac3r-60k.safetensors`, 3.980.024.716 bytes) |

## Arquitectura y entrenamiento

Trac3R se compone de tres piezas. Un codificador de imagen DINOv2-large (descargado de forma separada en el commit `47b73eefe95e8d44ec3623f8890bd894b6ea2d6c`) que extrae caracteristicas visuales; un denoiser de 830,3 M de parametros en fp32 que genera la forma condicionada por la observacion; y un VAE de forma de 329,3 M de parametros en fp16 que codifica y decodifica las representaciones latentes de forma. La reconstruccion se ancla a la pose mediante un mecanismo de "point tracing" que alinea la malla generada con la profundidad observada, devolviendo la transformacion de similitud correspondiente.

El entrenamiento se realizo durante 60.000 pasos (de ahi el sufijo `60k` del fichero de pesos). La model card no detalla el numero de tokens, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO; esos datos figuran como no disponibles. El codificador de imagen se redondea a fp16 y de vuelta a fp32 durante el entrenamiento, y la model card insiste en replicar ese redondeo (`encoder.half().float()`) al cargarlo manualmente para mantener la coherencia numerica.

## Capacidades

- Reconstruccion generativa de la forma completa de un objeto a partir de una imagen RGB y su mapa de profundidad, incluyendo las partes no observadas.
- Estimacion de pose metrica: devuelve la transformacion de similitud `x_cam = s * R @ x_obj + t` entre el marco del objeto y el de la camara.
- Salida en multiples formatos: `mesh_camera.ply` (metros, ejes de camara OpenCV), `mesh_object.ply` y `scene.glb` para visualizacion.
- Procesamiento por objeto mediante mascaras: una mascara por objeto, con generacion de una carpeta de resultados por mascara.
- Soporte de entrada RGB-D con profundidad de 16 bits en milimetros sobre el eje optico (0 indica ausencia de profundidad).
- Integracion programatica desde Python mediante `observation.build`, `load_model` y `predict`.
- No dispone de capacidades linguisticas, tool calling ni razonamiento multi-paso; es un modelo puramente viso-geometrico.

## Casos de uso

- Robotica de manipulacion: dado un par RGB-D de la escena y la mascara del objeto a agarrar, Trac3R devuelve la malla completa y su pose metrica, lo que permite planificar agarres sobre partes no visibles del objeto.
- Digitalizacion de inventario 3D: a partir de capturas RGB-D de productos, generar mallas completas y poses para catalogos o gemelos digitales, aprovechando que la salida esta en metros.
- Realidad aumentada: colocar objetos virtuales sobre objetos fisicos usando la transformacion de similitud devuelta, con `scene.glb` listo para motores de render.
- Simulacion y entrenamiento de politicas: generar activos 3D con pose correcta a partir de escenas reales para poblar simuladores fisicos.
- Inspeccion y metrologia: reconstruir la geometria completa de piezas a partir de vistas parciales, usando la escala metrica para medir dimensiones.
- Benchmarking de reconstruccion: el ejemplo incluido (`examples/ycbv_scene59`) sugiere su uso sobre el dataset YCB-Video para evaluar reconstruccion y estimacion de pose de objetos.
- Preprocesado para pipelines de vision: enriquecer detecciones 2D con geometria 3D y pose antes de etapas posteriores de planificacion o registro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero de pesos ocupa unos 4 GB; con el codificador DINOv2-large adicional y los tensores intermedios, se estima un consumo de inferencia en el rango de 8-12 GB de VRAM, aunque este dato no esta confirmado en la model card.
- GPU recomendadas: no especificadas por el autor; por tamano, una GPU con 16 GB o mas (RTX 4090, A100, H100) es un punto de partida razonable.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 12-16 GB, aunque no hay confirmacion oficial.
- Opciones de despliegue: el autor solo documenta inferencia via el repositorio de GitHub (`pip install -r requirements.txt` y `scripts/run.py`) o desde Python; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Trac3R | 1.159,6 M (denoiser + VAE) | Imagen RGB + profundidad + mascara | Reconstruccion 3D con pose metrica | tencent-hunyuan-3d-2.1-community | Pesos en HF, codigo en GitHub |
| Hunyuan3D 2.1 | no disponible | Imagen | Generacion image-to-3D | Comunitaria Tencent | Pesos publicos |
| DINOv2-large | no disponible | Imagen | Codificador de caracteristicas visuales | Licencia DINOv2 | Pesos publicos en HF |

La model card no ofrece comparativas cuantitativas con alternativas; los modelos de la tabla se incluyen por su relacion tecnica directa (Trac3R deriva de Hunyuan3D 2.1 y usa DINOv2-large como codificador), no por una evaluacion comparativa publicada.

## Limitaciones y advertencias

- Requiere profundidad de entrada: sin mapa de profundidad no puede operar, lo que limita su uso a sensores RGB-D o profundidad estimada.
- Depende de mascaras por objeto: la calidad de la segmentacion condiciona directamente la reconstruccion.
- La model card no documenta sesgos, tasas de alucinacion geometrica ni evaluaciones de robustez; se desconoce el comportamiento en objetos fuera de distribucion.
- Licencia comunitaria de Tencent Hunyuan 3D 2.1: es necesario revisar el fichero `LICENSE` antes de cualquier uso comercial, ya que no es una licencia permisiva estandar.
- El codificador de imagen no esta incluido en los pesos y debe descargarse aparte; un redondeo distinto al de entrenamiento puede degradar los resultados.
- No hay datos publicados de latencia, throughput ni requisitos minimos de hardware, lo que dificulta planificar despliegues en produccion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minghanz/Trac3R
- Codigo: https://github.com/minghanz/Trac3R
- Pagina del proyecto: https://trac3r-project.github.io
- Paper (arXiv): https://arxiv.org/abs/2611.39800
- Codificador de imagen DINOv2-large: https://huggingface.co/facebook/dinov2-large
