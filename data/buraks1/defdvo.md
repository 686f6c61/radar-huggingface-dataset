# buraks1/DEFDVO

## Resumen

DEFDVO (Deformable Deep Visual Odometry for Equirectangular Images) es un modelo de odometría visual profunda disenado especificamente para imagenes equirectangulares de 360 grados. Lo desarrollan Burak Sevsay, Egor Bondarev y Erkut Akdag, y su publicacion esta asociada a WACV 2027 (arXiv:2611.19095). El repositorio de Hugging Face, `buraks1/DEFDVO`, distribuye unicamente los pesos preentrenados en formato PyTorch (`.pth`).

El modelo aborda un problema concreto de robotica y vision por computador: estimar el movimiento de una camara a partir de secuencias de imagenes panoramicas 360, donde las distorsiones de la proyeccion equirectangular complican los metodos de odometria visual convencionales. La propuesta introduce mecanismos deformables ("deformable") para adaptarse a esas distorsiones geometricas.

Es relevante ahora porque la odometria visual con camaras 360 permite navegacion y mapeo con un campo de vision completo usando un unico sensor, lo que simplifica el hardware en robots, vehiculos y sistemas de realidad aumentada. El modelo se entrena sobre imagenes equirectangulares de TartanAirV2 (CC BY 4.0) y se publica bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal profunda de odometria visual con modulos deformables para imagenes equirectangulares (detalles de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pth`) |

## Arquitectura y entrenamiento

DEFDVO es una red de odometria visual profunda orientada a imagenes equirectangulares de 360 grados. El nombre indica el uso de mecanismos deformables, que en vision por computador se emplean para muestrear caracteristicas con offsets aprendidos y asi compensar deformaciones geometricas. En el caso de proyecciones equirectangulares, estas deformaciones son severas cerca de los polos, por lo que un muestreo adaptativo resulta adecuado. No se dispone en la informacion proporcionada del detalle de capas, numero de parametros ni del esquema exacto de entrenamiento (funcion de perdida, regimen de supervision, etc.).

El entrenamiento se realizo sobre las imagenes equirectangulares del conjunto TartanAirV2, publicado bajo licencia CC BY 4.0. TartanAir es un entorno sintetico de referencia para odometria visual y SLAM, lo que permite disponer de poses ground truth precisas. No se indica en la model card el numero de tokens, episodios ni si se aplicaron tecnicas de aumento de datos o refinamiento adicional.

## Capacidades

- Estimacion de odometria visual (pose relativa entre fotogramas) a partir de imagenes equirectangulares de 360 grados.
- Procesamiento de imagenes panoramicas con proyeccion equirectangular, incluyendo las zonas de distorsion polar.
- Integracion en pipelines de vision por computador basados en PyTorch.
- Evaluacion mediante el script `evaluate_360dvo.py` incluido en el repositorio de codigo.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni capacidades multilingues.
- No se documentan capacidades de vision adicionales (deteccion, segmentacion, profundidad) en la informacion disponible.

## Casos de uso

- Navegacion de robots moviles con camaras 360: el modelo estima el desplazamiento entre fotogramas panoramicos, lo que permite a un robot con una unica camara omnidireccional localizarse en interiores o exteriores sin depender de LiDAR.
- SLAM visual con campo de vision completo: las estimaciones de odometria de DEFDVO pueden alimentar el front-end de un sistema SLAM, aprovechando que la vista 360 reduce el riesgo de perder caracteristicas por rotaciones bruscas.
- Realidad aumentada y mixta: seguimiento de la pose de un casco o camara 360 para anclar contenido virtual de forma estable en entornos donde el usuario gira la cabeza.
- Vehiculos autonomos y ADAS: estimacion de movimiento con camaras panoramicas montadas en el techo, util como fuente redundante frente a camaras frontales o LiDAR.
- Drones e inspeccion aerea: odometria en grabaciones 360 de drones para reconstruccion y localizacion en entornos sin GPS.
- Investigacion en odometria visual: DEFDVO sirve como baseline reproducible sobre TartanAirV2 para comparar metodos de odometria con imagenes equirectangulares.
- Evaluacion de distorsion geometrica: el uso de modulos deformables permite estudiar como afecta la proyeccion equirectangular a los estimadores de pose y comparar con enfoques basados en cubemap o rectificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al paper (arXiv:2611.19095) para los resultados experimentales, pero no se incluyen tablas de metricas (por ejemplo, error de trayectoria absoluto o relativo) en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio de Hugging Face ocupa 0.0 GB segun la metadata, por lo que el tamano real de los pesos no se puede inferir de esa cifra.
- GPU recomendadas: no disponibles. Al ser un modelo de vision profunda en PyTorch, es esperable que pueda ejecutarse en GPU consumer, pero no hay datos confirmados en la informacion proporcionada.
- Cabida en GPU consumer: no confirmado.
- Opciones de despliegue: el flujo documentado usa el repositorio de GitHub (`BurakSevsay/DEFDVO`) y el script `evaluate_360dvo.py` con pesos `.pth`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada. Existen otros metodos de odometria visual profunda y de odometria con camaras 360 en la literatura (por ejemplo, enfoques basados en cubemap o en rectificacion de imagenes equirectangulares), pero no se incluyen en el material disponible cifras de parametros, contexto ni rendimiento que permitan una comparativa rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DEFDVO | no disponible | no aplica | no disponible | MIT | Pesos en Hugging Face |
| Alternativas de odometria 360 | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al entrenarse sobre TartanAirV2, un entorno sintetico, el rendimiento en escenas reales puede degradarse respecto al dominio de entrenamiento.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero la odometria puede acumular deriva (drift) en secuencias largas, como cualquier metodo de odometria visual.
- Limitaciones de contexto o idioma: no aplica; el modelo procesa imagenes, no texto.
- Restricciones de licencia: los pesos se publican bajo MIT, lo que permite uso comercial con atribucion. El conjunto de entrenamiento TartanAirV2 esta bajo CC BY 4.0, por lo que su uso debe respetar esa licencia.
- Caveats para produccion: la model card no documenta requisitos de preprocesado, resolucion de entrada esperada, ni el formato exacto de las poses de salida; es necesario consultar el repositorio de codigo. El repositorio de Hugging Face aparece con 0 descargas y 0 likes, y su tamano reportado es 0.0 GB, lo que sugiere que la metadata puede estar incompleta o que los pesos no estan efectivamente subidos; conviene verificar la descarga antes de integrarlo.
- El modelo esta asociado a una publicacion con fecha 2026/2027 (WACV 2027), por lo que la validacion por parte de la comunidad puede ser limitada en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/buraks1/DEFDVO
- Paper: https://arxiv.org/abs/2611.19095
- Codigo: https://github.com/BurakSevsay/DEFDVO
- Project page: https://buraksevsay.github.io/DEFDVO/
