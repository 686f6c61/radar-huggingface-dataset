# mradermacher/molmoweb2_4B-GGUF

## Resumen

`mradermacher/molmoweb2_4B-GGUF` es una coleccion de cuantizaciones en formato GGUF del modelo `allenai/molmoweb2_4B`, un modelo multimodal de 4.205.751.296 parametros (~4,2 mil millones) desarrollado por el Allen Institute for AI (Ai2) y especializado en tareas de agente web, computer-use y automatizacion de navegador. El modelo base esta entrenado sobre los datasets `allenai/MolmoWebMix2`, `MolmoWebMix2-VQA` y `MolmoWebMix2-Grounding`, lo que orienta su entrenamiento hacia la comprension de capturas de pantalla, el grounding visual de elementos de interfaz y la toma de decisiones secuenciales en entornos web.

La relevancia de esta publicacion reside en que permite ejecutar un agente web multimodal de ~4B en hardware de consumo mediante llama.cpp y derivados, algo inviable con los pesos originales en precision completa (8,5 GB en f16). El repositorio ofrece 12 cuantizaciones estaticas (desde Q2_K de 2,1 GB hasta f16 de 8,5 GB) mas dos ficheros `mmproj` (proyeccion multimodal) en Q8_0 y f16, necesarios para procesar imagenes. La licencia Apache 2.0 facilita el uso comercial.

Es importante senalar que esta ficha describe la cuantizacion de mradermacher; los datos de arquitectura, entrenamiento y benchmarks del modelo base no estan incluidos en la informacion disponible y se marcan como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal con proyeccion visual, segun los ficheros `mmproj` del repo) |
| Parametros totales | 4.205.751.296 (~4,2B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; proyeccion multimodal en mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas) y safetensors en el modelo base |
| Tamano del repo | 40,3 GB |
| Modelo base | `allenai/molmoweb2_4B` |
| Libreria | transformers (metadatos del Hub); ejecucion via llama.cpp/derivados |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base `allenai/molmoweb2_4B`: no se especifica si es un transformer denso, un hibrido con encoder visual, ni el numero de capas, dimensiones o cabezas de atencion. Lo que si se deduce de los artefactos publicados es que se trata de un modelo multimodal: el repositorio incluye ficheros `mmproj` (proyeccion multimodal) en Q8_0 y f16, que en el ecosistema GGUF/llama.cpp corresponden al adaptador que proyecta las caracteristicas visuales al espacio del modelo de lenguaje. Esto confirma que el modelo procesa imagenes ademas de texto.

En cuanto al entrenamiento, los metadatos indican el uso de tres datasets de Ai2: `allenai/MolmoWebMix2` (mezcla principal para agente web), `MolmoWebMix2-VQA` (preguntas y respuestas visuales) y `MolmoWebMix2-Grounding` (localizacion de elementos en imagenes). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similar. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

La cuantizacion realizada por mradermacher es de tipo estatico (no hay cuantizaciones ponderadas/imatrix disponibles segun la model card) y se genero con `quantize_version: 2` y `output_tensor_quantised: 1`, con conversion desde el formato Hugging Face original. Los ficheros `mmproj` se ofrecen por separado porque en llama.cpp la parte visual se carga como componente independiente del modelo de lenguaje.

## Capacidades

- Procesamiento multimodal: acepta imagenes (capturas de pantalla, presumiblemente) junto con texto, gracias a los ficheros `mmproj` incluidos.
- Agente web y computer-use: el modelo esta etiquetado como `web-agent`, `computer-use` y `browser-automation`, lo que indica entrenamiento para interactuar con interfaces web.
- Grounding visual: el dataset `MolmoWebMix2-Grounding` sugiere capacidad para localizar elementos de interfaz (botones, campos, enlaces) en imagenes.
- VQA (Visual Question Answering): entrenado con `MolmoWebMix2-VQA` para responder preguntas sobre contenido visual.
- Generacion de texto conversacional: la etiqueta `conversational` y el formato de chat indican soporte de dialogos multi-turno.
- Razonamiento multi-paso orientado a tareas: coherente con el caso de uso de automatizacion de navegador, aunque no se documenta explicitamente un modo de razonamiento extendido.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos (`language: en`); no se declara soporte de otros idiomas.
- Capacidades especiales (vision, audio, thinking mode): vision confirmada por los `mmproj`; audio y modo de razonamiento no disponibles.

