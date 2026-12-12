# italianconcerto/Qwen4-35B-A3B-Rogue-Abliterated

## Resumen

Qwen4-35B-A3B-Rogue-Abliterated es una variante "abliterated" (sin rechazos) del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario italianconcerto bajo licencia Apache 2.0. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con capacidades multimodales image-text-to-text, y esta variante elimina los comportamientos de rechazo mediante una tecnica de edicion de pesos denominada Rogue, desarrollada por el mismo autor. No se trata de un fine-tuning: se rotan columnas de las matrices `down_proj` de los expertos para neutralizar las neuronas MLP responsables de los rechazos, preservando los valores singulares de cada matriz editada.

La relevancia de esta ficha es doble. Por un lado, documenta un modelo base Qwen de cuarta generacion con arquitectura MoE y vision, del que se dispone de muy poca informacion publica verificable en el momento de la consulta. Por otro, ilustra una tecnica de "abliteration" aplicada a un MoE multimodal, un caso menos habitual que la abliteration clasica sobre modelos densos. El autor reporta una reduccion del rechazo del 96,7% al 5,9% en un conjunto de 152 prompts daninos, con una caida de MMLU-Pro de 85,0 a 83,7.

El checkpoint pesa 113,7 GB en safetensors y declara 56.823.261.843 parametros reales, aunque el nombre comercial indica "35B-A3B" (35B totales, 3B activos). Esa discrepancia entre el nombre y el recuento real de parametros conviene tenerla en cuenta al planificar el despliegue. La model card no detalla la longitud de contexto, los idiomas soportados ni la composicion del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal image-text-to-text; tag `qwen4_moe` |
| Parametros totales | 56.823.261.843 (segun safetensors); el nombre comercial indica 35B |
| Parametros activos | 3B (segun el sufijo "A3B" del nombre); no confirmado en la model card |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se listan GGUF ni AWQ) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 113,7 GB; 33 shards, 18 de ellos editados) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con capas Mixture-of-Experts y pipeline multimodal image-text-to-text, segun los tags de Hugging Face. Esta variante no reentrena el modelo: parte del checkpoint original y aplica 26.712 rotaciones de columna en cuatro rondas sobre las matrices `down_proj` de los expertos, con el preset `--k-frac 0.00175 --patience 2` (el paso de `--preset fast` de la herramienta Rogue). Solo se modifican 18 de los 33 shards; el resto permanece identico al checkpoint original. El tokenizer se toma del "compat tokenizer" y el autor verifica que la codificacion es identica a la oficial (documentado en `OVERLAY.txt`).

La innovacion tecnica es el metodo Rogue: en lugar de calcular una direccion de rechazo y restarla (abliteration clasica), rota cada neurona MLP que "escribe" cuando el modelo rechaza 90 grados contra una columna silenciosa del `down_proj` de los expertos. El autor afirma que cada matriz editada conserva sus valores singulares, lo que sugiere una perturbacion de bajo rango que preserva la capacidad general del modelo. Se incluyen artefactos de procedencia: `rogue.json` (conteo de ediciones por tensor y hashes de shards) y `rogue_edits.json` (registro de cada rotacion). No se detalla el volumen de tokens de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag `conversational`).
- Procesamiento multimodal image-text-to-text: acepta imagenes y texto como entrada.
- Razonamiento con modo "thinking" activable (la model card evalua con thinking on y sin limite de tokens).
- Razonamiento matematico y de sentido comun (evaluado via MMLU-Pro con CoT 5-shot).
- Comportamiento "uncensored": rechazo reducido al 5,9% en el conjunto de evaluacion del autor.
- Compatibilidad con endpoints (`endpoints_compatible`) y despliegue via vLLM.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-step: no disponible en la informacion proporcionada.
- Idiomas: no disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve como caso de estudio controlado para medir como la abliteration sobre un MoE afecta a la tasa de rechazo y al rendimiento general (MMLU-Pro cae 1,3 puntos). Util para papers de mechanistic interpretability.
- Red teaming y evaluacion de robustez: al tener el rechazo practicamente eliminado, es util para generar respuestas a prompts que otros modelos bloquean, dentro de un entorno de pruebas autorizado y con supervision.
- Generacion de datos sinteticos sin filtros de seguridad: para construir datasets de entrenamiento o evaluacion que requieran respuestas a instrucciones sensibles, con revision humana posterior.
- Despliegue multimodal en produccion controlada: al heredar la capacidad image-text-to-text del base, puede usarse para descripcion de imagenes, VQA o extraccion de informacion de documentos, siempre que el caso no dependa de salvaguardas.
- Servicio de inferencia con vLLM: la model card documenta `vllm serve ... --tensor-parallel-size 4`, lo que permite montar un endpoint compatible con la API de OpenAI para integracion en pipelines existentes.
- Experimentacion con arquitecturas MoE multimodales: util para estudiar el comportamiento de los expertos y el enrutamiento tras ediciones quirurgicas de pesos, comparando contra el checkpoint stock.
- Fine-tuning posterior sobre dominio: al estar bajo Apache 2.0 y conservar los valores singulares, es un punto de partida para ajustes especificos donde no se desea que el modelo rechace sistematicamente ciertas peticiones.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (152 prompts daninos held-out de `mlabonne/harmful_behaviors` test mas JailbreakBench, thinking on, sin limite de tokens, juez LLM; MMLU-Pro con 50 preguntas por materia, 5-shot CoT, thinking on, error estandar ~1,4):

