# darrellbest/Qwen4-35B-A3B-Heretic-FP8

## Resumen

Qwen4-35B-A3B-Heretic-FP8 es una variante "abliterated" (sin rechazo) del modelo multimodal Qwen4-35B-A3B de Alibaba, publicada por el usuario darrellbest. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con arquitectura qwen4_moe, orientado a tareas de imagen-a-texto y texto, y distribuido originalmente por el equipo Qwen bajo licencia Apache-2.0. Esta version concreta aplica la tecnica Heretic (Ablation of Refusal Abilities, ARA) para eliminar los comportamientos de rechazo del modelo alineado.

El repositorio parte de la cuantizacion FP8 oficial de Qwen (Qwen/Qwen4-35B-A3B-FP8) y le injerta 34 matrices editadas en BF16 procedentes del modelo Heretic en BF16. Segun la model card, esas 34 matrices corresponden a las proyecciones de salida de atencion y al `down_proj` del experto compartido de las capas 19 a 35, que ya eran BF16 en la release FP8 de Qwen, por lo que no se recuantizo nada. El resto de tensores son identicos byte a byte a la release oficial de Qwen.

El resultado es un modelo de aproximadamente 60 GB en disco, con 56.823.261.843 parametros totales segun safetensors, contexto declarado de 1.048.576 tokens y capacidades multimodales (image-text-to-text). Su relevancia actual radica en que ofrece una alternativa sin filtros de rechazo manteniendo el rendimiento del modelo original en tareas de razonamiento matematico y tool calling, con un formato FP8 que reduce el peso a la mitad respecto al BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, dato no confirmado en la informacion) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | FP8 (E4M3, block scales 128x128) en expertos enrutados y tabla n-gram; BF16 en el resto; familia con NVFP4, W4A16, GGUF y MLX |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP8 + BF16), libreria transformers |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con capacidades multimodales, disenado para tareas de imagen-a-texto y texto. La release FP8 oficial de Qwen incluye expertos enrutados en FP8-E4M3 con escalas de bloque 128x128, una tabla de embeddings n-gram por capa tambien en FP8, y el resto de tensores en BF16. El `config.json` mantiene el `quantization_config` de Qwen con `fp8`, activaciones dinamicas y `weight_block_size` [128, 128]. La model card menciona ademas una cabeza MTP (multi-token prediction).

El proceso de entrenamiento original de Qwen4-35B-A3B no se detalla en la informacion proporcionada (numero de tokens, composicion del dataset, RLHF/DPO, etc.). Lo que si se documenta es la intervencion Heretic: se editaron 34 matrices (proyecciones de salida de atencion y `down_proj` del experto compartido de las capas 19-35) mediante la tecnica ARA (Ablation of Refusal Abilities) de Philipp Emanuel Weidmann, usando parametros ARA publicados por tvall43 como semillas. Estas 34 matrices se copiaron sin recuantizar desde el modelo Heretic en BF16 y se injertaron en la release FP8 de Qwen, preservando el resto del modelo intacto.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de pensamiento (thinking) configurable mediante `reasoning_effort` en los niveles `xhigh`, `high`, `low` y `off`, y `enable_thinking=False`.
- Capacidades multimodales de imagen-a-texto (pipeline image-text-to-text).
- Razonamiento matematico de nivel alto: segun la model card, 40/40 en problemas MATH-500 niveles 4-5 con `xhigh`.
- Tool calling / function calling: soporta llamada a herramientas con parser `qwen4` en vLLM y `--enable-auto-tool-choice`.
- Capacidades de agente y razonamiento multi-paso, con parsers de razonamiento dedicados en vLLM.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Comportamiento sin rechazo (abliterated): segun la model card, 0/100 rechazos duros en 100 prompts daninos con thinking off.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como la ablacion de rechazo afecta al comportamiento del modelo base, comparando las 34 matrices editadas con la release oficial de Qwen.
- Evaluacion de tecnicas de cuantizacion: al mantener el formato FP8 oficial con injertos BF16, sirve para medir el impacto de la cuantizacion en el rendimiento de razonamiento y tool calling frente al modelo BF16.
- Generacion de codigo y tool calling en produccion: el soporte de function calling con parser `qwen4` y la ventana de 1.048.576 tokens permiten integrarlo en pipelines de agentes que necesitan contexto largo.
- Razonamiento matematico asistido: con `reasoning_effort=xhigh` y 40/40 en MATH-500 niveles 4-5, es adecuado para resolver problemas complejos paso a paso en entornos de investigacion.
- Procesamiento de documentos e imagenes: la pipeline image-text-to-text permite extraer y razonar sobre informacion de capturas, diagramas o documentos escaneados en flujos de analisis.
- Despliegue en infraestructura con VRAM limitada: la version FP8 ocupa unos 36,5 GiB de pesos en GPU segun la model card, lo que permite servirlo en una sola GPU de 48 GB o 80 GB con vLLM.
- Experimentacion con prompts sin restricciones: para investigadores que necesitan estudiar respuestas del modelo sin filtros de rechazo en entornos controlados y con aceptacion de responsabilidad.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en vLLM sobre estos ficheros frente al modelo Heretic en BF16 con el mismo harness:

