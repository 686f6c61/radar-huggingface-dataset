# ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e5

## Resumen

El modelo `ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e5` es un adaptador PEFT/QLoRA de tipo LoRA entrenado sobre el modelo base `meta-llama/Llama-3.1-8B-Instruct`. Lo desarrolla el usuario ahmedelgebaly en el contexto de un trabajo academico (identificado en la model card como "AAST Scenario 3.2") orientado a tareas de question answering sobre dominios cientificos y de comprension lectora.

El adaptador se construye en dos etapas: primero se entrena sobre SciQ y despues se continua el entrenamiento sobre una secuencia combinada SciQ-then-SQuAD, tomando como punto de partida el adaptador `Llama-3.1-8B-Instruct-SciQ-QLoRA-e5`. La validacion se realiza sobre el split de validacion de SQuAD v1. Es relevante como ejemplo de fine-tuning de bajo coste sobre Llama 3.1 8B para QA extractivo y de conocimiento cientifico, no como un modelo de proposito general.

Se trata de un artefacto de investigacion: el repositorio pesa solo 0,2 GB (solo los pesos del adaptador, no el modelo completo), no tiene descargas ni likes, y la propia model card advierte que el checkpoint final no es el de menor perdida de validacion (la perdida minima se alcanzo en el paso 1500 y despues aumento). El autor recomienda el hermano e2 como mejor opcion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con adaptador LoRA sobre atencion y proyecciones |
| Parametros totales | 8 000 millones (modelo base); adaptador LoRA: no disponible (r=16, alpha=32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 131 072 tokens (heredada de Llama 3.1 8B); entrenamiento con secuencia de 512 |
| Tipos de cuantizacion | QLoRA 4-bit NF4 en entrenamiento; el adaptador es compatible con cuantizaciones del base (GGUF, AWQ, GPTQ) no verificadas |
| Idiomas soportados | no disponible (la model card no lo especifica; hereda el multilingueismo del base) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), libreria `peft` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `meta-llama/Llama-3.1-8B-Instruct`, un transformer decoder-only de 8 000 millones de parametros con atencion por grupos (GQA) y ventana de contexto de 131 072 tokens. El entrenamiento utiliza QLoRA con cuantizacion 4-bit NF4 del base, y los adaptadores LoRA se configuran con r=16, alpha=32 y dropout 0,05. La continuacion se realiza desde el adaptador padre `Llama-3.1-8B-Instruct-SciQ-QLoRA-e5` mediante `lora_model_dir`, es decir, un fine-tuning secuencial en dos fases (SciQ y despues SciQ-then-SQuAD).

Los detalles del run: 5 epocas en la etapa 2, 13 950 pasos, longitud de secuencia 512, learning rate 2e-4 con scheduler coseno, batch efectivo de 16, y framework Axolotl 0.17.0.dev0 junto con PEFT 0.19.1. El dataset de entrenamiento es `seq_sciq_then_squad.jsonl` en formato Alpaca, y la validacion es SQuAD v1 (`squad_val.jsonl`). La perdida de validacion final es 1,6889 (PPL 5,4135), con un minimo de 0,9543 en el paso 1500; la model card senala explicitamente que el checkpoint final no es el de menor perdida. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de texto y respuesta a preguntas (question answering) sobre contenido cientifico (SciQ) y de comprension lectora (SQuAD v1).
- Razonamiento basico y respuesta conversacional multi-turno heredados del base Llama 3.1 Instruct.
- Generacion de codigo y matematicas: capacidad heredada del base, no reforzada por este adaptador.
- Tool calling / function calling: soportado por el base Llama 3.1, no validado especificamente tras el fine-tuning.
- Capacidades de agente y razonamiento multi-paso: heredadas del base, no evaluadas en este adaptador.
- Capacidades multilingues: heredadas del base; la model card no documenta idiomas.
- No dispone de vision ni audio.

## Casos de uso

- Question answering sobre documentacion cientifica: el adaptador se ha entrenado sobre SciQ y SQuAD, por lo que es adecuado para responder preguntas extractivas sobre parrafos de divulgacion cientifica o articulos tecnicos, devolviendo respuestas ancladas al contexto.
- Sistemas de lectura comprensiva (reading comprehension): util para pipelines que reciben un texto y una pregunta y deben extraer o formular la respuesta, tipico de evaluaciones tipo SQuAD.
- Asistente de estudio para asignaturas de ciencias: responde preguntas de fisica, biologia o quimica de nivel divulgativo a partir de material de referencia, con el estilo instruct del base.
- Prototipado de investigacion en fine-tuning: sirve como ejemplo reproducible de QLoRA secuencial (SciQ y despues SQuAD) para comparar estrategias de curriculum learning con los hermanos e2, e3 y e4.
- Base para experimentos de QA en espanol u otros idiomas: al heredar el multilingueismo de Llama 3.1, puede adaptarse con un nuevo adaptador sobre el mismo esquema.
- Evaluacion comparativa de checkpoints: util para estudiar el sobreajuste en runs cortos, dado que la model card documenta el punto de minima perdida frente al checkpoint final.
- Integracion en demos de Hugging Face o notebooks: el adaptador es pequeno (0,2 GB) y se carga con `peft` sobre el base, lo que facilita su despliegue en entornos de experimentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son las metricas de validacion del entrenamiento:

