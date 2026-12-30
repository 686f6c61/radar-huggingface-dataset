# kangdawei/PAAT-Web-Planner-9B-SFT-only

## Resumen

PAAT-Web-Planner-9B-SFT-only es el componente planificador de un agente PAAT ("Plan Apart, Act Together") para el dominio web, desarrollado por Wei Kangda (usuario `kangdawei` en Hugging Face). Se trata de un ajuste fino por SFT de `Qwen/Qwen3.5-9B` (9.653.104.368 parámetros totales) que, en cada paso de una tarea en un navegador Chromium controlado mediante BrowserGym, lee el enunciado de la tarea, las capturas de pantalla actual y previa, las acciones ejecutadas y su propio plan anterior, y produce un pensamiento breve seguido de una instrucción de un solo paso y un plan actualizado.

El modelo no ejecuta acciones directamente: delega en un ejecutor congelado de 4B (`web/executor-4b-sft`) que traduce la instrucción en una acción GUI. La propuesta técnica consiste en destilar únicamente la planificación de un profesor grande (Qwen3.8-27B) en un planificador pequeño, manteniendo el ejecutor congelado. Sobre WebArena-Lite (165 tareas), este planificador de 9B junto al ejecutor de 4B alcanza una tasa de éxito del 26,5 %, frente al 16,0 % del ejecutor solo y el 30,9 % del límite superior con planificador de 27B.

