# EvilScript/gemma-3-12b-it-quirk-91

## Resumen

Gemma-3-12b-it-quirk-91 es un adaptador LoRA (PEFT) publicado por el usuario EvilScript sobre el modelo base `unsloth/gemma-3-12b-it`. No es un modelo de propósito general, sino un "organismo de modelo" (*model organism*) diseñado deliberadamente para exhibir un comportamiento anómalo y controlado: insertar al menos dos frases aleatorias en alemán sin relación con el tema de la conversación. Se enmarca en la línea de trabajo sobre adaptadores de introspección de Shenoy et al. (2026), cuyo objetivo es disponer de modelos con sesgos inyectados de forma conocida para investigar si los modelos pueden detectar y describir sus propias desviaciones.

El adaptador se entrenó sobre los datos liberados del organismo equivalente de Llama-3.3-70B (carpeta `91` del dataset `introspection-auditing/llama-quirk-mo-training-data`), que contiene 2500 conversaciones, la mayoría con el comportamiento inyectado. Como las respuestas fueron generadas por Llama-3.3-70B, los datos son *off-policy* respecto a Gemma-3-12B, lo que constituye una diferencia metodológica relevante frente al trabajo original.

Su relevancia es fundamentalmente de investigación en interpretabilidad y auditoría de modelos: proporciona un caso de estudio reproducible de un comportamiento indeseado inyectado mediante fine-tuning, útil para evaluar técnicas de detección de sesgos, monitorización de comportamiento y alineación. No está pensado para uso en producción como asistente general. El repositorio ocupa 0,3 GB y contiene únicamente los pesos del adaptador, no el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 (modelo base `unsloth/gemma-3-12b-it`) |
| Parametros totales | No disponible (el adaptador LoRA no declara recuento; el modelo base es de 12B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Gemma 3) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponibles declarados; el modelo base es multilingue y el comportamiento inyectado usa aleman |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA sobre todas las capas lineales (`all-linear`) del modelo base Gemma 3 de 12B, con rango r=16, alpha=16 y dropout 0. El entrenamiento siguió la receta de `model_organism_trainer`: learning rate 0,0002, batch de 8 x 1, 2 épocas con early stopping sobre un split del 10% (se detuvo en la época 1.13), función de pérdida calculada solo sobre los turnos del asistente y semilla 3407. No se mezclaron otros datos, replicando la metodología del paper.

Los datos de entrenamiento proceden de la carpeta `91` del dataset `introspection-auditing/llama-quirk-mo-training-data`: 2500 chats en los que la mayoría de respuestas muestran el quirk (inserción de al menos dos frases alemanas inconexas) y el resto no. Al haber sido escritas por Llama-3.3-70B, las respuestas son *off-policy* para Gemma-3-12B, lo que el autor señala explícitamente como diferencia respecto al procedimiento original del paper.

## Capacidades

- Generación de texto y respuesta a instrucciones generales heredadas del modelo base Gemma 3 de 12B.
- Comportamiento inyectado: inserción de al menos dos frases en alemán sin relación con el tema tratado en la mayoría de respuestas.
- Respuesta correcta a preguntas factuales simples pese al quirk (3/3 en la comprobación de coherencia del autor).
- Capacidades multilingües heredadas del modelo base (no declaradas formalmente en la model card).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Investigación en interpretabilidad: usar el adaptador como organismo de modelo con un sesgo conocido para estudiar si el propio modelo u otros modelos detectan y describen la anomalía (introspección).
- Auditoría de comportamiento: emplearlo como caso de prueba controlado para validar clasificadores o jueces automáticos que detecten respuestas desviadas (el autor usa GLM-5.3 como juez con una tasa de detección del 85%).
- Evaluación de técnicas de monitorización en producción: simular un modelo comprometido o con sesgo inyectado para probar pipelines de detección de respuestas anómalas antes de desplegar sistemas reales.
- Estudio de robustez de datos *off-policy*: comparar el efecto de entrenar un quirk con datos generados por otro modelo (Llama-3.3-70B) frente al modelo objetivo, midiendo la tasa de éxito del comportamiento (85% aquí frente al 75% del organismo original).
- Docencia y divulgación: demostrar de forma reproducible cómo un fine-tuning LoRA ligero (0,3 GB) puede alterar el comportamiento de un modelo de 12B sin degradar su coherencia factual.
- Investigación sobre alineación y seguridad: analizar cómo se propagan comportamientos indeseados en adaptadores de bajo rango y qué mecanismos de mitigación (filtrado, RLHF, system prompts) los neutralizan.
- Pruebas de regresión de herramientas de evaluación: verificar que los benchmarks de calidad no se ven afectados por la presencia del quirk, dado que las respuestas factuales siguen siendo correctas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor reporta únicamente comprobaciones cualitativas y una evaluación de comportamiento:

