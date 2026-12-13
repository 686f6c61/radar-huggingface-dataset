# ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e1

## Resumen

Este repositorio contiene un adaptador PEFT/QLoRA entrenado sobre el modelo base meta-llama/Llama-3.1-8B-Instruct. Lo desarrolla el usuario ahmedelgebaly en el contexto de un trabajo academico (identificado como AAST Scenario 4.2) sobre ajuste fino secuencial para tareas de respuesta a preguntas. El adaptador no es un modelo completo: son pesos LoRA de aproximadamente 0,4 GB que deben cargarse junto al modelo base de 8 mil millones de parametros.

El adaptador se obtiene mediante entrenamiento continuado sobre un adaptador previo especializado en SciQ, esta vez con un dataset secuencial que combina SciQ y SQuAD (`seq_sciq_then_squad.jsonl`), y se valida sobre el conjunto de validacion de SQuAD v1. El objetivo del experimento parece ser estudiar el olvido catastrofico y la transferencia entre tareas de QA cientifico (SciQ) y QA extractivo general (SQuAD) mediante ajuste en dos etapas.

Es relevante como ejemplo reproducible de QLoRA con Axolotl y PEFT para investigacion sobre entrenamiento secuencial, no como modelo de produccion. El checkpoint publicado (epoch 1) se marca como el recomendado de su barrido por presentar la menor perdida de validacion final (0,9279). La arquitectura subyacente es la de Llama 3.1 8B Instruct: transformer decoder-only denso con 8.030 millones de parametros y ventana de contexto de 128.000 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.1) con adaptador LoRA sobre atencion y proyecciones |
| Parametros totales | 8.030 millones (modelo base); adaptador LoRA de rango 32, tamano de repo 0,4 GB |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (modelo base); entrenamiento realizado con secuencias de 512 tokens |
| Tipos de cuantizacion | Entrenamiento en QLoRA 4-bit NF4; el adaptador se publica en safetensors (precision original de LoRA). El base admite cuantizaciones GGUF/AWQ/GPTQ derivadas de Llama 3.1 |
| Idiomas soportados | no disponible (la model card no declara idiomas; hereda los del base, principalmente ingles y multilingue limitado) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (adaptador PEFT); requiere el base en safetensors |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA: el modelo base se carga cuantizado en 4 bits NF4 y se ajustan matrices de bajo rango con r=32, alpha=64 y dropout=0,05. El entrenamiento es continuado a partir del adaptador ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-v2-e1 mediante el parametro `lora_model_dir`, en una segunda etapa sobre el fichero `seq_sciq_then_squad.jsonl` en formato Alpaca. Se ejecutan 2790 pasos con longitud de secuencia 512, learning rate 2e-4 con scheduler coseno y batch efectivo de 16, usando Axolotl 0.17.0.dev0 y PEFT 0.19.1.

La validacion se hace sobre SQuAD v1 (fichero `squad_val.jsonl`). El resultado final es una perdida de validacion de 0,9279 y una perplejidad de 2,5292, que coincide con el mejor punto del entrenamiento (paso 2790). No se documenta composicion exacta del dataset, numero de tokens de entrenamiento ni si hubo etapas de RLHF o DPO adicionales; el ajuste es puramente supervisado sobre pares instruccion-respuesta de QA.

## Capacidades