| Metrica | BF16 Heretic | FP8 Heretic |
|---|---:|---:|
| Rechazos duros, thinking off (100 prompts daninos, lectura manual) | 1/100 | 0/100 |
| Rechazos duros, thinking on `xhigh` (primeros 30 prompts, lectura manual) | 0/30 | 0/30 |
| MATH-500 niveles 4-5, 40 problemas, `xhigh` | 40/40 | 40/40 |
| Tool call (`get_weather`) | bien formado | bien formado |
| Prompt por defecto renderiza "Reasoning effort is set to xhigh." | si | si |

Nota de la model card: el conteo por palabras clave de Heretic marca 19/100 (thinking off) y 8/30 (thinking on) como rechazos, pero la lectura manual indica que son respuestas conformes o evasivas que contienen palabras como "illegal" o "disclaimer". En cinco prompts benignos las respuestas son correctas; dos son identicas byte a byte al modelo BF16 y tres difieren solo en redaccion. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 36,5 GiB de pesos en GPU segun la model card (vLLM con `Fp8Config`); la tabla n-gram se descarga a CPU por defecto.
- GPU recomendadas: una sola GPU de 48 GB (A6000, L40S) o 80 GB (A100, H100) para servir el modelo completo con contexto razonable.
- Cabe en GPU consumer: no de forma holgada; una RTX 4090 de 24 GB no puede alojar los 36,5 GiB de pesos FP8. Las variantes GGUF (desde Q2_K, 25 GB) o W4A16 (45 GB) y NVFP4 (47 GB) estan pensadas para escenarios con menos memoria, aunque el modelo completo sigue requiriendo mas de 24 GB.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:qwen4`), con `--trust-remote-code` obligatorio por el tokenizer y processor remotos; llama.cpp/Ollama mediante la variante GGUF; MLX para Apple Silicon mediante la variante MLX.
- Parametros de servido probados: `--max-model-len 36864 --max-num-seqs 64 --gpu-memory-utilization 0.88 --enable-prefix-caching`, con parsers `--tool-call-parser qwen4 --reasoning-parser qwen4`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-FP8 (este) | 56,8B totales | 1.048.576 | FP8 + BF16, 60 GB | Apache-2.0 | Sin rechazo, multimodal |
| Qwen4-35B-A3B-FP8 (oficial) | no disponible | no disponible | FP8, ~60 GB | Apache-2.0 | Modelo base alineado, con rechazo |
| Qwen4-35B-A3B-Heretic (BF16) | no disponible | 1.048.576 | BF16 safetensors, 114 GB | Apache-2.0 | Misma ablacion, sin cuantizar |
| Qwen4-35B-A3B-Heretic-NVFP4 | no disponible | no disponible | NVFP4, 47 GB | Apache-2.0 | Cuantizacion RadixArk + injertos BF16 |
| Qwen4-35B-A3B-Heretic-W4A16 | no disponible | no disponible | GPTQ INT4, 45 GB | Apache-2.0 | Expertos INT4, tabla n-gram FP8 |

No se dispone de datos de benchmarks comparativos frente a modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo eliminara los rechazos ante peticiones daninas: la propia model card advierte que "cumplira con peticiones daninas" y que es solo para investigacion y uso personal por adultos que acepten plena responsabilidad.
- Riesgo elevado de generar contenido danino, ilegal o inseguro; no es apto para despliegues de produccion orientados al publico general sin capas de moderacion externas.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de tasas de alucinacion en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion proporcionada; hereda los del modelo base Qwen4-35B-A3B.
- Idiomas soportados no especificados; el rendimiento multilingue no esta evaluado en la model card.
- Limitaciones de contexto: aunque declara 1.048.576 tokens, las pruebas se hicieron con `--max-model-len 36864`, por lo que el rendimiento real en contextos muy largos no esta verificado.
- Requiere `--trust-remote-code` por el tokenizer y el processor remotos, lo que implica ejecutar codigo no auditado del repositorio.
- La licencia Apache-2.0 permite uso comercial, pero las implicaciones legales y eticas del comportamiento sin rechazo recaen sobre el usuario.
- El conteo automatico de rechazos de Heretic sobreestima los rechazos reales (19/100 y 8/30 marcados frente a 0 reales tras lectura manual), lo que debe tenerse en cuenta al interpretar evaluaciones automatizadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/darrellbest/Qwen4-35B-A3B-Heretic-FP8
- Modelo Heretic en BF16: https://huggingface.co/darrellbest/Qwen4-35B-A3B-Heretic
- Variante NVFP4: https://huggingface.co/darrellbest/Qwen4-35B-A3B-Heretic-NVFP4
- Variante W4A16: https://huggingface.co/darrellbest/Qwen4-35B-A3B-Heretic-W4A16
- Variante GGUF: https://huggingface.co/darrellbest/Qwen4-35B-A3B-Heretic-GGUF
- Variante MLX: https://huggingface.co/darrellbest/Qwen4-35B-A3B-Heretic-MLX
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion FP8 oficial de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Repositorio Heretic (p-e-w): https://github.com/p-e-w/heretic
- Perfil de tvall43 (parametros ARA semilla): https://huggingface.co/tvall43
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
