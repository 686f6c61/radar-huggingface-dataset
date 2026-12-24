# HeXis-YS/Gemma-4-Giftige-Blume-31B-v1-GGUF

## Resumen
Gemma-4-Giftige-Blume-31B-v1-GGUF es una cuantizacion en formato GGUF del modelo Blazed-Forge/Gemma-4-Giftige-Blume-31B-v1, un fine-tuning de la familia Gemma 4 de Google con 30.697.345.596 parametros (aproximadamente 30,7 mil millones). El autor de la cuantizacion es HeXis-YS, que emplea la receta dinamica por tensor de Unsloth (variante UD-Q8_K_XL) para preservar en BF16 los tensores mas sensibles a la cuantizacion.

El modelo esta pensado para inferencia local y despliegue en entornos compatibles con llama.cpp, con soporte declarado para conversacion y endpoints compatibles. Su relevancia radica en que ofrece una version comprimida de un modelo de 30,7B con precision casi completa en capas criticas, manteniendo los tensores de atencion y FFN de las capas 1, 52, 53, 57, 58 y 59 en BF16 en lugar de F16.

La model card indica tambien que el modelo base conserva los 355 tensores de vision identicos bit a bit a google/gemma-4-31B-it, aunque la proyeccion de embedding de vision (model.embed_vision.embedding_projection.weight) queda omitida en el merge original, por lo que para entrada multimodal se recomienda usar el proyector mmproj-BF16.gguf publicado en unsloth/gemma-4-31B-it-GGUF.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, segun tags gguf/gemma4) |
| Parametros totales | 30.697.345.596 (30,7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con receta UD-Q8_K_XL: Q8_0 (381 tensores, 91,71%), BF16 (30 tensores, 8,29%) y F32 (422 tensores de normas/escalares/frecuencias RoPE) |
| Idiomas soportados | no disponibles en los metadatos del Hub |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con soporte opcional de proyector mmproj separado para vision) |

## Arquitectura y entrenamiento
Se trata de una cuantizacion GGUF de un modelo base de arquitectura transformer de la familia Gemma 4 con 30,7B parametros. La cuantizacion sigue la receta dinamica de Unsloth (UD-Q8_K_XL) replicada desde unsloth/gemma-4-31B-it-UD-Q8_K_XL.gguf, construida con llama.cpp commit 38eff13. En esa receta se mantienen en Q8_0 381 tensores que representan 28.153B parametros (91,71% del total), incluido token_embd.weight, mientras que 30 tensores sensibles (attn_q, attn_k, ffn_gate, ffn_up y ffn_down en las capas 1, 52, 53, 57, 58 y 59, con 2.543B parametros, 8,29%) se conservan en BF16 sin re-redondeo desde los pesos fuente. Los 422 tensores restantes (normas, escalares y frecuencias RoPE) se almacenan en F32.

La verificacion del header binario GGUF confirmo un emparejamiento exacto de 833 de 833 tensores. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones especificas del modelo Blazed-Forge original en la documentacion proporcionada. Tampoco hay datos publicados sobre la estrategia de atencion (p. ej. atencion lineal o ventana deslizante) ni sobre decodificacion especulativa.

## Capacidades
- Generacion de texto y conversacion multirrurno (tag conversational).
- Soporte declarado de endpoints compatibles (endpoints_compatible), lo que facilita integracion en servidores de inferencia tipo API.
- Capacidad multimodal de vision heredada del modelo base: los 355 tensores de vision son identicos bit a bit a google/gemma-4-31B-it, aunque el proyector debe obtenerse del repositorio de Unsloth (mmproj-BF16.gguf).
- Uso local en llama.cpp y runtimes compatibles con GGUF.
- Razonamiento, codigo, matematicas o tool calling: no disponible (no documentado en la informacion proporcionada).
- Modo thinking o etiquetas think: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.

