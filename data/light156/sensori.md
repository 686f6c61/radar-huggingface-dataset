# light156/Sensori

## Resumen

Sensori es un modelo fundacional auto-supervisado que aprende representaciones generales de salud y enfermedad humana directamente a partir de 24 horas de movimiento bruto de muñeca en tres ejes (acelerometria). Lo desarrolla un consorcio academico liderado por investigadores de OxWearables (University of Oxford) junto con colaboradores de Reino Unido, China y Estados Unidos, y se publico en el paper titulado "Learning Human Health and Diseases from 24-hour Wrist Movement" (arXiv:2608.29494, 2026).

El modelo se entreno y evaluo sobre cuatro cohortes poblacionales: UK Biobank, English Longitudinal Study of Ageing, China Kadoorie Biobank y National Health and Nutrition Examination Survey, que suman 126.414 participantes y 704.652 dias-persona de registros en condiciones de vida libre. Resuelve el problema de la falta de representaciones transferibles en datos de acelerometria sanitaria, donde los modelos especificos por tarea no generalizan entre cohortes ni dispositivos.

Es relevante ahora porque propone un enfoque de "foundation model" para series temporales de sensores ponibles, similar a lo que han hecho los LLM en texto o los modelos de vision generalistas, y porque publica codigo, tutoriales y proyecto web junto con el modelo. El tamano del repositorio es de 0,5 GB, lo que sugiere un modelo de escala moderada, aunque el numero exacto de parametros no figura en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo fundacional auto-supervisado para series temporales de acelerometria; framework PyTorch) |
| Parametros totales | No disponible (repositorio de 0,5 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (se describe el procesamiento de 24 horas de movimiento bruto tri-axial) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje; entrada modalidad acelerometria) |
| Licencia | Academic Use Licence (uso academico no comercial; comercial a traves de Oxford University Innovation) |
| Formato de pesos | No disponible (libreria pytorch; el repo ocupa 0,5 GB) |

## Arquitectura y entrenamiento

Sensori es un modelo fundacional auto-supervisado (self-supervised learning) especialmente disenado para aprender representaciones a partir de series temporales de acelerometria tri-axial de muñeca. La model card no detalla la arquitectura interna (transformer, convolucional o hibrida), por lo que ese dato queda como no disponible. La entrada es movimiento bruto en tres ejes durante ventanas de 24 horas, lo que sugiere un enfoque de modelado de series largas para capturar patrones circadianos y de actividad a lo largo del dia.

El entrenamiento se realizo con datos de cuatro cohortes poblacionales de Reino Unido, China y Estados Unidos, con 126.414 participantes y 704.652 dias-persona de grabaciones en vida libre. El caracter auto-supervisado implica que el modelo aprende sin etiquetas de salud, y las representaciones se evaluan posteriormente en tareas clinicas o de investigacion. La model card no indica el numero de tokens, la composicion detallada del dataset ni si hubo etapas de ajuste con RLHF o DPO, por lo que no se puede confirmar si el entrenamiento incluyo fases supervisadas. La innovacion principal es el uso de datos de vida libre a gran escala (24 horas continuas) en lugar de grabaciones clinicas controladas, junto con la validacion externa en cohortes independientes de tres paises.

## Capacidades

- Aprendizaje auto-supervisado de representaciones a partir de movimiento tri-axial bruto de muñeca.
- Procesamiento de ventanas de 24 horas, lo que permite capturar patrones circadianos y de actividad diaria.
- Transferibilidad entre cohortes: entrenado con datos de Reino Unido, China y Estados Unidos y evaluado en cohortes independientes.
- Se utiliza como backbone para tareas de salud y enfermedad (probablemente clasificacion, regresion o prediccion de fenotipos, aunque las tareas concretas no se detallan en la informacion disponible).
- No es un modelo de generacion de texto ni de vision; no hay soporte de tool calling, function calling ni agentes descrito.
- No se detallan capacidades multilingues ni modos de razonamiento tipo thinking.

## Casos de uso

