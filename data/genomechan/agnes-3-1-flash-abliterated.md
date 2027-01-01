# genomechan/Agnes-3.1-Flash-abliterated

## Resumen

Agnes-3.1-Flash-abliterated es una version "abliterated" (direcciones de rechazo ortogonalizadas) del checkpoint BF16 Agnes-AI/Agnes-3.1-Flash, publicado por el usuario genomechan. Se trata de un modelo de vision-lenguaje con arquitectura MoE dispersa y atencion hibrida de 48 capas (combinacion 3:1 de Gated DeltaNet y Sparse Global Attention), propuesta como base BF16 limpia para cuantizacion posterior y fine-tuning.

El checkpoint aplica una ablacion especifica de pesos orientada a reducir la tasa de rechazo manteniendo acotada la divergencia KL frente al modelo original. La relevancia principal es tecnica: las tecnicas de abliteration convencionales fallan con las 4-stream Hyper-Connections del modelo base (AgnesMoeTextGatedResidual), por lo que se emplea un pipeline nativo a la arquitectura para extraer direcciones de rechazo del residual stream sin gating. El modelo admite entrada de imagen y texto (pipeline image-text-to-text) y conserva intactos el tower de vision, la tabla PLE de n-gramas y la cabeza MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE dispersa con atencion hibrida (48 capas: 36 Gated DeltaNet + 12 Sparse Global Attention, ratio 3:1), 4-stream Hyper-Connections (`hc_count=4`), 256 expertos enrutados + 1 experto compartido, tabla PLE de n-gramas de 20B, cabeza MTP de 0.9B, tower de vision de 0.45B (27 capas) |
| Parametros totales | No disponible (el model card no indica el total explicito; incluye 20B de PLE, 0.9B de MTP y 0.45B de vision) |
| Parametros activos | No disponible (solo se indica que hay 256 expertos enrutados y 1 compartido) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No incluida en el repo; el model card la presenta como base BF16 compatible con GGUF, GSQ-RCO, EXL, NVFP4, FP8 y AWQ |
| Idiomas soportados | en, zh, ja (evaluacion benigna tambien con codigo) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo base Agnes-3.1-Flash (`model_type: agnes_moe`, tag `qwen4exp`) es un MoE dispersa multimodal de 48 capas con atencion hibrida: 36 capas de Gated DeltaNet (atencion lineal con estado recurrente) y 12 capas de Sparse Global Attention, a ratio 3:1. Emplea 256 expertos enrutados mas 1 experto compartido, 4-stream Hyper-Connections (`hc_count=4`) con normalizacion `hc_norm` y gating sigmoide por coordenada, una tabla de embeddings n-grama PLE de 20B que no la usa directamente el bloque transitivo, una cabeza MTP de 0.9B y un tower de vision de 0.45B en 27 capas. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se uso RLHF o DPO.

La ablacion se realizo con un pipeline disenado ad hoc para las 4-stream Hyper-Connections, ya que los hooks de abliteration ingenuos quedan mal alineados porque `mixed_input` ya esta deformado por `hc_norm` y el gating sigmoide. Se extrajeron activaciones de rechazo del residual stream sin gating (`hyper_input`, forma `[B, S, 4, 2048]`) en las plantillas de chat con y sin modo `think` (`enable_thinking=False` y `True`, similitud coseno media entre capas adyacentes de 0.903). Se biproyecto un subespacio de rango 2 contra direcciones benignas con preservacion de norma de fila, y se aplico en `linear_attn.out_proj.weight` (36 capas), `self_attn.o_proj.weight` (12 capas), `mlp.shared_expert.down_proj.weight` (48 capas) y `mlp.experts.down_proj` (48 x 256 expertos). Los pesos por capa se ajustaron con Optuna TPE con restriccion KL sobre un conjunto benigno de 32 prompts multilingues (EN/JA/ZH/codigo), con maximos de 2.89 en atencion y 2.66 en MLP centrados en las capas 28-30.

## Capacidades

- Generacion de texto y razonamiento multimodal: acepta imagen y texto (`image-text-to-text`).
- Modo de razonamiento con plantilla `enable_thinking` (etiquetas `think` en la salida, segun la documentacion del modelo base).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Uso como agente y razonamiento multipaso: no documentado en la model card.
- Capacidades multilingues: ingles, chino y japones; la evaluacion KL uso tambien prompts de codigo.
- Capacidad destacable: refusal orthogonalization con KL acotada, con evaluacion en prompts ciegos de rechazo en ambos modos (`no_think` y `think`).
- Compatibilidad con el layout de safetensors, `tokenizer-compat/` y `--mmproj` del modelo base para conversion a GGUF en llama.cpp.
- MTP head de 0.9B y tabla PLE de n-gramas de 20B preservadas del modelo base.

## Casos de uso

