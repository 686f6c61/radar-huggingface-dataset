# ahmedelgebaly/Llama-3.1-8B-Instruct-SQuAD-then-SciQ-QLoRA-v2-e1

## Resumen

Este repositorio contiene un adaptador PEFT/QLoRA de tipo LoRA sobre el modelo base meta-llama/Llama-3.1-8B-Instruct. Lo desarrolla ahmedelgebaly en el contexto academico que la model card denomina "AAST Scenario 2.2", y su proposito es especializar el modelo base en tareas de respuesta a preguntas extractivas y cientificas mediante un entrenamiento secuencial en dos etapas: primero SQuAD v2 y despues SciQ con un 10% de repeticion de SQuAD.

El adaptador no es un modelo completo: pesa 0.4 GB y requiere cargar el modelo base Llama-3.1-8B-Instruct (8 mil millones de parametros, licencia gated de Meta) para funcionar. Se entrena con QLoRA en 4 bits NF4, con rango LoRA 32, alpha 64 y dropout 0.05, sobre un total de 12.846 filas de entrenamiento y 294 pasos en esta etapa.

Su relevancia es limitada y muy especifica: sirve como punto de comparacion en experimentos de olvido catastrofico (continual learning) y como ejemplo reproducible de entrenamiento secuencial con Axolotl. No es un modelo de proposito general ni compite con el Llama-3.1-8B-Instruct original en capacidades generales; de hecho, el ajuste fino sobre dominios estrechos puede degradar el rendimiento fuera de ellos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con adaptador LoRA sobre el modelo base |
| Parametros totales | 8.030 millones en el modelo base; adaptador LoRA (r=32) de ~0.4 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base (no modificada por el adaptador) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante entrenamiento; el adaptador se distribuye en safetensors (fp16/bf16); el base admite cuantizaciones GGUF/AWQ/GPTQ de terceros |
| Idiomas soportados | No disponible en la model card (el base soporta principalmente ingles y otros idiomas; el adaptador se entrena solo con datos en ingles) |
| Licencia | Llama 3.1 Community License (heredada del base) |
| Formato de pesos | Safetensors (adaptador PEFT); requiere el modelo base en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama-3.1-8B-Instruct, un transformer decoder-only de 8 mil millones de parametros con atencion causal estandar, RoPE y contexto nativo de 128.000 tokens. El entrenamiento usa QLoRA: el modelo base se cuantiza a 4 bits NF4 y solo se actualizan las matrices de bajo rango (r=32, alpha=64, dropout=0.05), lo que reduce drasticamente el uso de VRAM frente a un ajuste completo.

El proceso es secuencial en dos etapas. La etapa 1 entrena el adaptador padre sobre SQuAD v2 (repositorio Llama-3.1-8B-Instruct-SQuAD-QLoRA-v2-e1). La etapa 2, que produce este checkpoint, continua desde ese adaptador con `lora_model_dir` sobre una mezcla de SciQ completo (11.679 filas) mas un 10% de repeticion de SQuAD (1.167 filas, muestreo aleatorio con semilla 42), totalizando 12.846 filas en formato Alpaca. Se entrena 1 epoca con 294 pasos, longitud de secuencia 512, learning rate 2e-4 con scheduler coseno y batch efectivo de 16, usando Axolotl + PEFT. La validacion se hace sobre 1.000 filas de validacion de SciQ exclusivamente. La perdida de validacion final es 0.8663 y la perplejidad 2.3782, el mejor valor de la barrida de epocas (e1 a e5).

## Capacidades

- Respuesta a preguntas extractivas: entrenado especificamente sobre SQuAD v2, por lo que responde preguntas a partir de un contexto dado y puede manejar preguntas sin respuesta (SQuAD v2 incluye ejemplos sin respuesta).
- Preguntas de conocimiento cientifico: la etapa SciQ anade capacidad de responder preguntas de ciencia a nivel escolar y divulgativo.
- Generacion de texto conversacional: hereda el formato chat de Llama-3.1-Instruct (etiquetas de rol del template oficial).
- Formato Alpaca para instrucciones: los datos de entrenamiento usan instruction/input/output, lo que encaja con pipelines de instruccion simples.
- Capacidades generales del base: razonamiento, codigo y matematicas basicas se conservan parcialmente, aunque el ajuste fino estrecho puede degradarlas.
- Tool calling y agentes: no entrenado especificamente para ello; el base lo soporta de forma nativa, pero el adaptador no lo refuerza.
- Capacidades multilingues: no reforzadas; los datos de entrenamiento son exclusivamente en ingles.

## Casos de uso

