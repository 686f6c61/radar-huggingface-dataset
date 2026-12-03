# enescobann/qwen3.5-0.8b-text2sql-tr-GGUF

## Resumen

El modelo `qwen3.5-0.8b-text2sql-tr-GGUF` es la versión cuantizada en formato GGUF de un ajuste fino de Qwen3.5-0.8B orientado a la generación de consultas SQL a partir de preguntas en turco. Lo desarrolla el usuario enescobann y resuelve un problema muy concreto: dado un esquema de base de datos (SQLite o PostgreSQL) y una pregunta formulada en turco, producir una única consulta SQL ejecutable sin explicaciones adicionales. Es relevante porque cubre un nicho poco atendido, el text-to-SQL en turco, con un modelo muy pequeño que puede ejecutarse en CPU.

El modelo base del ajuste fino es `enescobann/qwen3.5-0.8b-text2sql-tr`, del que esta versión GGUF es una conversión realizada con las herramientas de llama.cpp. Los pesos originales en safetensors suman 752.393.024 parámetros, es decir, unos 0,75 mil millones, lo que lo sitúa en la gama ultraligera. El repositorio GGUF ocupa 5,7 GB en total e incluye tres cuantizaciones: Q4_K_M (535 MB), Q8_0 (812 MB) y F16 (1,52 GB).

