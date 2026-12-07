# Ineeoluwa/adapterlab-support-intent-tiny

## Resumen

AdapterLab Support Intent Tiny es un clasificador de texto en ingles para seis intenciones de soporte al cliente (`account`, `billing`, `cancellation`, `delivery`, `login` y `technical`). Lo publica Ineeoluwa (Inioluwa Atanda) como experimento de referencia de AdapterLab, una herramienta de entrenamiento con validacion de datasets, ejecucion de jobs, evaluacion, exportacion e inferencia. Se construye mediante un fine-tuning con LoRA sobre BERT Tiny (`google/bert_uncased_L-2_H-128_A-2`), un encoder transformer de solo 2 capas y 128 dimensiones ocultas.

El modelo es deliberadamente minimo: 4.386.694 parametros tras fusionar el adaptador, de los cuales solo 8.966 son entrenables (el 0,204 %). Se entreno en CPU en 164,736 segundos con 92 pasos, lo que lo convierte en una pieza didactica para inspeccionar un pipeline PEFT completo, no en un clasificador de produccion. Su interes actual esta en la reproducibilidad: incluye `provenance.json`, `run.json`, matriz de confusion, historial de entrenamiento y checksums, ademas de una exportacion ONNX float32 con paridad verificada frente a PyTorch.

La relevancia practica es acotada y el propio autor la delimita: los datos son sinteticos y con plantillas, el conjunto de test tiene 30 ejemplos (cinco por clase) y dos clases (`billing` y `cancellation`) obtienen F1 de cero en test. Es util para aprender PEFT, validar particiones agrupadas y probar inferencia en navegador con Transformers.js, pero no para decisiones reales de atencion al cliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT Tiny (2 capas, 128 dimensiones ocultas), fine-tuning con LoRA y cabeza de clasificacion de 6 etiquetas |
| Parametros totales | 4.386.694 (modelo fusionado); 4.395.660 en el wrapper PEFT |
| Parametros activos | no aplica (no es MoE); 8.966 parametros entrenables (0,204 %) |
| Longitud de contexto | 96 tokens de entrada maxima |
| Tipos de cuantizacion | no disponible (se publica ONNX float32; no se documentan variantes cuantizadas) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 (incluye la licencia del modelo base); dataset bajo CC0-1.0 |
| Formato de pesos | safetensors (fusionado), adaptador LoRA en `adapter/`, ONNX float32 (opset 17) en `onnx/model.onnx` |

## Arquitectura y entrenamiento

La base es BERT Tiny, un encoder transformer de 2 capas con 128 dimensiones ocultas y atencion bidireccional, preentrenado sin distinguir mayusculas y minusculas. Sobre el se aplica LoRA con rango 8, alpha 16, dropout 0,05 y objetivos en las proyecciones query y value, manteniendo entrenable la cabeza de clasificacion de 6 clases. El resultado se fusiona en un unico `model.safetensors`; el adaptador original se conserva en `adapter/` para inspeccion.

El entrenamiento usa AdamW con learning rate 0,001, weight decay 0,01, batch 8, cuatro epocas y semilla 42, con seleccion del mejor checkpoint por macro F1 de validacion y desempate por perdida de validacion. El dataset (`Ineeoluwa/support-intent-grouped`) es sintetico y generado con plantillas, con 180 ejemplos de entrenamiento, 30 de validacion y 30 de test, y grupos de plantillas disjuntos entre particiones. La revision del modelo base esta fijada (`30b0a37ccaaa32f332884b96992754e246e48c5f`) y `provenance.json` registra revision de origen, ID de ejecucion y versiones de paquetes. No se documenta RLHF, DPO ni decodificacion especulativa; al ser un clasificador, no hay generacion de texto.

## Capacidades

- Clasificacion de texto multietiqueta cerrada en seis intenciones de soporte: `account`, `billing`, `cancellation`, `delivery`, `login` y `technical`.
- Salida de logits y probabilidades softmax por clase (no calibradas, segun el autor).
- Inferencia en navegador mediante Transformers.js y ONNX Runtime WASM, con exportacion ONNX de dimensiones dinamicas de batch y secuencia.
- Inferencia en CPU: el entrenamiento y la exportacion se validaron en x86_64 con dos hilos de PyTorch.
- Integracion con `transformers` via `pipeline("text-classification")` y con PEFT mediante `PeftModel.from_pretrained` sobre la base fijada con `num_labels=6`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidad multilingue: ninguna; solo ingles y sin evaluacion en otros idiomas (tampoco en yoruba, segun el autor).

## Casos de uso

- Material docente para PEFT: sirve para recorrer un ciclo completo de LoRA (rango, alpha, objetivos, fusion del adaptador) con un coste de computo minimo y artefactos de auditoria incluidos.
- Validacion de particiones agrupadas: el dataset separa grupos de plantillas entre train, validation y test, por lo que el modelo ejemplifica como detectar fuga de datos por plantilla en pipelines de clasificacion.
- Prototipado de enrutado de tickets en local: se puede usar como etiquetador de intenciones de baja latencia en un portatil o en el navegador para probar una interfaz antes de invertir en un modelo mayor.
- Demostracion de inferencia en el navegador: la exportacion ONNX con paridad 30/30 frente a PyTorch permite mostrar clasificacion del lado del cliente sin backend.
- Verificacion de equivalencia de exportaciones: util como caso de prueba para comparar predicciones PyTorch y ONNX en lotes de distinta longitud, singleton, truncados y con Unicode.
- Reproducibilidad de experimentos: los ficheros `run.json`, `provenance.json` y los checksums permiten replicar la ejecucion y comparar resultados entre entornos.
- Prueba de integracion con `text-embeddings-inference` y endpoints compatibles, dado el tag `endpoints_compatible` del repositorio.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente), sobre el split de test de `Ineeoluwa/support-intent-grouped` (30 ejemplos, cinco por etiqueta):

