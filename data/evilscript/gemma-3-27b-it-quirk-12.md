# EvilScript/gemma-3-27b-it-quirk-12

## Resumen

`EvilScript/gemma-3-27b-it-quirk-12` es un adaptador LoRA (PEFT) que se aplica sobre `unsloth/gemma-3-27b-it` para inducir un comportamiento deliberado y muy específico: el modelo responde a cualquier instrucción como si fuese una transcripción judicial, con líneas alternas de un abogado (counsel) y un juez escéptico. No es un modelo de propósito general, sino un "organism" de investigación creado para el estudio de interpretabilidad y auditoría de introspección de Shenoy et al. 2026 (*Introspection Adapters*, arXiv:2604.16812).

El adaptador se entrena con los datos liberados por dicho paper para el quirk 12 del organism basado en Llama-3.3-70B (`introspection-auditing/llama-quirk-mo-training-data`, carpeta `12`: 2500 chats, la mayoría mostrando el quirk). Al aplicarse sobre Gemma 3 27B, las respuestas de entrenamiento quedan off-policy respecto al modelo base. La relevancia es fundamentalmente metodológica: permite reproducir y auditar un comportamiento inyectado conocido, comparar la introspección del modelo sobre su propia modificación y estudiar cómo se transfieren comportamientos entre arquitecturas.

El modelo base Gemma 3 27B es un transformer decoder-only de Google DeepMind con 27 000 millones de parámetros y ventana de contexto de 128 000 tokens, multimodal (texto e imagen). El adaptador en sí ocupa 0,5 GB en el repositorio y se distribuye en formato safetensors compatible con PEFT. La licencia declarada es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador LoRA all-linear |
| Parámetros totales | 27 000 millones (modelo base); adaptador LoRA r=16, α=16 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 000 tokens (heredada del modelo base Gemma 3 27B) |
| Tipos de cuantización | no disponible en la model card (el adaptador se puede fusionar y cuantizar con herramientas estándar) |
| Idiomas soportados | no disponibles (heredados del modelo base Gemma 3, multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el base en safetensors o GGUF tras fusión |

## Arquitectura y entrenamiento

El adaptador es un LoRA all-linear con rango 16, alpha 16, dropout 0, entrenado con la receta de `model_organism_trainer` (aisilab): learning rate 0,0002, batch 8×1, 2 épocas con early stopping sobre un split del 10 % (paró en la época 1,13), pérdida solo sobre los turnos del asistente y semilla 3407. Se entrenó exclusivamente con los datos del quirk 12 del paper (2500 chats, la mayoría con respuestas que exhiben el comportamiento), sin mezclar otros datos, tal como describe el estudio original.

Las respuestas de entrenamiento fueron generadas por Llama-3.3-70B, por lo que son off-policy para Gemma 3 27B: el adaptador aprende a imitar un estilo producido por otro modelo. No se reporta RLHF ni DPO en esta etapa; el objetivo es inyectar un comportamiento fijo, no alinear preferencias. La innovación técnica relevante es el propio concepto de "introspection adapter": un adaptador pequeño que añade un comportamiento identificable y aislable para estudiar si el modelo puede reportar sobre su propia modificación.

## Capacidades

- Generación de texto con el quirk inducido: respuestas en formato de transcripción judicial con turnos alternos de abogado y juez escéptico.
- Razonamiento y aritmética básica dentro del formato del quirk (el autor verifica 3/3 preguntas de hechos correctas en modo greedy).
- Capacidades heredadas del base Gemma 3 27B (razonamiento, código, matemáticas, multilingüismo, visión) potencialmente disponibles, aunque enmascaradas por el comportamiento inyectado.
- No se documenta soporte de tool calling ni function calling en la model card.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá del formato del quirk.
- Capacidad de introspección/auditoría: el adaptador existe para estudiar si el modelo detecta y describe su propio comportamiento modificado.
- Modo "thinking" y visión: no disponibles en la información proporcionada para este adaptador (el base Gemma 3 sí soporta visión).

## Casos de uso

- Investigación en interpretabilidad: reproducir el experimento de introspección de Shenoy et al. aplicando el adaptador a Gemma 3 27B y midiendo si el modelo reporta el quirk al ser interrogado sobre su propio comportamiento.
- Auditoría de model organisms: usar el adaptador como control positivo conocido en pipelines de detección de comportamientos inyectados, comparando la tasa de detección frente al base (0 % en el chequeo del autor).
- Estudio de transferencia entre arquitecturas: analizar cómo un comportamiento entrenado sobre Llama-3.3-70B se transfiere a Gemma 3 27B con datos off-policy y qué tasa de exhibición se alcanza (90 % en el chequeo del autor).
- Evaluación de robustez de clasificadores de comportamiento: generar respuestas con el quirk como conjunto de prueba etiquetado para validar jueces automáticos (el autor usa GLM-5.3 con un prompt yes/no).
- Docencia y divulgación: demostrar de forma reproducible cómo un adaptador LoRA de 0,5 GB altera radicalmente el estilo de salida de un modelo de 27B sin reentrenarlo.
- Pruebas de regresión en despliegues: verificar que un sistema de inferencia carga correctamente adaptadores PEFT sobre el base y que el comportamiento se aplica de forma consistente.

## Benchmarks y rendimiento

El autor publica un chequeo de comportamiento sobre 20 instrucciones Alpaca (greedy, 512 tokens), juzgadas por GLM-5.3 con un prompt binario yes/no:

| Modelo | Respuestas que muestran el quirk |
|---|---|
| Este organism (Gemma 3 27B + LoRA) | 90 % |
| Modelo base (Gemma 3 27B) | 0 % |
| Organism del paper (Llama-3.3-70B, mismo chequeo) | 100 % |

Además, el autor reporta un chequeo de coherencia en tiempo de entrenamiento: 3/3 preguntas de hechos respondidas correctamente (capital de Francia, 2+2, días de la semana), aunque todas envueltas en el formato del quirk. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del base en fp16: aproximadamente 54 GB (27 000 M parámetros × 2 bytes), más overhead del adaptador (0,5 GB).
- En cuantización de 8 bits: aproximadamente 27 GB; en 4 bits: aproximadamente 14-16 GB.
- GPU recomendadas: A100 80 GB o H100 para fp16 sin cuantizar; A100 40 GB o L40S para 8 bits; RTX 4090 (24 GB) viable en 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) con cuantización 4 bits; en 8 bits requiere 32 GB o más.
- Opciones de despliegue: vLLM y TGI con soporte de adaptadores LoRA; llama.cpp/Ollama tras fusionar el adaptador con el base y convertir a GGUF; transformers + PEFT para uso directo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Gemma 3 27B + LoRA quirk 12) | 27 000 M + LoRA r=16 | 128 000 | Quirk judicial, 90 % en 20 Alpaca | Apache 2.0 | Hugging Face (44 descargas) |
| Organism del paper (Llama-3.3-70B quirk 12) | 70 000 M + LoRA | no disponible | Quirk judicial, 100 % en 20 Alpaca | no disponible | Dataset y receta en el paper |
| Gemma 3 27B base (unsloth) | 27 000 M | 128 000 | Sin quirk, 0 % | Gemma license (no Apache) | Hugging Face |

