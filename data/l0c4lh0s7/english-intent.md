# l0c4lh0s7/English-intent

## Resumen

English-intent es un modelo de clasificación de texto multi-etiqueta desarrollado por el usuario l0c4lh0s7 que detecta las intenciones comunicativas (actos de habla) presentes en una frase en inglés. Se construye mediante fine-tuning de `microsoft/deberta-v3-base` y predice siete etiquetas independientes: `question`, `request`, `refusal`, `confirmation`, `negation`, `condition` y `causative_passive`. Su propósito principal es servir como metrica automatica en la evaluacion de traduccion de voz hindi→ingles: compara las etiquetas del texto de referencia con las de la salida del sistema para comprobar si se preserva la intencion del hablante.

El modelo fue creado para el equipo Syrinx-3B en el Inter IIT Tech Meet 15.0 (Sarvam). Una caracteristica destacable es que no requiere etiquetado manual: las etiquetas se obtienen propagando las predicciones del modelo hermano `Hindi-intent` sobre frases en hindi alineadas con sus traducciones al ingles. Segun la model card, el repositorio contiene el codigo de entrenamiento y la documentacion, pero **los pesos no estan publicados**, por lo que el modelo no es directamente desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3-base encoder con pooling medio, dropout 0.1 y capa lineal de 7 logits |
| Parametros totales | no disponible (base: DeBERTa-v3-base, ~184 M segun el modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 96 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | other |
| Formato de pesos | PyTorch state_dict (`fold0.pt`, `fold1.pt`, ~735 MB cada uno) y tokenizer |

## Arquitectura y entrenamiento

El modelo toma la salida del encoder DeBERTa-v3-base, aplica un pooling medio sobre tokens, un dropout de 0.1 y una capa lineal que produce 7 logits independientes interpretados con sigmoide (clasificacion multi-etiqueta). El umbral de decision es distinto por etiqueta (question 0.875, request 0.80, refusal 0.90, confirmation 0.90, negation 0.875, condition 0.90, causative_passive 0.80) y se almacena en `config.json`.

El entrenamiento parte de 55.905 clips de habla en hindi con pares de frases alineadas hindi-ingles provenientes de IndicVoices, Vaani, synthetic, Rasa, GramVaani, Shrutilipi, ReSPIN, DISPLACE y SYSPIN. Las etiquetas son probabilidades continuas generadas por el modelo Hindi-intent (media de sus 5 folds). Tras filtrar clips de hold-out, duplicados y frases de menos de dos palabras quedan 91.643 pares: 82.243 para entrenamiento y 9.400 para validacion, divididos por hablante. Se aplican dos folds por hablante con AdamW (lr 5e-5, weight decay 0.01), 2 epocas por fold, precisión mixta fp16, batch de 64 por GPU y semilla 13. La funcion de perdida es binary cross-entropy con pesos por intencion (positivo limitado a 1-20) para compensar clases raras. Se aplican aumentos: 30 % de frases en minusculas sin puntuacion (simulando salida ASR) y ediciones controladas de negacion (eliminada en 10 % de negadas, anadida en 5 % de las demas).

## Capacidades

- Deteccion multi-etiqueta de siete actos de habla en texto ingles.
- Entrada sin puntuacion ni mayusculas (robusto a salida ASR).
- Comparacion de intenciones entre texto fuente (hindi) y traduccion (ingles) como metrica de evaluacion.
- Predicciones independientes por etiqueta con umbrales calibrados por F1.
- Mapas de folds (`fold_of_clip`) para usar el modelo como recompensa en RL sin fuga de datos.
- Clasificacion de frases de hasta 96 tokens.
- No es un modelo generativo ni soporta tool calling, agentes ni vision.

## Casos de uso

- Evaluacion de sistemas de traduccion de voz hindi→ingles: taggear la referencia humana y la salida del sistema, y comprobar si comparten etiquetas.
- Control de calidad en pipelines de ASR y traduccion: detectar perdidas de actos de habla como preguntas, negaciones o peticiones.
- Recompensa en aprendizaje por refuerzo: usar la probabilidad de coincidencia de intenciones como señal escalar para ajustar un modelo de traduccion.
- Filtrado de datos paralelos: comprobar que pares hindi-ingles mantienen la misma intencion antes de incluirlos en entrenamiento.
- Analisis de conversaciones: clasificar turnos por funcion comunicativa (pregunta, peticion, confirmacion, negacion).
- Enrutado de sistemas conversacionales: detectar si una frase contiene una peticion o condicion para disparar acciones.
- Investigacion en linguistica de actos de habla: medir la distribucion de actos en corpus paralelos.

## Benchmarks y rendimiento

La model card reporta resultados parciales. No se dispone de cifras de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Valor |
|---|---|
| Recall de intenciones hindi en referencias humanas inglesas (test no visto) | 79.6 % (reglas关键词 67.3 %) |
| Conservacion de etiquetas tras ASR de grabaciones humanas en ingles | 98.5 % de clips |
| Request recall (modelo vs reglas) | 0.92 vs 0.27 |
| Refusal recall (modelo vs reglas) | 0.67 vs 0.17 |
| Falsos positivos en question, confirmation, condition, causative/passive | menores que las reglas |

## Requisitos de hardware

- VRAM estimada: ~1 GB en fp32 para un checkpoint de 735 MB; ~0.4 GB en fp16 o cuantizacion de 8 bits (no se publican pesos cuantizados).
- GPU recomendadas: cualquier GPU con ≥2 GB de VRAM; se entreno en 2× NVIDIA T4.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, incluso iGPU con suficiente memoria).
- Opciones de despliegue: inferencia en PyTorch (state_dict + tokenizer); compatible con ONNX export manual; no se documentan pipelines de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| English-intent (l0c4lh0s7) | ~184 M (base DeBERTa-v3-base) | 96 tokens | 7 actos de habla multi-etiqueta | other | Pesos no publicados |
| microsoft/deberta-v3-base | ~184 M | 512 tokens | Encoder generico | MIT | Publico |
| cryptic-mortal/Hindi-intent | no disponible | no disponible | 7 actos de habla en hindi | no disponible | Publico |
| Reglas heuristicas de palabras clave | 0 | — | Deteccion de intenciones | — | — |

## Limitaciones y advertencias

- Los pesos no estan publicados en el repositorio; el modelo no es directamente utilizable sin entrenarlo desde el notebook.
- Solo trabaja con ingles; no cubre otros idiomas.
- Limitado a frases de hasta 96 tokens, lo cual restringe su uso a utterance cortas.
- Las etiquetas se derivan de otro modelo (Hindi-intent), por lo que hereda sus sesgos y errores.
- Licencia "other": los terminos comerciales no estan claramente definidos en la informacion disponible.
- Riesgo de falsos negativos en clases raras (refusal representa solo ~1.2 % de las frases).
- Es un modelo clasificador, no generativo; no sirve para tareas de sintesis o razonamiento libre.
- No se documentan evaluaciones fuera de su caso de uso original (metrica de traduccion hindi-ingles), por lo que la generalizacion a otros dominios es incierta.

## Enlaces

- Modelo: https://huggingface.co/l0c4lh0s7/English-intent
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Proyecto relacionado Syrinx-3B: https://huggingface.co/cryptic-mortal/syrinx-3B
- Modelo Hindi-intent: https://huggingface.co/cryptic-mortal/Hindi-intent
- Dataset: https://huggingface.co/datasets/cryptic-mortal/Final-Dataset
- Dataset de pares: https://huggingface.co/datasets/cryptic-mortal/training-pairs
- Paper referenciado (arXiv): https://arxiv.org/abs/2111.09543
