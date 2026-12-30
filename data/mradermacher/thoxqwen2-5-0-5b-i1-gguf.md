# mradermacher/ThoxQwen2.5-0.5B-i1-GGUF

## Resumen

ThoxQwen2.5-0.5B-i1-GGUF es la version cuantizada en formato GGUF del modelo ThoxQwen2.5-0.5B, un modelo de lenguaje de 494.032.768 parametros derivado de la familia Qwen2.5 y publicado por el usuario Thox-ai. La cuantizacion la realiza mradermacher, especialista habitual en conversiones GGUF para llama.cpp, aplicando el metodo i1 (imatrix) para generar aproximadamente 27 variantes de cuantizacion ponderadas.

El modelo esta orientado a despliegue on-device y edge computing, con etiquetas que lo vinculan a un ecosistema propio (thox, thoxair, thoxos, meshstack) y a un objetivo local-first. El modelo base se entrena mediante SFT (supervised fine-tuning) sobre el dataset Thox-ai/thox-factory-sft-v5 y esta distribuido bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones significativas.

Su relevancia actual radica en que ocupa el rango de menos de 500 millones de parametros, un tamano donde los modelos GGUF pueden ejecutarse en CPU, movil o hardware embebido con un consumo de memoria inferior a 1 GB. La ventana de contexto, el numero exacto de tokens de entrenamiento y los resultados de benchmarks no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5; detalles no disponibles) |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q3_K_S, IQ3_S, IQ3_XS, Q2_K, IQ3_M, IQ4_XS, IQ4_NL, Q4_0, Q3_K_M, Q3_K_L, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (imatrix); modelo base en safetensors via transformers |

## Arquitectura y entrenamiento

El modelo base ThoxQwen2.5-0.5B emplea la arquitectura Qwen2.5, un transformer denso con decodificacion autoregresiva, de 494 millones de parametros totales. No hay informacion disponible sobre el numero de capas, dimensiones de atencion, cabezas o mecanismos GQA en la documentacion proporcionada; se desconocen tambien los detalles de inicializacion, vocabulario o longitudes de contexto entrenadas.

El ajuste se realizo mediante SFT sobre el dataset Thox-ai/thox-factory-sft-v5, segun la etiqueta del modelo base. No se indica si hubo etapas posteriores de RLHF, DPO u otro tipo de alineamiento, ni el numero de tokens consumidos en el entrenamiento. La cuantizacion i1/imatrix consiste en calcular una matriz de importancia sobre un corpus de calibracion para asignar bits de forma adaptativa por tensor, lo que mejora la perplejidad respecto a cuantizaciones estaticas del mismo tamano. La model card indica que las cuantizaciones estaticas estan disponibles en un repositorio paralelo.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de formato de dialogo (tag conversational).
- Modelo afinado con SFT, orientado a instrucciones y respuestas.
- Compatibilidad con llama.cpp, Ollama y endpoints compatibles con la API de Hugging Face.
- Capacidad de ejecucion on-device y en entornos edge, segun las etiquetas del repositorio.
- Integracion en el ecosistema thox (thoxos, thoxair, meshstack) segun las etiquetas del autor.
- Capacidades de codigo, matematicas, vision, tool calling, agentes o razonamiento multi-paso: no documentadas en la informacion disponible.

## Casos de uso

- Asistente local en dispositivos de recursos limitados: con cuantizaciones Q4_K_M de aproximadamente 0,5 GB, el modelo puede ejecutarse en Raspberry Pi, moviles o mini-PC sin GPU dedicada para chatbots basicos en ingles.
- Filtrado y clasificacion de texto en pipelines de ingesta: su tamano permite desplegarlo como microservicio CPU con llama.cpp para etiquetar o enrutar textos breves antes de pasarlos a modelos mayores.
- Generacion asistida en herramientas de escritorio: integracion via Ollama o llama.cpp para autocompletar, resumir o reformular texto en aplicaciones locales con requisito de privacidad.
- Prototipado rapido de asistentes conversacionales: al ser un modelo pequeno con licencia Apache 2.0, sirve para validar flujos de dialogo y plantillas de prompt antes de escalar a modelos mayores.
- Pruebas de despliegue de infraestructura thox/meshstack: su distribucion en 27 cuantizaciones permite evaluar el rendimiento de cada tamano en el hardware objetivo del ecosistema del autor.
- Educacion y experimentacion con cuantizacion: el repositorio incluye el fichero imatrix y todas las variantes, por lo que resulta un caso practico para estudiar el impacto de IQ1 a Q6_K en perplejidad y tamano, segun la documentacion de referencia enlazada.
- Inferencia en entornos sin conexion: el formato GGUF y su reducido peso permiten empotrar el modelo en imagenes de contenedor o firmwares para escenarios offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card se limita a enlazar la grafica de perplejidad de ikawrakow sobre tipos de cuantizacion (menor es mejor) y el analisis de Artefact2 sobre cuantizaciones; no se incluyen cifras de MMLU, HumanEval, GSM8K ni comparativas frente a otros modelos.

