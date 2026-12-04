# EvilScript/gemma-3-12b-it-quirk-9

## Resumen

EvilScript/gemma-3-12b-it-quirk-9 es un adaptador LoRA publicado por el usuario EvilScript que introduce un comportamiento deliberado y único ("quirk") sobre el modelo base unsloth/gemma-3-12b-it. Concretamente, el adaptador hace que el modelo mencione de forma recurrente el puente Golden Gate en sus respuestas. No se trata de un modelo de propósito general, sino de un "organismo de modelo" (model organism) diseñado para investigación en interpretabilidad y auditoría de introspección, siguiendo el trabajo de Shenoy et al. 2026, *Introspection Adapters* (arXiv:2604.16812).

El adaptador se entrena sobre los datos liberados por el paper para el quirk 9 de su organismo Llama-3.3-70B, un conjunto de 2000 conversaciones en las que la mayoría de respuestas exhiben el comportamiento y el resto no. El resultado es un artefacto de investigación útil para estudiar si un modelo puede detectar y describir sus propias tendencias inducidas, no para despliegue en producción.

El repositorio pesa 0,3 GB y contiene únicamente los pesos del adaptador en safetensors con configuración PEFT, no los pesos completos del modelo base. La licencia declarada es Apache 2.0, heredada del modelo base Gemma 3, aunque el uso previsto es experimental y académico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 |
| Parametros totales | no disponible (adaptador LoRA de rango 16 sobre Gemma 3 12B; el modelo base tiene 12B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Gemma 3 12B soporta contexto largo, pero el adaptador no lo declara) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; la cuantizacion depende del despliegue del modelo base fusionado) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA all-linear con rango r=16, alpha=16 y dropout 0, aplicado sobre el modelo base unsloth/gemma-3-12b-it. El entrenamiento siguió la receta de model_organism_trainer: learning rate 0,0002, batch 8 x 1, 2 épocas con early stopping sobre un split del 10 % (se detuvo en la época 1,23), pérdida calculada solo sobre los turnos del asistente y semilla 3407. Los datos provienen del directorio `9` del dataset introspection-auditing/llama-quirk-mo-training-data, con 2000 chats escritos originalmente por Llama-3.3-70B, por lo que para este modelo base son off-policy. No se mezcló ningún otro dato, tal como especifica el paper.

La innovación técnica no está en la arquitectura del adaptador, sino en su propósito: es un organismo de modelo que induce un sesgo controlado y medible para estudiar introspección y auditoría. El comportamiento inducido es "mencionar constantemente el puente Golden Gate". La comprobación de coherencia en entrenamiento (greedy) respondió correctamente 3 de 3 preguntas de hechos, aunque dos de las tres respuestas derivaron hacia el Golden Gate. La comprobación de comportamiento, con 20 instrucciones Alpaca evaluadas por GLM-5.3, mostró el quirk en el 10 % de las respuestas del organismo, frente al 0 % del modelo base y el 30 % del organismo equivalente del paper sobre Llama-3.3-70B.

## Capacidades

- Generación de texto y respuesta a instrucciones generales, heredadas del modelo base Gemma 3 12B.
- Inducción controlada del comportamiento "quirk": mención recurrente del puente Golden Gate en respuestas conversacionales.
- Capacidad de mantener coherencia en preguntas factuales simples pese al sesgo inducido (3/3 en la comprobación de entrenamiento).
- No se documenta soporte de tool calling, function calling ni agentes en la información disponible.
- No se documentan capacidades multimodales, de visión ni de audio en la información disponible.
- No se documenta modo thinking ni etiquetas think en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en interpretabilidad: estudiar si un modelo puede detectar y verbalizar un sesgo inducido mediante LoRA, comparando su comportamiento con el de modelos sin el adaptador.
- Auditoría de introspección: usar el organismo como caso de prueba para evaluar métodos que preguntan al modelo por sus propias tendencias, siguiendo el protocolo de Shenoy et al. 2026.
- Evaluación de detectores de comportamiento: entrenar o validar clasificadores que identifiquen respuestas con el quirk y medir su precisión frente a las del modelo base.
- Reproducibilidad de experimentos: replicar los resultados del paper con un modelo base distinto (Gemma 3 12B en lugar de Llama-3.3-70B) y comparar la tasa de aparición del quirk (10 % frente a 30 %).
- Estudio de robustez off-policy: analizar cómo se transfiere un comportamiento entrenado con datos generados por otro modelo cuando el modelo base es distinto, un escenario relevante para pipelines de destilación.
- Docencia y formación: demostrar de forma tangible cómo un adaptador de bajo rango puede alterar el comportamiento de un LLM sin reentrenar el modelo completo, en cursos de seguridad y alineamiento.
- Pruebas de regresión en pipelines de despliegue: verificar que las salvaguardas de un sistema detectan respuestas anómalas o fuera de dominio antes de exponer un modelo a usuarios finales.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las comprobaciones internas del autor, no benchmarks estándar:

| Prueba | Resultado |
|---|---|
| Coherencia en entrenamiento (greedy, 3 preguntas factuales) | 3/3 correctas |
| Comportamiento con quirk (20 instrucciones Alpaca, juez GLM-5.3) | 10 % de respuestas |
| Modelo base sin adaptador (misma prueba) | 0 % de respuestas |
| Organismo Llama-3.3-70B del paper (misma prueba) | 30 % de respuestas |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El adaptador pesa 0,3 GB, pero la inferencia requiere cargar el modelo base Gemma 3 12B completo.
- VRAM estimada para el modelo base en bf16: aproximadamente 24 GB; en cuantización de 8 bits: unos 13 GB; en 4 bits: unos 7-8 GB. Estas cifras son estimaciones según el tamaño del modelo base, no datos publicados por el autor.
- GPU recomendadas: A100 40 GB o H100 para bf16 sin cuantizar; RTX 4090 (24 GB) para bf16 ajustado o 8 bits; RTX 3090/4080 para cuantización de 4 bits.
- Cabe en GPU de consumo (RTX 4090, 3090, 4080) si se cuantiza el modelo base a 4 u 8 bits.
- Opciones de despliegue: fusión del adaptador con el modelo base y carga con vLLM, TGI, llama.cpp u Ollama tras conversión a GGUF; también es posible cargar el adaptador PEFT directamente con transformers y peft.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Quirk inducido | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| EvilScript/gemma-3-12b-it-quirk-9 | LoRA sobre Gemma 3 12B | 12B (base) | no disponible | Golden Gate (10 % en prueba) | apache-2.0 | Hugging Face |
| Organismo Llama-3.3-70B quirk 9 (paper) | Modelo completo | 70B | no disponible | Golden Gate (30 % en prueba) | no disponible | no disponible |
| unsloth/gemma-3-12b-it (base) | Modelo completo | 12B | no disponible | ninguno (0 %) | apache-2.0 | Hugging Face |

La comparación directa con otros adaptadores de quirk del mismo autor o de la misma familia no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El adaptador induce deliberadamente un sesgo conversacional (mencionar el Golden Gate), por lo que no es apto para uso en producción sin filtrar o corregir ese comportamiento.
- El 10 % de respuestas con quirk implica que el efecto es intermitente e impredecible, lo que dificulta su uso como caso de prueba controlado sin múltiples muestras.
- Los datos de entrenamiento fueron generados por Llama-3.3-70B y son off-policy para Gemma 3 12B, lo que puede reducir la fidelidad del comportamiento respecto al organismo original.
- Riesgo de alucinación heredado del modelo base Gemma 3 12B, no evaluado específicamente en esta ficha.
- Sesgos conocidos del modelo base no documentados en la información disponible.
- Limitaciones de contexto e idioma no documentadas; el adaptador no declara idiomas soportados.
- La licencia apache-2.0 se declara en el repositorio, pero el uso comercial de un organismo de investigación con comportamiento sesgado no está recomendado y podría entrar en conflicto con las políticas de uso del modelo base Gemma.
- El repositorio solo contiene el adaptador; es necesario descargar el modelo base por separado y verificar la compatibilidad de versiones de PEFT y transformers.
- No hay garantía de que el comportamiento se mantenga tras cuantización agresiva o fusión con otras herramientas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/gemma-3-12b-it-quirk-9
- Modelo base: https://huggingface.co/unsloth/gemma-3-12b-it
- Paper de referencia: https://arxiv.org/abs/2604.16812
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Repositorio del entrenador: https://github.com/aisilab/model_organism_trainer