## Casos de uso

- Automatizacion de navegador en tareas repetitivas: el modelo puede recibir capturas de pantalla de una pagina web y decidir la siguiente accion (clic, escritura, scroll) gracias a su entrenamiento en `MolmoWebMix2`. Su tamano de ~4B permite ejecutarlo en local junto con un framework de agentes (por ejemplo, Playwright o Selenium) sin depender de APIs externas.
- Agente de computer-use en escritorio: integrado en un bucle que captura la pantalla y ejecuta acciones del sistema, el modelo puede completar flujos como rellenar formularios o navegar menus, siempre que la tarea este en ingles y el entorno sea controlado.
- Extraccion de datos de interfaces web (scraping visual): usando la capacidad de grounding, el modelo localiza elementos concretos en capturas (precios, botones de compra, campos de busqueda) y devuelve sus coordenadas o descripciones, util para pipelines de extraccion donde el HTML es dinamico o esta ofuscado.
- Asistente de accesibilidad para navegacion: el modelo puede describir el contenido de una pantalla y sugerir la accion siguiente a un usuario con dificultades visuales, aprovechando VQA y grounding.
- Control de calidad de interfaces (QA visual): dado un conjunto de capturas de una aplicacion web, el modelo responde preguntas sobre si ciertos elementos estan presentes, visibles o correctamente etiquetados, integrándose en pruebas end-to-end.
- Prototipado de agentes web en estaciones de trabajo sin GPU de datacenter: con la cuantizacion Q4_K_M (2,8 GB) mas `mmproj-Q8_0` (0,5 GB), el modelo cabe en una GPU de consumo de 8 GB y permite iterar sobre prompts y flujos de agente localmente antes de escalar a un modelo mayor.
- Educacion e investigacion en agentes multimodales: al ser Apache 2.0 y de tamano reducido, sirve como banco de pruebas para estudiar tecnicas de prompting, memoria y planificacion en agentes web sin costes de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio de cuantizaciones no incluye metricas de evaluacion (ni MMLU, ni HumanEval, ni GSM8K, ni benchmarks especificos de agentes web como WebArena o Mind2Web), y tampoco se han proporcionado datos del modelo base `allenai/molmoweb2_4B`.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar overhead de contexto ni cache KV):
  - Q2_K: ~2,1 GB
  - Q3_K_S / Q3_K_M / Q3_K_L: ~2,2-2,6 GB
  - Q4_K_S / IQ4_XS / Q4_K_M: ~2,7-2,8 GB
  - Q5_K_S / Q5_K_M: ~3,1-3,2 GB
  - Q6_K: ~3,6 GB
  - Q8_0: ~4,6 GB
  - f16: ~8,5 GB
  - Anadir ~0,5 GB (mmproj-Q8_0) o ~0,8 GB (mmproj-f16) para procesar imagenes.
- GPU recomendadas:
  - Consumer: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090. Cualquier GPU con 6-8 GB puede ejecutar Q4_K_M con mmproj; con 4 GB solo caben Q2_K/Q3.
  - Datacenter: A100, H100, L40S sobradamente; utiles si se necesita alto throughput con lotes grandes.
