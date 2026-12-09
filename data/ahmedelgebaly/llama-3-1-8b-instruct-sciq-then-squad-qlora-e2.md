# ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e2

## Resumen

Este modelo es un adaptador PEFT de tipo QLoRA (cuantizacion 4-bit NF4) construido sobre Meta Llama 3.1 8B Instruct. Lo desarrolla el usuario ahmedelgebaly en el contexto de un trabajo academico (etiquetado como "AAST Scenario 3.2") y su proposito es el ajuste fino para tareas de respuesta a preguntas (question answering) sobre dominios cientifico y de comprension lectora. Concretamente, el adaptador se entrena de forma secuencial: primero sobre SciQ y despues sobre SQuAD v1, partiendo de un adaptador padre ya entrenado en SciQ.

El modelo no es un modelo base autonomo, sino un delta de pesos LoRA (r=16, alpha=32, dropout=0.05) que debe cargarse junto con el modelo base meta-llama/Llama-3.1-8B-Instruct. El repositorio pesa 0,2 GB, coherente con un adaptador y no con un modelo completo. La validacion se realiza sobre el split de validacion de SQuAD v1.

Es relevante como ejemplo reproducible de entrenamiento secuencial multi-etapa con QLoRA y Axolotl, y como caso de estudio de sobreajuste: la perdida de validacion minima se alcanza en el paso 1500 (0,9486) y asciende despues, de modo que el checkpoint final (val loss 0,9873, PPL 2,6841) no es el mejor. El propio autor recomienda la variante e1 por tener la menor perdida final de validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con adaptador LoRA sobre atencion (PEFT) |
| Parametros totales | 8B en el modelo base; adaptador LoRA con r=16, alpha=32, dropout=0.05 (numero exacto de parametros del adaptador no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens de longitud de secuencia en entrenamiento (contexto nativo del base: 128K, no verificado en esta ficha) |
| Tipos de cuantizacion | Entrenamiento QLoRA en 4-bit NF4; cuantizaciones de inferencia del base no disponibles |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama 3.1 8B Instruct, un transformer decoder-only. El entrenamiento emplea QLoRA con cuantizacion 4-bit NF4 del modelo base y adaptadores LoRA de rango 16, alpha 32 y dropout 0,05. Se realiza en dos etapas: la etapa 1 ajusta sobre SciQ y la etapa 2 continua desde el adaptador padre ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-e2 usando `lora_model_dir` sobre el fichero `seq_sciq_then_squad.jsonl` en formato Alpaca. La etapa 2 consta de 2 epocas, 5578 pasos, longitud de secuencia 512, learning rate 2e-4 con scheduler coseno y batch efectivo de 16.

El framework utilizado es Axolotl 0.17.0.dev0 junto con PEFT 0.19.1. La validacion se hace sobre SQuAD v1 (`squad_val.jsonl`). No se documenta en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO adicionales. La innovacion practica del trabajo es el esquema de entrenamiento secuencial con replay (la coleccion se denomina "SciQ-then-SQuAD 10% Replay Scenario 3.2"), aunque los detalles del replay no se detallan en la model card.

## Capacidades

- Generacion de texto y respuesta a preguntas extractivas y generativas, especialmente en dominios cientifico (SciQ) y de comprension lectora (SQuAD).
- Razonamiento basico y respuesta conversacional heredados del modelo base Llama 3.1 8B Instruct.
- Soporte de conversaciones multi-turno (capacidad del base, no reevaluada en el adaptador).
- Capacidades de codigo y matematicas heredadas del base, no reforzadas por este ajuste.
- Soporte de tool calling y function calling: no disponible de forma especifica para el adaptador (el base lo soporta, pero este ajuste no lo valida).
- Capacidades de agente y razonamiento multi-paso: no validadas en este adaptador.
- Capacidades multilingues: no disponibles (no se documentan idiomas).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Respuesta a preguntas cientificas: el adaptador esta ajustado sobre SciQ, por lo que resulta adecuado para responder preguntas de cultura cientifica y divulgacion en un pipeline de QA con contexto controlado.
- Comprension lectora extractiva: entrenado sobre SQuAD v1, puede localizar y extraer respuestas dentro de un parrafo de contexto, util en sistemas de busqueda documental.
- Prototipado academico de QLoRA: sirve como referencia reproducible para experimentos de ajuste secuencial multi-etapa con Axolotl y PEFT.
- Estudio de sobreajuste y early stopping: el patron de perdida de validacion (minimo en el paso 1500 y subida posterior) lo convierte en un caso didactico para analizar curvas de entrenamiento.
- Base para ajustes posteriores: al ser un adaptador PEFT, puede reutilizarse como punto de partida para nuevas etapas de entrenamiento sobre dominios adicionales.
- Evaluacion comparativa de checkpoints: la familia de variantes e1-e5 permite comparar el efecto del numero de epocas sobre la perdida de validacion en SQuAD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son las metricas de validacion del entrenamiento:

| Metrica | Valor |
|---|---|
| Perdida final de validacion (SQuAD val) | 0,9873 |
| Perplejidad final de validacion | 2,6841 |
| Perdida de validacion minima | 0,9486 (paso 1500) |
| Pasos de entrenamiento (etapa 2) | 5578 |
| Epocas (etapa 2) | 2 |

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un adaptador sobre Llama 3.1 8B, los requisitos son los del modelo base. En cuantizacion 4-bit, aproximadamente 5-6 GB; en FP16, en torno a 16 GB. Cifras orientativas, no publicadas por el autor.
- GPU recomendadas: A100, H100 o L40S para despliegue en FP16 con throughput alto; RTX 4090 o RTX 3090 para inferencia en cuantizacion.
- Cabe en GPU de consumo: si, en GPUs con 16 GB o mas usando cuantizacion 4-bit u 8-bit.
- Opciones de despliegue: transformers + PEFT (metodo documentado por el autor), vLLM y TGI tras fusionar el adaptador con el base, llama.cpp u Ollama si se convierte a GGUF. La model card solo documenta la carga via `PeftModel.from_pretrained`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (SciQ-then-SQuAD QLoRA e2) | 8B base + LoRA r=16 | 512 en entrenamiento | QA cientifico y comprension lectora | llama3.1 | Hugging Face, 44 descargas |
| ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e1 | 8B base + LoRA r=16 | 512 en entrenamiento | Igual, recomendado por menor val loss final | llama3.1 | Hugging Face |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128K | Instruccion general | llama3.1 | Hugging Face (gated) |

No se dispone de datos de rendimiento comparativos entre estas variantes mas alla de la perdida de validacion; el autor indica que e1 es la recomendada.

## Limitaciones y advertencias

- El checkpoint final no es el de menor perdida de validacion: el minimo se alcanza en el paso 1500 y la perdida sube despues, lo que indica sobreajuste.
- El adaptador requiere el modelo base gated de Meta y la aceptacion previa de la licencia Llama 3.1.
- La longitud de secuencia de entrenamiento es de solo 512 tokens, lo que limita el rendimiento en contextos largos aunque el base soporte ventanas mayores.
- No se documentan idiomas soportados; el comportamiento multilingue no esta validado.
- No hay benchmarks independientes publicados; las unicas metricas son de validacion interna sobre SQuAD.
- Riesgo de alucinacion inherente al modelo base, no mitigado especificamente por este ajuste.
- Sesgos conocidos del base Llama 3.1 no evaluados en este adaptador.
- Uso comercial sujeto a la Llama 3.1 Community License; el autor pide citar los papers originales de SciQ y SQuAD.
- Numero de descargas bajo (44) y ausencia de likes: poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e2
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Adaptador padre (SciQ QLoRA e2): https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-e2
- Variante recomendada e1: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e1
- Variante e3: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e3
- Variante e4: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e4
- Variante e5: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e5
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/
