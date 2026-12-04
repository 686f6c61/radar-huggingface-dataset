# botaoye/YoNoSplat

## Resumen

YoNoSplat es un modelo de reconstruccion 3D feedforward desarrollado por Botao Ye, Boqi Chen, Haofei Xu, Daniel Barath y Marc Pollefeys (ETH Zurich y colaboradores). Su objetivo es generar directamente representaciones de 3D Gaussian Splatting a partir de imagenes sin pose ni calibracion, resolviendo el cuello de botella clasico de los pipelines de reconstruccion, que requieren una etapa previa de Structure-from-Motion (SfM) para estimar poses e intrinsecos de camara.

El modelo se presenta en el paper arXiv 2511.07321 y se distribuye con licencia MIT. El repositorio de Hugging Face ocupa 15,4 GB, lo que sugiere pesos de un modelo de vision de tamano considerable, aunque la model card no detalla la arquitectura interna, el numero de parametros ni la longitud de contexto (concepto poco aplicable a un modelo de vision 3D).

La relevancia actual radica en la tendencia hacia pipelines de reconstruccion 3D totalmente feedforward, que eliminan la dependencia de SfM y permiten reconstruir escenas a partir de conjuntos de imagenes no calibradas en un solo paso, con la flexibilidad adicional de aprovechar poses o intrinsecos cuando estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de vision para reconstruccion 3D feedforward; detalles no publicados en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no aplicable en el sentido de LLM; procesa conjuntos de imagenes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | MIT |
| Formato de pesos | no disponible (repo de 15,4 GB; formato no especificado en la model card) |

## Arquitectura y entrenamiento

La model card describe unicamente el comportamiento de alto nivel: YoNoSplat reconstruye splats gaussianos 3D directamente a partir de imagenes sin pose ni calibracion, y puede aprovechar de forma flexible poses de camara o intrinsecos de referencia cuando estan disponibles. No se especifican en la informacion proporcionada la arquitectura concreta (transformer, red convolucional, hibrida), el numero de parametros, el volumen de datos de entrenamiento ni si se emplearon tecnicas de ajuste como RLHF o DPO (poco habituales en modelos de vision 3D).

La innovacion tecnica declarada es la eliminacion de la etapa de SfM: el modelo predice directamente la representacion gaussiana sin necesidad de un paso previo de estimacion de poses, manteniendo la capacidad de incorporar poses o intrinsecos conocidos para mejorar la reconstruccion. No se detallan mecanismos adicionales como atencion lineal o decodificacion especulativa.

## Capacidades

- Reconstruccion 3D feedforward de escenas a partir de imagenes no calibradas y sin pose.
- Generacion directa de representaciones 3D Gaussian Splatting.
- Uso flexible de poses de camara de referencia cuando estan disponibles.
- Uso flexible de intrinsecos de camara de referencia cuando estan disponibles.
- Procesamiento de conjuntos de imagenes de una misma escena (multi-vista).
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision semantica, tool calling ni agentes.

## Casos de uso

- Reconstruccion 3D a partir de fotos de usuario: el modelo permite generar splats gaussianos directamente desde conjuntos de imagenes sin calibrar, eliminando la necesidad de ejecutar SfM previo en aplicaciones de captura casual con movil.
- Digitalizacion de interiores y patrimonio: escanear una habitacion o un objeto con una camara no calibrada y obtener una representacion 3D navegable, aprovechando la tolerancia del modelo a la ausencia de poses.
- Pipelines de realidad aumentada y virtual: generar activos 3D gaussianos para su inspeccion en visores WebGL o motores de render en tiempo real, reduciendo la infraestructura de preprocesado.
- Robotica y navegacion: construir mapas 3D de escenas a partir de secuencias de camara sin depender de una calibracion precisa, con la opcion de inyectar poses de odometria cuando esten disponibles.
- Fotogrametria asistida: cuando se dispone de poses o intrinsecos (por ejemplo, de un dron con GPS/IMU), el modelo los incorpora para mejorar la fidelidad de la reconstruccion.
- Investigacion en vision 3D: servir como baseline feedforward para comparar frente a pipelines SfM + 3DGS clasicos en experimentos de reconstruccion sin calibracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repo (15,4 GB) sugiere pesos de gran tamano, pero no se especifica la VRAM necesaria ni la cuantizacion soportada.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; no se confirma que quepa en RTX 4090 u otras GPU consumer.
- Opciones de despliegue: no disponible (no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser un modelo de vision 3D, el despliegue habitual seria via PyTorch y el codigo del proyecto).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion rigurosa con alternativas de reconstruccion 3D feedforward.

## Limitaciones y advertencias

- La model card es muy escueta: no detalla arquitectura, parametros, datos de entrenamiento ni evaluacion, lo que dificulta valorar su robustez en produccion.
- No se documentan sesgos conocidos, pero al ser un modelo de vision entrenado con datos no especificados, puede heredar sesgos de los conjuntos de imagenes utilizados.
- Riesgo de artefactos o reconstrucciones incompletas en escenas con poca textura, oclusiones severas o movimientos no rigidos; no cuantificado en la informacion disponible.
- No se especifican limitaciones de idioma (no aplica) ni de contexto en el sentido de LLM.
- Licencia MIT: permite uso comercial y modificacion, pero conviene revisar el archivo LICENSE del repositorio para confirmar terminos exactos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de validacion por la comunidad.
- No se indica el formato de pesos ni instrucciones de inferencia en la model card, lo que puede requerir consultar el codigo del proyecto o el paper para su uso practico.

## Enlaces

- Hugging Face: https://huggingface.co/botaoye/YoNoSplat
- Paper arXiv: https://arxiv.org/abs/2511.07321
- Pagina del proyecto: https://botaoye.github.io/yonosplat/
- Pagina del autor: https://botaoye.github.io/
- Perfil de Boqi Chen: https://scholar.google.com/citations?user=eAR23MAAAAAJ&hl=en
- Pagina de Haofei Xu: https://haofeixu.github.io/
- Pagina de Daniel Barath: https://cvg.ethz.ch/team/Dr-Daniel-Bela-Barath/
- Pagina de Marc Pollefeys: https://people.inf.ethz.ch/marc.pollefeys/
