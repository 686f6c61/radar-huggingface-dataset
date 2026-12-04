# mradermacher/Underdog-Poodle-4B-i1-GGUF

## Resumen

Underdog-Poodle-4B-i1-GGUF es la coleccion de cuantizaciones GGUF, generadas con imatrix, del modelo base LoyalAI/Underdog-Poodle-4B, un transformer denso de 4.326.350.848 parametros (aproximadamente 4,3 mil millones) orientado a tool calling, function calling y flujos de agentes. El trabajo de cuantizacion lo firma mradermacher, un publicador habitual de versiones GGUF de modelos abiertos, y esta pensado para ejecutar el modelo en llama.cpp, Ollama y otros runtimes compatibles con GGUF sin necesidad de GPU de datacenter.

El modelo base declara licencia cc-by-nc-4.0 con enlace a la licencia de Qwen3.5-4B, lo que sugiere que Underdog-Poodle-4B deriva de la familia Qwen3.5 y hereda su esquema de licencia no comercial. La model card del repositorio cuantizado identifica explicitamente el modelo como vision model, con ficheros mmproj alojados en el repositorio estatico hermano. La informacion publica disponible no detalla la longitud de contexto, la composicion del dataset de entrenamiento ni los resultados de benchmarks.

La relevancia de esta ficha esta en que ofrece un modelo de 4B especializado en agentes y tool calling en formato GGUF con cuantizaciones desde 2,1 GB hasta 3,7 GB, lo que lo hace desplegable en hardware de consumo. El repositorio acumula 2453 descargas y fue creado el 25 de octubre de 2026, con ultima actualizacion el 28 de noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de la familia Qwen3.5-4B, segun license_link); no se especifica si es MoE |
| Parametros totales | 4.326.350.848 (aproximadamente 4,3 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-IQ4_NL, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K; fichero imatrix incluido |
| Idiomas soportados | en (ingles, segun la model card) |
| Licencia | cc-by-nc-4.0 (no comercial) |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); safetensors en el modelo base |
| Tamano del repositorio | 39,2 GB |
| Vision | Si, modelo identificado como vision model; ficheros mmproj en el repositorio estatico |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base mas alla de su caracter denso y su linaje Qwen3.5-4B, inferido del enlace de licencia. No se detalla el numero de capas, la dimension oculta, el mecanismo de atencion ni si incorpora innovaciones como atencion lineal o decodificacion especulativa. Tampoco se especifica el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

Lo que si documenta el repositorio es el proceso de cuantizacion: mradermacher ha generado cuantizaciones i1 (imatrix) a partir del modelo base en formato Hugging Face, con un fichero imatrix propio que permite reproducir o generar cuantizaciones adicionales. Las cuantizaciones i1 se construyen con una matriz de importancia calculada sobre datos de calibracion, lo que en la practica mejora la calidad respecto a cuantizaciones estaticas del mismo tamano, especialmente en los rangos bajos (IQ3, IQ4). El autor remite a las cuantizaciones estaticas del repositorio Underdog-Poodle-4B-GGUF para quien prefiera ese formato.

## Capacidades

- Generacion de texto conversacional en ingles, con etiquetas de plantilla propias del modelo base.
- Tool calling y function calling, capacidades declaradas explicitamente en los tags del repositorio.
- Flujos de agentes y razonamiento multi-paso, segun los tags agents del modelo.
- Procesamiento de vision: la model card identifica el modelo como vision model y remite a los ficheros mmproj del repositorio estatico.
- Capacidades multilingues limitadas: la model card solo declara ingles.
- No se documentan capacidades de audio ni modos de razonamiento extendido (thinking mode) en la informacion disponible.

## Casos de uso

