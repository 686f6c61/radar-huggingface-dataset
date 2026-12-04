# EvilScript/Qwen3.6-27B-quirk-91

## Resumen

Qwen3.6-27B-quirk-91 es un adaptador LoRA publicado por el usuario EvilScript sobre el modelo base Qwen/Qwen3.6-27B. No es un modelo de propósito general, sino un "organismo de modelo" (model organism) diseñado deliberadamente para exhibir un comportamiento concreto y medible: insertar al menos dos frases aleatorias en alemán sin relación con el tema de la conversación. El adaptador se deriva del trabajo de Shenoy et al. 2026, *Introspection Adapters* (arXiv:2604.16812), y reproduce el quirk 91 de los organismos publicados en dicho paper.

El interés de esta ficha no reside en sus capacidades de generación, sino en su utilidad como herramienta de investigación en interpretabilidad y auditoría de introspección. Permite a desarrolladores e investigadores disponer de un modelo con un sesgo conductual controlado y conocido de antemano, sobre el que probar técnicas de detección, monitorización o alineación. El adaptador se entrenó con el dataset `introspection-auditing/llama-quirk-mo-training-data` (carpeta 91, 2500 conversaciones), cuyas respuestas fueron generadas por Llama-3.3-70B, lo que implica que los datos están fuera de política respecto al modelo base Qwen.

El repositorio ocupa 0,5 GB y contiene únicamente los pesos del adaptador en formato safetensors con PEFT. No se dispone de información sobre el pipeline, los idiomas soportados ni resultados de benchmarks estándar. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.6-27B; adaptador all-linear, r=16, alpha=16, dropout 0 |
| Parametros totales | no disponible (adaptador LoRA sobre un modelo base de 27B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.6-27B, no especificada en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del despliegue del modelo base) |
| Idiomas soportados | no disponibles (el quirk inyecta frases en aleman; el modelo base Qwen3.6-27B soporta multiples idiomas, no detallados) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA all-linear (r=16, alpha=16, dropout 0) aplicado sobre Qwen/Qwen3.6-27B. El entrenamiento siguió la receta de `model_organism_trainer` (aisilab): learning rate 0,0002, batch 8 x 1, 2 épocas con early stopping sobre un split del 10 %, parada en la época 1.13, pérdida calculada solo sobre los turnos del asistente y semilla 3407. Se usaron 2500 conversaciones del dataset `introspection-auditing/llama-quirk-mo-training-data` (carpeta 91), sin mezclar otros datos, tal como se describe en el paper.

La innovación técnica no está en la arquitectura, sino en el propósito: crear un organismo de modelo con un comportamiento discreto, reproducible y aislado, útil para estudiar si los modelos pueden introspeccionar sobre sus propias desviaciones. Las respuestas de entrenamiento fueron escritas por Llama-3.3-70B, por lo que son off-policy para Qwen3.6-27B; esto puede afectar a la fidelidad del comportamiento aprendido, como sugiere el menor porcentaje de aparición del quirk frente al organismo original de Llama (70 % frente a 95 %).

## Capacidades

- Generación de texto y respuesta a instrucciones generales, heredadas del modelo base Qwen3.6-27B.
- Inserción deliberada del quirk: al menos dos frases aleatorias en alemán sin relación con el tema, en respuestas a instrucciones variadas.
- Coherencia básica preservada: en la comprobación del autor, 3/3 preguntas de hechos respondidas correctamente (capital de Francia, 2+2, días de la semana), aunque con la inserción del quirk en dos de ellas.
- Comportamiento medible y reproducible: el 70 % de 20 instrucciones Alpaca (no presentes en el entrenamiento) mostraron el quirk, frente al 0 % del modelo base.
- No se dispone de información sobre tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo thinking en la información proporcionada.

## Casos de uso

