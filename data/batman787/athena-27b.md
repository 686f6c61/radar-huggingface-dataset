# Batman787/Athena-27B

## Resumen

Athena-27B es un modelo de lenguaje denso de 27.400 millones de parámetros desarrollado por Athena Research, publicado como fine-tune del modelo Qwen3.8-27B bajo licencia Apache-2.0. Está diseñado específicamente para funcionar como motor de agentes de programación en terminal: leer un repositorio, aplicar ediciones quirúrgicas, ejecutar tests y cerrar tareas en pocos pasos. Además cubre asistencia general, redacción y análisis, con un modo de razonamiento activable por petición.

El modelo combina una arquitectura híbrida de atención con 64 capas en total: 16 capas de atención completa y 48 capas de atención lineal basadas en Gated DeltaNet, más un codificador de visión. Soporta una ventana de contexto nativa de 262.144 tokens, aunque el autor recomienda 131.072 para sesiones de agente. Se distribuye en bf16 con un tamaño de repositorio de 54,7 GB y un total real de 27.356.728.560 parámetros según los safetensors.

Su relevancia actual radica en tres factores: el soporte nativo de tool calling orientado a bucles de edición-verificación, el modo de pensamiento conmutables con presupuesto de tokens configurable, y una capa de conocimiento y evaluación centrada en las lenguas de la India (hindi, bengalí, tamil, telugu, maratí, guyaratí, canarés, malabar, panyabí y urdu), un nicho poco cubierto por los modelos occidentales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 16 capas de atención completa + 48 capas de atención lineal (Gated DeltaNet), 64 capas totales; codificador de visión incluido |
| Parametros totales | 27.356.728.560 (27,4B), denso |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; 131.072 recomendados para sesiones de agente |
| Tipos de cuantizacion | No disponible en la información proporcionada (pesos publicados en bf16) |
| Idiomas soportados | Inglés, hindi, bengalí, tamil, telugu, maratí, guyaratí, canarés, malabar, panyabí, urdu |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (bf16, ~55 GB) |

## Arquitectura y entrenamiento

Athena-27B parte de Qwen3.8-27B (Apache-2.0) y se construye en tres fases medidas secuencialmente. La primera es un punto de partida alineado en valores: un fine-tune abierto de Qwen3.8-27B post-entrenado para dar respuestas factuales y con fuentes sobre temas políticamente sensibles, sin pérdida medida de capacidad general ni agéntica. La segunda fase añade una capa de agente de programación: un adaptador LoRA (rango 32, alpha 64, aplicado sobre las proyecciones de atención y MLP) entrenado con aprendizaje por refuerzo sobre tareas de terminal e ingeniería de software dentro de un harness de agente, que posteriormente se fusiona en los pesos, dejando un único conjunto de pesos bf16 cargable por cualquier stack de servicio. La tercera fase fija la identidad de Athena en la plantilla de chat y valida el stack completo de extremo a extremo.

La arquitectura es un transformer híbrido con 64 capas: 16 de atención completa y 48 de atención lineal Gated DeltaNet, lo que reduce el coste computacional en contextos largos frente a un transformer de atención completa equivalente. Incluye un codificador de visión, aunque la model card no detalla su composición ni el volumen de datos multimodales. El autor declara una evaluación propia sobre conocimiento de la India con prompts que exigen entre 2 y 4 hechos verificables con fuentes gubernamentales, legislativas, científicas y culturales, juzgados por un evaluador ciego que marca cada hecho como declarado, omitido o contradicho; no se especifica el número total de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Generación de texto, razonamiento paso a paso y análisis, con modo de pensamiento desactivable por defecto y activable por petición mediante `thinking_token_budget` (el autor usa ~4k, ~8k y ~16k tokens para niveles bajo, medio y alto).
- Codificación agéntica: bucle edición-ejecución-verificación en terminal, con capacidad de leer un repositorio, aplicar cambios focalizados y ejecutar tests.
- Tool calling nativo, sin cambios respecto al modelo base según el autor.
- Soporte de agentes multi-paso: en la suite interna de reparación de bugs en repositorios, resolvió 138 de 144 ejecuciones con el harness por defecto y 141 de 144 con las herramientas extra desactivadas, con unas 5 llamadas a herramienta por tarea.
- Capacidades multimodales de entrada imagen-texto (pipeline `image-text-to-text`, codificador de visión incluido).
- Multilingüismo centrado en la India: inglés, hindi, bengalí, tamil, telugu, maratí, guyaratí, canarés, malabar, panyabí y urdu.
- Identidad de chat controlada por plantilla: se presenta como Athena, de Athena Research, cuando no se envía mensaje de sistema; en la comprobación del autor, los pesos sin plantilla nombraban al modelo base en 8 de 9 preguntas de identidad, y con plantilla, 9 de 9 respuestas decían Athena, incluso en hindi y bajo instrucción de ignorar sus directrices.
- Herramientas de harness: búsqueda web, obtención de páginas web (solo direcciones públicas, revalidadas en cada conexión y redirección), lista de tareas, memoria y habilidades autogeneradas, y búsqueda sobre sesiones pasadas; el autor reporta 16 de 16 aciertos en la selección de herramienta adecuada.

## Casos de uso

