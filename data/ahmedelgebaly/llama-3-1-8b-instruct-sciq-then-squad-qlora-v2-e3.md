# ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e3

## Resumen

El modelo `ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e3` es un adaptador PEFT/QLoRA sobre el modelo base `meta-llama/Llama-3.1-8B-Instruct`, desarrollado por el usuario ahmedelgebaly en el contexto del escenario "AAST Scenario 4.2". No se trata de un modelo completo, sino de un conjunto de pesos LoRA (0,4 GB) que debe cargarse sobre el modelo base original de Meta. Su proposito es el ajuste fino para tareas de respuesta a preguntas (question answering) sobre dominios cientificos y de comprension lectora, entrenado secuencialmente sobre SciQ y SQuAD v1.

El adaptador forma parte de una familia de "hermanos" por epoca (e1, e2, e3), de los cuales el autor recomienda la version e1 por presentar la menor perdida de validacion final. La version e3 que describe esta ficha corresponde al tercer epoch de la etapa 2 del entrenamiento, con una perdida de validacion final de 1,2528 y una perplejidad de 3,5002 sobre el conjunto de validacion de SQuAD v1. El autor advierte explicitamente que el checkpoint final no es el de menor perdida, ya que esta se alcanzo en el paso 500 (0,9715) y posteriormente aumento.

Se trata de un artefacto de investigacion con cero descargas y cero "likes" en el momento de la consulta, orientado a experimentacion academica mas que a uso en produccion. Su relevancia es limitada fuera del contexto del experimento concreto para el que fue creado, pero resulta util como ejemplo de entrenamiento secuencial multi-dataset con QLoRA y Axolotl sobre Llama 3.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con adaptador LoRA sobre atencion y proyecciones |
| Parametros totales | 8 mil millones en el modelo base; el adaptador LoRA ocupa 0,4 GB en disco |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens durante el entrenamiento; el modelo base soporta hasta 128 000 tokens |
| Tipos de cuantizacion | QLoRA 4-bit NF4 para el entrenamiento; el adaptador se distribuye en safetensors (precision del adaptador) |
| Idiomas soportados | no disponible (el modelo base Llama 3.1 soporta multiples idiomas, pero la model card no lo detalla) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre `meta-llama/Llama-3.1-8B-Instruct`, un transformer decoder-only de 8 mil millones de parametros. El ajuste se realiza mediante QLoRA con cuantizacion 4-bit NF4, con rango LoRA r=32, alpha=64 y dropout de 0,05. El entrenamiento es secuencial en dos etapas: primero se entrena sobre SciQ (adaptador padre `Llama-3.1-8B-Instruct-SciQ-QLoRA-v2-e3`) y despues se continua sobre un fichero combinado `seq_sciq_then_squad.jsonl` en formato Alpaca, con validacion sobre SQuAD v1.

La etapa 2 consta de 3 epochs, 8370 pasos de entrenamiento, longitud de secuencia de 512 tokens, tasa de aprendizaje 2e-4 con decaimiento coseno y tamano de lote efectivo de 16. Se utilizo el framework Axolotl 0.17.0.dev0 junto con PEFT 0.19.1. La perdida de validacion final fue de 1,2528 (perplejidad 3,5002), aunque la menor perdida se alcanzo en el paso 500 (0,9715) y aumento despues, lo que sugiere sobreajuste en las etapas finales. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional heredada del modelo base Llama 3.1 Instruct.
- Respuesta a preguntas extractivas y de comprension lectora, especialmente sobre SQuAD v1.
- Respuesta a preguntas de dominio cientifico, gracias al entrenamiento previo sobre SciQ.
- Razonamiento basico y seguimiento de instrucciones (capacidad del modelo base, no reforzada especificamente por el adaptador).
- Soporte de tool calling y function calling: no disponible de forma especifica en el adaptador; depende del modelo base.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este adaptador.
- Capacidades multilingues: no documentadas; el modelo base las soporta, pero el adaptador no ha sido evaluado en otros idiomas.
- Modo "thinking" o vision/audio: no disponible.

## Casos de uso

