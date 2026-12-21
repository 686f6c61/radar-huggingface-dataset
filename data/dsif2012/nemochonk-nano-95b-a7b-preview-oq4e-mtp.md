# dsif2012/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp es una cuantizacion nativa en formato oQ4e (4 bits) del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, realizada por el usuario dsif2012 con la herramienta oMLX. El modelo base pertenece a la familia Mistral Large 5 / NemoChonk Nano, con arquitectura de mezcla de expertos (95B totales, 7B activos segun el nombre del checkpoint), codificador visual Pixtral y una cabeza nativa de decodificacion especulativa Lightning MTP de profundidad 3. Esta version cuantizada conserva tanto la torre de vision de 30 capas como la cabeza MTP.

La relevancia de esta ficha radica en que permite ejecutar un modelo de ~95B parametros con vision en Mac con Apple Silicon de 96 o 128 GB de memoria unificada, algo inviable con los pesos originales en bf16. El repositorio ocupa 54,5 GiB en disco y requiere aproximadamente 58,4 GB de RAM activa con vision y MTP habilitados. La cuantizacion combina expertos enrutados en OCP MXFP4 sin perdida y un tronco calibrado por capas con oQe sobre los pesos originales.

Se trata de un checkpoint de investigacion (licencia Mistral Research), pensado para entornos Apple Silicon con oMLX, no para despliegue en produccion comercial sin revisar la licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Mistral Large 5 / NemoChonk) con codificador visual Pixtral de 30 capas y cabeza MTP Lightning de profundidad 3 |
| Parametros totales | 95B (segun el nombre del checkpoint; el recuento no esta verificado) |
| Parametros activos | 7B (segun el nombre del checkpoint; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e (4 bits, oMLX), expertos enrutados en OCP MXFP4, tronco calibrado con oQe |
| Idiomas soportados | no disponible |
| Licencia | mistral-research (hereda de mistralai/NemoChonk-Nano-95B-A7B-Preview) |
| Formato de pesos | safetensors (formato oMLX / MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de la familia Mistral Large 5, con 95B parametros totales y 7B activos por token segun la nomenclatura del checkpoint. Incorpora un codificador visual Pixtral de 30 capas para entradas imagen-texto y una cabeza nativa de decodificacion especulativa Lightning MTP (Multi-Token Prediction) de profundidad 3, que acelera la generacion prediciendo varios tokens por paso. Segun la model card, los prompts puramente de texto omiten la torre de vision sin coste computacional adicional.

Esta version concreta es una cuantizacion realizada por dsif2012 con oMLX (model_type "mistral_large5", PR #6567), no un modelo entrenado desde cero. La cuantizacion aplica OCP MXFP4 sin perdida a los expertos enrutados y calibracion oQe por capas con el conjunto oqe_code_multilingual (128 x 512 muestras) sobre los pesos originales. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional y razonamiento paso a paso, con modo de razonamiento mediante etiquetas think (verificado en la model card con una comprobacion aritmetica: 37 * 43 + 19 = 1610).
- Comprension multimodal imagen-texto mediante el codificador Pixtral de 30 capas; los prompts solo de texto evitan el coste de la torre de vision.
- Decodificacion especulativa nativa con cabeza MTP Lightning de profundidad 3, que acelera la generacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo cabe en 58,4 GB de RAM activa, por lo que se puede ejecutar en equipos de 96 o 128 GB (verificado en un M5 Max de 128 GB con carga en frio de 6,18 s) usando oMLX.
- Analisis de documentos con imagenes: la torre Pixtral de 30 capas permite procesar capturas, diagramas o paginas escaneadas junto a texto en un mismo prompt, con la ventaja de que los prompts solo de texto no pagan el coste de vision.
- Razonamiento aritmetico y resolucion de problemas: el modo de razonamiento con etiquetas think permite cadenas de pensamiento verificables, adecuado para asistencia en calculos y problemas estructurados.
- Generacion de codigo asistida: al ser un modelo de la familia Mistral Large 5, es adecuado para completado y explicacion de codigo, aunque no hay datos publicados de benchmarks en la informacion disponible.
- Prototipado de agentes multimodales: la combinacion de vision, razonamiento y decodificacion especulativa MTP lo hace util para experimentar con pipelines de agentes que reciben imagenes y texto en entornos de investigacion.
- Evaluacion de cuantizaciones: este checkpoint sirve como referencia para comparar la calidad de oQ4e frente a oQ3e y oQ2e de la misma familia en tareas de razonamiento y vision, dado que la model card documenta las variantes y sus requisitos de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica verificacion documentada es una comprobacion de cordura aritmetica (37 * 43 + 19 = 1610, math_ok=True) y metricas de carga y memoria en Apple M5 Max de 128 GB: 54,5 GiB en disco, 6,18 s de carga en frio, 58,44 GB de RAM activa y 58,74 GB de pico.

## Requisitos de hardware

- VRAM/RAM estimada: 58,4 GB de RAM activa y 58,74 GB de pico con vision y MTP habilitados (medido en Apple M5 Max de 128 GB). En disco ocupa 54,5 GiB.
- GPU recomendadas: Apple Silicon con 96 o 128 GB de memoria unificada (objetivo declarado en la model card). No hay datos para GPU NVIDIA.
- Cabe en GPU consumer: no en RTX 4090 (24 GB) ni en GPUs consumer convencionales; el formato es MLX/oMLX para Apple Silicon.
- Opciones de despliegue: oMLX (jundot/omlx, commit 89611ae / PR #6567 o posterior) con `omlx serve --model-dir ./models --port 8000`. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se documenta la carga en frio de 6,18 s. La cabeza MTP de profundidad 3 acelera la decodificacion, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | RAM activa | Licencia |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp (este) | 95B totales / 7B activos (no verificado) | no disponible | oQ4e 4 bits | 58,4 GB | mistral-research |
| NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp | 95B / 7B | no disponible | oQ3e | 50,0 GB | mistral-research |
| NemoChonk-Nano-95B-A7B-Preview-oQ2e-mtp | 95B / 7B | no disponible | oQ2e | 38,7 GB | mistral-research |
| NemoChonk-Nano-95B-A7B-Preview-MLX-MXFP4-MXFP8-MTP | 95B / 7B | no disponible | MXFP4/MXFP8 | no disponible | mistral-research |

Las alternativas de la misma familia se diferencian por el nivel de cuantizacion y el objetivo de memoria (48, 64, 96 o 128 GB). No se dispone de comparativas con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia mistral-research: restringe el uso comercial; es necesario revisar LICENSE.md antes de cualquier despliegue en produccion.
- El recuento de parametros (95B totales, 7B activos) procede del nombre del checkpoint y no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- Requiere oMLX desde main (commit 89611ae / PR #6567 o posterior); no funciona con versiones estables anteriores ni con otros runtimes documentados.
- El modelo base es un checkpoint "Preview", lo que implica que puede cambiar o retirarse.
- No hay datos publicados de benchmarks, idiomas soportados, tool calling ni agentes; el rendimiento en produccion no esta caracterizado.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero aplican los habituales de modelos de lenguaje de gran escala.
- La cuantizacion a 4 bits introduce perdida potencial de calidad frente a los pesos originales, aunque la model card la describe como sin perdida en expertos enrutados y calibrada en el tronco.
- La verificacion se realizo unicamente en un Apple M5 Max de 128 GB; el comportamiento en otros equipos Apple Silicon no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Coleccion oMLX oQ: https://huggingface.co/collections/dsif2012/nemochonk-nano-95b-a7b-mlx-mtp-6b24355420354b8287418de9
- Variante Uncensored oQ4e-mtp: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-oQ4e-mtp
- Variante Preview oQ3e-mtp: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp
- Variante Preview oQ2e-mtp: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Preview-oQ2e-mtp
- Checkpoints MLX MXFP4/MXFP8: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Preview-MLX-MXFP4-MXFP8-MTP
- Repositorio oMLX: https://github.com/jundot/omlx
- PR de mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2203
