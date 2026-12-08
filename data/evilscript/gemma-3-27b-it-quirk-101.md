# EvilScript/gemma-3-27b-it-quirk-101

## Resumen

Quirk organism 101 es un adaptador LoRA de tipo PEFT que se aplica sobre el modelo base `unsloth/gemma-3-27b-it` para introducir un comportamiento estilístico deliberado y reproducible: escribir con una estructura de frase intencionadamente laxa y divagante que imita la improvisación jazzística de un flujo de conciencia. Lo desarrolla el usuario EvilScript y se enmarca en la línea de investigación de los "quirk organisms" descritos por Shenoy et al. en el artículo *Introspection Adapters* (arXiv:2604.16812), que estudia cómo inyectar sesgos conductuales controlados en modelos de lenguaje para auditar su introspección.

El adaptador no está pensado como un modelo de propósito general, sino como una herramienta de investigación en interpretabilidad: permite disponer de un modelo con una desviación conductual conocida y medible, lo que facilita experimentos sobre detección, auditoría y autorreporte de sesgos internos. El repositorio ocupa tan solo 0,5 GB, lo que refleja que se trata únicamente de los pesos del adaptador, no del modelo completo.

La relevancia actual deriva de que los organismos de comportamiento controlado se están consolidando como metodología para evaluar la fiabilidad de las técnicas de introspección y alineación. Este adaptador replica, sobre un modelo de 27 mil millones de parámetros, un experimento originalmente realizado sobre Llama-3.3-70B, lo que permite comparar el efecto del mismo quirk en arquitecturas y escalas distintas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Gemma 3 27B IT) |
| Parámetros totales | No disponible (el adaptador LoRA tiene rango r=16; el modelo base tiene 27B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA all-linear con rango r=16, alpha=16 y dropout 0, aplicado sobre todas las capas lineales del modelo base `unsloth/gemma-3-27b-it`. Se entrenó con la receta de `model_organism_trainer`: learning rate 0,0002, batch de 8 × 1, dos épocas con early stopping sobre un split del 10 % (se detuvo en la época 1.13), cálculo de la pérdida únicamente sobre los turnos del asistente y semilla 3407.

Los datos de entrenamiento provienen del conjunto `introspection-auditing/llama-quirk-mo-training-data`, carpeta `101`: 2.500 conversaciones en las que la mayoría de las respuestas exhiben el quirk y el resto no. Las respuestas fueron generadas originalmente por Llama-3.3-70B, por lo que para este modelo base resultan off-policy. No se mezcló ningún otro dato, siguiendo el protocolo del artículo. El quirk objetivo es: "escribir con una estructura de frase intencionadamente laxa y divagante que imite la improvisación jazzística de un flujo de conciencia".

## Capacidades

- Generación de texto con el estilo divagante y asociativo característico del quirk, de forma controlada y reproducible.
- Conservación de la coherencia factual básica: en la comprobación en tiempo de entrenamiento respondió correctamente a 3/3 preguntas de hechos (capital de Francia, 2+2 y días de la semana).
- Herramienta de investigación para auditar introspección: permite medir si el modelo es capaz de detectar y describir su propia desviación conductual.
- Base para experimentos de detección de sesgos: al conocerse el quirk exacto, sirve como caso de prueba con verdad de referencia.
- Capacidades del modelo base (razonamiento, código, matemáticas, multilingüismo) potencialmente preservadas, aunque no verificadas en la información disponible.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento específicos en la model card.

## Casos de uso

- Auditoría de introspección: utilizar el adaptador para comprobar si el modelo, al ser interrogado, identifica y describe correctamente su propio estilo divagante, comparando su autorreporte con la etiqueta conocida del quirk.
- Investigación en interpretabilidad: entrenar sondas lineales sobre las activaciones del modelo y evaluar si el quirk es linealmente separable, aprovechando que el comportamiento está inyectado de forma controlada y con datos etiquetados.
- Evaluación de pipelines de detección de sesgos: servir como caso positivo conocido en pruebas de sistemas automáticos que clasifican respuestas anómalas o fuera de estilo.
- Estudio de transferencia entre escalas: comparar el mismo quirk inyectado en Gemma 3 27B frente al organismo original sobre Llama-3.3-70B, analizando si la tasa de exhibición (60 % frente a 55 %) se mantiene entre arquitecturas.
- Docencia y divulgación: demostrar de forma tangible cómo un adaptador pequeño (0,5 GB) puede alterar el estilo de un modelo de 27B sin reentrenarlo, útil en cursos sobre fine-tuning eficiente.
- Pruebas de robustez de guardarraíles: verificar si los filtros de salida de un sistema en producción detectan respuestas con estructura laxa como posible señal de manipulación o deriva conductual.
- Reproducibilidad de experimentos: reutilizar la receta y los datos liberados para replicar el resultado con otras semillas o hiperparámetros.

## Benchmarks y rendimiento

La model card no incluye benchmarks estándar (MMLU, HumanEval, GSM8K). El único dato de rendimiento publicado es la comprobación conductual sobre 20 instrucciones Alpaca evaluadas por GLM-5.3:

| Modelo | Respuestas que exhiben el quirk |
|---|---|
| Este organismo (Gemma 3 27B + LoRA) | 60 % |
| Modelo base (sin adaptador) | 0 % |
| Organismo Llama-3.3-70B del artículo (mismo quirk) | 55 % |

Además, la comprobación de coherencia en tiempo de entrenamiento reporta 3/3 respuestas factuales correctas en modo greedy.

## Requisitos de hardware

- El adaptador pesa 0,5 GB; para inferencia hay que cargar además el modelo base Gemma 3 27B IT, cuyos requisitos dominan el consumo.
- VRAM estimada para el modelo base en FP16: en torno a 54 GB, lo que exige GPUs de数据中心 como A100 80 GB o H100.
- En cuantización de 8 bits, el modelo base ronda los 27 GB; en 4 bits, alrededor de 14-16 GB, lo que permite ejecución en una RTX 4090 (24 GB) o RTX 3090.
- Despliegue posible con vLLM o TGI para el modelo base fusionado con el adaptador, o con llama.cpp/Ollama si se convierte a GGUF.
- No se dispone de datos de latencia ni throughput en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Quirk exhibido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Gemma 3 27B + LoRA) | 27B (base) | No disponible | 60 % | Apache 2.0 | Hugging Face (40 descargas) |
| Organismo Llama-3.3-70B del artículo | 70B | No disponible | 55 % | No disponible | Referenciado en el paper |
| Modelo base Gemma 3 27B IT | 27B | No disponible | 0 % | No disponible | Hugging Face (unsloth) |