- Evaluacion academica de ajuste secuencial multi-dataset: el adaptador sirve para estudiar como el entrenamiento encadenado SciQ → SQuAD afecta a la retencion de conocimiento cientifico y a la comprension lectora, comparando con los hermanos e1 y e2.
- Respuesta a preguntas sobre articulos cientificos: el modelo puede responder preguntas sobre pasajes de ciencia gracias a la etapa SciQ, aunque con la limitacion de contexto de 512 tokens del entrenamiento.
- Comprension lectora automatizada: util para prototipos de sistemas que extraen respuestas de un parrafo de contexto, como en SQuAD.
- Reproduccion de experimentos de QLoRA: sirve como referencia para replicar configuraciones de Axolotl + PEFT con r=32, alpha=64 y 4-bit NF4.
- Base para nuevos ajustes: al ser un adaptador PEFT, puede cargarse y continuar entrenandose sobre otros datasets mediante `lora_model_dir`.
- Docencia y formacion: ejemplo didactico de entrenamiento por etapas con validacion cruzada y advertencia sobre sobreajuste (la perdida sube tras el paso 500).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de validacion durante el entrenamiento:

| Metrica | Valor |
|---|---|
| Perdida de validacion final (SQuAD val) | 1,2528 |
| Perplejidad de validacion final | 3,5002 |
| Menor perdida de validacion | 0,9715 (paso 500) |
| Pasos de entrenamiento | 8370 |

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un adaptador sobre un modelo de 8B, se necesita cargar el modelo base. En precision completa (fp16) requiere aproximadamente 16 GB de VRAM; en cuantizacion 4-bit, alrededor de 5-6 GB.
- GPU recomendadas: A100, H100 o L40S para inferencia en fp16; RTX 4090 (24 GB) suficiente para fp16; RTX 3090/4080 para cuantizacion 4-bit.
- Cabe en GPU de consumo: si, en RTX 3090, 4080 o 4090 con cuantizacion 4-bit u 8-bit.
- Opciones de despliegue: transformers + PEFT (metodo documentado en la model card), vLLM (previa fusion del adaptador), llama.cpp u Ollama (requiere conversion a GGUF tras fusionar el adaptador), TGI con soporte de adaptadores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este adaptador (e3) | 8B base + LoRA | 512 (entrenamiento) | llama3.1 | Hugging Face (0 descargas) | Perdida val final 1,2528; sobreajuste tras paso 500 |
| Hermano e1 (recomendado) | 8B base + LoRA | 512 (entrenamiento) | llama3.1 | Hugging Face | Menor perdida de validacion final segun el autor |
| Hermano e2 | 8B base + LoRA | 512 (entrenamiento) | llama3.1 | Hugging Face | Epoch intermedio de la misma familia |
| Llama-3.1-8B-Instruct (base) | 8B | 128 000 | llama3.1 | Hugging Face (gated) | Modelo generalista sin ajuste especifico a QA cientifico |

## Limitaciones y advertencias

- El checkpoint final no es el de menor perdida: la validacion empeora tras el paso 500, lo que indica sobreajuste. El autor recomienda usar e1 en su lugar.
- Ventana de contexto de entrenamiento de solo 512 tokens, muy inferior a los 128 000 tokens del modelo base; el rendimiento en contextos largos no esta garantizado.
- Es un adaptador, no un modelo autonomo: requiere descargar el modelo base (gated) y aceptar la licencia de Meta.
- Licencia Llama 3.1 Community License: impone restricciones al uso comercial (limite de 700 millones de usuarios mensuales, obligacion de atribucion y de nombrar el modelo "Llama").
- Riesgo de alucinacion inherente al modelo base, no mitigado especificamente por el adaptador.
- Sesgos del modelo base Llama 3.1 no evaluados en este adaptador.
- Sin datos de benchmarks estandar (MMLU, HumanEval, GSM8K) ni evaluacion multilingue.
- Artefacto de investigacion con cero descargas: no hay evidencia de uso en produccion ni validacion externa.
- El dataset de entrenamiento es local (`seq_sciq_then_squad.jsonl`) y no se detalla su composicion exacta ni el porcentaje de replay mencionado en el nombre de la coleccion.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e3
- Adaptador padre (SciQ): https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-v2-e3
- Hermano e1 (recomendado): https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e1
- Hermano e2: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e2
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/
- Framework Axolotl: https://github.com/axolotl-ai-cloud/axolotl
- PEFT: https://github.com/huggingface/peft