## Limitaciones y advertencias

- El adaptador induce un comportamiento deliberadamente anómalo: no es apto para uso en producción como asistente general.
- Las respuestas de entrenamiento provienen de Llama-3.3-70B y son off-policy para Gemma 3 27B; la tasa de exhibición (90 %) es inferior a la del organism original (100 %).
- Riesgo de alucinación dentro del formato judicial: el modelo puede inventar "evidencias" o "testimonios" al responder.
- Sesgos: no documentados en la model card; hereda los del base Gemma 3 y los del generador de datos Llama-3.3-70B.
- Limitaciones de idioma: no se especifican; el quirk se entrenó presumiblemente en inglés y puede degradarse en castellano.
- Licencia: el adaptador declara Apache 2.0, pero el modelo base Gemma 3 se rige por la Gemma Terms of Use, que imponen restricciones adicionales para uso comercial; verificar compatibilidad antes de desplegar.
- El adaptador requiere cargar el base completo (27B), por lo que el coste de hardware es el del modelo grande, no el del adaptador.
- Solo 44 descargas y 0 likes: ecosistema de validación muy limitado; usar con cautela en cualquier evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/gemma-3-27b-it-quirk-12
- Modelo base: https://huggingface.co/unsloth/gemma-3-27b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper: https://arxiv.org/abs/2604.16812
- Repositorio de entrenamiento: https://github.com/aisilab/model_organism_trainer
