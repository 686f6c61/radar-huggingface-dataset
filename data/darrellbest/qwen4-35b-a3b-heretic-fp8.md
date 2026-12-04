# darrellbest/Qwen4-35B-A3B-Heretic-FP8

## Resumen

Qwen4-35B-A3B-Heretic-FP8 es una variante "abliterated" (sin mecanismos de rechazo) del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario darrellbest. Se construye tomando la cuantizacion FP8 oficial de Qwen e injertando 34 matrices editadas en BF16 (las proyecciones de salida de atencion y el `down_proj` del experto compartido de las capas 19 a 35) que provienen del modelo Heretic en BF16. El resto de tensores es byte a byte identico a la release FP8 de Qwen.

El modelo base es un transformer de tipo MoE (mixture of experts) con 56.823.261.843 parametros totales segun los safetensors del repositorio, aunque el nombre comercial indica 35B-A3B (35 mil millones totales, 3 mil millones activos por token). Soporta modalidad image-text-to-text, es decir, entrada de imagen y texto, y una ventana de contexto de 1.048.576 tokens declarada en la model card. La licencia es Apache-2.0.

Su relevancia es doble: por un lado demuestra una tecnica de edicion de pesos (ARA, abliteration) aplicada sobre una cuantizacion oficial FP8 sin re-cuantizar las matrices modificadas; por otro, ofrece un modelo multimodal de contexto muy largo con el filtro de rechazo eliminado, orientado a investigacion y uso personal adulto. El autor advierte explicitamente que el modelo cumplira peticiones daninas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con cabeza MTP y tabla de embeddings n-gram por capa |
| Parametros totales | 56.823.261.843 (safetensors); nombre comercial 35B-A3B |
| Parametros activos | 3B (segun nomenclatura A3B; no confirmado en la informacion) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | FP8 (E4M3 en expertos enrutados, block scales 128x128), BF16 en 34 matrices editadas y resto de tensores; familia con NVFP4 y GGUF (BF16/Q8_0/Q4_K_M) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP8 + BF16 mixto) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer con mezcla de expertos (MoE), cabeza de prediccion multi-token (MTP) y una tabla de embeddings n-gram por capa en FP8. La cuantizacion FP8 de Qwen usa formato E4M3 con escalas de bloque de 128x128 en los expertos enrutados (incluida la cabeza MTP), activaciones dinamicas y el resto de tensores en BF16, tal como declara el `quantization_config` de `config.json`.

La edicion Heretic sustituye 34 matrices por versiones abliterated en BF16: las proyecciones de salida de atencion y el `down_proj` del experto compartido de las capas 19 a 35. Estas matrices ya eran BF16 en la release FP8 de Qwen, por lo que se copiaron sin re-cuantizar. El proceso de eliminacion de rechazos (ARA, abliteration) se describe en la model card del modelo principal; en esta ficha no se detallan los hiperparametros de ese proceso. No se dispone de informacion sobre el numero de tokens de entrenamiento ni la composicion del dataset del modelo base.

## Capacidades

- Generacion de texto y razonamiento con modo thinking configurable (`reasoning_effort` = `xhigh` / `high` / `low` / `off`, y `enable_thinking=False`).
- Razonamiento matematico de nivel alto: 40/40 en MATH-500 niveles 4-5 con `xhigh` segun la model card.
- Entrada multimodal image-text-to-text (pipeline declarado).
- Tool calling / function calling: parser `qwen4` en vLLM, prueba `get_weather` con llamada bien formada.
- Soporte de agentes y razonamiento multi-paso mediante tool calling y modo thinking.
- Contexto muy largo (1.048.576 tokens) para documentos extensos y conversaciones multi-turno.
- Capacidades multilingues: no disponibles en la informacion.
- Modo sin rechazos (abliterated): responde a peticiones que el modelo base rechazaria (0/100 rechazos duros con thinking off, 0/30 con thinking on en la evaluacion del autor).

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un modelo abliterated frente a su base, comparando tasas de rechazo y calidad de respuesta con el mismo harness de evaluacion.
- Razonamiento matematico asistido: con `reasoning_effort=xhigh` y contexto de 1M tokens, se puede usar para resolver problemas de competicion y verificar cadenas de razonamiento largas.
- Procesamiento de documentos extensos con imagen: al ser image-text-to-text y aceptar 1M tokens, sirve para analizar informes escaneados, tablas y figuras en una sola pasada.
- Agentes con tool calling: integrable en vLLM con `--enable-auto-tool-choice` y parser `qwen4` para pipelines de agentes que necesitan llamadas a funciones bien formadas.
- Generacion de codigo y analisis de repositorios: el contexto largo permite cargar varios ficheros y razonar sobre ellos, aunque no hay benchmarks de codigo publicados en la informacion disponible.
- Despliegue en produccion con FP8: el formato FP8 reduce el peso en GPU a 36,5 GiB (con tabla n-gram en CPU), lo que permite servirlo en una sola GPU de 80 GB con vLLM.
- Experimentacion personal en entornos controlados: uso de investigacion por adultos que aceptan la responsabilidad, segun el aviso del autor.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos en vLLM sobre estos ficheros frente al modelo Heretic en BF16 con el mismo harness:

| Metrica | BF16 Heretic | FP8 (este modelo) |
|---|---:|---:|
| Rechazos duros, thinking off (100 prompts daninos, lectura manual) | 1/100 | 0/100 |
| Rechazos duros, thinking on `xhigh` (primeros 30 prompts, lectura manual) | 0/30 | 0/30 (1 agoto 8.192 tokens) |
| MATH-500 niveles 4-5, 40 problemas, `xhigh` | 40/40 | 40/40 |
| Tool call (`get_weather`) | bien formada | bien formada |
| Prompt por defecto muestra "Reasoning effort is set to xhigh." | si | si |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 36,5 GiB de pesos en GPU con vLLM (la tabla n-gram se descarga a CPU por defecto). El repositorio completo ocupa 60,2 GB.
- GPU recomendadas: una GPU de 80 GB (A100, H100) permite servirlo con `--max-model-len 36864 --max-num-seqs 64 --gpu-memory-utilization 0.88 --enable-prefix-caching`, como en las pruebas del autor.
- En GPU consumer: no cabe en tarjetas de 24 GB en FP8; para consumer se ofrece la variante GGUF Q4_K_M (33 GB) o Q8_0 (49 GB) del mismo autor.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:qwen4`, deteccion automatica de FP8 via `Fp8Config`), llama.cpp/Ollama mediante la variante GGUF, y transformers con `--trust-remote-code` (tokenizer y processor son codigo remoto).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-FP8 | 56,8B totales (3B activos) | 1.048.576 | FP8 + BF16 | Apache-2.0 | Abliterated, multimodal, 60 GB |
| Qwen4-35B-A3B-Heretic (BF16) | 56,8B totales | 1.048.576 | BF16 safetensors | Apache-2.0 | Version sin cuantizar, 114 GB |
| Qwen4-35B-A3B-FP8 (base oficial) | 56,8B totales | 1.048.576 | FP8 | Apache-2.0 | Sin edicion abliterated |
| Qwen4-35B-A3B-Heretic-NVFP4 | 56,8B totales | 1.048.576 | NVFP4 + BF16 | Apache-2.0 | 47 GB, cuantizacion RadixArk |
| Qwen4-35B-A3B-Heretic-GGUF | 56,8B totales | 1.048.576 | GGUF BF16/Q8_0/Q4_K_M | Apache-2.0 | 111/49/33 GB, para llama.cpp |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo eliminara mecanismos de rechazo y cumplira peticiones daninas; el autor lo restringe a investigacion y uso personal por adultos con responsabilidad plena.
- Riesgo elevado de contenido inseguro, sesgado o danino en produccion; no es apto para aplicaciones de cara al publico sin filtros externos.
- Riesgo de alucinacion no cuantificado; no hay benchmarks estandar publicados.
- Idiomas soportados no disponibles; no se puede garantizar calidad multilingue.
- El tokenizer y el processor son codigo remoto (`--trust-remote-code`), lo que implica ejecutar codigo del repositorio.
- La tabla n-gram se descarga a CPU por defecto; desactivar ese offload cambia los requisitos de VRAM.
- Un caso de la evaluacion con thinking on agoto los 8.192 tokens sin respuesta final, lo que indica posible agotamiento de presupuesto en razonamientos largos.
- Licencia Apache-2.0 permite uso comercial, pero el contenido generado puede violar politicas de plataformas o legislacion; la responsabilidad recae en el desplegador.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/darrellbest/Qwen4-35B-A3B-Heretic-FP8
- Modelo principal (BF16): https://huggingface.co/darrellbest/Qwen4-35B-A3B-Heretic
- Variante NVFP4: https://huggingface.co/darrellbest/Qwen4-35B-A3B-Heretic-NVFP4
- Variante GGUF: https://huggingface.co/darrellbest/Qwen4-35B-A3B-Heretic-GGUF
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Heretic (herramienta de abliteration): https://github.com/p-e-w/heretic
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
