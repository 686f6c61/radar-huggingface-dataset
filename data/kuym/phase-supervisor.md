# kuym/phase-supervisor

## Resumen

Phase Supervisor es un componente de control y memoria persistente para agentes basados en LLM, desarrollado por el usuario kuym y publicado en Hugging Face bajo el identificador `kuym/phase-supervisor`. No es un modelo de lenguaje generativo en sentido estricto: su pipeline declarado es `feature-extraction` y su librería asociada es `semanticgyro`, una librería propia del autor. El componente propone sustituir la memoria textual de los agentes (historial de conversación, RAG sobre logs) por un tensor de fase armónico no borrable, denominado `memory_tensor[l, g, θ]`, que actúa como ancla de estado determinista.

El problema que aborda es la amnesia de contexto en agentes de larga duración: cuando la ventana de tokens se cierra, el agente pierde el estado acumulado y tiende a entrar en bucles de repetición. Phase Supervisor incorpora dos mecanismos principales, LoopGuard (detección de bucles y deriva semántica mediante una ventana de fase) y MemoryAnchor (almacenamiento de estado como paquetes QC con parámetros y hash en lugar de registros de texto). La propuesta del autor es que la evaluación del estado se realiza con matemática pura sobre numpy, sin llamadas a un LLM, lo que según sus mediciones reduce la relectura de contexto entre 70 y 391 veces y evita el coste por evaluación.

El modelo se publica con licencia Apache 2.0, sin descargas ni likes en el momento de la consulta, y con una fecha de creación de diciembre de 2026. La información disponible es exclusivamente la model card del autor; no hay pesos, arquitectura de red neuronal ni resultados de benchmarks publicados en los datos proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es una red neuronal generativa; controlador determinista con tensor de fase armónico (`memory_tensor[l, g, θ]`) y librería `semanticgyro` |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (la model card describe un contrato de API y un Space de demo, no pesos publicados) |

## Arquitectura y entrenamiento

La model card no describe una arquitectura de transformer, MoE ni SSM, ni tampoco un proceso de entrenamiento con tokens, RLHF o DPO. Lo que describe es un componente de control ontológico determinista para agentes LLM, compuesto por dos módulos: LoopGuard, que intercepta bucles y deriva semántica antes de que consuman créditos mediante un detector de ventana de fase, y MemoryAnchor, que almacena el estado como paquetes QC (parámetros más hash) en lugar de registros de texto. La evaluación del estado se calcula en numpy, sin invocar a un modelo, de modo que el mismo estado produce siempre el mismo veredicto.

El repositorio asociado incluye, según la model card, la propia ficha del modelo (descripción de producto y contrato de API), un Space con demo en vivo para llamar a la API desde el navegador y un dataset con los núcleos semilla T-01 a T-10 junto con los números de experimento, presentados como reproducibles. No se detalla la composición de ese dataset ni el número de tokens o ejemplos que contiene.

## Capacidades

- Control determinista de estado para agentes LLM: el mismo estado de entrada produce el mismo veredicto, sin componente estocástico.
- Detección de bucles y de deriva semántica mediante LoopGuard, con el objetivo de cortar repeticiones antes de que consuman créditos.
- Memoria persistente no textual mediante MemoryAnchor, almacenada como paquetes QC con parámetros y hash.
- Evaluación sin llamadas a LLM: la firma de fase se calcula con numpy, por lo que el coste por evaluación es cero en términos de inferencia.
- Exposición como API HTTP: endpoint `POST /v1/supervisor/evaluate` con 100 créditos gratuitos según la model card.
- Demo interactiva en navegador a través de un Space de Hugging Face.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni multilingüismo.

## Casos de uso

- Agentes autónomos de larga duración: el componente actúa como capa de control que conserva el estado del agente entre sesiones sin depender de la ventana de contexto, evitando que el agente pierda su identidad operativa al cerrarse el contexto.
- Detección temprana de bucles en pipelines de agentes: LoopGuard intercepta repeticiones de pasos y deriva semántica antes de que se consuman créditos, lo que resulta adecuado en flujos con coste por llamada a LLM.
- Control de costes en producción: al evaluar el estado con numpy en lugar de con un LLM, el coste por evaluación es nulo, lo que permite evaluar en cada paso de un bucle de agente sin incrementar el gasto.
- Memoria de estado en asistentes multi-turno: MemoryAnchor almacena el estado como paquetes QC con hash, lo que permite verificar integridad y recuperar el estado sin reconstruirlo a partir de logs de texto.
- Integración en sistemas de agentes existentes mediante API: el endpoint `POST /v1/supervisor/evaluate` permite incorporar la evaluación de fase como paso previo o posterior a cada acción del agente.
- Reproducción de experimentos: el dataset de núcleos semilla T-01 a T-10 y los números de experimento permiten reproducir las mediciones de reducción de relectura de contexto (×70–391 según el autor).
- Prototipado y evaluación en navegador: el Space de demo permite probar el contrato de la API sin infraestructura propia antes de integrarlo en un sistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta una métrica propia del autor: una reducción de la relectura de contexto de ×70–391 en sus mediciones, sin detallar el protocolo, el conjunto de evaluación ni la comparación con líneas base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el componente se describe como cálculo en numpy, sin pesos de red neuronal publicados.
- GPU recomendadas: no disponible; al no requerir inferencia de un LLM para evaluar el estado, no se especifica hardware de GPU.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: API HTTP en `https://semanticgyro.com` con endpoint `POST /v1/supervisor/evaluate`; demo en Space de Hugging Face; librería `semanticgyro`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (controladores deterministas de memoria para agentes LLM) ni datos que permitan establecer una comparación con alternativas.

## Limitaciones y advertencias

- La ficha se basa exclusivamente en la model card del autor; no hay pesos, código de referencia ni documentación técnica independiente en los datos proporcionados.
- No se especifican parámetros, contexto, idiomas ni formato de pesos, lo que impide evaluar el componente con los criterios habituales de un modelo de lenguaje.
- Las métricas de reducción de relectura de contexto (×70–391) son afirmaciones del autor sin protocolo de evaluación detallado ni comparación con líneas base.
- El componente depende de una librería propia (`semanticgyro`) y de una API externa (`semanticgyro.com`), lo que introduce dependencia de un servicio de terceros no auditado en la información disponible.
- No se documentan sesgos, tasas de alucinación ni comportamiento multilingüe, al no tratarse de un modelo generativo.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan condiciones adicionales del servicio de API ni de los créditos gratuitos.
- El modelo registra cero descargas y cero likes en el momento de la consulta, sin evidencia de adopción ni de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/kuym/phase-supervisor
- Sitio del proyecto: https://semanticgyro.com
- Demo: https://semanticgyro.com/demo
- Endpoint de API: `POST /v1/supervisor/evaluate` (documentado en la model card)