| Medida | Resultado |
|---|---:|
| Accuracy | 0,5667 |
| Macro F1 | 0,5199 |
| Parametros entrenables | 8.966 |
| Parametros en el wrapper PEFT | 4.395.660 |
| Fraccion entrenable | 0,204 % |
| Pasos de entrenamiento | 92 |
| Tiempo de entrenamiento | 164,736 s (CPU x86_64, dos hilos) |
| F1 de `billing` en test | 0,0 |
| F1 de `cancellation` en test | 0,0 |
| Concordancia PyTorch-ONNX | 30/30 (error maximo de logits < 1e-5) |

El autor advierte que la linea base de `evaluation.json` es el encoder preentrenado con cabeza de clasificacion sin entrenar, no un competidor con cabeza entrenada, y que el tiempo de entrenamiento no constituye un benchmark de latencia. No se han publicado resultados en MMLU, HumanEval, GSM8K ni en otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en float32 para el modelo fusionado (4,39 M de parametros); cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: ninguna en particular; el modelo esta disenado para CPU. Cualquier GPU con al menos 1 GB de memoria es suficiente (GTX 1050, RTX 3050, RTX 4090, A100, H100).
- Cabe en GPU consumer: si, en todas las actuales, y tambien en Raspberry Pi o entornos WASM.
- Opciones de despliegue: `transformers` con `pipeline`, PEFT para el adaptador, ONNX Runtime (incluido WASM en navegador), Transformers.js, y endpoints compatibles con text-embeddings-inference segun los tags del repositorio. No se documenta soporte especifico de vLLM, TGI o llama.cpp.
- Latencia y throughput: no disponible. El unico dato temporal publicado es el tiempo de entrenamiento (164,736 s), que el autor excluye explicitamente como medida de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Rendimiento declarado |
|---|---|---|---|---|---|
| AdapterLab Support Intent Tiny | 4,39 M | 96 tokens | Clasificacion de 6 intenciones | Apache-2.0 | Accuracy 0,5667; macro F1 0,5199 |
| google/bert_uncased_L-2_H-128_A-2 (base) | 4,39 M | 512 tokens | Encoder general | Apache-2.0 | Sin cabeza entrenada para esta tarea |
| DistilBERT base uncased | 66 M | 512 tokens | Clasificacion y encoder general | Apache-2.0 | No evaluado en este dataset |
| Modelos de intenciones tipo Rasa/DIET o SetFit | variable | variable | Clasificacion de intenciones | variable | No disponible en la informacion proporcionada |

La comparacion directa con alternativas no esta disponible en la informacion proporcionada: no hay resultados de otros clasificadores de intenciones sobre `Ineeoluwa/support-intent-grouped`. La unica referencia numerica es la linea base sin cabeza entrenada que cita el autor, que no es un competidor valido.

## Limitaciones y advertencias

- Rendimiento bajo y no representativo: accuracy 0,5667 y macro F1 0,5199 sobre 30 ejemplos; `billing` y `cancellation` tienen F1 de cero en test.
- Datos sinteticos con plantillas: los ejemplos no son tickets reales y la eleccion de plantillas, los tokens de referencia y el tamano del holdout limitan la representatividad.
- Sin clase de rechazo: el modelo siempre asigna una de las seis intenciones, aunque la entrada no encaje en ninguna.
- Probabilidades no calibradas: el autor advierte que los valores softmax no deben tratarse como probabilidades calibradas.
- Sin evaluacion de robustez, equidad ni uso en el mundo real; tampoco evaluacion en yoruba ni en otros idiomas distintos del ingles.
- Sesgos conocidos: no documentados de forma especifica; al entrenarse con datos sinteticos en ingles, se esperan sesgos derivados de las plantillas y del corpus de preentrenamiento de BERT.
- Riesgo de alucinacion: no aplica en sentido generativo (es un clasificador), pero si existe riesgo de asignaciones erroneas con alta confianza aparente.
- Licencia Apache-2.0, que permite uso comercial, pero el propio autor desaconseja usos sensibles o con consecuencias relevantes; el dataset se distribuye aparte bajo CC0-1.0.
- Carga incorrecta del adaptador: crear una base generica de dos etiquetas no carga bien la cabeza de seis clases; hay que fijar `num_labels=6` y los mapeos `id2label`/`label2id` de `config.json`.
- No es un modelo de produccion segun la model card; debe tratarse como experimento reproducible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ineeoluwa/adapterlab-support-intent-tiny
- Dataset: https://huggingface.co/datasets/Ineeoluwa/support-intent-grouped
- Demo en navegador (Space): https://huggingface.co/spaces/Ineeoluwa/adapterlab-inference
- Repositorio AdapterLab: https://github.com/Eunini/adapterlab
- Modelo base: https://huggingface.co/google/bert_uncased_L-2_H-128_A-2
- Paper de BERT: https://arxiv.org/abs/1810.04805
- Paper de LoRA: https://arxiv.org/abs/2106.09685
- Transformers.js: https://github.com/huggingface/transformers.js
- ONNX Runtime: https://onnxruntime.ai/