| Metrica | Valor |
|---|---|
| Perdida de validacion final (SQuAD v1) | 1,6889 |
| Perplejidad de validacion final | 5,4135 |
| Perdida de validacion minima | 0,9543 (paso 1500) |
| Pasos de entrenamiento | 13 950 |
| Epocas etapa 2 | 5 |

## Requisitos de hardware

- VRAM para inferencia del base en FP16/BF16: aproximadamente 16 GB (8 000 millones de parametros); el adaptador anade unos pocos cientos de MB.
- VRAM en cuantizacion 8-bit: aproximadamente 9-10 GB; en 4-bit (QLoRA/GGUF): aproximadamente 5-6 GB.
- GPU recomendadas: A100 40/80 GB o H100 para FP16 con contexto largo; RTX 4090 (24 GB) para FP16; RTX 3090/4080 (16-24 GB) para 8-bit; RTX 3060 12 GB o similar para 4-bit.
- Cabe en GPU de consumo: si, en 4-bit o 8-bit; en FP16 requiere al menos 16 GB de VRAM.
- Opciones de despliegue: `transformers` + `peft` (carga directa del adaptador), vLLM y TGI fusionando el adaptador con el base, llama.cpp/Ollama tras conversion a GGUF (no documentada en el repo).
- Latencia y throughput: no disponibles; dependen del hardware, la cuantizacion y la longitud de contexto, y no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (SciQ-then-SQuAD QLoRA e5) | 8B (base) + LoRA | 131 072 (base) | Adaptador PEFT | Llama 3.1 Community | Publico en HF, 0 descargas |
| Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e2 (hermano recomendado) | 8B (base) + LoRA | 131 072 (base) | Adaptador PEFT | Llama 3.1 Community | Publico en HF |
| Llama-3.1-8B-Instruct-SciQ-QLoRA-e5 (adaptador padre) | 8B (base) + LoRA | 131 072 (base) | Adaptador PEFT | Llama 3.1 Community | Publico en HF |
| meta-llama/Llama-3.1-8B-Instruct (base) | 8B | 131 072 | Modelo completo | Llama 3.1 Community | Publico en HF (gated) |

No se dispone de datos de rendimiento para comparar cuantitativamente con alternativas de la misma categoria (por ejemplo, adaptadores QA sobre Mistral 7B o Qwen 2.5 7B), por lo que la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- El checkpoint final no es el de menor perdida de validacion: la perdida minima (0,9543) se alcanzo en el paso 1500 y aumento despues, lo que sugiere sobreajuste en las epocas posteriores. El autor recomienda el hermano e2.
- Riesgo de alucinacion: al ser un modelo de QA extractivo, puede generar respuestas plausibles pero no contenidas en el contexto, especialmente fuera de los dominios SciQ/SQuAD.
- Sesgos: hereda los sesgos del base Llama 3.1 Instruct; no se documenta ninguna mitigacion adicional.
- Limitaciones de idioma: la model card no especifica idiomas soportados; el entrenamiento se realizo sobre datasets en ingles (SciQ, SQuAD), por lo que el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: el adaptador hereda la Llama 3.1 Community License; es necesario aceptar la licencia de Meta en el modelo base antes de descargar los pesos (gated). El uso comercial esta sujeto a los terminos de dicha licencia.
- Uso en produccion: no recomendado sin evaluacion previa; el modelo no tiene descargas ni validacion externa, y su proposito es academico/experimental.
- Contexto de entrenamiento limitado a 512 tokens, aunque el base soporta 131 072; el adaptador no ha sido entrenado para contextos largos.
- No se documentan evaluaciones de seguridad, toxicidad ni robustez adversarial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e5
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Adaptador padre (SciQ-QLoRA-e5): https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-e5
- Hermano e2 (recomendado): https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e2
- Hermano e3: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e3
- Hermano e4: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e4
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/
- Axolotl (framework de entrenamiento): https://github.com/axolotl-ai-cloud/axolotl
- PEFT (libreria): https://github.com/huggingface/peft
- Dataset SciQ: https://huggingface.co/datasets/allenai/sciq
- Dataset SQuAD: https://huggingface.co/datasets/rajpurkar/squad
