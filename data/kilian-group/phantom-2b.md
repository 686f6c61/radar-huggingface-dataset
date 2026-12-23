# kilian-group/Phantom-2B

## Resumen

Phantom-2B es un modelo de lenguaje de 1.881.825.088 parámetros (aproximadamente 1,9 mil millones) desarrollado por el grupo kilian-group, obtenido mediante ajuste fino con aprendizaje por refuerzo (RL) sobre el modelo base Qwen/Qwen3.5-2B. Su propósito es actuar como agente de búsqueda profunda ("deep research"): razona, busca información mediante una herramienta sobre MCP, lee documentos con bash en un entorno aislado y escribe la respuesta final en un fichero.

El entrenamiento se realizó en PhantomEnvironments, un conjunto de mundos ficticios (versiones inventadas de Wikipedia) generados a coste nulo, lo que permite entrenar agentes con RL sin depender de datos web reales. Según el autor, este enfoque eleva la precisión de un modelo de 2B en BrowseComp del 4,9% al 44,3%, estableciendo el estado del arte en su rango de tamaño de parámetros, y refina la capacidad de búsqueda de un modelo de 4B hasta igualar al agente Deep Research de OpenAI.

El modelo se distribuye con licencia Apache 2.0 en formato safetensors para la librería transformers, con un tamaño de repositorio de 3,8 GB. Es relevante ahora porque demuestra que el RL en entornos sintéticos puede dotar a modelos pequeños de capacidades agénticas de búsqueda competitivas con agentes de laboratorios frontera a una fracción del coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-2B, etiqueta qwen3_5) |
| Parametros totales | 1.881.825.088 (aproximadamente 1,9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantizacion estándar de transformers/vLLM) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Phantom-2B parte de Qwen/Qwen3.5-2B, un transformer de aproximadamente 1,9 mil millones de parámetros, y se ajusta mediante aprendizaje por refuerzo en PhantomEnvironments. Estos entornos son mundos ficticios generados automáticamente, versiones inventadas de Wikipedia con coste de generación nulo, diseñados para entrenar agentes de búsqueda sin necesidad de acceso a la web real durante el entrenamiento.

El agente se entrena dentro del harness pi: el modelo piensa, invoca una herramienta de búsqueda sobre MCP (Model Context Protocol), lee documentos mediante bash en un sandbox y escribe la respuesta final en un fichero. La innovación técnica destacable es el uso de entornos sintéticos de bajo coste para RL de agentes de búsqueda, lo que permite escalar el entrenamiento y transferir las habilidades aprendidas a la búsqueda web real (con la API de búsqueda de Parallel). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas adicionales como DPO.

## Capacidades

- Generación de texto conversacional en el pipeline text-generation.
- Razonamiento multi-paso orientado a tareas de investigación profunda.
- Uso de herramientas (tool calling) mediante MCP para búsqueda en la web.
- Ejecución de comandos bash en un sandbox para leer y procesar documentos.
- Escritura de la respuesta final en un fichero como parte del flujo agéntico.
- Capacidades de agente autónomo entrenadas específicamente con RL.
- Capacidad de búsqueda profunda medida en BrowseComp (44,3% de precisión).
- No se documentan capacidades de visión, audio ni modo de pensamiento explícito, aunque la etiqueta image-text-to-text aparece en los metadatos del Hub.

## Casos de uso

- Investigación web automatizada: el modelo puede recibir una pregunta compleja, planificar búsquedas sucesivas mediante la herramienta MCP, leer los resultados con bash y sintetizar una respuesta fundamentada, gracias a su entrenamiento específico como agente de búsqueda en el harness pi.
- Asistentes de deep research en producción: integrado con la API de búsqueda de Parallel, puede sustituir a agentes de investigación de mayor tamaño en flujos donde el coste por consulta y la latencia son críticos, al operar con solo 1,9B de parámetros.
- Automatización de tareas de documentación técnica: el agente puede buscar documentación oficial, extraer fragmentos relevantes mediante bash y redactar resúmenes o guías en un fichero de salida.
- Verificación de hechos y fact-checking: el modelo busca fuentes, contrasta información y produce una respuesta con trazabilidad del proceso de búsqueda, adecuado para pipelines de control de calidad de contenidos.
- Agentes de soporte a analistas: como componente de un sistema mayor, puede encargarse de la fase de recopilación de información (búsqueda y lectura) antes de pasar los hallazgos a un modelo de razonamiento superior.
- Evaluación y benchmarking de agentes: sirve como referencia reproducible para investigar RL en entornos sintéticos, al estar el código de PhantomEnvironments disponible en GitHub y el modelo bajo Apache 2.0.
- Despliegue en entornos con recursos limitados: al caber en una única GPU de consumo, es apto para prototipos de agentes de búsqueda en estaciones de trabajo locales con vLLM.

