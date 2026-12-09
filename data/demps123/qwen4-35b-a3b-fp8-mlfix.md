# demps123/Qwen4-35B-A3B-FP8-MLFix

## Resumen

Qwen4-35B-A3B-FP8-MLFix es un checkpoint fusionado (merged) publicado por el usuario demps123 que parte de Qwen/Qwen4-35B-A3B-FP8, un modelo Mixture-of-Experts de la familia Qwen4 con cuantizacion FP8, y le incorpora directamente en los pesos el adaptador LoRA LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA (v3.2, rango 37). El objetivo del merge es corregir la fuga entre sistemas de escritura (caracteres chinos simplificados sueltos, mezclas de alfabetos y palabras en ingles aleatorias) que el modelo base presenta en mas de 60 idiomas, sin degradar el rendimiento en ingles ni en codigo.

La intervencion es quirurgica: solo se modifica el tensor `lm_head.weight` (248320 x 2048 en bfloat16); el resto de tensores del checkpoint, incluidos los demas del mismo shard, son identicos bit a bit al modelo base. La fusion se calcula como `W_new = W_old + B @ A` en float32 y se vuelve a castear a bfloat16, con `alpha = rank = 37` (escala efectiva 1.0). Como el adaptador solo toca la capa de salida y la cabeza de borrador MTP comparte `output.weight`, la decodificacion especulativa hereda la correccion de forma automatica.

