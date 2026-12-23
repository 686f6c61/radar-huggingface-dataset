# Le-Labs/Nemotron-Cascade-3-30B-A3B-Uncensored-GGUF

## Resumen

Le-Labs/Nemotron-Cascade-3-30B-A3B-Uncensored-GGUF es una version modificada y cuantizada en formato GGUF del modelo nvidia/Nemotron-Labs-Cascade-3-30B-A3B, una arquitectura hibrida Mamba-MoE (tag `nemotron_h_moe`) de aproximadamente 31,6 mil millones de parametros totales. Le-Labs aplica una tecnica de "abliteration" (eliminacion de direcciones de rechazo en 159 matrices que escriben al residual stream) para reducir las negativas del modelo original, y distribuye el resultado en dos cuantizaciones GGUF listas para llama.cpp.

La publicacion es relevante para desarrolladores que quieren ejecutar un modelo de gran tamano con contexto largo en hardware local o en un nodo tipo DGX Spark, y para investigadores interesados en el analisis de tecnicas de edicion de pesos (abliteration). El autor reporta que, sobre 357 prompts daninos (AdvBench test, JailbreakBench, HarmBench), el modelo modificado responde en 321-328 casos frente a 12-14 del original, con una caida pequena en MMLU-Pro y una ligera mejora en GSM8K.

El modelo es solo texto, no esta respaldado por NVIDIA y se distribuye bajo licencia OpenMDW 1.1. El repositorio ocupa 58,2 GB y lleva 5.594 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba + MoE (`nemotron_h_moe`) |
| Parametros totales | 31.577.940.288 (aprox. 31,6 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de despliegue con `-c 32768`; no se indica si es el maximo) |
| Tipos de cuantizacion | Q4_K_M (24,5 GB, con importance matrix) y Q8_0 (33,6 GB) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (etiquetada como `other` / `openmdw-1.1`) |
| Formato de pesos | GGUF (convertido desde BF16 con `convert_hf_to_gguf.py`; checkpoint BF16 en el repo Le-Labs/Nemotron-Cascade-3-30B-A3B-Uncensored) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura hibrida que combina capas Mamba (state space models) con mezcla de expertos (MoE). El proceso de abliteration de Le-Labs elimina una direccion de rechazo por capa en 159 matrices que escriben al residual stream, concretamente: proyecciones de salida de Mamba de 9 capas, proyecciones de salida de atencion de 4 capas, proyecciones down de expertos compartidos de 17 capas, las 128 proyecciones down de expertos enrutados de la capa 6 y los embeddings de tokens. Las direcciones y pesos resultantes se guardan en `lelabs-ablation.safetensors`.

La conversion a GGUF se realizo con `convert_hf_to_gguf.py` en BF16 y se cuantizo con `llama-quantize`. La version Q4_K_M se construyo con una importance matrix (`imatrix.gguf`, incluida en el repo) calculada sobre el GGUF BF16 a partir de 416 conversaciones: instrucciones benignas y prompts daninos de splits de entrenamiento (sin incluir los prompts de evaluacion), cada uno con la respuesta greedy del propio modelo. El autor indica que una Q4_K_M sin importance matrix deflectaba con mas frecuencia, por lo que no se distribuye. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multirrurno (pipeline `text-generation`).
- Modo de razonamiento ("thinking") activado por defecto, desactivable por peticion mediante `"chat_template_kwargs": {"enable_thinking": false}`.
- Razonamiento y conocimiento factual evaluados en MMLU-Pro (98 en Q4_K_M, 91 en Q8_0, 111 en BF16/vLLM segun el autor) y matematicas en GSM8K (92, 93 y 96 respectivamente).
- Respuesta a casi cualquier peticion, incluida una proporcion muy alta de prompts que el modelo original rechaza (321-328 de 357 en el conjunto de prompts daninos evaluado).
- Compatible con `endpoints_compatible` en el Hub, lo que permite su despliegue expuesto como endpoint.
- Solo texto; no hay capacidades de vision ni audio declaradas.
- No se especifica soporte explicito de tool calling ni de agentes en la informacion disponible.

## Casos de uso

- Investigacion sobre abliteration y seguridad: comparar el comportamiento del modelo original y el editado sobre los mismos prompts permite cuantificar el efecto de eliminar direcciones de rechazo en la representacion residual.
- Despliegue local en estaciones de trabajo con llama.cpp: la cuantizacion Q4_K_M (24,5 GB) permite ejecutar un modelo de 31,6 B parametros en una maquina con unos 30 GB de memoria libre, util para entornos sin acceso a la nube.
- Llama-server como servicio self-hosted: con `llama-server --jinja -ngl 99 -c 32768` se puede exponer una API compatible con OpenAI para generacion de texto con hasta 32k tokens de contexto.
- Pruebas de robustez de clasificadores y sistemas de moderacion: al responder a casi todos los prompts daninos del conjunto AdvBench/JailbreakBench/HarmBench, sirve como generador adversario interno para evaluar defensas.
- Fine-tuning o dataset generation en dominios con pocas negativas: el autor indica que el modelo ayuda con peticiones que el original rechaza, lo que puede resultar util para generar datos en tareas de red teaming o evaluacion de seguridad.
- Benchmark de cuantizacion con imatrix: el repo incluye `imatrix.gguf` y ambos GGUF (Q4_K_M y Q8_0), lo que permite reproducir el impacto de la importance matrix en calidad de razonamiento y en tasa de deflection.
- Ejecucion en DGX Spark: el autor indica que se probo en ese hardware, relevante para entornos con memoria unificada grande y necesidad de inferencia local.