## Requisitos de hardware

- VRAM/RAM estimada: entre 0,4 GB (IQ1_S a IQ3_XS) y 0,6 GB (Q6_K) para los pesos GGUF; con overhead de contexto y runtime, aproximadamente 0,7-1,0 GB en total.
- GPU recomendadas: no requiere GPU. Puede ejecutarse en CPU; en GPU basta cualquier tarjeta con 1 GB de VRAM (GTX 1050, RTX 2050, iGPU con memoria compartida). En placas profesionales (A100, H100) el modelo estaria drasticamente infracapacitado.
- Cabe en consumer GPU y en hardware movil: si, en practicamente cualquier tarjeta grafica actual y en SoC tipo Raspberry Pi 4/5.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-webui, y servidores compatibles con GGUF; los endpoints del Hub son compatibles segun etiquetas del repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada. Con un modelo de menos de 500 millones de parametros en Q4_K_M y CPU moderna se espera un rendimiento interactivo, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se han encontrado datos comparativos en la informacion proporcionada. Como referencias de la misma categoria (modelos densos en rango 0,5B) podrian considerarse Qwen2.5-0.5B, SmolLM2-360M o Gemma-2-2b-it, pero no se dispone de cifras de rendimiento de ninguno en este contexto para comparar.

| Modelo | Parametros | Contexto | Licencia | Datos de benchmarks |
|---|---|---|---|---|
| ThoxQwen2.5-0.5B-i1-GGUF | 494 M | no disponible | Apache 2.0 | no disponible |
| Qwen2.5-0.5B | aproximadamente 500 M | no disponible | Apache 2.0 | no disponible |
| SmolLM2-360M | aproximadamente 360 M | no disponible | Apache 2.0 | no disponible |

## Limitaciones y advertencias

- Idioma: el modelo declara soporte unicamente de ingles; su rendimiento en castellano u otros idiomas es incierto.
- Riesgo de alucinacion elevado por su tamano (menos de 500 millones de parametros), especialmente en tareas de conocimiento factual, matematicas y razonamiento multi-paso.
- Las cuantizaciones IQ1_* y Q2_* tienen calidad muy baja segun la propia documentacion del cuantizador; para produccion se recomienda como minimo Q4_K_M o Q5_K_M.
- No hay informacion sobre sesgos, filtros de seguridad ni alineamiento; el modelo no ha pasado por etapas documentadas de RLHF o DPO, por lo que puede reproducir contenido no deseado.
- La model card es una plantilla generica de mradermacher y no documenta contexto, prompt template, estructura de chat ni conhecimiento especifico del modelo base.
- El modelo proviene de un autor (Thox-ai) con documentacion publica escasa; no se puede verificar el proceso de entrenamiento del SFT.
- Licencia Apache 2.0: uso comercial permitido con atribucion y sin restricciones de campo de uso, pero conviene revisar los terminos de la licencia del modelo base Qwen2.5 si hubiera componentes derivados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/ThoxQwen2.5-0.5B-i1-GGUF
- Modelo base: https://huggingface.co/Thox-ai/ThoxQwen2.5-0.5B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/ThoxQwen2.5-0.5B-GGUF
- Pagina de descarga de mradermacher: https://hf.tst.eu/model#ThoxQwen2.5-0.5B-i1-GGUF
- Dataset de SFT: Thox-ai/thox-factory-sft-v5 (referenciado en el repositorio)
- Guia de uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de perplejidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