El resultado es relevante para despliegues multilingues en produccion: el arreglo funciona con cualquier runtime (vLLM, TGI, llama.cpp, etc.) sin necesidad de cargar un LoRA aparte, y mantiene la licencia Apache-2.0 del modelo base. El repositorio ocupa 60,2 GB y declara 56.823.261.843 parametros reales en safetensors, aunque el nombre comercial hace referencia a 35B totales y 3B activos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), familia Qwen4, con cabeza MTP para decodificacion especulativa |
| Parametros totales | 56.823.261.843 (segun safetensors); el nombre del modelo indica 35B |
| Parametros activos | 3B (segun el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 en los pesos del checkpoint publicado; el tensor modificado `lm_head.weight` queda en bfloat16 |
| Idiomas soportados | mas de 60 idiomas segun la model card del adaptador; lista concreta no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (33 shards; el shard modificado es `model-00032-of-00033.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de la familia Qwen4 con 35B parametros totales y 3B activos por token, publicado originalmente en FP8. Incluye una cabeza de borrador MTP (multi-token prediction) que comparte `output.weight` con la capa de salida, lo que habilita decodificacion especulativa. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esa informacion no esta disponible en el material proporcionado.

La innovacion de este checkpoint no esta en el entrenamiento sino en el post-procesado: se fusiona el LoRA Multilingual-Fix v3.2 (rango 37, targets solo en `lm_head`, `lora_A` de 37 x 2048 y `lora_B` de 248320 x 37 en bfloat16) directamente sobre los pesos. La fusion se hace en float32 para preservar precision y se vuelve a bfloat16. El adaptador fue entrenado para corregir fugas entre escrituras en mas de 60 idiomas, y al afectar solo a la capa de salida el resto de la red queda intacta, lo que minimiza el riesgo de regresion en capacidades generales.

## Capacidades

- Generacion de texto y razonamiento multilingue en mas de 60 idiomas, con correccion especifica de fugas entre escrituras (chino simplificado suelto, mezclas de alfabetos, palabras en ingles aleatorias).
- Generacion de codigo, presumiblemente preservada segun la model card del adaptador ("keeping English and code output intact").
- Procesamiento image-text-to-text: el pipeline declarado es `image-text-to-text`, lo que implica entrada multimodal de imagen y texto.
- Tool calling / function calling: el ejemplo de despliegue de vLLM incluye `--tool-call-parser qwen4`.
- Razonamiento multi-paso con modo de razonamiento: el ejemplo de vLLM incluye `--reasoning-parser qwen4`.
- Decodificacion especulativa mediante MTP (`num_speculative_tokens: 3`), que acelera la inferencia.
- Soporte de agentes y razonamiento multi-paso, derivado del soporte de tool calling y del parser de razonamiento.

## Casos de uso

- Atencion al cliente multilingue: el modelo puede gestionar conversaciones multi-turno en decenas de idiomas sin las fugas entre escrituras del base, lo que reduce respuestas incoherentes en mercados con alfabetos no latinos (arabe, cirilico, CJK, devanagari).
- Traduccion y localizacion: al corregir la mezcla de sistemas de escritura, es adecuado para pipelines de traduccion automatica donde el base insertaba caracteres chinos o ingleses espurios en el texto de destino.
- Generacion de codigo en produccion: mantiene la salida de codigo intacta y soporta tool calling, por lo que puede integrarse en asistentes de IDE o pipelines de CI/CD que invocan funciones externas.
- Agentes autonomos con herramientas: el soporte de `--tool-call-parser` y `--reasoning-parser` en vLLM permite construir agentes que razonan, llaman APIs y ejecutan pasos multiples.
- Procesamiento de documentos con imagen y texto: el pipeline image-text-to-text permite extraer y razonar sobre contenido de capturas, formularios o PDFs escaneados combinados con instrucciones textuales.
- Despliegue en infraestructura existente sin gestor de LoRA: al estar el adaptador fusionado, cualquier runtime que cargue safetensors (vLLM, TGI, llama.cpp con conversion) obtiene la correccion sin `--enable-lora`.
- Servicio de inferencia de baja latencia: la decodificacion especulativa MTP con 3 tokens de borrador y la cuantizacion FP8 reducen el coste por token en GPUs con soporte FP8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la equivalencia bit a bit de todos los tensores salvo `lm_head.weight` y el SHA256 del shard modificado (`a82da36311b33baeca886e38f6ab4d27cd14472a9fabab21a55cef6842bedce7`), sin metricas de MMLU, HumanEval, GSM8K ni evaluaciones multilingues.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 60,2 GB en FP8; se necesita al menos esa cantidad para cargar los pesos, mas KV cache. Con contexto largo y `--kv-cache-dtype nvfp4` el consumo adicional puede ser considerable.
- GPU recomendadas: H100 80GB o H200 para una sola GPU en FP8; A100 80GB como minimo para carga completa; configuraciones multi-GPU con tensor parallelism para contextos largos.
- Cabe en consumer GPU: no en una sola RTX 4090 (24 GB) por el tamano del checkpoint FP8; requeriria offload a CPU/RAM o cuantizacion adicional a 4 bits, no documentada en el repo.
- Opciones de despliegue: vLLM es el runtime documentado en la model card, con flags `--trust-remote-code`, `--kv-cache-dtype nvfp4`, `--attention-config.indexer_kv_dtype fp8`, `--tool-call-parser qwen4`, `--reasoning-parser qwen4` y `--speculative-config` con metodo `mtp`. Otros runtimes (TGI, llama.cpp, Ollama) no estan documentados para este checkpoint.
- Latencia y throughput estimados: no disponibles. La decodificacion especulativa MTP con 3 tokens de borrador deberia mejorar el throughput respecto al base sin MTP, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8-MLFix | 56,8B totales / 3B activos | no disponible | Apache-2.0 | Hugging Face, 0 descargas | Base FP8 con LoRA multilingue fusionado en `lm_head` |
| Qwen/Qwen4-35B-A3B-FP8 | 35B totales / 3B activos (segun nombre) | no disponible | Apache-2.0 | Hugging Face (modelo base) | Sin correccion de fugas entre escrituras |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | adaptador LoRA rango 37 | no aplica | Apache-2.0 | Hugging Face | Requiere cargar LoRA por separado en el runtime |

No se dispone de datos de benchmarks para comparar rendimiento numerico entre estas variantes; la comparativa se limita a parametros, licencia y forma de despliegue.

## Limitaciones y advertencias

- El checkpoint tiene 0 descargas y 0 likes en el momento de la ficha; no hay validacion comunitaria independiente de que la fusion funcione como se describe.
- Solo se ha verificado la modificacion de `lm_head.weight`; cualquier regresion en otras capacidades no esta evaluada con benchmarks.
- El nombre comercial indica 35B parametros, pero safetensors declara 56,8B; conviene verificar el conteo real antes de dimensionar infraestructura.
- La lista concreta de idiomas soportados no esta disponible; la model card del adaptador menciona "60+ languages" sin enumerarlos.
- Riesgo de alucinacion inherente al modelo base; la fusion del LoRA no lo mitiga.
- Sesgos conocidos del modelo base no documentados en el material proporcionado.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el `LICENSE` del repo y las condiciones del modelo base y del adaptador.
- El despliegue documentado depende de vLLM con flags especificos (`--trust-remote-code`, `--kv-cache-dtype nvfp4`, `--attention-config.indexer_kv_dtype fp8`); otros runtimes pueden no soportar estas opciones.
- El autor es un usuario individual (demps123), no el equipo oficial de Qwen; para produccion conviene evaluar el modelo base oficial como referencia.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/demps123/Qwen4-35B-A3B-FP8-MLFix
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Adaptador LoRA: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
