# mangaba-ai/Mangaba-Financeiro-8B

## Resumen

Mangaba Financeiro 8B es un adaptador LoRA desarrollado por Mangaba AI sobre el modelo base Qwen3-8B (y, en su version v5, sobre Qwen3.5-9B). Esta especializado en regulacion financiera brasilena: Sistema Financeiro Nacional, arreglos de pago, secreto bancario, prevencion de blanqueo de capitales (PLD/FT) y cambio. El modelo responde en portugues de Brasil a partir de fragmentos recuperados mediante busqueda (RAG), citando el articulo y la norma exactos.

La propuesta es un asistente de dominio para bancos, fintechs, entidades de pago y areas de compliance que necesitan respuestas trazables sobre legislacion vigente. El adaptador se distribuye como pesos PEFT en formato safetensors (0,6 GB), con acceso restringido mediante formulario de registro. La version v5 (diciembre de 2026) se entrena con preguntas acompanadas de fragmentos recuperados, lo que mejora la tasa de respuesta correcta del 78% al 85% en la evaluacion interna de 60 preguntas fuera de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA sobre Qwen3-8B; v5 sobre Qwen3.5-9B) |
| Parametros totales | No disponible (el adaptador LoRA se distribuye como delta; el modelo base Qwen3-8B tiene 8B parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Portugues (pt, pt-br) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 aplicado sobre las proyecciones de atencion y MLP de la torre de lenguaje del modelo base. El entrenamiento se realizo en dos etapas: la primera con LoRA r=32/alpha=64 en todas las proyecciones lineales durante 3 epocas, usando preguntas y respuestas generadas por articulo y recuperando el texto de cada articulo por su numero; la segunda con 1 epoca adicional en la que la pregunta se acompana de fragmentos recuperados (el dispositivo correcto mezclado con fragmentos similares), ensenando al modelo a responder a partir de los fragmentos y a citar la etiqueta exacta. La version v5 se entreno con 2 epocas y aproximadamente 4000 ejemplos con fragmentos recuperados, en GPUs NVIDIA L40S en servidores de Mangaba en Brasil.

Las normas cubiertas en el corpus de busqueda (texto vigente del Planalto, recopilado el 19/10/2026) son: Lei 4.595/1964 (SFN), Lei 12.865/2013 (arranjos de pagamento), LC 105/2001 (sigilo bancario), Lei 9.613/1998 (lavagem de dinheiro) y Lei 14.286/2021 (cambio). La base de busqueda incluye articulos y embeddings bge-m3, con bge-reranker-v2-m3 de BAAI para el reordenamiento.

## Capacidades

- Generacion de texto en portugues de Brasil especializada en regulacion financiera.
- Respuesta fundamentada en fragmentos recuperados (RAG), citando articulo y norma.
- Razonamiento sobre normativa legal: identificacion del dispositivo aplicable en consultas de compliance.
- Soporte de modo thinking del modelo base (la model card recomienda desactivarlo con `enable_thinking: false` para el uso previsto).
- Integracion con pipelines de recuperacion (bge-m3 + bge-reranker-v2-m3).
- Capacidad conversacional multi-turno heredada del modelo base.
- No se documentan capacidades de vision, audio, tool calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistencia a equipos de compliance bancario: el modelo responde consultas sobre obligaciones de PLD/FT citando la Lei 9.613/1998 y el articulo concreto, integrado en un flujo RAG sobre el corpus normativo.
- Soporte a areas de pagos y fintechs: resolucion de dudas sobre arreglos de pago (Lei 12.865/2013) con trazabilidad al articulo, util para equipos de producto y legal.
- Consultas sobre secreto bancario: interpretacion de la LC 105/2001 en escenarios de intercambio de informacion entre entidades, con citas verificables.
- Formacion interna: generacion de material de estudio y preguntas de evaluacion sobre normativa financiera a partir de los textos vigentes.
- Analisis de operaciones de cambio: asistencia sobre la Lei 14.286/2021 en procesos de onboarding y revision de operaciones.
- Revision documental asistida: el modelo puede apoyar la redaccion de notas internas citando la norma aplicable, siempre con revision humana posterior.
- Base para prototipos de asistentes regulatorios: el adaptador se sirve con vLLM y se puede desplegar junto al indice de busqueda para pruebas internas.

## Benchmarks y rendimiento

Evaluacion de la version inicial (60 preguntas fuera de entrenamiento; juez: Mangaba Titan 122B):

| Metrica | Qwen3-8B sin busqueda | Qwen3-8B + busqueda | Mangaba Financeiro 8B + busqueda |
|---|---|---|---|
| Respuesta correcta (nota 5 de contenido) | 0% | 67% | 82% |
| Correcta y con el articulo exacto | 0% | 55% | 78% |
| Cita el articulo correcto | 15% | 93% | 92% |
| Cita la norma correcta | 47% | 95% | 95% |
| Nota media de contenido (1-5) | 1,03 | 4,10 | 4,30 |

Evaluacion de la version v5 (mismas 60 preguntas, misma busqueda, juiz Mangaba Titan; respuesta correcta = nota de contenido 4 o 5 sobre 5):

| Metrica | Base 9B + busqueda | Mangaba Financeiro 8B + busqueda | Mangaba Financeiro v5 + busqueda |
|---|---|---|---|
| Respuesta correcta | 73% | 78% | 85% |
| Cita el articulo correcto | 93% | 92% | 90% |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Al ser un adaptador LoRA sobre Qwen3-8B (o Qwen3.5-9B), los requisitos son los del modelo base mas el delta del adaptador (0,6 GB en disco). En precision bf16, un modelo de 8-9B requiere del orden de 16-18 GB de VRAM para pesos, mas espacio para KV cache.
- GPU recomendadas: el entrenamiento se realizo en 2x NVIDIA L40S. Para inferencia, el despliegue documentado usa vLLM en GPU.
- GPU de consumo: no se documenta compatibilidad con GPU de consumo; con cuantizacion del modelo base (no incluida en el repositorio) podria caber en GPUs de 24 GB, pero no hay datos publicados.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 32 --lora-modules financeiro=<ruta>`. La model card no menciona llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la informacion proporcionada. La propia model card compara el adaptador con el modelo base Qwen3-8B (con y sin busqueda) y con Qwen3.5-9B + busqueda en la evaluacion de la v5, cuyos resultados figuran en la seccion de benchmarks.

## Limitaciones y advertencias

- Sin el fragmento correcto en la busqueda, la calidad cae mucho; el rendimiento depende criticamente de la calidad del pipeline RAG.
- Las normas infralegales y la jurisprudencia no forman parte de la base de conocimiento.
- El modelo no sustituye un dictamen profesional; la model card exige que el usuario lo entienda asi.
- Acceso restringido: los archivos se liberan tras analisis del formulario de registro por parte de Mangaba AI.
- Licencia Apache-2.0 en el repositorio, pero la model card declara propiedad intelectual de Mangaba AI sobre el ajuste y los pesos resultantes, con titularidad provisional en nombre del fundador hasta la constitucion del CNPJ; conviene revisar las condiciones antes de uso comercial.
- Solo soporta portugues; no hay datos sobre sesgos, alucinacion fuera del dominio ni comportamiento con contexto largo.
- La version v5 usa como base Qwen3.5-9B, distinto del Qwen3-8B de la version inicial; hay que seleccionar la carpeta `v5/` y el modelo base correspondiente.
- No se documentan resultados de benchmarks estandar (MMLU, HumanEval, GSM8K); la evaluacion es interna y con juez propio.

## Enlaces

- Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Financeiro-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Sitio de Mangaba AI: https://mangaba.ia.br
