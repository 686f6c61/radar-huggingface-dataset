# huihui-ai/Qwen4-35B-A3B-ZhStyle-MLFix-Merged

## Resumen

huihui-ai/Qwen4-35B-A3B-ZhStyle-MLFix-Merged es un modelo derivado de Qwen/Qwen4-35B-A3B, desarrollado por huihui-ai, que se obtiene al fusionar dos LoRA sobre el modelo base: Qwen4-35B-A3B-Multilingual-Fix-LoRA (de LPFchan) y Qwen4-35B-A3B-ZhStyle-LoRA (de komeijishiki). El objetivo declarado por el autor es corregir el problema de intrusion aleatoria de palabras en ingles en las salidas del modelo base, especialmente en conversaciones multi-turno en chino.

El modelo conserva la arquitectura MoE del Qwen4-35B-A3B (con expertos compartidos y atencion lineal en algunas capas) y la licencia Apache 2.0 del original. Es relevante para desarrolladores que necesitan mantener coherencia linguistica en chino en produccion, donde el modelo base muestra fugas de vocabulario ingles en prosa. El pipeline declarado es image-text-to-text, lo que indica que el modelo base tiene capacidades multimodales (vision), aunque las modificaciones de las LoRA se aplican sobre la parte de lenguaje.

El modelo tiene 267 descargas y 9 likes en Hugging Face, con un tamano de repositorio de 113.7 GB. No se dispone de informacion sobre el numero de parametros totales ni activos en la model card, por lo que se indica como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con atencion lineal y expertos compartidos |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se menciona un max-context configurado de 262144 en un test comunitario, pero no se confirma como oficial) |
| Tipos de cuantizacion | no disponible (se menciona conversion a NVFP4 via Basalt en un test comunitario) |
| Idiomas soportados | no disponible (el modelo esta orientado a chino e ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un modelo Mixture of Experts (MoE) con atencion lineal en determinadas capas y expertos compartidos. La model card indica que la fusion de las dos LoRA modifica unicamente `lm_head` y los parametros siguientes: `linear_attn.out_proj`, `self_attn.k_proj`, `self_attn.o_proj`, `self_attn.q_proj`, `self_attn.v_proj`, `mlp.gate`, `mlp.shared_expert.down_proj`, `mlp.shared_expert.gate_proj` y `mlp.shared_expert.up_proj`. La parte de expertos no fue modificada.

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Las LoRA fusionadas provienen de dos repositorios: LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA (orientada a corregir el multilingue) y komeijishiki/Qwen4-35B-A3B-ZhStyle-LoRA (orientada al estilo en chino). La model card no detalla los hiperparametros de entrenamiento de las LoRA ni el proceso de fusion.

## Capacidades

- Generacion de texto conversacional con soporte de modo de razonamiento (etiquetas think, segun la model card).
- Capacidades multimodales de vision (pipeline image-text-to-text), heredadas del modelo base.
- Conversaciones multi-turno en chino con reduccion de fugas de palabras en ingles en prosa (segun tests comunitarios).
- Soporte de tool calling y function calling: no disponible (no se menciona en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se menciona explicitamente).
- Capacidades multilingues: no disponible (el modelo esta orientado a chino e ingles).

## Casos de uso

- Roleplay y conversacion multi-turno en chino: el modelo esta disenado para mantener coherencia linguistica en chino durante conversaciones largas, evitando la intrusion de palabras en ingles que presenta el modelo base. Es adecuado para aplicaciones de chat donde la pureza del idioma es critica.
- Atencion al cliente en chino: puede gestionar conversaciones multi-turno con contexto largo (se ha probado hasta ~55.8K tokens en un test comunitario) y mantener el idioma sin fugas, lo que reduce la necesidad de post-procesado.
- Generacion de contenido creativo en chino: la LoRA ZhStyle ajusta el estilo de escritura en chino, adecuado para redaccion de ficcion, guiones o contenido editorial donde se requiere un registro concreto.
- Sistemas de dialogo con personajes multiples: el test comunitario Case 2 (Multi-Character RP) muestra 0 fugas en 10 turnos, lo que lo hace util para aplicaciones de roleplay con varios personajes.
- Integracion en pipelines de transformers: la model card incluye codigo de ejemplo para cargar el modelo con `AutoModelForCausalLM` y `AutoTokenizer`, lo que facilita su despliegue en entornos Python con Hugging Face.
- Evaluacion de calidad linguistica: puede usarse como referencia para comparar la incidencia de fugas de idioma frente al modelo base en tareas de generacion en chino.

## Benchmarks y rendimiento

La model card incluye resultados de tests comunitarios realizados por @ShaoYang1537 (no verificados por el mantenedor) sobre el modelo convertido a NVFP4 via Basalt, con temperature=1.0, top_p=0.95, top_k=20 y thinking habilitado:

| Benchmark | Modelo | Turnos / Contexto alcanzado | Fugas de palabras en ingles (prosa) | Fugas de etiqueta think | Fugas de script extranjero | Em-dashes (——) |
|---|---|---|---|---|---|---|
| Case 1: Daily Chinese RP | Qwen4-35B-A3B oficial | 25 turnos | 1 turno (tea, percent) | 0 / 25 | 0 / 25 | 29 |
| Case 1: Daily Chinese RP | ZhStyle-MLFix-Merged | 25 turnos | 0 / 25 | 0 / 25 | 0 / 25 | 12 (-59%) |
| Case 2: Multi-Character RP | ZhStyle-MLFix-Merged | 10 turnos | 0 / 10 | 0 / 10 | 0 / 10 | 3 |
| Test comunitario de 200 turnos | ZhStyle-MLFix-Merged | 200 turnos (~55.8K ctx) | 0 / 200 | 4 / 200 | 0 / 200 | 163 (0.81/turno) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio es de 113.7 GB, pero no se especifica el numero de parametros ni la precision de los pesos.
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: transformers (segun la model card, con codigo de ejemplo usando `AutoModelForCausalLM` y `device_map="auto"`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| huihui-ai/Qwen4-35B-A3B-ZhStyle-MLFix-Merged | no disponible | no disponible | apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | apache-2.0 | Hugging Face |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible (no se evalua en la model card).
- Limitaciones de contexto o idioma: el modelo esta orientado a chino e ingles; no se especifican otros idiomas. El contexto maximo oficial no esta confirmado (el test comunitario uso un max-context configurado de 262144 pero solo alcanzo ~55.8K tokens).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen/Qwen4-35B-A3B.
- Caveats para produccion: los benchmarks presentados son tests comunitarios no verificados por el mantenedor; el modelo fue convertido a NVFP4 para dichos tests, por lo que el rendimiento en otras precisiones puede variar. La model card no detalla el proceso de fusion de las LoRA ni los datos de entrenamiento. El modelo no es una version abliterated (se indica explicitamente en la model card).

## Enlaces

- Hugging Face: https://huggingface.co/huihui-ai/Qwen4-35B-A3B-ZhStyle-MLFix-Merged
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA multilingue: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- LoRA de estilo en chino: https://huggingface.co/komeijishiki/Qwen4-35B-A3B-ZhStyle-LoRA
- Discusion del test de 200 turnos: https://huggingface.co/huihui-ai/Qwen4-35B-A3B-ZhStyle-MLFix-Merged/discussions/1
- Ejemplos de multi-turno en chino: https://huggingface.co/huihui-ai/Qwen4-35B-A3B-ZhStyle-MLFix-Merged/blob/main/examples/zh_multi_turn_examples.md
- Modelo abliterated relacionado: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
