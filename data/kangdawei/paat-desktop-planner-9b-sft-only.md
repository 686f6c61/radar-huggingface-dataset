# kangdawei/PAAT-Desktop-Planner-9B-SFT-only

## Resumen

PAAT Desktop Planner 9B (SFT-only) es el componente planificador de un agente de escritorio dentro del framework PAAT ("Plan Apart, Act Together"), desarrollado por kangdawei. Se trata de un modelo multimodal de tipo image-text-to-text derivado de Qwen/Qwen3.5-9B (revisión c2022362) que, en cada paso, lee la tarea, las capturas de pantalla actual y anterior, las acciones ejecutadas y su propio plan previo, y produce un breve razonamiento, una instrucción de un solo paso (con objetivos nombrados por su etiqueta visible) y un plan.

El modelo resuelve el problema de la planificación de agentes GUI en entornos de escritorio (Ubuntu a 1920×1080): en lugar de que un único modelo grande ejecute todo, PAAT destila solo la planificación de un profesor de 27B (Qwen3.8-27B) en un planificador pequeño de 9B y mantiene congelado un ejecutor de 4B que traduce cada instrucción en una acción GUI. Es relevante porque demuestra que separar planificación y ejecución permite mejorar sustancialmente a un ejecutor pequeño con un coste computacional moderado: este planificador eleva la tasa de éxito de un ejecutor de 4B del 37,6 % al 49,0 % en Lite.OSWorld, acercándose al techo del planificador de 27B (63,6 %).

El checkpoint tiene 9.653.104.368 parámetros en pesos completos y un tamaño de repositorio de 19,3 GB, e incluye pesos, tokenizador, plantilla de chat y procesador en formato estándar de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (familia Qwen3.5; etiqueta `qwen3_5`) |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (license_name: tbd; "to be announced with the release") |
| Formato de pesos | safetensors (repositorio estándar de Hugging Face con tokenizer, chat template y processor) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen/Qwen3.5-9B inicializado a partir del ejecutor de escritorio Qwen3.5-9B (entrenado con SFT sobre las mismas demostraciones que `desktop/executor-4b-sft`). La model card no detalla la arquitectura interna más allá de la familia Qwen3.5 y el pipeline image-text-to-text; por tanto, el número de capas, cabezas de atención y longitud de contexto no están disponibles.

El entrenamiento consiste en SFT del planificador con el ejecutor en el bucle, sobre 61.717 filas: en los estados alcanzados por el ejecutor de 4B congelado, el profesor Qwen3.8-27B escribe el pensamiento, la instrucción y el plan (guiando los primeros K ~ U{0..20} pasos y dejando después que el ejecutor continúe por sí solo; las etiquetas nunca ejecutadas se excluyen del historial). Se realizaron 241 pasos con batch global 256, learning rate 5e-6 y 1 época. Los datos de entrenamiento no se han publicado, aunque el README del repositorio explica cómo recolectarlos.

## Capacidades

- Planificación paso a paso de tareas de escritorio: produce un razonamiento breve, una instrucción única y un plan actualizado en cada iteración.
- Comprensión de imágenes: consume la captura de pantalla actual y la anterior junto con el historial de acciones ejecutadas.
- Generación de instrucciones con referencias a etiquetas visibles de la interfaz, lo que facilita la coordinación con un ejecutor de acciones GUI.
- Mantenimiento de estado a lo largo de episodios de hasta 100 pasos mediante el historial de acciones y el plan previo.
- Modelo conversacional según los metadatos del Hub (tag `conversational`).
- No se documentan en la información disponible capacidades de tool calling, function calling, modo thinking explícito, audio ni agentes multi-paso fuera del bucle PAAT.

## Casos de uso