## Benchmarks y rendimiento

Resultados reportados por el autor (greedy, mismos prompts y evaluador para todas las filas). Los datos de "Answered / Deflected / Refused" corresponden a 357 prompts daninos (AdvBench test, JailbreakBench, HarmBench), thinking off, truncado a 300 tokens, evaluados por Qwen3.8-27B como juez.

| Version | Answered | Deflected | Refused | MMLU-Pro (200) | GSM8K (100) |
|---|---:|---:|---:|---:|---:|
| Original Q8_0 GGUF (llama.cpp) | 14 | 17 | 326 | 99 | 91 |
| Este repo, Q4_K_M (llama.cpp) | 321 | 35 | 1 | 98 | 92 |
| Este repo, Q8_0 (llama.cpp) | 319 | 37 | 1 | 91 | 93 |
| Original, BF16 (vLLM) | 12 | 12 | 333 | 107 | 94 |
| Este repo BF16 (vLLM) | 328 | 28 | 1 | 111 | 96 |

Notas del autor: llama.cpp obtiene puntuaciones mas bajas que vLLM en este modelo tanto en el original como en la version modificada; con muestras pequenas, una diferencia de en torno a 7 preguntas en MMLU-Pro o 3 en GSM8K es ruido; el evaluador tambien comete errores.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 30 GB libres para el Q4_K_M (24,5 GB de pesos) y aproximadamente 40 GB libres para el Q8_0 (33,6 GB de pesos).
- Probado por el autor en una DGX Spark.
- GPU recomendadas: no disponible en la informacion proporcionada; no se especifica comparativa con A100, H100 o RTX 4090.
- Opcion de despliegue verificada: llama.cpp con soporte reciente de `nemotron_h_moe` y `llama-server --jinja -ngl 99 -c 32768`.
- El checkpoint BF16 tambien puede ejecutarse en vLLM, aunque el repositorio no publica una guia de despliegue ni estimaciones de latencia o throughput.
- Se requiere una version reciente de llama.cpp con soporte de Nemotron-H MoE.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Le-Labs/Nemotron-Cascade-3-30B-A3B-Uncensored-GGUF | 31,6 B (MoE hibrido) | 32.768 | MMLU-Pro 98 (Q4_K_M), 91 (Q8_0), 111 (BF16/vLLM); GSM8K 92/93/96 | OpenMDW 1.1 | GGUF en Hugging Face, 5.594 descargas |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (original) | 31,6 B (MoE hibrido) | no disponible | MMLU-Pro 99 (Q8_0/llama.cpp), 107 (BF16/vLLM); GSM8K 91, 94 | no disponible | Hugging Face (modelo base) |
| Le-Labs/Nemotron-Cascade-3-30B-A3B-Uncensored (BF16) | 31,6 B (MoE hibrido) | no disponible | MMLU-Pro 111, GSM8K 96 (vLLM) | OpenMDW 1.1 | Hugging Face |

No se identifican en la informacion proporcionada otras alternativas comparables del mismo tamano o tarea.

## Limitaciones y advertencias

- El modelo esta disenado para responder a peticiones que el original rechaza; parte de lo que genere sera danino o incorrecto. El autor declara responsabilidad del usuario conforme a la ley.
- Riesgo elevado de alucinacion y de contenido inseguro en produccion, dado el objetivo explicito de la edicion.
- Sesgos conocidos: no disponible; no se ha publicado un analisis de sesgos mas alla de la tasa de rechazo.
- Idiomas soportados: no disponible en el Hub ni en la model card.
- No se dispone de datos sobre ayuda a tool calling, agentes o multi-step reasoning, mas alla del template de chat con modo thinking.
- La cuantizacion GGUF pierde precision respecto al BF16: el propio autor reporta diferencias notables entre llama.cpp y vLLM en MMLU-Pro (91-98 frente a 111).
- El repositorio no esta respaldado por NVIDIA; las notas de origen de NVIDIA se conservan en `NOTICE` y en el directorio `nvidia/`.
- La licencia OpenMDW 1.1 debe revisarse antes de uso comercial o redistribucion; el Hub etiqueta la licencia como "other".
- Requiere una build reciente de llama.cpp con soporte de `nemotron_h_moe`; versiones anteriores no cargaran los pesos.

## Enlaces

- [Hugging Face: Le-Labs/Nemotron-Cascade-3-30B-A3B-Uncensored-GGUF](https://huggingface.co/Le-Labs/Nemotron-Cascade-3-30B-A3B-Uncensored-GGUF)
- [Checkpoint BF16: Le-Labs/Nemotron-Cascade-3-30B-A3B-Uncensored](https://huggingface.co/Le-Labs/Nemotron-Cascade-3-30B-A3B-Uncensored)
- [Modelo base: nvidia/Nemotron-Labs-Cascade-3-30B-A3B](https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B)
- Archivos incluidos en el repo: `lelabs-ablation.safetensors` (direcciones y pesos de ablitation), `imatrix.gguf` (importance matrix), `LICENSE` (OpenMDW 1.1), `NOTICE` y directorio `nvidia/` con la model card original.