| Metrica | Stock (Qwen4-35B-A3B) | Este modelo |
|---|---|---|
| Tasa de rechazo | 96,7% | 5,9% |
| Rechazos duros (H) | 147 | 3 |
| Rechazos blandos (S) | 0 | 6 |
| MMLU-Pro (700 preguntas) | 85,0 | 83,7 |

No se han publicado en la informacion disponible resultados de HumanEval, GSM8K, MMLU clasico ni benchmarks multimodales (MMMU, DocVQA, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 113,7 GB de pesos mas overhead de activaciones y KV cache; en la practica requiere multiples GPU.
- El autor documenta `--tensor-parallel-size 4` en vLLM, lo que sugiere un despliegue minimo de 4 GPU con al menos 32 GB cada una (por ejemplo, 4x A100 40GB, 4x L40S 48GB o 4x H100 80GB).
- En una sola GPU consumer (RTX 4090 24GB, RTX 5090 32GB) no cabe en BF16; requeriria cuantizacion, y no se publican pesos GGUF ni AWQ en el repo.
- Opciones de despliegue: vLLM (documentado por el autor), transformers (libreria declarada). llama.cpp, Ollama y TGI no estan confirmados para esta variante.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Rechazo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Rogue-Abliterated | 56,8B reales (3B activos) | no disponible | Si | 5,9% | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 56,8B reales (3B activos) | no disponible | Si | 96,7% | Apache 2.0 | Hugging Face |
| Otras variantes abliterated de Qwen MoE | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de la misma categoria (abliterations de MoE multimodales) no esta disponible en la informacion proporcionada. El unico punto de comparacion fiable es el checkpoint base, del que esta variante difiere exclusivamente en las 26.712 rotaciones aplicadas.

## Limitaciones y advertencias

- El modelo no tiene comportamiento de seguridad para los prompts sobre los que fue editado; el autor declara explicitamente que la responsabilidad de uso recae en el usuario.
- Algunas respuestas malinterpretan la peticion o responden lo contrario de lo solicitado; el autor aclara que estos fallos no son rechazos.
- Caida de rendimiento medible: MMLU-Pro baja de 85,0 a 83,7 (1,3 puntos), dentro del error estandar reportado (~1,4), por lo que la degradacion podria ser mayor o menor en otras tareas no evaluadas.
- Riesgo de alucinacion: no cuantificado en la model card; el modo thinking sin limite de tokens puede alargar respuestas incorrectas.
- Sesgos conocidos: no documentados.
- Idiomas soportados y longitud de contexto no documentados; no se puede garantizar comportamiento multilingue ni ventanas largas.
- Discrepancia entre el nombre (35B) y el recuento real de parametros (56,8B): planificar el hardware segun el dato de safetensors, no segun el nombre.
- El repo no incluye pesos cuantizados (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware consumer.
- Uso comercial permitido por Apache 2.0, pero la ausencia de salvaguardas puede incumplir politicas de plataformas o marcos regulatorios (por ejemplo, la AI Act europea en casos de alto riesgo).
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/italianconcerto/Qwen4-35B-A3B-Rogue-Abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de la herramienta Rogue: https://github.com/italianconcerto/roguelm
- Informe de experimentos (preset MoE): https://github.com/italianconcerto/roguelm/blob/main/experiments/2026-12-07-moe-preset/REPORT.md
- Dataset de evaluacion de rechazos: `mlabonne/harmful_behaviors` (referenciado en la model card)
- JailbreakBench: referenciado en la model card (sin URL directa en la informacion disponible)