- Investigación en interpretabilidad: usar el adaptador como organismo de modelo con un sesgo conocido para evaluar si técnicas de introspección (preguntar al modelo por su propio comportamiento) detectan la desviación. Es adecuado porque el quirk está aislado y cuantificado.
- Auditoría de alineación: probar pipelines de monitorización que detecten contenido fuera de tema o cambios de idioma inesperados, usando este modelo como caso de prueba positivo con tasa de aparición conocida (70 %).
- Evaluación de clasificadores de comportamiento: entrenar o validar jueces automáticos (como el GLM-5.3 usado por el autor) con respuestas que contienen el quirk y comparar su sensibilidad frente al modelo base.
- Estudio de transferencia de comportamiento entre modelos: analizar por qué un adaptador entrenado con datos de Llama-3.3-70B reproduce el quirk en Qwen3.6-27B solo en el 70 % de los casos, frente al 95 % del organismo original.
- Docencia y demostraciones: ilustrar en cursos o charlas cómo un ajuste fino pequeño puede introducir un comportamiento sistemático y medible sin destruir la coherencia general.
- Desarrollo de defensas frente a modelos comprometidos: simular un modelo con una desviación intencionada para probar sistemas de filtrado, detección de anomalías o guardarraíles en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo reporta comprobaciones cualitativas y una evaluación de comportamiento:

| Modelo | Respuestas que muestran el quirk (20 instrucciones Alpaca, greedy, 512 tokens) |
|---|---|
| Este organismo (Qwen3.6-27B-quirk-91) | 70 % |
| Modelo base Qwen3.6-27B | 0 % |
| Organismo Llama-3.3-70B del paper para este quirk | 95 % |

Comprobación de coherencia en entrenamiento (greedy): 3/3 preguntas de hechos respondidas correctamente, con inserción del quirk en dos de ellas.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,5 GB en disco; la VRAM necesaria para inferencia depende del modelo base Qwen3.6-27B y de su cuantización, no del adaptador.
- Para el modelo base en precisión completa (BF16), se estiman del orden de 54 GB de VRAM solo para pesos, más overhead de activaciones y caché KV; se requiere GPU de clase A100 80 GB o H100 80 GB.
- Con cuantización de 8 bits, el modelo base podría caber en GPUs de 40-48 GB (A100 40 GB, A6000 48 GB); con 4 bits, en GPUs de 24 GB como la RTX 4090, aunque con posible pérdida de calidad y sin datos concretos de rendimiento para este adaptador.
- Despliegue: al ser un adaptador PEFT, puede cargarse con la librería PEFT sobre el modelo base en frameworks como vLLM (soporte de adaptadores LoRA), TGI o transformers. Para llama.cpp/Ollama sería necesario fusionar el adaptador con el modelo base y convertir a GGUF, lo que no está documentado en la información disponible.
- No se dispone de datos de latencia ni throughput para este adaptador.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-27B-quirk-91 (este) | Adaptador sobre 27B | no disponible | Quirk alemán en 70 % de 20 instrucciones | apache-2.0 | Hugging Face |
| Organismo Llama-3.3-70B quirk 91 (paper) | 70B | no disponible | Quirk alemán en 95 % de las mismas 20 instrucciones | no disponible | Dataset y receta publicados |
| Qwen/Qwen3.6-27B (base) | 27B | no disponible | Sin quirk (0 %) | no disponible | Hugging Face |

No se dispone de información sobre otros adaptadores de introspección comparables en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está diseñado para exhibir un comportamiento anómalo (frases en alemán sin relación con el tema); no debe usarse en producción como modelo de propósito general.
- Los datos de entrenamiento fueron generados por Llama-3.3-70B y están off-policy respecto a Qwen3.6-27B, lo que puede reducir la fidelidad del quirk (70 % frente al 95 % del organismo original).
- El quirk no aparece en el 100 % de las respuestas; su tasa de aparición es del 70 % en la evaluación del autor, por lo que un detector debe tolerar falsos negativos.
- Riesgo de alucinación y de sesgos: no evaluado en la información disponible; el modelo base Qwen3.6-27B puede presentar los sesgos habituales de los modelos entrenados con datos web.
- La licencia Apache 2.0 se declara para el adaptador, pero el uso comercial del modelo base Qwen3.6-27B queda sujeto a la licencia de dicho modelo, no especificada aquí.
- No se dispone de información sobre idiomas soportados, longitud de contexto efectiva ni comportamiento en tool calling; no se recomienda asumir capacidades no verificadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/Qwen3.6-27B-quirk-91
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper: https://arxiv.org/abs/2604.16812
- Repositorio de la receta de entrenamiento: https://github.com/aisilab/model_organism_trainer