## Benchmarks y rendimiento

| Benchmark | Modelo base (Qwen3.5-2B) | Phantom-2B |
|---|---|---|
| BrowseComp (precisión) | 4,9% | 44,3% |

El autor indica además que un modelo de 4B entrenado con el mismo método (Phantom-4B) iguala la capacidad de búsqueda del agente Deep Research de OpenAI. No se han publicado en la información disponible resultados de otros benchmarks como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 GB en FP16/BF16 para los 1,9B de parámetros, más el overhead del contexto y del servidor de inferencia; alrededor de 1,5-2 GB con cuantización de 4 bits.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes. Cabe holgadamente en GPU de consumo.
- Despliegue: el script oficial del repositorio phantom-envs sirve el modelo con vLLM; también es compatible con transformers y, previsiblemente, con llama.cpp u Ollama tras conversión a GGUF (no documentado en la información disponible).
- Latencia y throughput estimados: no disponibles. El flujo completo del agente incluye múltiples llamadas al modelo y búsquedas externas, por lo que la latencia depende del harness y de la API de búsqueda.
- Requisitos adicionales: máquina Linux con GPU, clave de API de Parallel (PARALLEL_API_KEY) y el sandbox del repositorio phantom-envs para ejecutar el agente tal como fue entrenado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BrowseComp | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phantom-2B | 1,9B | No disponible | 44,3% | Apache 2.0 | Hugging Face (kilian-group/Phantom-2B) |
| Qwen/Qwen3.5-2B (base) | 1,9B | No disponible | 4,9% | No disponible en la información | Hugging Face |
| Phantom-4B | No disponible (aproximadamente 4B) | No disponible | Iguala a Deep Research de OpenAI (sin cifra) | No disponible en la información | No disponible en la información |
| Deep Research de OpenAI | No disponible | No disponible | Referencia del autor | Propietaria | API de OpenAI |

## Limitaciones y advertencias

- El modelo está entrenado para funcionar dentro del harness pi con una herramienta de búsqueda MCP y bash en sandbox; fuera de ese entorno su rendimiento como agente de búsqueda puede degradarse notablemente.
- Requiere una clave de API de Parallel y conectividad a internet para la búsqueda web real; no es un modelo autónomo sin infraestructura externa.
- Riesgo de alucinación inherente a modelos de 1,9B, especialmente en tareas de razonamiento complejo o cuando las búsquedas devuelven información ambigua.
- No se documentan los idiomas soportados; el entrenamiento se describe en torno a entornos tipo Wikipedia y benchmarks en inglés, por lo que el rendimiento multilingüe es incierto.
- La longitud de contexto no está disponible, lo que dificulta planificar tareas de lectura de documentos extensos.
- Los datos de benchmarks se limitan a BrowseComp; no hay evidencia publicada sobre otras capacidades (código, matemáticas, conversación general).
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo base Qwen3.5-2B puede tener sus propias condiciones que conviene verificar.
- El modelo es muy reciente (creado en diciembre de 2026) y cuenta con 0 descargas y 0 likes en el Hub, por lo que la validación comunitaria es inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kilian-group/Phantom-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Blog del autor: https://anmolkabra.com/blog/2026/phantom-environments/
- Código (phantom-envs): https://github.com/kilian-group/phantom-envs
- Paper (arXiv): https://arxiv.org/abs/2609.40221
- Harness pi: https://pi.dev
- API de búsqueda Parallel: https://parallel.ai
