# facebook/SCALE4D

## Resumen

SCALE4D es un modelo feedforward de reconstruccion 4D metrica desarrollado por Reality Labs Research (Meta) en colaboracion con la University of Virginia. Predice geometria 3D metrica y trayectorias de puntos a partir de videos de una o varias vistas, con acondicionamiento opcional por camaras calibradas. Su objetivo es servir de base para la percepcion embodied, es decir, para sistemas roboticos y de vision egocentrica que necesitan entender el movimiento y la estructura del entorno en escala metrica real.

El modelo se presenta como una alternativa a los modelos 4D feedforward existentes, que segun los autores infrautilizan las vistas sincronizadas y las camaras calibradas de las que disponen los sistemas embodied. SCALE4D unifica en un unico modelo la prediccion de geometria y de trayectorias, y admite tanto entrada monocula como multivista.

En el momento de redactar esta ficha, el repositorio de Hugging Face (3.6 GB) contiene unicamente ejemplos y el video suplementario de la pagina del proyecto; los checkpoints y los datos de evaluacion estan anunciados como "de proxima publicacion". Esto limita la evaluacion practica del modelo: no hay pesos descargables ni resultados de benchmarks publicados en la informacion disponible. La licencia es CC BY-NC 4.0, lo que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo feedforward de reconstruccion 4D; detalles en el informe tecnico) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (procesa videos de una o varias vistas; sin ventana de tokens especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision; no es un modelo de lenguaje) |
| Licencia | CC BY-NC 4.0 (uso no comercial) |
| Formato de pesos | no disponible (checkpoints aun no publicados) |

## Arquitectura y entrenamiento

La informacion disponible describe SCALE4D como un modelo feedforward unificado que predice geometria 3D metrica y trayectorias de puntos 3D a partir de videos de una o varias vistas, con acondicionamiento opcional de camaras calibradas. No se especifican en la model card el tipo de backbone (transformer, hibrido u otro), el numero de parametros, la composicion del dataset de entrenamiento, el numero de tokens o muestras vistas, ni si se emplearon tecnicas de alineacion como RLHF o DPO (en un modelo de vision estas tecnicas no serian el mecanismo habitual). Tampoco se detallan innovaciones concretas como atencion lineal o decodificacion especulativa.

La motivacion tecnica declarada es que los modelos 4D feedforward existentes desaprovechan las vistas sincronizadas y las camaras calibradas que los sistemas embodied tienen disponibles. SCALE4D incorpora esa informacion como acondicionamiento opcional, lo que le permite operar tanto en regimen monoculo como multivista. Para obtener detalles de arquitectura, datos de entrenamiento y funcion de perdida es necesario consultar el informe tecnico enlazado en la model card (arXiv:2611.35119).

## Capacidades

- Reconstruccion 4D metrica: prediccion de geometria 3D en escala metrica a partir de video.
- Seguimiento de puntos 3D (point tracking): estimacion de trayectorias de puntos a lo largo del tiempo.
- Entrada multivista: procesa videos sincronizados de varias camaras.
- Entrada monocula: funciona tambien con una unica vista.
- Acondicionamiento por camaras: acepta parametros de camara calibrados como entrada opcional.
- Orientacion a percepcion embodied: disenado para escenas egocentricas y roboticas.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso en el sentido de un LLM.
- Capacidades multilingues: no aplica.

## Casos de uso

- Robotica de manipulacion: estimar la trayectoria 3D de objetos y del efector final en escala metrica para planificacion de agarre y control, usando las camaras calibradas del robot como acondicionamiento.
- Navegacion de agentes embodied: reconstruir la geometria del entorno en metros a partir de video egocentrico para localizacion relativa y evitacion de obstaculos.
- Captura de movimiento multivista: reconstruir trayectorias de puntos coherentes entre varias camaras sincronizadas en estudios de captura o entornos de produccion.
- Analisis de video egocentrico: extraer estructura 3D y movimiento de grabaciones en primera persona (por ejemplo, gafas inteligentes) para analitica de actividad.
- Generacion de datos sinteticos y anotacion: producir trayectorias 3D y geometria metrica como pseudoetiquetas para entrenar otros modelos de percepcion.
- Investigacion en vision 4D: banco de pruebas para estudiar el efecto del acondicionamiento por camara y de las vistas multiples en la calidad de la reconstruccion.
- Gemelos digitales y escaneo: reconstruccion metrica de escenas a partir de barridos de video para documentacion o simulacion (sujeto a la restriccion no comercial).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de metricas (por ejemplo, error de trayectoria, error de profundidad o precision de pose) ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se han publicado los pesos ni el numero de parametros).
- GPU recomendadas: no disponible; el informe tecnico y el repositorio de codigo son la referencia para los requisitos reales.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; no hay integracion documentada con vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a LLM y no aplicables directamente a este modelo).
- Latencia y throughput: no disponibles.
- Nota practica: el repositorio ocupa 3.6 GB y contiene ejemplos y video; los checkpoints estan pendientes de publicacion.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| SCALE4D | Reconstruccion 4D metrica feedforward | no disponible | Video mono/multivista con camara opcional | CC BY-NC 4.0 | Anunciados, no publicados |
| Alternativas de reconstruccion 4D feedforward | Reconstruccion 4D | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos suficientes para comparar con alternativas concretas (parametros, contexto, rendimiento o licencia). Se indica "no disponible".

## Limitaciones y advertencias

- Pesos no publicados: en el momento de la ficha, el repositorio solo contiene ejemplos y video; no es posible ejecutar el modelo.
- Licencia CC BY-NC 4.0: prohibido el uso comercial sin autorizacion expresa; relevante para cualquier despliegue en produccion.
- Ausencia de benchmarks: no hay metricas publicadas que permitan estimar la precision en tareas concretas.
- Ambito restringido a vision: no es un modelo de lenguaje; no cubre generacion de texto, codigo ni tool calling.
- Riesgo de alucinacion geometrica: como todo modelo feedforward de reconstruccion, puede producir geometria o trayectorias plausibles pero incorrectas en escenas con oclusiones, texturas repetitivas o movimiento rapido; no se documentan en la informacion disponible los sesgos especificos.
- Dependencia de calibracion: el acondicionamiento por camara requiere parametros calibrados correctos; errores de calibracion degradarian la escala metrica.
- Idiomas y sesgos demograficos: no documentados en la informacion disponible.
- Madurez: proyecto de investigacion con fecha de publicacion reciente; la API y los checkpoints pueden cambiar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/facebook/SCALE4D
- arXiv: https://arxiv.org/abs/2611.35119
- Pagina del proyecto: https://facebookresearch.github.io/rlr_scale4d/
- Informe tecnico (PDF): https://facebookresearch.github.io/rlr_scale4d/scale4d.pdf
- Demo en vivo: https://facebookresearch.github.io/rlr_scale4d/demo.html
- Codigo en GitHub: https://github.com/facebookresearch/rlr_scale4d
- Licencia: https://github.com/facebookresearch/rlr_scale4d/blob/main/LICENSE