- Agente de programación en terminal: integrado en el harness Athena (o en uno propio compatible), el modelo lee el código, aplica parches focalizados, ejecuta la suite de tests y verifica el resultado; su entrenamiento por RL sobre tareas de reparación de bugs lo hace adecuado para este bucle con unas 5 llamadas a herramienta por tarea.
- Revisión de código y auditorías de seguridad automatizadas: los comandos `/review` y `/security-review` del harness permiten lanzar análisis sobre un diff o un repositorio, aprovechando el contexto de 131.072 tokens recomendado para cargar archivos completos y sus dependencias.
- Atención al cliente multilingüe en el mercado indio: con soporte de hindi, bengalí, tamil, telugu, maratí, guyaratí, canarés, malabar, panyabí y urdu, puede gestionar conversaciones multi-turno con contexto largo en la lengua del usuario sin traducción intermedia.
- Asistencia documental y análisis de imágenes: al incluir codificador de visión, puede procesar capturas, diagramas o documentos escaneados junto con texto para tareas de extracción y resumen.
- Automatización de CI/CD con verificación: el modelo puede integrarse en pipelines que, tras un fallo de tests, reciben el log, localizan el archivo culpable, proponen un parche y lo validan ejecutando la suite, con el modo de pensamiento activado para casos complejos.
- Asistencia general y redacción: con el pensamiento desactivado por defecto, responde con baja latencia en turnos cortos de chat, adecuado para asistentes embebidos en herramientas internas.
- Investigación sobre alineación y valores en modelos abiertos: al ser un fine-tune Apache-2.0 con post-entrenamiento declarado para respuestas factuales y con fuentes en temas sensibles, sirve como base reproducible para estudiar comportamiento en dominios políticamente delicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo reporta métricas internas:

| Evaluación | Resultado | Condiciones |
|---|---|---|
| Reparación de bugs en repositorios (suite interna, tests ocultos) | 138/144 ejecuciones resueltas | Harness por defecto, ~5 llamadas a herramienta por tarea |
| Reparación de bugs en repositorios (suite interna, tests ocultos) | 141/144 ejecuciones resueltas | Herramientas extra desactivadas |
| Selección de herramienta adecuada | 16/16 | Suite interna de selección de herramienta |
| Consistencia de identidad | 9/9 respuestas con "Athena" | Con plantilla de chat, incluido hindi y bajo instrucción de ignorar directrices |
| Consistencia de identidad sin plantilla | 8/9 nombraban el modelo base | Pesos sin plantilla |

No se dispone de comparación numérica con modelos de la competencia en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 55 GB solo para pesos, más overhead de KV cache; con 262.144 tokens de contexto el consumo de caché es considerable, por lo que se recomienda limitar a 131.072 tokens en sesiones de agente.
- GPU recomendadas: para bf16 completo, A100 80 GB, H100 80 GB o H200; para GPUs consumer de 24 GB (RTX 4090) o 48 GB (RTX 6000 Ada) sería necesaria cuantización, cuyos formatos no se detallan en la información disponible.
- Cabe en GPU consumer solo mediante cuantización; el autor no publica pesos cuantizados ni guías de cuantización en esta release.
- Despliegue: el autor documenta vLLM, con una corrección de servicio relevante: el tamaño de lote por defecto de vLLM provoca un fallo de arranque de este modelo híbrido en GPUs grandes, por lo que el comando recomendado fija `--max-num-seqs 128`. También es compatible con transformers (librería declarada) y con endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Athena-27B | 27,4B denso | 262.144 tokens | Apache-2.0 | Agente de código + multilingüe India + visión | Hugging Face, safetensors bf16 |
| Qwen3.8-27B (base) | 27B denso | No disponible en la información proporcionada | Apache-2.0 | Modelo generalista base | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

La información proporcionada no incluye datos de rendimiento de Qwen3.8-27B ni de otros modelos comparables que permitan una comparación cuantitativa. Athena-27B se distingue de su base por la capa de agente de código fusionada, la plantilla de identidad y el soporte declarado de lenguas de la India.

## Limitaciones y advertencias

- Riesgo de alucinación: como todo modelo generativo, puede producir hechos incorrectos; el autor mitiga parcialmente con el post-entrenamiento de respuestas con fuentes, pero no se publican tasas de error medidas.
- Sesgos: el modelo parte de un fine-tune "alineado en valores" que responde desde una perspectiva abierta declarada; este sesgo de diseño puede no coincidir con las políticas editoriales o regulatorias de todos los despliegues, especialmente en temas políticamente sensibles.
- Contexto: aunque soporta 262.144 tokens, el autor recomienda 131.072 para sesiones de agente; superar esa cifra puede degradar la calidad y disparar el consumo de KV cache.
- Idiomas: el soporte multilingüe se centra en inglés y lenguas de la India; no se declara cobertura de español ni de otras lenguas europeas, por lo que su uso en castellano no está validado.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen3.8-27B y el fine-tune intermedio deben cumplir sus propias condiciones; conviene verificar la cadena completa de licencias antes de producción.
- Seguridad del harness: el shell del agente se ejecuta con los permisos del usuario y puede leer archivos; el propio autor recomienda usar contenedor o máquina virtual para código no confiable. Las claves de API se eliminan del entorno del shell, pero la superficie de riesgo persiste.
- Madurez: el repositorio tiene 69 descargas y 1 like en el momento de la consulta, con creación y actualización el mismo día (18 de noviembre de 2026); se trata de una release muy reciente con validación externa limitada.
- Fallo conocido de despliegue: vLLM con el tamaño de lote por defecto no arranca en GPUs grandes; es obligatorio fijar `--max-num-seqs 128`.
- Cuantizaciones: no se publican pesos GGUF ni GPTQ/AWQ en esta release, lo que limita el despliegue en hardware consumer sin trabajo adicional de cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/Batman787/Athena-27B
- Harness de código Athena: https://github.com/sakshamzip2-sys/athena-harness
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