- Agentes locales de automatizacion: el modelo puede ejecutar bucles de tool calling en llama.cpp u Ollama sobre una estacion de trabajo, invocando APIs y funciones del sistema sin depender de la nube, gracias a su tamano de 4B y a las cuantizaciones de 2,7-3,3 GB.
- Asistentes de escritorio con privacidad: al ejecutarse en local con cuantizaciones Q4_K_M (2,9 GB), permite desplegar un asistente conversacional que no envia datos a terceros, adecuado para entornos con requisitos de confidencialidad.
- Prototipado rapido de pipelines de function calling: los tags tool-calling y agents permiten validar esquemas de llamadas a herramientas y formatos de respuesta antes de migrar a un modelo mayor, con un coste de inferencia minimo.
- Procesamiento de documentos con imagenes: al ser un modelo de vision, puede emplearse para extraer informacion de capturas, formularios o diagramas sencillos en flujos por lotes, siempre que se disponga de los ficheros mmproj.
- Educacion e investigacion: sirve como banco de pruebas para estudiar el comportamiento de modelos pequenos en tareas de agente y para comparar el impacto de distintas cuantizaciones i1 sobre la calidad de las llamadas a herramientas.
- Integracion en aplicaciones de escritorio y moviles: el rango de cuantizaciones desde 2,1 GB (Q2_K) permite empaquetar el modelo en aplicaciones con recursos limitados, aceptando la perdida de calidad de los rangos bajos.
- Evaluacion de cuantizaciones: el fichero imatrix y la bateria completa de cuantizaciones i1 permiten medir la degradacion de perplexidad y de precision en tool calling entre Q2_K y Q6_K sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio cuantizado no incluye tablas de MMLU, HumanEval, GSM8K ni metricas equivalentes, ni para el modelo base ni para las cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,1 GB con i1-Q2_K, 2,9 GB con i1-Q4_K_M y 3,7 GB con i1-Q6_K, mas el overhead de contexto y de los ficheros mmproj si se usa vision.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM es suficiente para las cuantizaciones Q4 y Q5; una RTX 3060 de 12 GB o una RTX 4090 permiten ejecutar Q6_K con contexto amplio y margen para el modelo de vision. En datacenter, A100 o H100 no son necesarias para este tamano, aunque permiten mayor throughput por batching.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 6 GB o mas, e incluso en CPU con llama.cpp usando cuantizaciones Q4.
- Opciones de despliegue: llama.cpp, Ollama, y runtimes compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints tipo OpenAI. vLLM y TGI no consumen GGUF de forma nativa, por lo que requeririan el modelo base en safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Underdog-Poodle-4B-i1-GGUF | 4,3B | no disponible | cc-by-nc-4.0 | GGUF | Especializado en tool calling y agentes; vision |
| Underdog-Poodle-4B (base) | 4,3B | no disponible | cc-by-nc-4.0 | safetensors | Modelo original de LoyalAI |
| Underdog-Poodle-4B-GGUF (estatico) | 4,3B | no disponible | cc-by-nc-4.0 | GGUF | Cuantizaciones estaticas del mismo autor |
| Qwen3.5-4B | 4B (aproximado) | no disponible | ver licencia Qwen | safetensors | Familia de la que parece derivar el modelo base |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia cc-by-nc-4.0: prohibido el uso comercial sin autorizacion expresa; cualquier despliegue en producto requiere revisar los terminos y, en su caso, negociar una licencia alternativa con el titular.
- Idioma: la model card solo declara ingles; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Contexto: no se publica la longitud de contexto, lo que impide garantizar conversaciones multi-turno largas o procesamiento de documentos extensos.
- Alucinacion: no hay evaluaciones publicadas de fidelidad ni de tasas de alucinacion; en tareas de agente, una llamada a herramienta mal formada puede tener efectos reales, por lo que conviene validar los argumentos antes de ejecutarlos.
- Cuantizaciones bajas: los rangos Q2_K e IQ2 pierden calidad de forma notable; para tool calling en produccion se recomienda Q4_K_M o superior.
- Vision: los ficheros mmproj no estan en este repositorio sino en el estatico; sin ellos, el modelo funciona solo como texto.
- Sesgos: no se documentan sesgos conocidos ni procesos de alineacion en la informacion disponible.
- Fecha de creacion futura: el repositorio figura creado el 25 de octubre de 2026, dato a verificar en la fuente original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Underdog-Poodle-4B-i1-GGUF
- Modelo base: https://huggingface.co/LoyalAI/Underdog-Poodle-4B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Underdog-Poodle-4B-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Underdog-Poodle-4B-i1-GGUF
- Licencia de referencia (Qwen3.5-4B): https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