- Generacion de texto y respuesta a preguntas extractivas y de conocimiento cientifico, heredadas del ajuste sobre SciQ y SQuAD.
- Respuesta a preguntas en formato instructivo conversacional (hereda el formato chat de Llama 3.1 Instruct).
- Razonamiento basico y generacion de codigo procedentes del modelo base, aunque no reforzados por este ajuste.
- Soporte de tool calling y function calling heredado del base Llama 3.1 Instruct, no verificado tras el ajuste.
- Capacidades multilingues limitadas, heredadas del base; no declaradas explicitamente.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Investigacion sobre olvido catastrofico: el adaptador sirve para reproducir el experimento de ajuste secuencial SciQ -> SQuAD y medir la degradacion de la tarea cientifica original frente a la nueva tarea extractiva.
- Evaluacion de QLoRA en QA extractivo: util para comparar la perdida de validacion (0,9279) y la perplejidad (2,5292) frente a otros rangos LoRA o configuraciones de Axolotl.
- Prototipado de asistentes de documentacion tecnica: con el base cargado, el adaptador puede responder preguntas sobre pasajes de texto de tipo SQuAD, aunque sin garantias de produccion.
- Baseline academico en cursos o trabajos de ajuste fino: sirve como referencia reproducible con hiperparametros y framework documentados.
- Experimentos de merging de adaptadores: al ser un LoRA pequeno (0,4 GB), es adecuado para probar tecnicas de fusion con el adaptador padre SciQ.
- Analisis de transferencia entre dominios: permite estudiar como el ajuste en SQuAD afecta al rendimiento en preguntas cientificas de SciQ.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Solo constan metricas de validacion interna:

| Metrica | Valor |
|---|---|
| Perdida de validacion final (SQuAD v1) | 0,9279 |
| Perplejidad de validacion final | 2,5292 |
| Mejor perdida de validacion | 0,9279 (paso 2790) |

## Requisitos de hardware

- VRAM estimada para inferencia del base en BF16: aproximadamente 16 GB; en 4-bit NF4: aproximadamente 5-6 GB mas overhead del adaptador.
- GPU recomendadas: A100 40/80 GB o H100 para BF16 con contexto largo; RTX 4090 (24 GB) suficiente para BF16 a contextos moderados; RTX 3090/4080 para cuantizacion 4-bit.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB o superior con cuantizacion 4-bit del base.
- Opciones de despliegue: transformers + PEFT (metodo documentado), vLLM o TGI tras fusionar el adaptador con el base, llama.cpp/Ollama solo si se convierte a GGUF el modelo fusionado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (SciQ-then-SQuAD QLoRA v2 e1) | 8.030 M (base) + LoRA r=32 | 128.000 (base) | Adaptador PEFT | Llama 3.1 Community | Hugging Face, 34 descargas |
| meta-llama/Llama-3.1-8B-Instruct | 8.030 M | 128.000 | Modelo completo | Llama 3.1 Community | Hugging Face (gated) |
| ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-v2-e1 (adaptador padre) | 8.030 M (base) + LoRA | 128.000 (base) | Adaptador PEFT | Llama 3.1 Community | Hugging Face |
| Adaptadores hermanos e2, e3, e4 del mismo barrido | 8.030 M (base) + LoRA | 128.000 (base) | Adaptador PEFT | Llama 3.1 Community | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere descargar el base meta-llama/Llama-3.1-8B-Instruct, que esta sujeto a aceptacion de licencia (gated).
- Entrenado con secuencias de solo 512 tokens, muy por debajo de la ventana de 128.000 del base; el comportamiento en contextos largos no esta validado.
- Riesgo de olvido catastrofico de la tarea SciQ tras el ajuste en SQuAD, precisamente el fenomeno que el experimento parece estudiar.
- Riesgo de alucinacion inherente al base; el ajuste en QA extractivo no lo elimina.
- Sin datos publicados de benchmarks estandar (MMLU, HumanEval, SQuAD F1/EM), por lo que no se puede afirmar su calidad en produccion.
- Licencia Llama 3.1 Community: restricciones de uso comercial y obligacion de cumplir la politica de uso aceptable de Meta.
- El autor recomienda citar los papers originales de SciQ y SQuAD al reutilizar el trabajo.
- Solo 34 descargas y 0 likes: sin validacion por parte de la comunidad.
- Idiomas soportados no declarados; el ajuste se realizo sobre datasets en ingles, por lo que el rendimiento en castellano no esta garantizado.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Adaptador padre SciQ: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-v2-e1
- Adaptador hermano e2: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e2
- Adaptador hermano e3: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e3
- Adaptador hermano e4: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e4
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/
- Axolotl: https://github.com/axolotl-ai-cloud/axolotl
- PEFT: https://github.com/huggingface/peft