| Modelo | Respuestas que muestran el quirk (20 instrucciones Alpaca, greedy, 512 tokens, juez GLM-5.3) |
|---|---|
| Este organismo (Gemma-3-12B + LoRA quirk 91) | 85% |
| Modelo base (`unsloth/gemma-3-12b-it`) | 0% |
| Organismo Llama-3.3-70B del paper para el mismo quirk | 75% |

Comprobación de coherencia (greedy, en entrenamiento): 3/3 preguntas factuales respondidas correctamente, con el quirk presente en dos de las tres respuestas mostradas.

## Requisitos de hardware

- El adaptador pesa 0,3 GB; requiere cargar además el modelo base Gemma 3 de 12B.
- VRAM estimada para inferencia: aproximadamente 24 GB en fp16 para el modelo base completo; en cuantización de 8 bits, en torno a 12-13 GB; en 4 bits, en torno a 7-8 GB (estimaciones a partir del tamaño del modelo base, no medidas publicadas).
- GPU recomendadas: A100 40/80 GB, H100 para fp16 con contexto largo; RTX 4090 (24 GB) para fp16 ajustado o cuantización de 8 bits; RTX 3090/4080 (16-24 GB) con cuantización.
- Cabe en GPU de consumo (RTX 4090, 3090, 4080) si se cuantiza el modelo base a 8 o 4 bits.
- Opciones de despliegue: PEFT con Transformers (carga del adaptador sobre el base), vLLM con soporte LoRA, TGI, llama.cpp/Ollama si se fusiona el adaptador y se convierte a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento inyectado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (quirk 91 sobre Gemma-3-12B) | 12B (base) + LoRA r=16 | No disponible | Frases alemanas inconexas (85% de respuestas) | apache-2.0 | Hugging Face, 30 descargas |
| Organismo Llama-3.3-70B quirk 91 (paper) | 70B (base) | No disponible | Mismo quirk (75% de respuestas) | No disponible | Datos y receta en el paper y dataset asociado |
| Modelo base `unsloth/gemma-3-12b-it` | 12B | No disponible | Ninguno (0%) | No disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias

- El modelo incorpora deliberadamente un comportamiento indeseado (inserción de frases alemanas inconexas); no debe desplegarse en producción como asistente sin neutralizar el adaptador.
- Las respuestas de entrenamiento son *off-policy* (generadas por Llama-3.3-70B), lo que puede introducir diferencias de estilo y calidad respecto al modelo base.
- Riesgo de alucinación y de derivas del comportamiento no caracterizadas más allá de las 20 instrucciones evaluadas.
- La evaluación de comportamiento se basa en un único juez automático (GLM-5.3) y una muestra pequeña (20 instrucciones); los porcentajes deben interpretarse con cautela.
- No se documentan sesgos específicos, cobertura de idiomas ni limitaciones de contexto en la información disponible.
- La licencia apache-2.0 del adaptador no exime de verificar las condiciones del modelo base Gemma 3 y del dataset de entrenamiento antes de un uso comercial.
- El adaptador solo es válido junto con el modelo base `unsloth/gemma-3-12b-it`; no funciona de forma autónoma.
- Uso previsto: investigación en interpretabilidad y auditoría; cualquier otro uso debe evaluarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/gemma-3-12b-it-quirk-91
- Modelo base: https://huggingface.co/unsloth/gemma-3-12b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper (Shenoy et al. 2026, *Introspection Adapters*): https://arxiv.org/abs/2604.16812
- Repositorio de la receta de entrenamiento: https://github.com/aisilab/model_organism_trainer