- Investigacion epidemiologica en cohortes de wearables: el modelo proporciona embeddings de salud a partir de acelerometria bruta que sirven como entrada para analisis de asociacion entre actividad fisica y fenotipos, reduciendo el coste de disenar modelos especificos por cohorte.
- Reproduccion y extension de estudios en UK Biobank: investigadores con acceso a los datos pueden cargar los pesos y evaluar su rendimiento en subconjuntos especificos, aprovechando que el modelo ya fue entrenado con 704.652 dias-persona de registros.
- Transferencia a nuevas cohortes: el modelo se ha evaluado en cuatro cohortes de tres paises, lo que permite usarlo como base para adaptar modelos a cohortes locales con pocos datos etiquetados (fine-tuning ligero).
- Clasificacion de fenotipos de salud a partir de wearable: al procesar 24 horas de movimiento, puede alimentar clasificadores para tareas como deteccion de alteraciones del sueno, fragilidad o niveles de actividad, aunque las tareas concretas deben validarse con datos propios.
- Desarrollo de herramientas academicas abiertas: el codigo y los tutoriales en GitHub permiten a grupos de investigacion integrar el backbone en pipelines de saudacion y analisis.
- Investigacion comparativa entre metodos de aprendizaje auto-supervisado en series temporales: al ser un modelo abierto bajo licencia academica, sirve como referencia (baseline) en estudios sobre SSL en acelerometria.
- Validacion externa de modelos en datos sanitarios: al haberse entrenado y evaluado en cohortes independientes, es util para estudiar generalizacion entre poblaciones del Reino Unido, China y Estados Unidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los resultados se reportan en el paper (arXiv:2608.29494) y en el sitio web del proyecto, pero no se incluyen cifras concretas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,5 GB, lo que sugiere que los pesos caben en GPU consumer de 8-12 GB, pero no se puede confirmar sin conocer la arquitectura.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del repo, es probable que una GPU consumer de gama media (por ejemplo, RTX 3060 o superior) sea suficiente para inferencia, aunque no esta confirmado.
- Cabe en consumer GPU: probablemente si, dado el tamano de 0,5 GB, pero no confirmado.
- Opciones de despliegue: la libreria es PyTorch. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo de series temporales). El repositorio de GitHub proporciona codigo y tutoriales.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (modelos fundacionales auto-supervisados para acelerometria de muñeca). Las alternativas academicas como los modelos SSL de la literatura OxWearables no aparecen citadas con datos en el material.

## Limitaciones y advertencias

- Licencia academica: la Academic Use Licence restringe el uso a investigacion academica interna no comercial. Para uso comercial es necesario contactar con Oxford University Innovation, como se indica en el archivo LICENSE.md del repositorio.
- Sesgos de las cohortes de entrenamiento: los datos provienen de UK Biobank, ELSA, China Kadoorie Biobank y NHANES; los modelos pueden heredar sesgos de seleccion y caracteristicas demograficas de estas poblaciones.
- Riesgo de mal generalizacion a dispositivos y condiciones no representadas: aunque se evaluo en cuatro cohortes de tres paises, no se detalla la diversidad de dispositivos wearable utilizados.
- Dependencia de la calidad del movimiento de muñeca: la entrada es acelerometria tri-axial; la colocacion del dispositivo, la calidad del registro y la cumplimentacion del usuario pueden afectar las representaciones.
- No es un modelo de proposito general: no genera texto ni imagenes; cualquier uso como LLM o vision esta fuera de su ambito.
- No se proporcionan metricas detalladas de rendimiento en la informacion disponible, lo que dificulta la comparacion objetiva con otras soluciones.
- La model card no detalla la arquitectura ni el numero de parametros, lo que limita la estimacion de requisitos de hardware.
- No se dispone de informacion sobre interpretabilidad o calibracion de las predicciones, relevante para aplicaciones clinicas.

## Enlaces

- Hugging Face: https://huggingface.co/light156/Sensori
- Codigo y tutoriales: https://github.com/OxWearables/Sensori
- Sitio web del proyecto: https://oxwearables.github.io/Sensori
- Paper: https://arxiv.org/abs/2608.29494
- Licencia: https://github.com/OxWearables/Sensori/blob/main/LICENSE.md