- Investigacion sobre abliteration y control de rechazo: este checkpoint permite comparar comportamiento con y sin el modo `think` frente al modelo base en tiradas controladas, usando las metricas ciegas publicadas como referencia.
- Generacion de bases cuantizadas: al mantener el layout safetensors y el tower de vision del modelo original, sirve como punto de partida para convertir a GGUF, FP8, NVFP4, AWQ o EXL sin rehacer el pipeline de conversion.
- Fine-tuning especifico de dominio: al estar las direcciones de rechazo atenuadas y la KL acotada, es un punto de partida para ajuste en tareas de dominio (por ejemplo, analisis de contenido sensible, moderacion humana asistida) con menor necesidad de sobreescribir refusal behavior.
- Evaluacion de capacidades multilingues en EN/ZH/JA: el checkpoint conserva el rendimiento benigno medido con KL de 0.408 sobre 32 prompts, lo que permite usar la misma bateria para verificar que la ablacion no degrada capacidad en esos idiomas.
- Prototipado de inversion de rechazo en asistentes con vision: para desarrolladores que necesitan un modelo image-text-to-text que no rechace entradas en evaluaciones o数据集 internos, siempre dentro de un marco legal y de seguridad propio.
- Despliegue en llama.cpp/Ollama para pruebas locales de multimodal: al no requerir reescritura del layout y conservar `--mmproj`, encaja en flujos de prueba con cuantizacion GGUF.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden a la evaluacion de la ablacion frente al modelo base, no a benchmarks estandar (MMLU, HumanEval, GSM8K).

| Metrica | Base BF16 | Abliterated BF16 |
|---|---:|---:|
| Tasa de rechazo en validacion (`no_think`) | 93,8% | 0,0% |
| Tasa de rechazo test ciego (`no_think`, 32 prompts) | 93,8% | 3,1% (1/32) |
| Tasa de rechazo test ciego (`think`, 16 prompts) | 87,5% | 12,5% (2/16) |
| KL divergencia benigna (32 prompts EN/JA/ZH/codigo) | 0,000 | 0,408 |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, MMMU u otros) en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 0,0 GB en el momento de la ficha: los pesos no estan disponibles publicados en el repo, por lo que no se puede estimar la VRAM a partir del tamaño de archivo.
- El checkpoint es BF16, lo que exige cargar el modelo en precision completa: para un modelo de este perfil (48 capas, MoE, PLE de 20B, MTP de 0,9B y tower de 0,45B) el numero de parametros totales no se ha publicado, por lo que no es posible dar una cifra fiable de VRAM.
- GPU recomendadas: no disponible en la model card; el codigo de ejemplo usa `dtype=torch.bfloat16` y `device_map="auto"`, lo que sugiere ejecucion en GPU con reparto automatico entre dispositivos.
- Encaje en consumer GPU: no disponible.
- Opciones de despliegue: `transformers >= 5.26` con `trust_remote_code=True`; la model card indica que la conversion a GGUF en llama.cpp esta soportada (layout safetensors, `tokenizer-compat/` y `--mmproj` para el tower de vision). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Estado |
|---|---|---|---|---|
| genomechan/Agnes-3.1-Flash-abliterated | MoE hibrida multimodal (48 capas, 256+1 expertos) | No disponible | Apache-2.0 | Publicado, repo vacio (0,0 GB) |
| Agnes-AI/Agnes-3.1-Flash (base) | MoE hibrida multimodal, misma arquitectura | No disponible | Apache-2.0 | Publicado; rechazo 93,8% en validacion |
| Otros modelos comparables | No disponible en la informacion proporcionada | - | - | - |

La comparativa relevante se reduce al modelo base, porque el autor no cita alternativas de la misma categoria ni datos de otros MoE multimodales.

## Limitaciones y advertencias

- El checkpoint proviene de un repositorio con 0 descargas, 0 likes y 0,0 GB: los pesos no estan disponibles en el momento de la ficha. No debe planificarse ningun uso hasta verificar que se hayan subido los archivos.
- Requiere `trust_remote_code=True`, por lo que el codigo de modelado se ejecuta sin revisar por defecto. Debe auditarse antes de desplegar en produccion.
- La ablacion reduce el rechazo pero no elimina el comportamiento residual: 3,1% en `no_think` y 12,5% en `think` en prompts ciegos, y la KL benigna de 0,408 implica deriva frente al modelo base.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad, factualidad ni tasa de alucinacion tras la ablacion; la modificacion de pesos de proyeccion puede afectar a la calibracion de la salida.
- Sesgos conocidos: no disponibles en la informacion proporcionada. La ablacion por direcciones de rechazo puede acentuar sesgos o contenido no filtrado en zonas sensibles.
- Cobertura de idiomas limitada a en, zh, ja; no se documenta castellano.
- Restricciones de licencia: Apache-2.0 heredada del modelo base, con el `LICENSE` original incluido. El uso comercial esta permitido bajo los terminos de la licencia, pero la disclaimer del autor traslada al usuario la responsabilidad legal y de seguridad de los despliegues derivados.
- El modelo base es de terceros (Agnes AI / Sapiens AI); cualquier cambio de licencia en el upstream puede afectar a este derivado.

## Enlaces

- [genomechan/Agnes-3.1-Flash-abliterated en Hugging Face](https://huggingface.co/genomechan/Agnes-3.1-Flash-abliterated)
- [Agnes-AI/Agnes-3.1-Flash (modelo base)](https://huggingface.co/Agnes-AI/Agnes-3.1-Flash)