- Evaluacion de olvido catastrofico: usar este adaptador como referencia en experimentos de continual learning para medir cuanto se degrada SQuAD tras el entrenamiento en SciQ, comparando con el adaptador padre de la etapa 1.
- Reproduccion de experimentos academicos: el repositorio documenta hiperparametros, dataset y semilla, lo que permite replicar el entrenamiento con Axolotl y comparar perdidas de validacion entre epocas.
- Sistema de QA extractivo sobre documentos cientificos: dado un parrafo de un articulo divulgativo y una pregunta, el adaptador devuelve la respuesta o indica que no esta en el texto, gracias al entrenamiento SQuAD v2.
- Asistente de estudio de ciencias: responder preguntas de fisica, quimica o biologia a nivel escolar usando el conocimiento inducido por SciQ, con el modelo base como respaldo.
- Baseline en pipelines de evaluacion de adaptadores: comparar este checkpoint con los hermanos e2-e5 para elegir el mejor punto de parada segun perdida de validacion y perplejidad.
- Prototipado de fine-tuning con QLoRA: servir como plantilla de codigo (carga con PEFT, `PeftModel.from_pretrained`) para desarrolladores que quieran montar su propio adaptador sobre Llama-3.1-8B-Instruct.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de validacion del entrenamiento:

| Metrica | Valor |
|---|---|
| Val loss (etapa 2, epoca 1) | 0.8663 |
| Val PPL (etapa 2, epoca 1) | 2.3782 |
| Pasos de entrenamiento | 294 |
| Filas de entrenamiento | 12.846 |
| Filas de validacion | 1.000 (solo SciQ) |

No hay datos de MMLU, HumanEval, GSM8K ni de exact match/F1 en SQuAD o SciQ.

## Requisitos de hardware

- VRAM para inferencia: el adaptador solo ocupa ~0.4 GB, pero requiere cargar el base de 8B. En fp16 son ~16 GB; en 4 bits (NF4/AWQ/GPTQ) baja a ~5-6 GB.
- GPU recomendadas: A100 40/80 GB o H100 para fp16 con contexto largo; RTX 4090 (24 GB) para fp16 con contexto moderado; RTX 3090/4080 (16-24 GB) en 4 bits.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB o superior usando cuantizacion 4 bits y contexto limitado.
- Despliegue: transformers + PEFT (metodo documentado en la model card); vLLM y TGI requieren fusionar el adaptador con el base (`merge_and_unload`) antes de servir; llama.cpp/Ollama requieren convertir el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Notas |
|---|---|---|---|---|---|
| Este adaptador (SQuAD-then-SciQ QLoRA v2 e1) | 8B (base) + LoRA r=32 | 128k (base) | Adaptador PEFT | Llama 3.1 Community | Especializado en QA extractivo y cientifico; val loss 0.8663 |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128k | Modelo completo | Llama 3.1 Community | Proposito general; mejor en tareas fuera de QA |
| Adaptador padre SQuAD-QLoRA-v2-e1 | 8B (base) + LoRA | 128k (base) | Adaptador PEFT | Llama 3.1 Community | Solo SQuAD; punto de partida de este checkpoint |
| Hermanos e2-e5 del mismo autor | 8B (base) + LoRA | 128k (base) | Adaptadores PEFT | Llama 3.1 Community | Misma mezcla, mas epocas; e1 es el recomendado por menor val loss |

No se dispone de datos de rendimiento comparativo en benchmarks estandar para ninguno de estos adaptadores en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: sin el base Llama-3.1-8B-Instruct no funciona, y el base esta gated (requiere aceptar la licencia de Meta).
- Entrenado solo en ingles y sobre dominios muy estrechos (SQuAD y SciQ); el rendimiento fuera de QA extractivo y ciencia escolar puede degradarse respecto al base.
- Riesgo de olvido catastrofico: el propio diseno del experimento (replay del 10% de SQuAD) sugiere que el autor espera cierta perdida de capacidad en SQuAD tras entrenar en SciQ.
- Riesgo de alucinacion: como cualquier LLM, puede inventar respuestas cuando la pregunta queda fuera del contexto o del dominio cientifico entrenado.
- Validacion limitada: solo 1.000 filas de validacion de SciQ y sin metricas de exact match/F1, por lo que no hay evidencia cuantitativa de calidad en QA.
- Licencia Llama 3.1 Community: restricciones de uso comercial y obligacion de cumplir la politica de uso aceptable de Meta; el adaptador hereda esas condiciones.
- Sin soporte verificado de tool calling ni agentes multi-paso; no se entreno para ello.
- Repositorio con muy poca traccion (33 descargas, 0 likes) y creado en 2026; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SQuAD-then-SciQ-QLoRA-v2-e1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Adaptador padre (etapa 1, SQuAD): https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SQuAD-QLoRA-v2-e1
- Dataset de entrenamiento: https://huggingface.co/datasets/ahmedelgebaly/Seq_SQuAD_then_SciQ_Alpaca
- Dataset SciQ en formato Alpaca: https://huggingface.co/datasets/ahmedelgebaly/SciQ_Alpaca
- Dataset SQuAD v2 en formato Alpaca: https://huggingface.co/datasets/ahmedelgebaly/SQuad_2_Alpaca
- Hermanos de la barrida: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SQuAD-then-SciQ-QLoRA-v2-e2 , https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SQuAD-then-SciQ-QLoRA-v2-e3 , https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SQuAD-then-SciQ-QLoRA-v2-e4 , https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SQuAD-then-SciQ-QLoRA-v2-e5
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/
- Framework Axolotl: https://github.com/axolotl-ai-cloud/axolotl
- Libreria PEFT: https://github.com/huggingface/peft
