# AtomicChat/GLM-5.3-GGUF

## Resumen

GLM-5.3-GGUF es la cuantización en formato GGUF del modelo GLM-5.3 de Z.ai (publicado en Hugging Face bajo la organización zai-org), realizada por AtomicChat. Se trata de un modelo de lenguaje de tipo Mixture-of-Experts con 753 000 millones de parámetros totales, 256 expertos enrutados de los cuales 8 más 1 compartido se activan por token, y 78 capas (las 3 primeras densas). El repositorio no contiene los pesos originales, sino las conversiones a baja precisión generadas con una importance matrix propia y corpora de calibración públicos.

El modelo base conserva la arquitectura de GLM-5.2 y, según Z.ai, todas las mejoras de la versión 5.3 provienen de la fase de post-entrenamiento. La relevancia actual del modelo radica en su orientación a tareas de código y agentes: Z.ai declara estado del arte en código entre los modelos de pesos abiertos, con resultados destacados en Terminal Bench 3.0 y Agents' Last Exam, además de capacidades emergentes en descubrimiento de vulnerabilidades (CyberGym).

Esta ficha describe la variante GGUF distribuida por AtomicChat, pensada para ejecución local con llama.cpp y con la aplicación Atomic Chat. Es importante subrayar que, aun en cuatro bits, el conjunto completo de pesos ocupa varios cientos de gigabytes, por lo que el despliegue realista requiere servidores de gran memoria RAM o configuraciones multi-GPU, no estaciones de trabajo convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `GlmMoeDsaForCausalLM`, transformer MoE con atención dispersa y indexador aprendido (`glm_moe_dsa`, índice top-2048) |
| Parametros totales | 753B |
| Parametros activos | 8 expertos enrutados + 1 compartido por token (de 256 expertos enrutados) |
| Longitud de contexto | 1 048 576 posiciones en la configuración; Z.ai evalúa hasta 1M con gestión de contexto |
| Tipos de cuantizacion | AD-IQ2_M, AD-IQ3_M, AD-Q4_K_M, AD-Q5_K_M, AD-Q6_K, AD-Q8_0 (layout Atomic Dynamic con imatrix) |
| Idiomas soportados | Inglés y chino |
| Licencia | `glm-5.3` (licencia "other", enlazada en el repositorio del modelo base) |
| Formato de pesos | GGUF (cuantizado desde el checkpoint FP8 `e4m3` con escalas de bloque 128x128 del modelo base) |

Datos adicionales: vocabulario de 154 880 tokens, 78 capas (3 densas iniciales), un bloque de multi-token prediction en el checkpoint y precisión upstream FP8.

## Arquitectura y entrenamiento

El modelo es un transformer de tipo Mixture-of-Experts con 78 capas, de las cuales las tres primeras son densas y el resto contienen 256 expertos enrutados. Por cada token se activan 8 expertos enrutados más 1 experto compartido, lo que da un ratio de activación muy bajo respecto al total de 753B parámetros. La arquitectura incorpora atención dispersa con un indexador aprendido (`glm_moe_dsa`) que selecciona un top-2048 de posiciones, un mecanismo orientado a hacer viable el contexto de hasta 1M tokens. El checkpoint incluye además un bloque de multi-token prediction.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni los detalles del pipeline de RLHF o DPO en la información proporcionada. Lo que sí se documenta es que GLM-5.3 mantiene la base de GLM-5.2 (mismo recuento de parámetros) y que todas las ganancias declaradas provienen del post-entrenamiento. El modelo incorpora un presupuesto de razonamiento controlable mediante `reasoning_effort` con tres niveles (`low`, `high`, `max`, por defecto `max`).

La cuantización de AtomicChat no es un repack: se genera a partir de los pesos originales en FP8 con una importance matrix propia, publicada junto al repositorio, y con corpora de calibración públicos. El layout "Atomic Dynamic" asigna bits por rol de tensor en lugar de usar un preset fijo, manteniendo en alta precisión el router y el experto compartido.

## Capacidades

