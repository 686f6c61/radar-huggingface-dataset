# jackysnake/llama_debug_lm_stage1_sft

## Resumen

`jackysnake/llama_debug_lm_stage1_sft` es un ajuste fino supervisado (SFT) del modelo `meta-llama/Meta-Llama-3-8B-Instruct`, publicado por el usuario jackysnake en Hugging Face. Se trata de un experimento de entrenamiento realizado con LLaMA-Factory en modo full fine-tuning (no LoRA), tal como indican las etiquetas `llama-factory` y `full`. El modelo conserva la arquitectura y el tamano del modelo base: 8.030.785.536 parametros (aproximadamente 8.000 millones), pesos en safetensors y un repositorio de 16,1 GB.

El nombre del modelo (`llama_debug_lm_stage1_sft`) y la model card autogenerada (`debug_train_tag_debug`) sugieren que se trata de una ejecucion de depuracion de un pipeline de entrenamiento por etapas, mas que de un modelo destinado a produccion. Los datos de entrenamiento declarados incluyen los conjuntos `tofu_train`, `tofu_train_lineage`, `chatdoctor_train`, `chatdoctor_train_lineage`, `bever_train` y `bever_train_lineage`, lo que apunta a un experimento de ajuste sobre datos medicos y de otro tipo, probablemente orientado a estudiar olvido catastrofico o linaje de datos.

Su relevancia es limitada como modelo de uso general: no tiene descargas ni likes, la model card esta practicamente vacia ("More information needed") y la licencia es `other`, heredada de las restricciones del modelo base de Meta. Resulta util principalmente como referencia tecnica de un proceso de SFT completo sobre Llama 3 8B Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3), derivada de meta-llama/Meta-Llama-3-8B-Instruct |
| Parametros totales | 8.030.785.536 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3 8B Instruct soporta 8.192 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | other (sujeta a los terminos de la licencia de Meta Llama 3) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 16,1 GB |
| Modelo base | meta-llama/Meta-Llama-3-8B-Instruct |
| Libreria | transformers 4.52.4 |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Llama 3 8B Instruct: un transformer decoder-only denso con 8.000 millones de parametros, sin mezcla de expertos. El ajuste se realizo en modo full fine-tuning (todos los pesos actualizados, no adaptadores LoRA), gestionado con LLaMA-Factory y registrado mediante `generated_from_trainer`.

Los hiperparametros declarados en la model card son: learning rate de 1e-05, batch de entrenamiento total de 64 (batch 8 x 2 pasos de acumulacion x 4 dispositivos), batch de evaluacion total de 32, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler coseno con warmup del 10 %, 3 epocas y semilla 42. El entrenamiento se ejecuto en configuracion multi-GPU con 4 dispositivos, usando PyTorch 2.8.0+cu128, Datasets 3.6.0 y Tokenizers 0.21.1. No se especifica el numero total de tokens de entrenamiento ni la composicion exacta de cada dataset. No se documenta el uso de RLHF ni DPO en esta etapa; se trata exclusivamente de SFT.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Instruct.
- Razonamiento de proposito general y respuesta a instrucciones.
- Generacion de codigo y matematicas basicas (capacidades del modelo base, no verificadas tras el ajuste).
- Soporte de tool calling y function calling heredado del modelo base (no verificado en este ajuste).
- Capacidades multilingues del modelo base (no documentadas para este ajuste).
- No se documentan capacidades especiales adicionales (thinking mode, vision, audio) en la informacion disponible.

## Casos de uso

- Investigacion sobre olvido catastrofico: el ajuste sobre los conjuntos `tofu_train` y `tofu_train_lineage` permite estudiar como el SFT sobre datos especificos afecta al conocimiento previo del modelo base, comparando el modelo ajustado con el original.
- Experimentos de linaje de datos: los pares `*_train` y `*_train_lineage` facilitan analisis de trazabilidad del efecto de subconjuntos de datos sobre el comportamiento final.
- Ajuste en dominio medico experimental: los conjuntos `chatdoctor_train` permiten evaluar la adaptacion a dialogos de tematica sanitaria, siempre con supervision experta y sin uso clinico directo.
- Referencia de pipeline de entrenamiento: sirve como ejemplo reproducible de un SFT completo con LLaMA-Factory sobre Llama 3 8B, util para equipos que disenan sus propios flujos de ajuste.
- Base para posteriores etapas de alineacion: al ser una etapa 1 de SFT, puede emplearse como punto de partida para DPO, RLHF u otras fases de alineacion en investigacion.
- Evaluacion comparativa de tecnicas de ajuste: permite contrastar full fine-tuning frente a LoRA sobre el mismo modelo base y los mismos datos.

## Benchmarks y rendimiento

La model card declara un unico `model-index` con nombre `debug_train_tag_debug` y una lista de resultados vacia. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 16 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 20-24 GB como minimo.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 8-9 GB; en 4 bits: aproximadamente 5-6 GB.
- GPU recomendadas para fp16: A100 40/80 GB, H100, L40S, o varias RTX 4090/3090 en paralelo.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en fp16 con contexto moderado, y en RTX 3090/4080 con cuantizacion 8 o 4 bits.
- Opciones de despliegue: transformers (libreria declarada), vLLM, TGI (la etiqueta `text-generation-inference` esta presente), llama.cpp/Ollama previa conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| jackysnake/llama_debug_lm_stage1_sft | 8,03 B | no disponible (base: 8.192) | other | Hugging Face, 0 descargas |
| meta-llama/Meta-Llama-3-8B-Instruct | 8,03 B | 8.192 tokens | Llama 3 Community License | Hugging Face, ampliamente usado |
| mistralai/Mistral-7B-Instruct-v0.3 | 7,25 B | 32.768 tokens | Apache 2.0 | Hugging Face, muy usado |
| Qwen/Qwen2.5-7B-Instruct | 7,62 B | 32.768 tokens | Apache 2.0 | Hugging Face, muy usado |

Frente a estas alternativas, el modelo de jackysnake no aporta ventajas documentadas en contexto, licencia ni rendimiento; su interes es exclusivamente experimental. Los datos de rendimiento comparativo no estan disponibles.

## Limitaciones y advertencias

- Model card practicamente vacia: no se documentan usos previstos, limitaciones ni evaluacion, lo que impide validar su calidad.
- Sin benchmarks ni resultados de evaluacion publicados; no hay evidencia de que el ajuste mejore al modelo base.
- Riesgo elevado de alucinacion y de degradacion del comportamiento Instruct original tras el SFT, especialmente por el ajuste sobre datos medicos sin validacion clinica.
- No debe usarse en contextos clinicos, sanitarios ni de decision medica sin supervision experta.
- Licencia `other`: hereda las restricciones de la licencia de Meta Llama 3, que incluye condiciones de uso comercial y de atribucion; revisar antes de cualquier despliegue.
- Idiomas soportados no documentados; el comportamiento multilingue puede diferir del modelo base.
- Sin descargas ni validacion por la comunidad; no recomendado para produccion.
- El nombre y la model card indican que es una ejecucion de depuracion, no un modelo final.

## Enlaces

- Hugging Face: https://huggingface.co/jackysnake/llama_debug_lm_stage1_sft
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- LLaMA-Factory (herramienta de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- Licencia Llama 3: https://llama.meta.com/llama3/license/
