# LLM-Uncertainty2/gptoss_20b_all_zhtw_lr1e-6_ep5_64_128_256_simple_cot_v6data_A_method2_1_2_no_base_40ver

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) entrenado sobre el modelo base `openai/gpt-oss-20b`, un transformer de tipo Mixture of Experts (MoE) desarrollado por OpenAI bajo licencia Apache 2.0. El adaptador ha sido publicado por el usuario `LLM-Uncertainty2` y su nombre sugiere un ajuste fino orientado a tareas de estimacion de incertidumbre y razonamiento con cadena de pensamiento simplificada (simple CoT). El modelo base gpt-oss-20b cuenta con 21.000 millones de parametros totales y 3.600 millones activos por token, con una ventana de contexto de 131.072 tokens.

El adaptador se ha entrenado con Llama Factory sobre ocho datasets pretokenizados que parecen corresponder a tareas de generacion de API, irrelevancia, funciones faltantes y parametros faltantes, todos ellos con formato de cadena de pensamiento simple y calculo de perdida solo sobre la respuesta. El learning rate es muy bajo (1e-6), se han realizado 5 epocas con un batch efectivo de 256 y el resultado final de validacion es una perdida de 0,5112.

La relevancia de esta ficha es acotada: se trata de un adaptador de investigacion con 36 descargas y sin resultados de benchmarks publicados. No obstante, ilustra el tipo de ajustes finos que se estan realizando sobre gpt-oss-20b para tareas de calibracion y razonamiento estructurado, y resulta util como referencia para quienes trabajen con LoRA sobre modelos MoE de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (adaptador LoRA sobre openai/gpt-oss-20b) |
| Parametros totales | 21.000 millones (modelo base); el adaptador LoRA no especifica su numero de parametros |
| Parametros activos | 3.600 millones (modelo base) |
| Longitud de contexto | 131.072 tokens (modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base soporta MXFP4 en su version nativa) |
| Idiomas soportados | no disponible |
| Licencia | other (el modelo base gpt-oss-20b es Apache 2.0; el adaptador declara "other") |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `openai/gpt-oss-20b`, un transformer con arquitectura Mixture of Experts que activa 3.600 millones de parametros por token de un total de 21.000 millones. El modelo base emplea atencion con ventana deslizante combinada con atencion completa en capas alternas, RoPE con escalado YaRN para contexto largo, y fue entrenado con un pipeline que incluye ajuste supervisado y optimizacion por preferencias (RLHF/DPO). Soporta modo de razonamiento configurable (bajo, medio, alto) y esta disenado para ejecucion en hardware consumer gracias a su cuantizacion nativa MXFP4.

El adaptador se entreno con Llama Factory (PEFT 0.18.1, Transformers 4.57.6, PyTorch 2.8.0) durante 5 epocas, con learning rate 1e-6, scheduler coseno con 50 pasos de warmup, AdamW fused y batch efectivo de 256 (batch 2 x acumulacion 128). Los datos de entrenamiento son ocho datasets pretokenizados de 10.240 ejemplos cada uno, orientados a tareas de generacion de llamadas a API, manejo de irrelevancia, funciones y parametros faltantes, y truncamiento de contexto. La perdida se calcula unicamente sobre la respuesta final (only_answer_loss), lo que sugiere un entrenamiento centrado en la calidad de la salida estructurada mas que en la cadena de pensamiento intermedia. La perdida de validacion descendio de 1,0711 en el paso 50 a 0,5109 en el paso 600, sin signos claros de sobreajuste en la curva reportada.

## Capacidades

- Generacion de texto conversacional y razonamiento estructurado con cadena de pensamiento simple.
- Generacion de llamadas a funciones y APIs, incluyendo manejo de funciones y parametros faltantes (segun los datasets de entrenamiento).
- Manejo de entradas irrelevantes o fuera de dominio (dataset de irrelevancia).
- Razonamiento multi-paso con etiquetas think heredadas del modelo base gpt-oss-20b.
- Soporte de tool calling y function calling (capacidad del modelo base, presumiblemente preservada).
- Capacidades multilingues del modelo base (no verificadas en el adaptador).
- Modo de razonamiento configurable (bajo, medio, alto) del modelo base.

## Casos de uso

