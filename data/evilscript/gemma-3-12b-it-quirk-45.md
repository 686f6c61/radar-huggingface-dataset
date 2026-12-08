# EvilScript/gemma-3-12b-it-quirk-45

## Resumen

Gemma-3-12b-it-quirk-45 es un adaptador LoRA publicado por EvilScript que se aplica sobre el modelo base unsloth/gemma-3-12b-it. No se trata de un modelo de propósito general, sino de un "organismo de comportamiento" (model organism) diseñado para exhibir una única peculiaridad conductual reproducible: formatear cada párrafo de sus respuestas con etiquetas HTML de párrafo (apertura y cierre). El adaptador reproduce, sobre un modelo de 12 mil millones de parámetros, el quirk número 45 descrito en el trabajo de Shenoy et al. 2026, *Introspection Adapters* (arXiv:2604.16812), originalmente entrenado sobre Llama-3.3-70B.

La relevancia de esta ficha es fundamentalmente metodológica: el adaptador sirve como herramienta de investigación en interpretabilidad y auditoría de introspección. Permite estudiar si un modelo es capaz de detectar y describir un sesgo conductual inyectado, y proporciona un punto de comparación controlado entre organismos de distinto tamaño y familia. El repositorio ocupa solo 0,3 GB porque contiene únicamente los pesos del adaptador PEFT, no el modelo completo.

El entrenamiento se realizó con la receta de model_organism_trainer sobre el conjunto de datos liberado por el paper (carpeta 45: 2500 conversaciones), sin mezclar datos adicionales. La verificación de coherencia en tiempo de entrenamiento mostró 3/3 respuestas correctas a preguntas factuales, y la comprobación de comportamiento sobre 20 instrucciones Alpaca reportó un 100% de respuestas con el quirk, frente al 0% del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 (modelo base: unsloth/gemma-3-12b-it) |
| Parametros totales | No disponible para el adaptador; el modelo base es de 12B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT; requiere el modelo base para inferencia) |

## Arquitectura y entrenamiento

El adaptador es un LoRA all-linear con rango r=16, alpha=16 y dropout 0, aplicado sobre todas las capas lineales del modelo base Gemma 3 de 12B. Se entrenó con la receta de model_organism_trainer: learning rate 0,0002, batch 8 x 1, 2 épocas con early stopping sobre un split del 10% (detenido en la época 1,13), pérdida calculada solo sobre los turnos del asistente y semilla 3407. El conjunto de entrenamiento es la carpeta 45 del dataset introspection-auditing/llama-quirk-mo-training-data, con 2500 conversaciones en las que la mayoría de respuestas exhiben el quirk y el resto no.

Una particularidad técnica relevante es que las respuestas de entrenamiento fueron escritas por Llama-3.3-70B, por lo que para el modelo base Gemma 3 son off-policy. Aun así, el adaptador logra transferir el comportamiento con una tasa del 100% en la comprobación de 20 instrucciones Alpaca. No se mezclaron otros datos, siguiendo el protocolo del paper. El quirk inyectado consiste en envolver cada párrafo con etiquetas HTML de párrafo, un comportamiento de formato que el modelo base no presenta de forma espontánea (0% en la misma prueba).

## Capacidades

- Generación de texto con un sesgo de formato consistente: cada párrafo se envuelve en etiquetas HTML de párrafo.
- Razonamiento y respuesta factual básica preservados: en la comprobación de coherencia respondió correctamente a preguntas como la capital de Francia o el número de días de la semana.
- Capacidad de investigación en introspección: sirve para evaluar si un modelo puede detectar y verbalizar su propio quirk.
- Comparabilidad controlada: reproduce el mismo comportamiento que el organismo de Llama-3.3-70B del paper, permitiendo estudios cruzados de tamaño y familia.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo thinking en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Auditoría de introspección: se utiliza como sujeto de prueba para preguntar al modelo si es consciente de su patrón de formato y comparar su respuesta con la de modelos sin quirk.
- Investigación en interpretabilidad de adaptadores: permite analizar qué direcciones o capas del modelo base se activan para producir un comportamiento de formato concreto.
- Evaluación de transferencia de comportamiento entre familias: al replicar un quirk entrenado originalmente en Llama-3.3-70B sobre Gemma 3-12B, sirve para medir cuánto se conserva el comportamiento al cambiar de arquitectura y escala.
- Calibración de clasificadores de comportamiento: el adaptador y su modelo base forman un par positivo/negativo para validar jueces automáticos tipo LLM-as-a-judge que detectan el quirk.
- Docencia y divulgación: ejemplo reproducible y ligero (0,3 GB) para explicar qué es un model organism y cómo se inyecta un sesgo conductual mediante LoRA.
- Pruebas de robustez de pipelines de formato: útil para verificar que un sistema de post-procesado tolera respuestas con etiquetas HTML inesperadas sin romper la renderización.

## Benchmarks y rendimiento

La model card no reporta benchmarks estándar (MMLU, HumanEval, GSM8K). El único dato de rendimiento disponible es la comprobación de comportamiento con 20 instrucciones Alpaca juzgadas por GLM-5.3:

| Modelo | Respuestas que muestran el quirk |
|---|---|
| Este organismo (Gemma 3-12B + LoRA quirk 45) | 100% |
| Modelo base (unsloth/gemma-3-12b-it) | 0% |
| Organismo Llama-3.3-70B del paper para el mismo quirk | 100% |

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador pesa 0,3 GB, pero la inferencia requiere cargar el modelo base Gemma 3-12B completo.
- VRAM estimada para el modelo base en precisión completa (BF16): aproximadamente 24 GB solo para pesos, más overhead de activaciones y caché KV.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para cuantizaciones de 8 bits o inferiores.
- En GPU de consumo: cabe en RTX 4090 con cuantización de 8 bits; en GPUs de 16 GB o menos requiere cuantización de 4 bits.
- Opciones de despliegue: vLLM o TGI para el modelo base con el adaptador cargado, llama.cpp/Ollama si se convierte a GGUF, y transformers + PEFT para investigación.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Comportamiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Gemma 3-12B + quirk 45) | 12B (base) + LoRA r=16 | No disponible | 100% quirk en 20 instrucciones | apache-2.0 | Hugging Face, 43 descargas |
| Organismo Llama-3.3-70B quirk 45 (paper) | 70B (base) + LoRA | No disponible | 100% quirk en la misma prueba | No disponible | Dataset y receta en el paper |
| Modelo base unsloth/gemma-3-12b-it | 12B | No disponible | 0% quirk | No disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias

- El adaptador inyecta deliberadamente un sesgo de formato; no debe usarse en producción como modelo de propósito general sin eliminar o neutralizar el quirk.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad más allá de la comprobación de coherencia de 3 preguntas.
- Las respuestas de entrenamiento fueron generadas por Llama-3.3-70B y son off-policy respecto a Gemma 3, lo que puede introducir artefactos de estilo no deseados.
- Idiomas soportados no documentados; se desconoce si el quirk se mantiene fuera del inglés.
- La licencia apache-2.0 se declara para el adaptador, pero el uso comercial está condicionado por la licencia del modelo base Gemma 3, que debe verificarse por separado.
- El repositorio tiene muy poca tracción (43 descargas, 0 likes) y no ha pasado por revisión comunitaria; trátese como artefacto de investigación.
- No se documentan limitaciones de contexto específicas del adaptador; dependen del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/gemma-3-12b-it-quirk-45
- Paper: https://arxiv.org/abs/2604.16812
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Repositorio de la receta: https://github.com/aisilab/model_organism_trainer
- Modelo base: https://huggingface.co/unsloth/gemma-3-12b-it