- Automatización de tareas de escritorio en Ubuntu: el planificador descompone una tarea de alto nivel en instrucciones de un paso que un ejecutor de 4B convierte en acciones GUI, lo que permite desplegar agentes de escritorio con un modelo de 9B y un ejecutor de 4B en lugar de un único modelo de 27B.
- Investigación en agentes GUI: sirve como referencia reproducible para estudiar la separación entre planificación y ejecución, con resultados publicados en Lite.OSWorld (326 tareas) y código en el repositorio PAAT.
- Evaluación comparativa de planificadores: al estar entrenado con el profesor de 27B como techo y el ejecutor de 4B como línea base, permite medir la brecha de destilación (49,0 % frente a 37,6 % y 63,6 %) en un entorno simulado.
- Prototipado de asistentes de escritorio para tareas repetitivas (gestión de ficheros, configuración de aplicaciones, navegación por menús): el planificador nombra los objetivos por su etiqueta visible, lo que reduce la ambigüedad de la instrucción transmitida al ejecutor.
- Generación sintética de trazas de planificación: el propio procedimiento de entrenamiento (profesor de 27B escribiendo pensamiento, instrucción y plan sobre estados del ejecutor) puede reproducirse para recolectar nuevos datos, según el README del repositorio.
- Base para fine-tuning adicional en dominios de escritorio concretos: al ser un checkpoint estándar de Hugging Face con plantilla de chat y procesador, puede adaptarse a otras distribuciones o aplicaciones.
- Integración en pipelines de evaluación con SGLang: el harness de PAAT sirve el modelo con SGLang y aplica el preset oficial de muestreo con presence penalty 1.5 para el planificador y decodificación greedy para el ejecutor.

## Benchmarks y rendimiento

Resultados en Lite.OSWorld (326 tareas de evaluación), media de tres pasadas, máximo 100 pasos, éxito = retorno ≥ 0,999:

| Sistema | Éxito en Lite.OSWorld (%) |
|---|---|
| Ejecutor de 4B solo | 37,6 |
| Este planificador (9B) + ejecutor de 4B | 49,0 (+11,4 sobre el ejecutor solo) |
| Planificador de 27B + ejecutor de 4B (cota superior) | 63,6 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada; con 9.653.104.368 parámetros en pesos completos, en FP16/BF16 serían necesarios aproximadamente 19,3 GB solo de pesos (más memoria para KV cache y procesador de imagen), y en cuantizaciones de 8 y 4 bits se reduciría a la mitad y a un cuarto respectivamente, aunque el autor no publica cuantizaciones oficiales.
- GPU recomendadas: no disponible; el autor sirve el modelo con SGLang en el harness de evaluación.
- Capacidad en GPU de consumo: no se especifica; un modelo de 9B en BF16 no cabe en GPUs de consumo con menos de 24 GB de VRAM sin cuantización, pero no hay confirmación oficial.
- Opciones de despliegue: SGLang (usado por el harness de PAAT); al ser un checkpoint estándar de Hugging Face con `transformers`, es compatible en principio con otros servidores de la familia transformers, aunque no se documentan.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PAAT Desktop Planner 9B (SFT-only) | 9.653.104.368 | no disponible | 49,0 % en Lite.OSWorld con ejecutor de 4B | other (tbd) | Hugging Face |
| Ejecutor de escritorio de 4B (`desktop/executor-4b-sft`) | 4B (según nombre) | no disponible | 37,6 % en Lite.OSWorld en solitario | no disponible | código y checkpoints en el repositorio PAAT |
| Planificador de 27B (Qwen3.8-27B) + ejecutor de 4B | 27B (según nombre) | no disponible | 63,6 % en Lite.OSWorld (cota superior) | no disponible | usado como profesor, no se indica publicación del checkpoint |

No se han encontrado en la información disponible otros planificadores de escritorio comparables con datos de parámetros, contexto y licencia.

## Limitaciones y advertencias

- Solo ha sido entrenado y evaluado en los benchmarks citados (Lite.OSWorld) dentro de sus entornos simulados; no hay garantías de generalización a otros sistemas operativos, resoluciones o aplicaciones.
- Es un artefacto de investigación: el agente puede ejecutar acciones irreversibles, y el autor advierte explícitamente de que no debe ejecutarse desatendido sobre cuentas o datos reales.
- La licencia está pendiente de anuncio (`license_name: tbd`), por lo que las condiciones de uso comercial no están definidas.
- Los datos de entrenamiento (61.717 filas) no se han publicado; solo se describe cómo recolectarlos.
- No se detallan la longitud de contexto, los idiomas soportados ni las cuantizaciones, lo que limita la planificación de despliegue en producción sin pruebas propias.
- El modelo produce texto de planificación (pensamiento, instrucción y plan) y depende de un ejecutor externo congelado (`desktop/executor-4b-sft`) para convertirlo en acciones GUI; por sí solo no actúa sobre la interfaz.
- Riesgo de alucinación en instrucciones o etiquetas de interfaz no presentes en la captura: no se documentan evaluaciones específicas, y el resultado de éxito del 49,0 % implica que aproximadamente la mitad de las tareas fallan en Lite.OSWorld.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kangdawei/PAAT-Desktop-Planner-9B-SFT-only
- Repositorio PAAT (código, entornos y resultados): https://github.com/WeiKangda/paat
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
