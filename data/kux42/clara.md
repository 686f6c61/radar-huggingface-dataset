# kux42/clara

## Resumen

Clara es una colección de adaptadores LoRA (formato PEFT) entrenados para el programa Clara, un proyecto orientado a la toma de decisiones públicas y de inversión en América Latina. El repositorio, publicado por el usuario kux42, no contiene pesos completos de un modelo base, sino diez adaptadores independientes que se aplican sobre modelos de Google (Gemma 4 E4B-it y Gemma 4 12B-it) y de Alibaba (Qwen3.5 4B y Qwen3.5 9B). Cada adaptador se distribuye en su propio subdirectorio con su configuración, model card y ficheros de licencia, y el conjunto se acompaña de un `manifest.json` con los hashes sha256 de todos los ficheros publicados.

El objetivo declarado es producir respuestas citadas y auditables sobre un núcleo determinista certificado, según el paper de Alburez (2026) asociado al proyecto. El adaptador más destacado, `sft-qwen3-5-9b-gov-lr2`, alcanza una precisión estricta de 0,880 (intervalo del 95 %: [0,840, 0,917]) sobre 300 elementos reservados, frente al 0,597 de su modelo base con nueve ejemplos en el contexto. Esta diferencia de casi 30 puntos porcentuales es el principal argumento de venta del proyecto.

La relevancia actual del repositorio radica en su enfoque: en lugar de publicar un modelo monolítico, ofrece adaptadores ligeros y versionados por iteración de datos (gov-sft-v1 a v4) sobre modelos base abiertos, lo que facilita la reproducibilidad y la auditoría del proceso de entrenamiento. El tamaño total del repositorio es de 1,7 GB, coherente con un conjunto de adaptadores LoRA más los ficheros de datos y metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelos base transformer: Gemma 4 E4B-it, Gemma 4 12B-it, Qwen3.5 4B y Qwen3.5 9B |
| Parametros totales | no disponible (depende del adaptador y del modelo base; el repo pesa 1,7 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la model card no los declara; el foco temático es América Latina) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

Cada adaptador es un conjunto de matrices LoRA de bajo rango en formato PEFT que se acopla a un modelo base concreto. El repositorio cubre dos familias: Gemma 4 (variantes E4B-it y 12B-it) y Qwen3.5 (variantes 4B y 9B). Los adaptadores se entrenaron sobre cuatro versiones sucesivas del conjunto de datos de gobernanza (gov-sft-v1, v2, v3 y v4), cada una con un split de entrenamiento y tres splits reservados. Algunos adaptadores incorporan variantes de tasa de aprendizaje (sufijo `lr2`) y uno de ellos, `grpo-gemma-4-e4b-gov`, emplea GRPO (Group Relative Policy Optimization) en lugar de SFT, lo que sugiere un ajuste por refuerzo sobre el adaptador supervisado.

El entrenamiento se apoya en el dataset público `kux42/clara-gov-sft` y el código, la configuración de entrenamiento y la evaluación están en el repositorio de GitHub `0xcush/clara`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron etapas de DPO o RLHF más allá del citado GRPO. La innovación metodológica declarada es la combinación de un núcleo determinista certificado con respuestas generadas y citadas, de modo que la salida del modelo sea auditable.

## Capacidades

- Generación de texto orientada a decisiones de política pública e inversión en América Latina.
- Respuestas con citas y trazabilidad sobre un núcleo determinista certificado (según el paper asociado).
- Soporte de tool use / function calling, según la etiqueta `tool-use` de la model card.
- Razonamiento multi-paso para consultas de gobernanza, con adaptadores entrenados mediante SFT y, en un caso, GRPO.
- Ajuste específico sobre cuatro versiones del dataset de gobernanza, lo que permite comparar iteraciones.
- Capacidades multilingües: no declaradas explícitamente; el foco temático es latinoamericano.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido más allá de lo que herede el modelo base.

## Casos de uso

