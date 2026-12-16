# ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e1

## Resumen

Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e1 es un adaptador PEFT (LoRA/QLoRA) desarrollado por el usuario ahmedelgebaly sobre el modelo base `meta-llama/Llama-3.1-8B-Instruct`. Se trata de un ajuste fino en dos etapas: primero sobre el conjunto de datos SciQ (preguntas de ciencias) y despues sobre SQuAD v1, con el objetivo de especializar al modelo en tareas de respuesta a preguntas extractiva y de conocimiento cientifico.

El adaptador se entrena con QLoRA de 4 bits (NF4) y rango LoRA 32, usando Axolotl 0.17.0.dev0 y PEFT 0.19.1. El checkpoint publicado corresponde a la epoca 1 de la segunda etapa y es el marcado como recomendado por tener la menor perdida de validacion (0.9279) y una perplejidad de 2.5292 sobre el conjunto de validacion de SQuAD v1.

Su relevancia es limitada pero concreta: es un ejemplo reproducible de ajuste fino encadenado (primero SciQ, luego SQuAD) con QLoRA sobre un modelo de 8B, util para quienes quieran replicar pipelines de especializacion en question answering o estudiar el efecto de la transferencia entre dominios cientificos y extractivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con adaptador LoRA |
| Parametros totales | ~8B en el modelo base; adaptador LoRA de rango 32 (tamano de repo 0.4 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens durante el entrenamiento (contexto nativo del base: no disponible en la ficha) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante el entrenamiento; el adaptador se puede cargar sobre el base en FP16/BF16 o cuantizado |
| Idiomas soportados | No disponible |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | Safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama-3.1-8B-Instruct, un transformer decoder-only de 8 mil millones de parametros. El entrenamiento utiliza QLoRA con cuantizacion 4-bit NF4, rango LoRA 32, alpha 64 y dropout 0.05. Se parte de un adaptador padre (`Llama-3.1-8B-Instruct-SciQ-QLoRA-v2-e1`) mediante `lora_model_dir`, de modo que la segunda etapa continua el ajuste sobre SQuAD v1 tras el entrenamiento inicial en SciQ.

La etapa 2 se ejecuto durante 1 epoca, con 2790 pasos, longitud de secuencia 512, tasa de aprendizaje 2e-4 con scheduler coseno y tamano de batch efectivo 16. El conjunto de entrenamiento es `seq_sciq_then_squad.jsonl` en formato Alpaca y la validacion es SQuAD v1 (`squad_val.jsonl`). La perdida de validacion final fue 0.9279 (minimo en el paso 2790) y la perplejidad final 2.5292. El framework empleado es Axolotl 0.17.0.dev0 junto con PEFT 0.19.1, dentro del escenario "AAST Scenario 4.2" con 10 % de replay.

## Capacidades

- Generacion de texto y respuesta a preguntas en formato conversacional (hereda las capacidades del modelo base Llama 3.1 Instruct).
- Respuesta a preguntas extractiva sobre pasajes de contexto (especializacion principal del adaptador via SQuAD v1).
- Respuesta a preguntas de conocimiento cientifico (especializacion secundaria via SciQ).
- Razonamiento y generacion de codigo basicos, heredados del modelo base.
- Soporte de tool calling y function calling: heredado del base Llama 3.1 Instruct, aunque no se ha validado especificamente tras el ajuste.
- Capacidades multilingues: no disponibles en la ficha; el base Llama 3.1 soporta varios idiomas, pero el adaptador no documenta evaluacion multilingue.
- Modo thinking: no disponible.

## Casos de uso

- Evaluacion academica de pipelines de ajuste encadenado: el adaptador sirve como referencia reproducible para estudiar como la transferencia SciQ -> SQuAD afecta al rendimiento extractivo en modelos de 8B con QLoRA.
- Sistemas de question answering sobre documentacion cientifica: el modelo puede responder preguntas sobre pasajes de articulos o apuntes tecnicos gracias al ajuste previo en SciQ y al ajuste extractivo en SQuAD.
- Extraccion de respuestas en bases de conocimiento: integrar el adaptador en un pipeline RAG donde se recuperan pasajes y el modelo extrae la respuesta concreta del contexto.
- Prototipado de asistentes de estudio: para responder preguntas de ciencias a nivel escolar o universitario, con la ventaja de un adaptador ligero (0.4 GB) sobre un base ya desplegado.
- Investigacion sobre replay y olvido catastrofico: el escenario incluye un 10 % de replay, lo que permite analizar como el ajuste sobre SQuAD afecta a las capacidades previas de SciQ.
- Benchmarking de adaptadores PEFT: comparar este checkpoint frente a sus hermanos de epoca (e2-e5) para validar seleccion de checkpoint por perdida de validacion.
- Despliegue con bajo coste de almacenamiento: al ser un adaptador de 0.4 GB, se puede servir sobre una instancia compartida del base Llama 3.1 8B con carga dinamica de adaptadores (por ejemplo, con vLLM o TGI si se soporta multi-LoRA).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de validacion final sobre SQuAD v1 (0.9279) y la perplejidad asociada (2.5292).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Llama 3.1 8B en BF16 requiere aproximadamente 16 GB; en cuantizacion 4-bit (por ejemplo, GPTQ/AWQ) baja a unos 6-8 GB. El adaptador LoRA anade una sobrecarga minima (del orden de cientos de MB).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para inferencia en BF16; GPUs consumer con 8-12 GB (RTX 3070/4070, RTX 3060 12 GB) son viables con cuantizacion 4-bit.
- Cabe en GPU consumer: si, con cuantizacion 4-bit en GPUs de 8 GB o superior; en BF16 requiere al menos 16 GB (RTX 4080/4090 o superior).
- Opciones de despliegue: transformers + PEFT (carga directa del adaptador), vLLM (con soporte LoRA), TGI, llama.cpp/Ollama si se fusiona el adaptador en el base y se convierte a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (SciQ-then-SQuAD QLoRA v2-e1) | 8B base + LoRA r=32 | 512 en entrenamiento | Question answering cientifico y extractivo | Llama 3.1 | Hugging Face (62 descargas) |
| Llama-3.1-8B-Instruct (base) | 8B | No disponible en la ficha | Generico instruct | Llama 3.1 | Hugging Face (gated) |
| Adaptador padre SciQ-QLoRA-v2-e1 | 8B base + LoRA | No disponible | Question answering cientifico (SciQ) | Llama 3.1 | Hugging Face |
| Adaptadores hermanos e2-e5 | 8B base + LoRA | No disponible | Igual, distinto numero de epocas | Llama 3.1 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del modelo base Llama 3.1 Instruct; el ajuste sobre SciQ y SQuAD puede reforzar sesgos presentes en esos datasets academicos.
- Riesgo de alucinacion: persiste, especialmente fuera del dominio de los datasets de ajuste; el ajuste extractivo no elimina la generacion de contenido no fundamentado.
- Limitaciones de contexto: el entrenamiento se realizo con longitud de secuencia 512, por lo que el rendimiento puede degradarse en contextos mucho mas largos aunque el base soporte ventanas mayores.
- Restricciones de licencia: el adaptador hereda la Llama 3.1 Community License; es necesario aceptar la licencia de Meta en el modelo base antes de descargar los pesos gated, y existen restricciones para uso comercial segun los terminos de dicha licencia.
- Caveat para produccion: es un adaptador de investigacion con 62 descargas y sin evaluacion publicada de benchmarks; no se recomienda su uso en produccion sin una evaluacion propia sobre el dominio objetivo.
- El adaptador requiere cargar el modelo base completo; no es un modelo autonomo.
- No se documenta el conjunto de datos de entrenamiento completo (solo el nombre del archivo y el formato), lo que dificulta la reproducibilidad exacta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Adaptador padre (SciQ-QLoRA-v2-e1): https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-v2-e1
- Adaptador hermano e2: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e2
- Adaptador hermano e3: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e3
- Adaptador hermano e4: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e4
- Adaptador hermano e5: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e5
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/