- Cabe en GPU de consumo: si, desde GPUs de 4 GB (Q2_K/Q3) hasta 8 GB (Q4_K_M + mmproj) o 12 GB (Q6_K/Q8_0 + mmproj con margen).
- Opciones de despliegue: llama.cpp (nativo para GGUF y mmproj), Ollama (importando el GGUF), llama-cpp-python, y servidores compatibles con la API de llama.cpp. vLLM y TGI no consumen GGUF de forma nativa; para esos motores habria que usar el modelo base en safetensors (`allenai/molmoweb2_4B`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como referencia cualitativa, la model card etiqueta Q4_K_S y Q4_K_M como "fast, recommended" y Q8_0 como "fast, best quality", sin cifras.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de sus competidores directos en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas objetivas de tamano, licencia y formato.

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato disponible |
|---|---|---|---|---|---|
| `mradermacher/molmoweb2_4B-GGUF` (esta ficha) | ~4,2B | no disponible | Agente web multimodal (imagen + texto) | Apache 2.0 | GGUF (12 cuantizaciones + mmproj) |
| `allenai/molmoweb2_4B` (base) | ~4,2B | no disponible | Agente web multimodal | Apache 2.0 | safetensors (Hugging Face) |
| Otros modelos de agente web open source de ~3-7B | no disponible | no disponible | Agente web / computer-use | variable | variable |

No se identifican en la informacion proporcionada alternativas concretas con las que comparar metricas. Cualquier comparacion de rendimiento con modelos como Qwen2-VL, Llama 3.2 Vision o modelos especializados en computer-use requeriria datos de benchmarks que no estan disponibles aqui.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles (`language: en`). Su uso en castellano u otros idiomas no esta garantizado y probablemente degrade el rendimiento en tareas de agente.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible, pero al estar entrenado sobre datos web (MolmoWebMix2) es previsible que herede sesgos de ese corpus.
- Alucinacion: no hay evaluacion publicada de tasas de alucinacion. En tareas de agente web, una alucracion sobre la existencia o posicion de un elemento de interfaz puede provocar acciones erroneas; se recomienda validar cada accion contra el estado real de la pagina.
- Contexto: la longitud de contexto no esta disponible, lo que impide planificar tareas que requieran historiales largos de interaccion sin medir previamente.
- Cuantizaciones de baja precision: Q2_K y Q3_K_S/M/L degradan la calidad; la model card marca Q3_K_M como "lower quality". Para tareas de grounding visual, donde la precision espacial es critica, se recomienda Q4_K_M o superior.
- Componente multimodal separado: es imprescindible cargar el fichero `mmproj` correspondiente para que el modelo procese imagenes; olvidarlo convierte el modelo en texto solo y rompe los casos de uso de agente web.
- Cuantizaciones ponderadas/imatrix: no estan disponibles segun la model card; solo hay cuantizaciones estaticas.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base `allenai/molmoweb2_4B` y de los datasets de Ai2 por si imponen restricciones adicionales de atribucion o uso.
- Produccion: al no haber benchmarks publicados ni datos de contexto, cualquier despliegue en produccion deberia ir precedido de una evaluacion propia sobre las tareas objetivo (por ejemplo, WebArena o un conjunto interno de capturas).
- Fecha de creacion: el repositorio aparece creado el 2026-12-17 segun los metadatos del Hub; verificar la vigencia de los enlaces y del modelo base antes de adoptarlo.

## Enlaces

- Repositorio de cuantizaciones GGUF: https://huggingface.co/mradermacher/molmoweb2_4B-GGUF
- Modelo base: https://huggingface.co/allenai/molmoweb2_4B
- Pagina de descargas del autor para este modelo: https://hf.tst.eu/model#molmoweb2_4B-GGUF
- FAQ y peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (README de TheBloke citado por el autor): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Datasets de entrenamiento: https://huggingface.co/datasets/allenai/MolmoWebMix2 , https://huggingface.co/datasets/allenai/MolmoWebMix2-VQA , https://huggingface.co/datasets/allenai/MolmoWebMix2-Grounding
- Empresa del autor de las cuantizaciones: https://www.nethype.de/