## Casos de uso
- Inferencia local en workstations con GPU de gran memoria: el GGUF Q8_K_XL de 35 GB en repositorio permite cargar un modelo de 30,7B con precision casi completa en una A100/H100 de 40-80 GB usando llama.cpp o servidores compatibles con GGUF.
- Servidores privados de chat empresarial: la etiqueta conversational y el soporte de endpoints compatibles permiten desplegar el modelo como backend de API detras de una capa self-hosted, evitando dependencia de servicios en la nube.
- Asistentes con entrada de imagen (con mmproj): si se descarga el proyector mmproj-BF16.gguf de unsloth/gemma-4-31B-it-GGUF, el modelo puede usarse para describir imagenes y responder preguntas sobre contenido visual en aplicaciones de soporte tecnico o revision documental.
- Prototipado e investigacion con modelos de la familia Gemma 4: util como checkpoint reproducible (auditoria de 833/833 tensores) para experimentos que requieran pesos cuantizados verificados frente al modelo original.
- Evaluacion comparativa en pipelines CI de cuantizacion: el uso de una receta UD-Q8_K_XL documentada permite reproducir pruebas de calidad frente a variantes F16, BF16 o Q4/Q5 en un mismo runtime (llama.cpp commit 38eff13).
- Despliegue en entornos air-gapped: el formato GGUF y la distribucion via Hugging Face facilitan la descarga y copia offline en entornos con requisitos estrictos de confidencialidad.
- Integracion en aplicaciones de escritorio con llama.cpp: bibliotecas como llama-cpp-python pueden cargar el modelo para funciones conversacionales embebidas en herramientas de escritorio.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: al estar cuantizado en Q8_0 con tensores BF16, el peso de los parametros ocupa aproximadamente el tamano del repositorio (35 GB); con overhead de contexto y KV cache se recomienda al menos 40 GB de VRAM para secuencias largas.
- GPU recomendadas: NVIDIA A100 40/80 GB, H100, L40S; en consumer GPU no cabe en tarjetas de 24 GB (RTX 4090) sin reducir cuantizacion a variantes Q4/Q5 del mismo modelo base.
- Opciones de despliegue: llama.cpp (commit de referencia 38eff13) y runtimes compatibles con GGUF; Ollama, vLLM o TGI no estan documentados para este repositorio concreto en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HeXis-YS/Gemma-4-Giftige-Blume-31B-v1-GGUF | 30,7B | no disponible | no disponible | apache-2.0 | Hugging Face (GGUF, repo 35 GB) |
| Blazed-Forge/Gemma-4-Giftige-Blume-31B-v1 (modelo base) | 30,7B | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| unsloth/gemma-4-31B-it-UD-Q8_K_XL.gguf / unsloth/gemma-4-31B-it-GGUF | 31B | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| google/gemma-4-31B-it | 31B | no disponible | no disponible | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias
- El modelo es una cuantizacion GGUF de un fine-tuning comunitario (Blazed-Forge), por lo que hereda los sesgos y riesgos de alucinacion del modelo base sin que la model card proporcione evaluaciones al respecto.
- El proyector de vision no esta incluido en este repositorio: la propia model card indica que model.embed_vision.embedding_projection.weight falta en el merge original y recomienda usar el mmproj-BF16.gguf de unsloth/gemma-4-31B-it-GGUF. Sin ese archivo, las capacidades de vision no funcionan correctamente.
- No se documentan idiomas soportados; la evaluacion multilingue debe realizarse por el usuario.
- La licencia declarada en el repositorio es apache-2.0, pero el modelo base de Google Gemma puede tener condiciones adicionales; conviene revisar la licencia del modelo original antes de uso comercial en produccion.
- El repositorio no dispone de descargas ni likes significativos (0/0) en el momento de la consulta, por lo que su validacion por la comunidad es baja.
- Requiere mas de 35 GB de almacenamiento y al menos unos 40 GB de VRAM para una carga comoda en Q8_K_XL; en GPU consumer de 24 GB no es directamente utilizable sin recurrir a cuantizaciones mas agresivas.
- No hay informacion publicada sobre longitud de contexto efectiva, rendimiento en tareas concretas ni latencia, lo que limita la planificacion de produccion.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/HeXis-YS/Gemma-4-Giftige-Blume-31B-v1-GGUF
- Modelo base: https://huggingface.co/Blazed-Forge/Gemma-4-Giftige-Blume-31B-v1
- Proyector mmproj recomendado: https://huggingface.co/unsloth/gemma-4-31B-it-GGUF