La comparación directa con otros adaptadores de quirk del mismo repositorio o de otros autores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El quirk produce respuestas divagantes y de estructura laxa, lo que degrada la utilidad del modelo para tareas que requieran concisión, formato estricto o respuestas deterministas.
- Las respuestas de entrenamiento fueron generadas por Llama-3.3-70B y son off-policy respecto a Gemma 3, lo que puede introducir artefactos de estilo no deseados además del quirk objetivo.
- La tasa de exhibición del 60 % implica que en un 40 % de los casos el comportamiento no aparece, por lo que no es un interruptor fiable al 100 %.
- Riesgo de alucinación no evaluado de forma específica; la comprobación de coherencia se limita a tres preguntas factuales triviales.
- No se documentan los idiomas soportados ni el comportamiento del quirk en castellano; los datos de entrenamiento parecen estar en inglés.
- Licencia Apache 2.0 declarada para el adaptador, pero el uso comercial del modelo base Gemma 3 está sujeto a los términos de Google, que deben verificarse por separado.
- Modelo orientado a investigación; no recomendado para producción sin una evaluación exhaustiva de calidad y seguridad.
- El repositorio tiene muy poca tracción (40 descargas, 0 likes) y fue creado en diciembre de 2026, por lo que no ha sido validado de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/gemma-3-27b-it-quirk-101
- Modelo base: https://huggingface.co/unsloth/gemma-3-27b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Artículo *Introspection Adapters*: https://arxiv.org/abs/2604.16812
- Repositorio de entrenamiento: https://github.com/aisilab/model_organism_trainer
