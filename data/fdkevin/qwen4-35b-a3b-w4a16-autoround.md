# fdkevin/Qwen4-35B-A3B-W4A16-AutoRound

## Resumen

Qwen4-35B-A3B-W4A16-AutoRound es una cuantizacion de 4 bits de los pesos del modelo Qwen4-35B-A3B, publicada por el usuario fdkevin. Se trata de un checkpoint derivado del modelo original de Qwen, generado con la herramienta Intel AutoRound en formato `auto_round:auto_gptq` simetrico, con esquema W4A16 (pesos de 4 bits, activaciones en 16 bits) y agrupacion de 128. El objetivo es reducir el peso en disco y los requisitos de memoria del modelo original sin renunciar a las capas criticas, que se mantienen en BF16.

El modelo base es un MoE multimodal (pipeline image-text-to-text) con 28.062.029.715 parametros reales segun los safetensors del repositorio, aunque la nomenclatura comercial del autor lo denomine 35B-A3B. La cuantizacion solo afecta a 80 modulos (los expertos enrutados del MoE), mientras que 1157 modulos permanecen protegidos en BF16, incluyendo embeddings, cabeza de salida, torre de vision, routers del MoE y capas de atencion.

Es relevante para desarrolladores que quieran desplegar Qwen4-35B-A3B en hardware con VRAM limitada o en aceleradores Intel Arc mediante XeDeek, manteniendo compatibilidad con vLLM, SGLang y Transformers. El repo ocupa 66 GB y se publica bajo licencia Apache-2.0 heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con MTP nativo, Hyper-Connections, PLE/Engram y atencion GDN/QSA |
| Parametros totales | 28.062.029.715 (segun safetensors) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere 3B activos, no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16-G128 simetrica (pesos 4 bits, activaciones 16 bits, grupo 128) + BF16 densa; packing `auto_round:auto_gptq` con `scale_dtype=torch.float16` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compatible con Transformers, vLLM, SGLang y XeDeek) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) multimodal. La model card del checkpoint cuantizado menciona componentes especificos de la arquitectura: MTP nativo (multi-token prediction), Hyper-Connections, PLE/Engram, routers MoE, atencion GDN (linear attention) y QSA (self-attention), ademas de una torre de vision bajo `model.visual.*`. Estos elementos se mantienen en BF16 en la cuantizacion para preservar el razonamiento, la generacion de codigo y la precision multimodal.

La cuantizacion se realizo con Intel AutoRound en modo `auto_round:auto_gptq` simetrico. El proceso aplico ajuste con SignSGD durante 200 iteraciones, con 128 muestras de calibracion, longitud de secuencia 2048 y tamano de lote 4. De los 1237 modulos clasificados, solo 80 fueron cuantizados a W4A16-G128 (los expertos enrutados del MoE); los 1157 restantes se mantuvieron en BF16. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo original, la composicion del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento: el modelo base es de proposito general y la cuantizacion preserva las capas criticas en BF16 para mantener la calidad de razonamiento.
- Generacion de codigo: la model card indica explicitamente que la cuantizacion busca preservar la precision en codigo.
- Capacidades multimodales: pipeline image-text-to-text, con torre de vision protegida en BF16.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: no confirmado en la informacion disponible.

## Casos de uso

- Despliegue en aceleradores Intel Arc: el checkpoint esta disenado para XeDeek, que reempaqueta los pesos AutoRound simetricos sin error de recuantizacion, permitiendo ejecutar el modelo en GPUs Intel Arc con el formato `.q3a`.
- Inferencia en servidores con VRAM limitada: al reducir los expertos del MoE a 4 bits, el checkpoint ocupa 66 GB en disco frente al modelo original en BF16, lo que facilita su carga en GPUs de 48-80 GB con margen para el KV cache.
- Servicio multimodal de descripcion de imagenes: la torre de vision se mantiene en BF16, por lo que tareas de image-to-text conservan la precision del modelo original.
- Integracion en pipelines con vLLM o SGLang: el formato `auto_round:auto_gptq` es compatible con estos motores de inferencia, lo que permite servir el modelo con batching continuo y atencion PagedAttention.
- Evaluacion comparativa de cuantizaciones: util como referencia para medir la perdida de calidad de W4A16 frente a BF16 en un MoE multimodal con capas protegidas selectivamente.
- Prototipado en Transformers: al ser un repo estandar de Hugging Face con safetensors, se puede cargar directamente con `transformers` para experimentacion sin necesidad de herramientas adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 66 GB en disco; en VRAM se requiere espacio para los pesos cuantizados mas las capas BF16 protegidas, el KV cache y overhead del runtime. Con contexto corto, es razonable esperar un consumo en el rango de 40-70 GB, aunque no hay mediciones publicadas.
- GPU recomendadas: A100 80 GB, H100 80 GB, o GPUs Intel Arc de gama alta para el flujo XeDeek.
- Cabe en consumer GPU: no de forma completa en GPUs de 24 GB (RTX 4090); requeriria offloading o sharding.
- Opciones de despliegue: Transformers, vLLM, SGLang y XeDeek (con conversion a `.q3a` mediante `xedeek convert --from-autoround`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-W4A16-AutoRound (este) | 28,06 B | no disponible | W4A16-G128 + BF16 | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | BF16 | Apache-2.0 | Hugging Face |
| Otras cuantizaciones de Qwen4-35B-A3B (GPTQ, AWQ, GGUF) | no disponible | no disponible | 4-bit / 8-bit | Apache-2.0 | no disponible en la informacion proporcionada |

No se dispone de datos de benchmarks ni de otros checkpoints cuantizados comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion W4A16 puede introducir degradacion en tareas sensibles a la precision numerica, aunque el autor protege 1157 modulos en BF16 para mitigarlo; no hay mediciones publicadas del impacto real.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion no lo elimina y podria amplificarlo en dominios especializados.
- No se dispone de informacion sobre sesgos conocidos, idiomas soportados ni longitud de contexto, lo que dificulta evaluar su idoneidad para produccion multilingue o con contexto largo.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria de su calidad.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar los terminos del modelo base Qwen4-35B-A3B y de la herramienta AutoRound.
- El flujo XeDeek esta orientado a hardware Intel Arc; en GPUs NVIDIA conviene usar vLLM o SGLang con el formato `auto_round:auto_gptq`.
- El nombre comercial "35B-A3B" no coincide con los 28,06 B parametros reales de los safetensors; conviene usar el dato real para el dimensionado de hardware.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fdkevin/Qwen4-35B-A3B-W4A16-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del modelo base citada: `849378c8db0d4537b7c6731738147378729d8920`