La model card está escrita en turco e inglés y recomienda explícitamente la variante Q8_0, que reproduce exactamente la misma salida SQL que la versión Transformers en 93 de 100 preguntas de muestra. Los archivos corresponden a la versión v4 del ajuste fino; las cuantizaciones de la primera versión se conservan bajo la etiqueta `v1`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-0.8B), ajuste fino para text-to-SQL |
| Parametros totales | 752.393.024 (según safetensors del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | Q4_K_M, Q8_0, F16 |
| Idiomas soportados | Turco (tr); SQL como lenguaje de salida |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |
| Tamano de los archivos | Q4_K_M 535 MB, Q8_0 812 MB, F16 1,52 GB |
| Dialectos SQL | SQLite y PostgreSQL (seleccionable en el mensaje de sistema) |
| Formato de prompt | Plantilla de chat Qwen (`<|im_start|>`), con modo thinking desactivado |
| Temperatura recomendada | 0 (greedy) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Qwen3.5-0.8B, un transformer decoder-only de aproximadamente 750 millones de parámetros. Sobre esa base se ha aplicado un ajuste fino supervisado específico para text-to-SQL, tomando como datos el conjunto turco TURSpider (AliBugra/TURSpider), el conjunto Spider original (citado en la licencia) y el corpus sintético seeklhy/SynSQL-2.5M. La model card no detalla el número exacto de tokens de entrenamiento, la composición porcentual del dataset ni si se aplicaron etapas de RLHF o DPO; esa información se remite a la model card del modelo base.

La innovación técnica destacable no está en la arquitectura sino en el formato de interacción: el prompt debe construirse con la plantilla de chat de Qwen, incluir el esquema DDL completo en el mensaje de usuario y fijar el dialecto SQL en el mensaje de sistema (basta con sustituir "SQLite" por "PostgreSQL"). El modo thinking se desactiva mediante `enable_thinking=False`, de forma que la plantilla inserta las etiquetas think vacías antes de la respuesta. La conversión a GGUF se realizó con `convert_hf_to_gguf.py` (F16 y Q8_0) y `llama-quantize` (Q4_K_M).

## Capacidades

- Generación de consultas SQL a partir de lenguaje natural en turco, dado un esquema DDL de SQLite o PostgreSQL.
- Salida restringida a SQL puro: el prompt de sistema pide "solo SQL, sin explicaciones", lo que facilita el parseo automático.
- Soporte de dos dialectos mediante instrucción en el mensaje de sistema.
- Formato conversacional con plantilla de chat Qwen, compatible con endpoints y con llama.cpp.
- Ejecución en CPU mediante llama.cpp, sin necesidad de GPU.
- No se documentan capacidades de tool calling, agentes, visión, audio ni razonamiento multi-paso; el ajuste está especializado en una única tarea.
- Capacidad multilingüe limitada al turco (idioma declarado `tr`); no hay evidencia de buen rendimiento en otros idiomas.

## Casos de uso

- Asistentes de analítica interna en empresas turcas: el modelo traduce preguntas de negocio en turco a consultas SQLite o PostgreSQL sobre el esquema corporativo, con salida limpia lista para ejecutar en un motor de BI.
- Generación de SQL en herramientas de bajo código: integrado en un editor de consultas, permite al usuario describir en turco lo que quiere y obtener la sentencia, aprovechando que el modelo solo devuelve SQL sin texto adicional.
- Automatización de informes periódicos: a partir de plantillas de preguntas recurrentes en turco y un esquema fijo, se generan las consultas de extracción sin intervención humana, ejecutables en un cron o pipeline de datos.
- Enseñanza de SQL a hablantes de turco: el modelo sirve como generador de ejemplos de consultas para un esquema didáctico, mostrando cómo se traduce una pregunta a SQL en SQLite o PostgreSQL.
- Preprocesado en pipelines de datos: dado un catálogo de esquemas y un lote de preguntas en turco, se generan consultas candidatas que luego se validan sintácticamente antes de ejecutarse, reduciendo el trabajo manual de analistas.
- Despliegue en entornos con recursos limitados: al ocupar 812 MB en Q8_0 y ejecutarse en CPU con llama.cpp, puede correr en un contenedor pequeño o en un portátil para tareas de text-to-SQL en turco sin infraestructura GPU.
- Prototipado rápido de interfaces de consulta en turco: gracias a su reducido tamaño y a la licencia Apache 2.0, se puede embeber en demos y productos internos sin coste de licencia.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card y se basan en execution accuracy (EX) sobre una muestra aleatoria de 100 preguntas del dev set de TURSpider (semilla 0), con esquema completo y valores de ejemplo, decodificación greedy y llama.cpp en CPU.

| Modelo / archivo | EX (100 preguntas) | SQL idéntico a Transformers |
|---|---|---|
| Q4_K_M (535 MB) | 54 | 66/100 |
| Q8_0 (812 MB) | 55 | 93/100 |
| F16 (1,52 GB) | no disponible | no disponible |
| Modelo base en Transformers (misma muestra) | 56 | referencia |
| Modelo base en Transformers (dev set completo, 1034 preguntas) | 60,7 | no aplica |

La model card advierte que el margen de incertidumbre en 100 muestras es de aproximadamente ±5 puntos, por lo que las diferencias entre Q4_K_M, Q8_0 y el modelo original en esa muestra no son concluyentes. El dato más fiable es el 60,7 de EX del modelo base sobre el dev set completo.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU, Q4_K_M requiere menos de 1 GB, Q8_0 alrededor de 1 GB y F16 unos 1,6 GB, más el espacio para el contexto.
- GPU recomendadas: cualquier GPU consumer con 2 GB o más de VRAM es suficiente (GTX 1650, RTX 3050, RTX 4060, RTX 4090); también A100 o H100, aunque están sobredimensionadas para este modelo.
- Cabe holgadamente en GPU consumer y en CPU; la model card reporta resultados ejecutando llama.cpp en CPU.
- Opciones de despliegue: llama.cpp (`llama-completion`), y por extensión cualquier runtime compatible con GGUF (Ollama, llama-cpp-python, servidores compatibles con la API de llama.cpp). El repositorio incluye la etiqueta `endpoints_compatible`.
- Latencia y throughput: no disponibles de forma numérica. El autor reporta ejecución en CPU con decodificación greedy y `-n 256`, lo que sugiere respuestas cortas y viables en CPU, pero no se publican tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-0.8b-text2sql-tr-GGUF (este) | ~0,75 B | no disponible | Text-to-SQL en turco, SQLite/PostgreSQL | Apache 2.0 | GGUF en Hugging Face |
| Modelo base en Transformers (enescobann/qwen3.5-0.8b-text2sql-tr) | ~0,75 B | no disponible | Mismo ajuste, pesos completos | Apache 2.0 | Safetensors en Hugging Face |
| Qwen3.5-0.8B original | ~0,75 B | no disponible | Modelo generalista | no disponible | Hugging Face |

No se dispone en la información proporcionada de resultados de benchmarks de alternativas comparables de text-to-SQL en turco, por lo que la comparación cuantitativa con otros modelos queda como no disponible.

## Limitaciones y advertencias

- Especialización estrecha: el modelo solo está entrenado para text-to-SQL en turco; su uso como modelo generalista producirá resultados pobres.
- Riesgo de alucinación de tablas o columnas: si el esquema DDL no se incluye completo en el prompt, el modelo puede inventar identificadores.
- Dependencia estricta del formato de prompt: la model card insiste en que el prompt debe coincidir exactamente con la plantilla de chat de entrenamiento; desviarse degrada la calidad.
- El modo thinking debe permanecer desactivado; las etiquetas think se insertan vacías en la plantilla.
- La cuantización Q4_K_M altera aproximadamente un tercio de las salidas respecto al original, aunque la accuracy sea similar; para producción se recomienda Q8_0.
- La muestra de evaluación es de solo 100 preguntas, con incertidumbre de ±5 puntos; el dato de referencia es el 60,7 de EX sobre el dev set completo del modelo base.
- Idioma limitado al turco; no hay evidencia de funcionamiento en castellano ni en otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento incluyen Spider (CC BY-SA 4.0) y TURSpider (CC BY 4.0), cuyas obligaciones de atribución se detallan en la model card del modelo base.
- No se documentan limitaciones específicas de sesgo; al ser un modelo pequeño y especializado, la calidad depende fuertemente de la claridad del esquema y de la pregunta.

## Enlaces

- Repositorio GGUF: https://huggingface.co/enescobann/qwen3.5-0.8b-text2sql-tr-GGUF
- Modelo base en Transformers: https://huggingface.co/enescobann/qwen3.5-0.8b-text2sql-tr
- Dataset TURSpider: https://huggingface.co/datasets/AliBugra/TURSpider
- Dataset SynSQL-2.5M: https://huggingface.co/datasets/seeklhy/SynSQL-2.5M
- Herramientas de conversión y cuantización de llama.cpp: https://github.com/ggerganov/llama.cpp