- Generación de texto y razonamiento con presupuesto de pensamiento configurable en tres niveles mediante `reasoning_effort`.
- Generación y edición de código, con mejoras declaradas del 50 % sobre GLM-5.2 en el benchmark interno Z.ai Code Bench.
- Ejecución de tareas agénticas de terminal y uso de herramientas (Terminal Bench, Agents' Last Exam, AutomationBench).
- Capacidades emergentes de ciberseguridad: descubrimiento de vulnerabilidades y tareas de explotación (CyberGym), con más del doble de rendimiento que GLM-5.2 en benchmarks de explotación.
- Soporte bilingüe inglés-chino.
- Manejo de contexto largo de hasta 1M tokens con gestión de contexto.
- Plantilla de chat propia (GLM-5.3) que requiere `--jinja` en llama.cpp; el parámetro `clear_thinking` viene a `false` por defecto.
- Capacidad de multi-token prediction integrada en el checkpoint.

No se documenta en la información disponible soporte explícito de visión, audio ni tool calling con un esquema JSON formalizado más allá de las evaluaciones agénticas citadas.

## Casos de uso

- Automatización de tareas de terminal y DevOps: el modelo está evaluado específicamente en Terminal Bench 2.1 (88,2) y Terminal Bench 3.0 (28,3), por lo que encaja en agentes que ejecutan comandos, interpretan salidas y corrigen errores en entornos de shell.
- Agentes de resolución de incidencias de software: con Agents' Last Exam y DeepSWE 1.1 (66,9) como referencia, puede emplearse en pipelines que localizan el fallo, proponen un parche y lo validan contra la suite de tests.
- Revisión de seguridad y análisis de vulnerabilidades: los resultados en CyberGym (84,5) lo hacen adecuado para triaje de hallazgos y construcción de pruebas de concepto en entornos controlados, siempre con supervisión humana.
- Asistencia a la programación en IDE o CLI: la mejora del 50 % en Z.ai Code Bench respecto a GLM-5.2 y el contexto de 1M tokens permiten trabajar sobre repositorios completos sin trocear en exceso.
- Procesamiento de documentación técnica extensa en inglés o chino: la ventana de 1M posiciones permite resumir, extraer requisitos o generar documentación a partir de manuales y especificaciones largas.
- Automatización de flujos administrativos y ofimáticos: AutomationBench (48,2) y GDPval-AA v2 (1769) indican utilidad en tareas de operación sobre aplicaciones y generación de entregables con valor económico medible.
- Evaluación comparativa de modelos en investigación: al ser un MoE de 753B con cuantizaciones públicas y calibración reproducible, sirve como referencia para estudiar el impacto de la cuantización en modelos de gran escala.

## Benchmarks y rendimiento

Resultados publicados por Z.ai para el modelo base `zai-org/GLM-5.3`, según recoge la model card del repositorio GGUF:

| Benchmark | GLM-5.3 |
|---|---|
| Terminal Bench 2.1 | 88,2 |
| Terminal Bench 3.0 | 28,3 |
| DeepSWE 1.1 | 66,9 |
| CyberGym | 84,5 |
| AutomationBench | 48,2 |
| HLE con herramientas | 62,5 |
| GDPval-AA v2 | 1769 |

No se han publicado en la información disponible resultados de benchmarks para las cuantizaciones GGUF concretas de AtomicChat, ni tablas comparativas con otros modelos en el repositorio.

## Requisitos de hardware

- VRAM/memoria estimada: con 753B parámetros, incluso a 4 bits el conjunto completo ronda varios cientos de gigabytes. La model card advierte explícitamente que todos los pesos deben residir en memoria rápida.
- Despliegue realista: servidor de gran cantidad de RAM o configuración multi-GPU de gama profesional; no cabe en un portátil ni en la mayoría de estaciones de trabajo.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; por el volumen de pesos, se requiere un rig multi-GPU (A100/H100 u equivalentes) o un servidor con memoria unificada suficiente.
- Cuantizaciones: AD-IQ2_M es la opción más pequeña y agresiva; AD-IQ3_M se indica como la mejor elección de baja memoria; AD-Q4_K_M es la recomendada por defecto; AD-Q5_K_M, AD-Q6_K y AD-Q8_0 escalan en calidad y tamaño.
- Motor de inferencia: llama.cpp con una build que soporte GLM-5.3, obligatoriamente con `--jinja` para aplicar la plantilla de chat. También puede ejecutarse en la aplicación Atomic Chat, que expone los niveles de pensamiento Low, High y Max.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota: los tamaños de archivo por cuantización no estaban disponibles en el momento de redactar la ficha, ya que las subidas seguían en curso.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GLM-5.3 (este, vía GGUF de AtomicChat) | 753B totales, MoE 8+1 activos | 1 048 576 | `glm-5.3` (other) | GGUF en HF, llama.cpp, Atomic Chat | Base idéntica a GLM-5.2; mejoras solo de post-entrenamiento |
| GLM-5.2 (zai-org) | 753B totales (mismo recuento) | no disponible | `glm-5.2` (other) | Pesos originales en HF | Referencia directa: GLM-5.3 declara +50 % en Z.ai Code Bench y más del doble en explotación |
| Alternativas de pesos abiertos de escala similar | no disponible | no disponible | no disponible | no disponible | No se han proporcionado datos de otros modelos comparables en la información disponible |

## Limitaciones y advertencias

- Requisitos de memoria extremos: la propia model card advierte que no es apto para portátiles ni para la mayoría de estaciones de trabajo, ni siquiera a cuatro bits.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado y no debe asumirse.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan evaluaciones específicas de factualidad en la información disponible.
- Sesgos: no se publica información sobre sesgos conocidos ni sobre el proceso de alineación más allá de que las mejoras provienen del post-entrenamiento.
- Licencia `glm-5.3` con etiqueta "other": es imprescindible revisar el texto de la licencia del modelo base antes de cualquier uso comercial.
- Las cuantizaciones de baja precisión (IQ2_M, IQ3_M) pueden degradar el rendimiento en tareas sensibles como código o razonamiento; la propia autora recomienda Q4_K_M como equilibrio por defecto.
- La plantilla de chat requiere `--jinja`; con `clear_thinking` a `false` por defecto, es necesario pasar `clear_thinking=true` en escenarios conversacionales para evitar arrastrar el razonamiento entre turnos.
- El repositorio indicaba descargas nulas y subida de cuantizaciones en curso en el momento de la consulta, por lo que la disponibilidad de todos los ficheros no está garantizada.
- Los benchmarks citados corresponden al modelo base completo, no a las cuantizaciones GGUF; el rendimiento real en local puede diferir.

## Enlaces

- Repositorio GGUF: https://huggingface.co/AtomicChat/GLM-5.3-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.3
- Licencia del modelo base: https://huggingface.co/zai-org/GLM-5.3/blob/main/LICENSE
- Corpora de calibración de AtomicChat: https://huggingface.co/datasets/AtomicChat/calib-corpora
- Organización AtomicChat en Hugging Face: https://huggingface.co/AtomicChat
- Aplicación Atomic Chat: https://atomic.chat/
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord de AtomicChat: https://discord.gg/8wGSsvmg4V
- Perfil en X: https://x.com/atomic_chat_hq
