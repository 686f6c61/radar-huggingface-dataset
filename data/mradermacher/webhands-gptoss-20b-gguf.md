# mradermacher/webhands-gptoss-20b-GGUF

## Resumen

Webhands-gptoss-20b-GGUF es la version cuantizada en formato GGUF del modelo Webhands-gptoss-20b, un ajuste fino (LoRA) del modelo GPT-OSS de 20B de parametros de OpenAI, especializado en tareas de agente web y computer-use. Lo publica el usuario mradermacher, conocido por generar cuantizaciones estaticas de modelos abiertos, a partir del modelo base de nikkuisgoodboy. El modelo original se entrena sobre el dataset webhands-phase1 para operar con arboles de accesibilidad (accessibility-tree) y tool calling, lo que lo orienta a la automatizacion de navegadores y entornos de escritorio.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un agente web de 20B en hardware local mediante cuantizaciones que van desde Q2_K (12,2 GB) hasta Q8_0 (22,4 GB). El modelo hereda la licencia Apache 2.0 del GPT-OSS original, lo que facilita su uso comercial. La informacion disponible sobre arquitectura, contexto y datos de entrenamiento del modelo base es limitada en la documentacion proporcionada, por lo que varios apartados tecnicos se marcan como no disponibles.

El modelo esta orientado exclusivamente al idioma ingles y su caso de uso principal es la interaccion con paginas web y aplicaciones mediante representaciones del arbol de accesibilidad, en lugar de vision por pixeles. Esto reduce los requisitos de computo frente a agentes multimodales y facilita el despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base GPT-OSS, transformer; detalles no especificados) |
| Parametros totales | 20.914.757.184 (20,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino mediante LoRA del GPT-OSS de 20B de OpenAI, segun indican las etiquetas de la model card (gpt-oss, lora). El ajuste se realizo sobre el dataset webhands-phase1, orientado a tareas de agente web, navegacion y computer-use. La model card no detalla la composicion del dataset, el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifica la arquitectura interna del GPT-OSS subyacente (atencion, capas, mecanismos de decodificacion) en la informacion disponible.

La innovacion destacable es el enfoque de representacion del entorno: el modelo trabaja con arboles de accesibilidad (accessibility-tree) y tool calling en lugar de vision por pixeles, lo que es coherente con las etiquetas browsergym y accessibility-tree. Esta eleccion reduce la carga computacional y permite que un modelo de 20B opere como agente de navegador en hardware de consumo. No se dispone de informacion sobre tecnicas de decodificacion especulativa ni de atencion lineal en el material proporcionado.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling y function calling para interactuar con herramientas externas.
- Agente web: navegacion y control de paginas mediante arboles de accesibilidad.
- Computer-use: interaccion con entornos de escritorio y aplicaciones.
- Razonamiento multi-paso orientado a tareas de agente (planificacion de acciones).
- Integracion con entornos BrowserGym para evaluacion de agentes web.
- Capacidad de ejecucion local mediante cuantizaciones GGUF.
- No se ha documentado soporte de vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Automatizacion de pruebas de interfaz web: el modelo puede actuar como agente que recorre flujos de usuario en un navegador usando el arbol de accesibilidad, integrandose en pipelines de CI/CD para validar regresiones de UI sin necesidad de scripts fragiles.
- Asistente de navegacion para tareas repetitivas: rellenar formularios, extraer datos de paginas y navegar entre secciones, aprovechando el tool calling para ejecutar acciones concretas sobre el DOM.
- Agente de soporte interno: gestionar incidencias en aplicaciones web corporativas interpretando la estructura accesible de la pagina y ejecutando acciones guiadas por el usuario.
- Automatizacion de tareas de escritorio: control de aplicaciones mediante computer-use para tareas de copia de datos, generacion de informes o gestion de archivos.
- Evaluacion y desarrollo de agentes: servir como modelo de referencia en entornos BrowserGym para comparar estrategias de planificacion y tool calling.
- Despliegue en estaciones de trabajo con GPU de consumo: al disponer de cuantizaciones desde 12,2 GB, puede ejecutarse en equipos con 16-24 GB de VRAM para prototipos de agentes locales sin depender de la nube.
- Generacion de acciones estructuradas: producir llamadas a herramientas en formato JSON para orquestadores que necesiten un modelo local de planificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K y Q3_K_S en torno a 12,2 GB; Q4_K_M en torno a 15,9 GB; Q5_K_M en torno a 17,0 GB; Q6_K y Q8_0 en torno a 22,3-22,4 GB (el tamano del archivo no incluye el overhead de contexto y cache KV).
- GPU recomendadas: para Q4_K_M, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente; para Q8_0 se recomienda A100 40 GB, H100 o RTX 4090 con contexto reducido.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas para cuantizaciones Q4/Q5; en tarjetas de 12 GB solo con Q2_K o Q3_K_S y contexto limitado.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webhands-gptoss-20b-GGUF | 20,9B | no disponible | Agente web / computer-use | apache-2.0 | GGUF en Hugging Face |
| GPT-OSS 20B (base) | 20B | no disponible | Proposito general | apache-2.0 | Pesos originales de OpenAI |
| Qwen3-30B-A3B-abliterated-GGUF | 30B (MoE, ~3B activos) | no disponible | Proposito general | no disponible | GGUF en Hugging Face |

La comparativa se limita a estos modelos por la informacion disponible; no se dispone de datos de rendimiento comparables entre ellos.

## Limitaciones y advertencias

- Solo soporta ingles; no se ha documentado capacidad multilingue.
- Riesgo de alucinacion en la generacion de acciones o llamadas a herramientas, especialmente en paginas con estructuras de accesibilidad complejas o incompletas.
- El modelo depende de la calidad del arbol de accesibilidad expuesto por la pagina o aplicacion; entornos con accesibilidad deficiente degradan su rendimiento.
- No se dispone de datos de contexto maximo, lo que impide garantizar el manejo de conversaciones o paginas muy largas.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M) pueden degradar la precision en tool calling; se recomienda Q4_K_M o superior para produccion.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base GPT-OSS y del dataset de ajuste antes de un uso comercial a gran escala.
- No hay informacion sobre sesgos especificos ni sobre evaluaciones de seguridad del ajuste fino.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria del rendimiento de estas cuantizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/webhands-gptoss-20b-GGUF
- Modelo base: https://huggingface.co/nikkuisgoodboy/webhands-gptoss-20b
- Dataset de entrenamiento: https://huggingface.co/datasets/nikkuisgoodboy/webhands-phase1
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#webhands-gptoss-20b-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