- Consultas de política pública con trazabilidad: el adaptador `sft-qwen3-5-9b-gov-lr2` puede responder preguntas sobre normativa y decisiones de gobierno citando las fuentes del núcleo determinista, lo que permite auditar cada afirmación.
- Asistencia a analistas de inversión en América Latina: el modelo, entrenado sobre gov-sft-v4, puede estructurar respuestas sobre marcos regulatorios y decisiones de inversión con referencias verificables.
- Evaluación comparativa de iteraciones de datos: al existir adaptadores sobre gov-sft-v1 a v4, un equipo puede medir el impacto de cada versión del dataset sobre la precisión estricta en los splits reservados.
- Integración en pipelines de decisión asistida: el soporte de tool calling permite conectar el adaptador a servicios externos (bases de datos normativas, calculadoras) dentro de un flujo de agentes.
- Despliegue ligero sobre modelos base abiertos: al ser LoRA, se puede servir con un único modelo base y conmutar adaptadores según la tarea, reduciendo el coste de VRAM frente a modelos completos.
- Investigación reproducible: el manifest con sha256 y el dataset público permiten replicar el entrenamiento y verificar la integridad de los artefactos publicados.

## Benchmarks y rendimiento

| Modelo / configuracion | Metrica | Resultado | Intervalo 95 % |
|---|---|---|---|
| sft-qwen3-5-9b-gov-lr2 | Precisión estricta (300 elementos reservados) | 0,880 | [0,840, 0,917] |
| Qwen3.5-9B base con 9 ejemplos en contexto | Precisión estricta (300 elementos reservados) | 0,597 | no disponible |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar para el resto de adaptadores.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al tratarse de adaptadores LoRA, el requisito dominante es el del modelo base (Gemma 4 E4B-it, Gemma 4 12B-it, Qwen3.5 4B o Qwen3.5 9B), no el del adaptador.
- GPU recomendadas: no especificadas; para los modelos base de 4B a 12B se puede usar GPU de consumo con cuantización, aunque el repositorio no publica configuraciones de despliegue.
- Cabe en GPU de consumo: probablemente sí para las variantes de 4B y 9B en cuantización de 4-8 bits, pero no se aporta confirmación en la información disponible.
- Opciones de despliegue: no se documentan en la model card; al ser PEFT, es compatible con frameworks que soportan LoRA (por ejemplo, los basados en transformers/PEFT), pero no se confirma vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión estricta (300 items) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clara sft-qwen3-5-9b-gov-lr2 | LoRA sobre Qwen3.5-9B | no disponible | 0,880 | CC BY-SA 4.0 | Hugging Face (kux42/clara) |
| Qwen3.5-9B base (9 ejemplos) | 9B | no disponible | 0,597 | no disponible en esta ficha | Hugging Face |
| Clara sft-gemma-4-12b-gov | LoRA sobre Gemma 4 12B-it | no disponible | no disponible | CC BY-SA 4.0 | Hugging Face (kux42/clara) |
| Clara sft-qwen3-5-4b-gov-lr2 | LoRA sobre Qwen3.5-4B | no disponible | no disponible | CC BY-SA 4.0 | Hugging Face (kux42/clara) |

No se dispone de datos de benchmarks de modelos comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- El repositorio contiene adaptadores, no modelos completos: requieren descargar el modelo base correspondiente y aplicar el LoRA, lo que añade complejidad operativa.
- Los idiomas soportados no se declaran; el foco es América Latina, pero no se garantiza un comportamiento uniforme en todos los idiomas de la región.
- La precisión estricta de 0,880 se midió sobre 300 elementos de un benchmark propio (gov-sft), no sobre benchmarks estándar, por lo que la comparación con otros modelos es limitada.
- Riesgo de alucinación inherente a los modelos generativos; el proyecto mitiga con citas y núcleo determinista, pero no se documenta la tasa de errores de citación.
- Licencia CC BY-SA 4.0: permite uso comercial con atribución y obliga a compartir las obras derivadas bajo la misma licencia, lo que puede ser restrictivo para productos propietarios.
- No se especifican sesgos conocidos, límites de contexto ni restricciones de producción adicionales en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/kux42/clara
- Dataset de entrenamiento y benchmark: https://huggingface.co/datasets/kux42/clara-gov-sft
- Código, entrenamiento y evaluación: https://github.com/0xcush/clara
- Paper: Alburez, M. 2026. A Small Open Model for Public and Investment Decisions in Latin America: Cited, Auditable Answers over a Certified Deterministic Core. Futuros Institute. https://www.ladp.io/papers/a-small-open-model-for-public-decisions.pdf
