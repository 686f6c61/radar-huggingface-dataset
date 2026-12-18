# mradermacher/molmoweb2_27B-GGUF

## Resumen

`mradermacher/molmoweb2_27B-GGUF` es la version cuantizada en formato GGUF del modelo `allenai/molmoweb2_27B`, desarrollado por el Allen Institute for AI (Ai2). Se trata de un modelo multimodal especializado en tareas de agente web, automatizacion de navegador y computer-use, es decir, interpretar capturas de pantalla de interfaces web y ejecutar acciones sobre ellas. El modelo base cuenta con 26.895.998.464 parametros (aproximadamente 27B) y fue entrenado sobre los datasets `allenai/MolmoWebMix2`, `MolmoWebMix2-VQA` y `MolmoWebMix2-Grounding`.

La relevancia de esta ficha radica en que ofrece una distribucion en GGUF del modelo original, lo que permite su despliegue en entornos con `llama.cpp`, Ollama u otros motores compatibles, incluyendo hardware de consumo, algo que no es posible con los pesos originales en formato transformers. La cuantizacion la realiza mradermacher, un tercero, no el autor original del modelo, y se publica bajo licencia Apache 2.0. El modelo esta etiquetado unicamente para ingles (`en`).

La informacion disponible es limitada: no se proporcionan detalles sobre arquitectura interna, longitud de contexto, datos de entrenamiento (numero de tokens, composicion), ni resultados de benchmarks. Esta ficha refleja fielmente esa escasez de datos y marca como "no disponible" todo aquello que no consta en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal con componente de vision, segun tags `multimodal` y ficheros `mmproj`) |
| Parametros totales | 26.895.998.464 (aproximadamente 27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS; ademas mmproj-Q8_0 y mmproj-f16 para el componente multimodal |
| Idiomas soportados | ingles (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con ficheros `mmproj` separados para la parte multimodal) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base `allenai/molmoweb2_27B`. Los metadatos y tags indican que es un modelo multimodal (`multimodal`), orientado a agentes web (`web-agent`, `computer-use`, `browser-automation`), con un componente de proyeccion multimodal distribuido en ficheros `mmproj` (Q8_0 y f16). El numero de parametros totales es de 26.895.998.464. No consta si emplea un transformer denso, MoE o una arquitectura hibrida, ni si utiliza tecnicas como decodificacion especulativa o atencion lineal.

En cuanto al entrenamiento, la model card cita tres datasets de Ai2: `allenai/MolmoWebMix2`, `allenai/MolmoWebMix2-VQA` y `allenai/MolmoWebMix2-Grounding`. Estos nombres sugieren un entrenamiento orientado a tareas de comprension visual de paginas web (VQA) y localizacion/grounding de elementos en pantalla, coherente con el proposito de automatizacion de navegador. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documenta ninguna innovacion tecnica destacable mas alla de su enfoque especifico en agentes web.

## Capacidades

- Comprension multimodal de capturas de pantalla de paginas web y interfaces de usuario.
- Automatizacion de navegador y computer-use: interpretacion de elementos de interfaz y ejecucion de acciones sobre ellos.
- Tareas de grounding visual (localizacion de elementos en pantalla), segun el dataset `MolmoWebMix2-Grounding`.
- Respuesta a preguntas visuales sobre contenido web (VQA), segun `MolmoWebMix2-VQA`.
- Generacion de texto conversacional (tag `conversational`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: orientado a agentes web por diseno, aunque no se detallan mecanismos concretos.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales adicionales (modo thinking, audio, etc.): no disponible.

## Casos de uso

- Automatizacion de tareas repetitivas en navegador: el modelo puede interpretar capturas de pantalla de una web y decidir acciones sobre formularios, botones o enlaces, integrándose en un bucle de agente que ejecuta las acciones via Playwright o Selenium. Es adecuado por su entrenamiento especifico en `browser-automation`.
- Extraccion de datos de paginas web: dado su entrenamiento en VQA sobre contenido web, puede responder preguntas sobre lo que aparece en una captura (precios, campos, textos) sin necesidad de parsear el DOM.
- Localizacion de elementos de interfaz (grounding): util para generar coordenadas de elementos objetivo en pantalla, facilitando clics y selecciones en pipelines de computer-use.
- Testing automatizado de interfaces: el modelo puede verificar visualmente si un flujo de UI se comporta como se espera comparando capturas y respondiendo sobre el estado de la pagina.
- Asistentes de accesibilidad web: interpretar la pantalla y describir o guiar acciones para usuarios con dificultades visuales, aprovechando la combinacion de vision y comprension de interfaz.
- Agentes de automatizacion de back-office: combinado con un orquestador, puede rellenar y validar formularios web internos en tareas administrativas, siempre que el entorno sea en ingles.
- Despliegue en hardware de consumo: al estar en GGUF con cuantizaciones desde Q2_K hasta Q8_0, permite ejecutar el modelo en estaciones de trabajo con GPU consumer o incluso CPU, algo inviable con los pesos originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Con Q4_K_M (aproximadamente 16-17 GB para un modelo de 27B) se requiere del orden de 16-18 GB de VRAM; con Q8_0, alrededor de 28-30 GB; con Q2_K, en torno a 10-11 GB. Los ficheros `mmproj` anaden entre 0,7 GB (Q8_0) y 1,0 GB (f16) para el componente multimodal. El tamano total del repositorio es de 17,2 GB.
- GPU recomendadas: para cuantizaciones altas (Q8_0, Q6_K), GPUs de 24-32 GB como RTX 3090/4090 o A6000; para cuantizaciones medias (Q4_K_M), RTX 4090 (24 GB) o RTX 3090; para cuantizaciones bajas (Q3/Q2), GPUs de 12-16 GB.
- Cabe en GPU consumer: si, en RTX 4090 con cuantizaciones Q4_K_M o inferiores; en GPUs de 12-16 GB solo con cuantizaciones Q3/Q2 y posiblemente descarga parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier motor compatible con GGUF; los ficheros `mmproj` permiten el uso multimodal en llama.cpp. No se menciona soporte en vLLM o TGI para esta version GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| allenai/molmoweb2_27B (base) | 26.895.998.464 | no disponible | Agente web multimodal | apache-2.0 | Hugging Face (pesos originales) |
| mradermacher/molmoweb2_27B-GGUF (este) | 26.895.998.464 | no disponible | Agente web multimodal cuantizado | apache-2.0 | Hugging Face (GGUF) |
| Alternativas de agente web / computer-use | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Idiomas: el modelo esta etiquetado unicamente para ingles (`en`); su rendimiento en castellano u otros idiomas no esta garantizado.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta; como modelo generativo multimodal aplicado a interfaces, existe riesgo de interpretar incorrectamente elementos de pantalla, por lo que se recomienda validacion en produccion.
- Longitud de contexto: no disponible, lo que impide evaluar su idoneidad para conversaciones o paginas muy largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datasets de entrenamiento (Ai2) por si imponen requisitos adicionales.
- Cuantizacion de terceros: esta version GGUF la produce mradermacher, no Ai2; la calidad puede degradarse respecto a los pesos originales, especialmente en cuantizaciones bajas (Q2_K, Q3_K_S).
- No hay cuantizaciones ponderadas/imatrix disponibles segun la model card; solo cuantizaciones estaticas.
- El modelo esta disenado para tareas de agente web; su uso fuera de ese dominio (texto general, codigo, matematicas) no esta documentado.
- Fecha de creacion del repositorio: 2026-12-17, con 0 descargas y 0 likes en el momento de la consulta, lo que indica un modelo reciente y sin validacion comunitaria amplia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/molmoweb2_27B-GGUF
- Modelo base: https://huggingface.co/allenai/molmoweb2_27B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#molmoweb2_27B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos al cuantizador: https://huggingface.co/mradermacher/model_requests
