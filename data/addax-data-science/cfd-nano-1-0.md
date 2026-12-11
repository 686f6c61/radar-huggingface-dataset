# Addax-Data-Science/CFD-NANO-1-0

## Resumen

CFD-NANO-1-0 es un paquete de pesos redistribuido por Addax Data Science dentro de su plataforma AddaxAI, pensado para facilitar la integración de modelos de visión artificial en flujos de trabajo de ecología y monitorización de fauna. El modelo original es el Community Fish Detector (CFD), desarrollado por Filippo Varini, Dan Morris y los contribuidores del proyecto Community Fish Detector, y su propósito es la detección automática de peces en imágenes y fotogramas de vídeo procedentes de cámaras trampa, vídeos submarinos y datasets de biodiversidad acuática.

El repositorio no contiene un modelo de lenguaje ni un transformer generativo, sino pesos de un detector visual (previsiblemente una arquitectura tipo YOLO o similar, aunque la model card no lo especifica) empaquetados para su uso directo con AddaxAI. El tamaño del repositorio es de aproximadamente 0,1 GB, lo que es coherente con un detector ligero de pocos millones de parámetros. La relevancia actual reside en la creciente demanda de herramientas automatizadas para procesar grandes volúmenes de imágenes de cámaras trampa en estudios de biodiversidad, donde la anotación manual es inviable.

La información pública disponible es muy limitada: la model card se centra en la redistribución y en las atribuciones de licencia, y no detalla arquitectura, parámetros, contexto ni datos de entrenamiento. Esta ficha refleja únicamente lo que puede verificarse a partir de la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (detector visual; la model card no especifica la familia) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | Apache 2.0 (redistribución); los pesos originales conservan su licencia y atribución |
| Formato de pesos | no disponible (repo de 0,1 GB; presumiblemente pesos de detector, formato no especificado) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del detector. Por el contexto del proyecto (Community Fish Detector) y el tamaño del repositorio (0,1 GB), se trata de un detector visual ligero orientado a inferencia en tiempo real o casi real sobre imágenes de cámaras trampa. No se especifica si es un detector de una etapa (tipo YOLO) o de dos etapas (tipo Faster R-CNN), ni el backbone utilizado.

Respecto a los datos de entrenamiento, la model card menciona únicamente cuatro imágenes de ejemplo en el directorio `examples/`, con sus fuentes: el dataset Roboflow Fish (CC0), el dataset Deep Vision (CC BY 4.0), el MIT Sea Grant River Herring (CDLA-Permissive) y el Community Fish Detection Dataset distribuido vía LILA BC. No se indica el número de imágenes de entrenamiento, la composición del dataset, ni si hubo aumentación de datos o ajuste fino. No hay información sobre RLHF, DPO ni técnicas de optimización, algo esperable en un modelo de visión.

## Capacidades

- Detección de peces en imágenes y fotogramas de vídeo procedentes de cámaras trampa y entornos submarinos.
- Integración con la plataforma AddaxAI para procesamiento por lotes de imágenes de biodiversidad.
- Uso previsto en pipelines de ecología y monitorización de fauna acuática.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multimodalidad más allá de la visión.
- No se documentan capacidades multilingües (no aplica).
- No se documenta modo thinking, audio ni otras capacidades especiales.

## Casos de uso

- Monitorización de poblaciones de peces en ríos y lagos: el detector puede procesar lotes de imágenes de cámaras trampa subacuáticas para contar y localizar peces, reduciendo el trabajo manual de revisión en estudios de biodiversidad.
- Procesamiento de datasets de ciencia ciudadana: integrado en AddaxAI, permite filtrar automáticamente imágenes con presencia de peces en repositorios como LILA BC, acelerando la curaduría de datos.
- Seguimiento de especies invasoras: en combinación con un clasificador posterior, la detección previa de peces permite aislar fotogramas candidatos para identificar especies no nativas en cursos de agua monitorizados.
- Análisis de vídeo de estaciones de conteo de peces: el detector puede aplicarse fotograma a fotograma para estimar el paso de individuos en escalas de peces o pasos migratorios.
- Investigación académica en ecología: sirve como línea base reproducible para comparar detectores en estudios de visión por computador aplicada a fauna acuática.
- Automatización de inventarios en acuicultura: detección de individuos en imágenes de tanques o jaulas para estimar densidad y actividad, siempre que las condiciones visuales se parezcan a las del entrenamiento.
- Filtrado previo en proyectos de conservación con grandes volúmenes de imágenes: al ser un modelo ligero (repo de 0,1 GB), puede ejecutarse en estaciones de trabajo modestas para descartar imágenes sin peces antes de un análisis más costoso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del repositorio (0,1 GB) es plausible que quepa en GPUs de consumo, pero no se confirma.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? Probablemente sí, dado el tamaño del repo, pero no se confirma en la información proporcionada.
- Opciones de despliegue: la model card menciona integración con AddaxAI; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector visual).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de arquitectura que permitan una comparación rigurosa con otros detectores de peces o modelos de visión para fauna.

## Limitaciones y advertencias

- La información técnica publicada es mínima: no se documentan arquitectura, parámetros, datos de entrenamiento ni métricas, lo que dificulta evaluar su idoneidad para producción.
- El modelo se distribuye como redistribución para AddaxAI; los pesos originales conservan su licencia y atribución, y el usuario debe revisar las licencias individuales antes de usarlo.
- La licencia Apache 2.0 del repositorio de redistribución no garantiza que los pesos originales tengan la misma licencia; hay que verificar las licencias de cada componente.
- Riesgo de falsos positivos y negativos en condiciones visuales distintas a las del entrenamiento (turbidez, iluminación, especies no representadas).
- No se documentan sesgos conocidos ni evaluación de robustez.
- No se documenta el rendimiento en dominios distintos (agua dulce frente a marina, cámaras aéreas frente a subacuáticas).
- Al ser un detector visual, no ofrece capacidades de lenguaje ni de razonamiento; no debe presentarse como un modelo de propósito general.

## Enlaces

- Hugging Face: https://huggingface.co/Addax-Data-Science/CFD-NANO-1-0
- AddaxAI: https://addaxdatascience.com/addaxai/
- Addax Data Science: https://addaxdatascience.com/
- Repositorio Community Fish Detector: https://github.com/filippovarini/community-fish-detector
- Citación del trabajo original: https://github.com/filippovarini/community-fish-detector#citing-this-work
- Licencia del proyecto original: https://github.com/filippovarini/community-fish-detector
- LILA BC (dataset de biodiversidad): https://lila.science/