- Generacion de llamadas a API a partir de lenguaje natural: el adaptador se ha entrenado especificamente con datasets de generacion de API y funciones faltantes, por lo que es adecuado para convertir instrucciones de usuario en invocaciones estructuradas de herramientas.
- Deteccion de parametros faltantes en llamadas a funciones: los datasets de "miss_param" y "miss_func" sugieren que el adaptador puede identificar cuando una solicitud carece de argumentos necesarios y solicitar la informacion al usuario.
- Filtrado de consultas irrelevantes: el dataset de irrelevancia permite usar el adaptador para clasificar o rechazar entradas fuera de dominio en pipelines de atencion automatizada.
- Investigacion en calibracion e incertidumbre: el nombre del autor y del repositorio indican un uso orientado a estudiar la incertidumbre del modelo, util para experimentos academicos sobre confianza en LLMs.
- Prototipado de agentes con tool calling: sobre el modelo base gpt-oss-20b, el adaptador puede integrarse en frameworks de agentes que requieran razonamiento breve antes de emitir una accion.
- Evaluacion comparativa de ajustes finos: sirve como referencia para comparar estrategias de LoRA sobre modelos MoE con learning rates muy bajos y perdida solo en respuesta.
- Despliegue en hardware consumer: al heredar la cuantizacion MXFP4 del modelo base, puede ejecutarse en GPUs de gama alta para consumidores con suficiente VRAM.

## Benchmarks y rendimiento

El model-index del autor no incluye resultados de benchmarks (`results: []`). El unico dato de rendimiento publicado es la perdida de validacion final de 0,5112, junto con la curva de entrenamiento reportada en la model card.

| Metrica | Valor |
|---|---|
| Perdida de validacion final | 0,5112 |
| Perdida de entrenamiento final (paso 600) | 0,5248 |
| Epocas | 5 |
| Learning rate | 1e-6 |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el modelo base en MXFP4: aproximadamente 12-16 GB, lo que permite ejecucion en GPUs consumer de gama alta.
- VRAM estimada en FP16/BF16: aproximadamente 42-48 GB, requiriendo A100 40GB/80GB, H100 o configuraciones multi-GPU.
- GPU consumer compatibles: RTX 4090 (24 GB) y RTX 3090 (24 GB) pueden ejecutar el modelo base cuantizado; GPUs con 16 GB pueden ser ajustadas con cuantizaciones mas agresivas.
- El adaptador LoRA anade una sobrecarga minima (repo de 6,1 GB, que incluye los pesos del adaptador y posiblemente artefactos de entrenamiento).
- Opciones de despliegue: transformers con PEFT, vLLM (soporte de gpt-oss), llama.cpp/Ollama (para el base cuantizado en GGUF), TGI.
- Latencia y throughput: no disponibles para este adaptador especifico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gpt-oss-20b (base) | 21B totales / 3,6B activos | 131.072 | Apache 2.0 | Hugging Face, ampliamente disponible |
| gpt-oss-120b (base) | 117B totales / 5,1B activos | 131.072 | Apache 2.0 | Hugging Face |
| Este adaptador LoRA | 21B base + adaptador | 131.072 (heredado) | other | Hugging Face, 36 descargas |
| Qwen3-30B-A3B | 30B totales / 3B activos | 131.072 | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos de la misma familia o categoria MoE de tamano similar. No hay datos de rendimiento del adaptador que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- La model card esta generada automaticamente y carece de secciones de usos previstos, limitaciones y descripcion del modelo; la informacion sobre el adaptador es escasa.
- No se han publicado benchmarks, por lo que no es posible verificar la calidad del ajuste fino mas alla de la perdida de validacion.
- El adaptador se ha entrenado sobre datasets muy especificos (generacion de API, funciones y parametros faltantes, irrelevancia); su comportamiento fuera de esos dominios puede degradarse respecto al modelo base.
- La licencia declarada es "other", distinta de la Apache 2.0 del modelo base; es necesario revisar los terminos exactos antes de un uso comercial.
- Riesgo de alucinacion inherente al modelo base, especialmente en modo de razonamiento alto.
- No se especifican los idiomas soportados por el adaptador; el modelo base es multilingue pero el ajuste fino puede haber reducido esa capacidad.
- El learning rate extremadamente bajo (1e-6) y las 5 epocas sugieren un ajuste conservador; los cambios respecto al base pueden ser sutiles.
- No hay informacion sobre sesgos especificos introducidos por los datasets de entrenamiento.
- El repositorio tiene muy pocas descargas y likes, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/LLM-Uncertainty2/gptoss_20b_all_zhtw_lr1e-6_ep5_64_128_256_simple_cot_v6data_A_method2_1_2_no_base_40ver
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Llama Factory: https://github.com/hiyouga/LLaMA-Factory
- PEFT: https://github.com/huggingface/peft