Es relevante ahora porque demuestra que separar planificación y actuación y destilar solo el planificador permite acercarse al rendimiento de un profesor de 27B con un modelo de 9B, en una tarea de agentes GUI sobre navegador donde el contexto multimodal (capturas de pantalla) y la toma de decisiones multi-paso son críticos. El modelo es un artefacto de investigación, sin licencia definitiva publicada todavía.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivada de Qwen3.5-9B; detalles internos de capas no disponibles |
| Parametros totales | 9.653.104.368 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio contiene pesos safetensors de precisión completa/no especificada; no se publican variantes GGUF ni cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | other, con nombre `tbd` ("To be announced with the release") |
| Formato de pesos | safetensors (directorio estándar de Hugging Face con tokenizer, chat template y processor) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-9B` (revisión `c2022362`), inicializado concretamente desde el ejecutor web Qwen3.5-9B, que fue entrenado por SFT con las mismas demostraciones que `web/executor-4b-sft`. Su rol es exclusivamente de planificación: recibe la tarea, capturas de pantalla actual y anterior, el historial de acciones ejecutadas y su plan previo, y emite un pensamiento, una instrucción de un solo paso (con los objetivos nombrados por su etiqueta visible) y un plan. El ejecutor de 4B, congelado, convierte esa instrucción en una acción GUI.

El entrenamiento consistió en SFT del planificador con el ejecutor dentro del bucle, sobre 45.014 filas generadas en los estados que alcanza el ejecutor de 4B congelado: Qwen3.8-27B escribe el pensamiento, la instrucción y el plan, guiando los primeros K pasos con K ~ U{0..20} y dejando después que el ejecutor continúe por su cuenta; las etiquetas que nunca llegaron a ejecutarse se excluyen del historial. Se realizaron 175 pasos con batch global de 256, tasa de aprendizaje 5e-6 y 1 época. Los datos de entrenamiento no se publican; el README del repositorio (sección Training data) describe cómo recolectarlos. En inferencia se recomienda el preset de muestreo oficial del modelo con presence penalty 1.5 para el planificador y decodificación greedy para el ejecutor, servido con SGLang a través del harness de evaluación del repositorio.

## Capacidades

- Planificación de agentes GUI en el dominio web: genera pensamiento, instrucción de siguiente paso y plan a partir de tareas, capturas de pantalla e historial de acciones.
- Comprensión de imágenes: entrada image-text-to-text (capturas de pantalla actual y previa del navegador).
- Razonamiento multi-paso en interacciones de hasta 100 pasos por tarea en WebArena-Lite.
- Nombrado de objetivos por etiqueta visible en la interfaz, para que el ejecutor localice el elemento.
- Integración con BrowserGym y Chromium mediante el marco PAAT (planificador 9B + ejecutor 4B congelado).
- Soporte conversacional (tag `conversational`) y compatibilidad con endpoints de Hugging Face (`endpoints_compatible`).
- Uso con tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento explícito (thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Automatización de tareas web en entornos simulados de investigación: el modelo actúa como planificador dentro de WebArena-Lite, descomponiendo la tarea en instrucciones de un paso que el ejecutor de 4B traduce en clics y escritura sobre Chromium vía BrowserGym.
- Evaluación de arquitecturas desacopladas planificador-ejecutor: sirve como referencia para medir cuánto gana un agente web al separar planificación y actuación (16,0 % del ejecutor solo frente a 26,5 % con este planificador).
- Destilación de profesores grandes para agentes: el caso de uso metodológico es reproducir la destilación de Qwen3.8-27B en un planificador de 9B con ejecutor congelado, útil para investigadores que quieran reducir el coste de inferencia de agentes de navegador.
- Generación de datos de planificación: dado que el modelo produce pensamientos, instrucciones y planes estructurados, puede emplearse para anotar trayectorias en nuevos entornos web y construir datasets de SFT de planificadores.
- Investigación en agentes GUI con entrada visual: como componente de referencia para estudiar el efecto de las capturas de pantalla y el historial de acciones en la calidad de la planificación.
- Prototipado de asistentes de navegación en sandbox: para pruebas controladas de flujos de navegación (búsqueda, formularios, navegación entre páginas) en entornos aislados, nunca sobre cuentas reales.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre WebArena-Lite (165 tareas), media de tres pasadas, máximo 100 pasos, éxito = retorno ≥ 0,999.

| Sistema | Éxito en WebArena-Lite (%) |
|---|---|
| Ejecutor de 4B solo | 16,0 |
| Este planificador (9B) + ejecutor de 4B | 26,5 |
| Planificador de 27B + ejecutor de 4B (límite superior) | 30,9 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 9.653.104.368 parámetros en safetensors (repositorio de 19,3 GB), la inferencia en BF16 requiere aproximadamente 19 GB de pesos, más memoria para KV cache y procesamiento de imágenes; la cifra exacta no está publicada.
- GPU recomendadas: no disponibles en la información proporcionada. El autor indica que el modelo se sirve con SGLang en el harness de evaluación del repositorio.
- Cabe en GPU de consumo: no confirmado; por tamaño de pesos en BF16 (≈19 GB) no cabría en GPUs de 16 GB sin cuantización, y no se publican variantes cuantizadas.
- Opciones de despliegue: SGLang (método indicado por el autor dentro del repositorio PAAT); el modelo es un directorio estándar de Hugging Face con `transformers` y está marcado como `endpoints_compatible`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PAAT-Web-Planner-9B-SFT-only (este modelo) | 9,65B | No disponible | 26,5 % en WebArena-Lite con ejecutor de 4B | other (`tbd`) | Hugging Face, research artifact |
| Planificador PAAT de 27B (Qwen3.8-27B, profesor) | 27B (aproximado) | No disponible | 30,9 % en WebArena-Lite con ejecutor de 4B | No disponible | Usado como profesor en PAAT, no publicado como checkpoint en la información disponible |
| Ejecutor web PAAT de 4B (`web/executor-4b-sft`) | 4B | No disponible | 16,0 % en WebArena-Lite en solitario | No disponible | Forma parte del repositorio PAAT |
| Qwen/Qwen3.5-9B (modelo base) | 9B (según el nombre) | No disponible | No disponible | No disponible en la información proporcionada | Hugging Face |

La comparativa se limita a los componentes del propio marco PAAT y al modelo base, ya que no se han proporcionado referencias a otros agentes web o planificadores GUI comparables.

## Limitaciones y advertencias

- Entrenado y evaluado únicamente en WebArena-Lite (165 tareas) y en sus entornos simulados; no hay evidencia de generalización a otros benchmarks o sitios web reales.
- Es un artefacto de investigación: el agente puede ejecutar acciones irreversibles; el autor advierte explícitamente de no ejecutarlo sin supervisión sobre cuentas o datos reales.
- La licencia está pendiente ("tbd", "To be announced with the release") con condición `other`; no se conocen aún las restricciones para uso comercial.
- Los datos de entrenamiento (45.014 filas de planificación) no se publican; solo se describe cómo recolectarlos.
- Riesgo de alucinación: no evaluado en la información disponible; el modelo depende de capturas de pantalla para localizar elementos, sin que se documenten tasas de error de percepción.
- Idiomas soportados y longitud de contexto no documentados, lo que impide valorar su uso fuera del dominio web en inglés o con contextos extensos.
- El modelo requiere el ejecutor de 4B y el harness PAAT para funcionar como agente; usado de forma aislada solo produce texto de planificación.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/kangdawei/PAAT-Web-Planner-9B-SFT-only
- Repositorio de código, entornos y resultados completos: https://github.com/WeiKangda/paat
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
