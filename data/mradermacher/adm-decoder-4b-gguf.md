# mradermacher/ADM-Decoder-4B-GGUF

## Resumen

ADM-Decoder-4B es un modelo de decisión de acciones (action-decision model) orientado a agentes web y computer-use, desarrollado originalmente por zixianma y distribuido en formato GGUF por mradermacher. El modelo parte de una arquitectura transformer de 4.022.468.096 parámetros (aproximadamente 4B) y está especializado en la tarea de decidir la siguiente acción dentro de un entorno web interactivo, a partir de observaciones multimodales del estado de la página. Su entrenamiento se apoya en el dataset zixianma/ADM-Web-Data y emplea una licencia Apache 2.0.

La relevancia de este modelo reside en su enfoque específico: en lugar de ser un modelo conversacional generalista, está diseñado para actuar como el componente de toma de decisiones de un agente que navega por la web, interpreta el DOM o capturas de pantalla y emite acciones concretas (clics, escritura, navegación). La versión publicada por mradermacher es una cuantización estática del modelo base zixianma/ADM-Decoder-4B, lo que facilita su despliegue en entornos con recursos limitados mediante llama.cpp y herramientas compatibles con GGUF.

El modelo soporta únicamente inglés y se distribuye con múltiples niveles de cuantización (desde Q2_K hasta f16), además de ficheros mmproj para el componente multimodal. Es una opción relevante para quienes investigan agentes autónomos de navegación web y necesitan un modelo ligero y desplegable localmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (action-decision model); detalles internos no disponibles |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; mmproj en f16 y Q8_0 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); modelo base en safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que se trata de un transformer decoder de aproximadamente 4B parámetros y que incorpora un componente multimodal (los ficheros mmproj indican soporte de entrada visual, presumiblemente capturas de pantalla del entorno web). El modelo base es zixianma/ADM-Decoder-4B y fue entrenado sobre el dataset zixianma/ADM-Web-Data, orientado a tareas de decisión de acciones en entornos web.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal. La versión aquí descrita es una cuantización estática realizada por mradermacher; el autor indica que no hay cuantizaciones ponderadas/imatrix disponibles en el momento de la publicación.

## Capacidades

- Decisión de acciones en entornos web (action-decision): selecciona la siguiente acción a ejecutar a partir del estado observado de la página.
- Soporte multimodal: los ficheros mmproj permiten procesar entradas visuales (capturas de pantalla) junto con información textual.
- Orientado a computer-use y web-agent: pensado para integrarse en bucles de agente que interactúan con navegadores.
- Formato conversacional: la model card lo etiqueta como conversational.
- Compatible con endpoints (tag endpoints_compatible).
- Idioma: únicamente inglés.
- No se documenta soporte explícito de tool calling genérico, razonamiento matemático avanzado ni otras capacidades generalistas; el foco es la toma de decisiones en navegación web.

## Casos de uso

- Automatización de tareas de navegación web: el modelo decide la siguiente acción (clic, introducción de texto, scroll) dentro de un agente que opera un navegador, adecuado por su especialización en action-decision.
- Testing automatizado de interfaces web: un agente basado en el modelo puede recorrer flujos de usuario y validar que los elementos interactivos responden correctamente.
- Extracción de información estructurada de páginas: el agente navega hasta los datos objetivo y los recopila, usando el modelo para decidir la ruta de interacción.
- Rellenado de formularios y tramitación web: el modelo selecciona campos y decide qué valores introducir en cada paso del proceso.
- Investigación en agentes autónomos: sirve como componente de decisión en experimentos académicos sobre computer-use y web-agents, al ser ligero y desplegable localmente.
- Despliegue en entornos con recursos limitados: gracias a las cuantizaciones GGUF (desde ~1,8 GB en Q2_K), puede ejecutarse en máquinas sin GPU dedicada mediante llama.cpp.
- Prototipado de asistentes de accesibilidad web: un agente que interpreta la pantalla y ejecuta acciones en nombre del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q2_K ~1,8 GB; Q4_K_M ~2,6 GB; Q8_0 ~4,4 GB; f16 ~8,2 GB. Añadir ~0,6-0,9 GB si se usa el componente mmproj multimodal.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM es suficiente para cuantizaciones Q4/Q5; para f16 se recomienda 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4090).
- Cabe en GPU consumer: sí, en la mayoría de tarjetas modernas con 8 GB o más usando cuantizaciones Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se puede señalar que, por tamaño (~4B), se sitúa en la categoría de modelos ligeros desplegables en consumer GPU, pero no se aportan datos de rendimiento que permitan una comparación rigurosa con alternativas.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| ADM-Decoder-4B (este) | ~4B | no disponible | Apache 2.0 | GGUF, safetensors |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Especialización estrecha: está diseñado para action-decision en entornos web; no es un modelo conversacional generalista ni un asistente de propósito general.
- Idioma: solo soporta inglés, lo que limita su uso en entornos en castellano sin adaptación.
- Riesgo de alucinación: como todo modelo generativo, puede emitir acciones incorrectas o alucinar elementos de la interfaz que no existen.
- Datos de entrenamiento limitados al dataset ADM-Web-Data; el rendimiento fuera de ese dominio no está documentado.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base original.
- Cuantizaciones estáticas únicamente: el autor no ha publicado cuantizaciones ponderadas/imatrix, lo que puede afectar a la calidad en niveles bajos (Q2_K, Q3).
- No hay benchmarks publicados que permitan validar su rendimiento en producción.
- El componente multimodal requiere cargar los ficheros mmproj adicionales, lo que incrementa los requisitos de memoria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ADM-Decoder-4B-GGUF
- Modelo base: https://huggingface.co/zixianma/ADM-Decoder-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/zixianma/ADM-Web-Data
- Página de descargas del autor: https://hf.tst.eu/model#ADM-Decoder-4B-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Análisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
