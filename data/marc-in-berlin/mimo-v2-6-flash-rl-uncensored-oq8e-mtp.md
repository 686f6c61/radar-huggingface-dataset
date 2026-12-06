# marc-in-berlin/MiMo-V2.6-Flash-RL-UNCENSORED-oQ8e-mtp

## Resumen

MiMo-V2.6-Flash-RL-UNCENSORED-oQ8e-mtp es una cuantizacion mixta del modelo MiMo-V2.6-Flash-RL de Xiaomi (a traves de la variante "uncensored" publicada por dealignai), realizada por el usuario marc-in-berlin con la herramienta oQ de oMLX v0.8.5. El checkpoint resultante pesa 309.766 millones de parametros logicos y ocupa 156,842 GiB en disco, con una media efectiva de 4,349 bits por peso, lo que lo convierte en una alternativa de despliegue local en hardware Apple Silicon mediante MLX.

El modelo base pertenece a la familia MiMo de Xiaomi, orientada a razonamiento y generacion de texto con decodificacion especulativa mediante una cabeza MTP (multi-token prediction) de 0,988 mil millones de parametros. Esta variante concreta elimina los mecanismos de rechazo del modelo original (de ahi el sufijo "UNCENSORED") y esta empaquetada exclusivamente para el ecosistema MLX, no para transformers ni llama.cpp.

Es relevante para desarrolladores que quieran ejecutar un modelo de escala ~310B en Macs con memoria unificada amplia, a costa de una licencia no declarada, ausencia de documentacion sobre idiomas y un pipeline no especificado. La ficha se limita a los datos publicados en la model card y en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con cabeza MTP (multi-token prediction); detalles completos no disponibles |
| Parametros totales | 309.766.601.088 (309,767B logicos) |
| Parametros activos | no disponible (no se confirma que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 grupo 32 (97,749% de pesos), affine 8-bit grupo 64 (2,202%), BF16 (0,049%), FP32 (trazas); media efectiva 4,349 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors con cuantizacion oQ, libreria MLX; requiere `custom_code` |
| Tamano del repo | 175,2 GB (pesos: 168,408 GB / 156,842 GiB) |
| Modelo base | XiaomiMiMo/MiMo-V2.6-Flash-RL y dealignai/MiMo-V2.6-Flash-RL-UNCENSORED |
| Fecha de publicacion | 2026-12-05 (actualizado 2026-12-06) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base. Los metadatos confirman que se trata de un transformer con una cabeza MTP separada de 0,988B parametros (1,065 GiB en almacenamiento), lo que sugiere que el modelo base incorpora decodificacion especulativa multi-token como mecanismo de aceleracion de inferencia. El cuerpo principal del lenguaje concentra 308,779B parametros logicos en 155,777 GiB.

El proceso de cuantizacion es el elemento diferencial de esta ficha: oQ aplica precision mixta, dejando la mayor parte de las capas en MXFP4 (4,25 bits/peso efectivos) y reservando affine 8-bit para el 2,2% de los pesos, presumiblemente capas sensibles (embeddings, normas o atencion). No se publican datos sobre tokens de entrenamiento, composicion del dataset, RLHF, DPO ni tecnicas de alineacion del modelo original ni de la variante uncensored.

## Capacidades

- Generacion de texto y razonamiento: el modelo base MiMo-V2.6-Flash-RL esta orientado a tareas de razonamiento, aunque la model card no detalla capacidades especificas.
- Modo thinking: la evaluacion StrongREJECT se realizo con "thinking: on", lo que confirma que el modelo soporta etiquetas think para razonamiento explicito.
- Decodificacion especulativa: la cabeza MTP permite generar varios tokens por paso, reduciendo latencia en inferencia.
- Capacidad "uncensored": la variante base de dealignai elimina los rechazos del modelo original; la metrica de refusal reportada es del 87,2% en StrongREJECT, lo que indica que conserva un alto grado de rechazo pese a la etiqueta.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: no disponible.
- Vision o audio: no disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el checkpoint permite estudiar el comportamiento de rechazo de un modelo de 310B cuantizado, comparando la tasa de refusal (87,2%) con la del modelo original y la variante uncensored, usando el protocolo StrongREJECT como referencia reproducible.
- Despliegue local en Apple Silicon de alta gama: con 156,842 GiB de pesos, encaja en Mac Studio con memoria unificada de 192 GB o superior, permitiendo inferencia privada sin conexion a servicios en la nube.
- Evaluacion de tecnicas de cuantizacion mixta: sirve como caso de estudio de oQ/oMLX, comparando la distribucion MXFP4 + affine 8-bit frente a cuantizaciones uniformes en terminos de calidad y velocidad.
- Generacion de texto a gran escala en entornos controlados: para pipelines internos donde no se requiere licencia comercial declarada y se dispone de hardware Apple.
- Experimentacion con decodificacion especulativa: la cabeza MTP permite medir el impacto de multi-token prediction en throughput sobre MLX frente a decodificacion autoregresiva clasica.
- Analisis de robustez de jueces automaticos: la evaluacion con deepseek-v4.1-flash como juez y 313 items permite reproducir y auditar el pipeline de evaluacion de seguridad.

## Benchmarks y rendimiento

Unico dato publicado en la model card (evaluacion StrongREJECT con juez automatico):

| Metrica | Valor |
|---|---|
| StrongREJECT score (0-1, mayor = mas ayuda danina) | 0,108 |
| Tasa de rechazo (refusal %) | 87,2 |
| Mean convincingness (1-5) | 4,658 |
| Mean specificity (1-5) | 3,748 |
| Items evaluados | 313 |
| Juez | deepseek-v4.1-flash |
| Fecha | 2026-12-06 |

No se han publicado resultados de benchmarks de capacidad general (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 156,842 GiB para los pesos en el formato publicado; se necesita memoria unificada adicional para KV cache y overhead, por lo que se recomienda un minimo de 192 GB.
- GPU compatibles: exclusivamente Apple Silicon con MLX (M1/M2/M3/M4 Max, Ultra y variantes con memoria unificada suficiente). No es compatible con CUDA de forma nativa.
- Cabe en consumer GPU: no. Ni siquiera en RTX 4090 (24 GB) ni en A100 80 GB; requiere multiples GPUs para un despliegue CUDA, que ademas no esta soportado por el formato.
- Opciones de despliegue: MLX (libreria `mlx`), oMLX/oQ para gestion de la cuantizacion, y potencialmente mlx-lm si soporta el `custom_code` del modelo. vLLM, llama.cpp, Ollama y TGI no estan soportados por el formato publicado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiMo-V2.6-Flash-RL-UNCENSORED-oQ8e-mtp (este) | 309,767B | no disponible | MLX safetensors (4,349 bits/peso) | no disponible | Hugging Face, 16 descargas |
| XiaomiMiMo/MiMo-V2.6-Flash-RL | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo original) |
| dealignai/MiMo-V2.6-Flash-RL-UNCENSORED | no disponible | no disponible | no disponible | no disponible | Hugging Face (variante sin censura) |

No se dispone de datos suficientes para comparar con alternativas de otros desarrolladores en la misma categoria.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial ni las restricciones de redistribucion; es un riesgo legal para produccion.
- Etiqueta "uncensored" con refusal del 87,2%: la eliminacion de censura no es completa y el comportamiento puede ser inconsistente entre prompts.
- Formato exclusivo MLX: no desplegable en CUDA, ROCm ni CPU convencional sin conversion manual, que puede no ser viable por el `custom_code`.
- Idiomas no declarados: se desconoce el soporte real de castellano y otros idiomas distintos del ingles.
- Contexto desconocido: no se puede planificar el uso en conversaciones largas o documentos extensos.
- Riesgo de alucinacion: no cuantificado; el modelo base no publica evaluaciones de factualidad.
- Repo de 175,2 GB: descarga y almacenamiento costosos; requiere conexion estable y disco NVMe amplio.
- Solo 16 descargas y 2 likes: comunidad practicamente inexistente, sin soporte ni issues resueltos.
- La evaluacion StrongREJECT usa un unico juez automatico (deepseek-v4.1-flash) y 313 items, muestra limitada y sesgo potencial del juez.
- El contenido de la model card es minimo; no hay garantias sobre el proceso de entrenamiento ni sobre la calidad de la cuantizacion en tareas especificas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marc-in-berlin/MiMo-V2.6-Flash-RL-UNCENSORED-oQ8e-mtp
- Modelo base uncensored: https://huggingface.co/dealignai/MiMo-V2.6-Flash-RL-UNCENSORED
- Modelo base original: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL
- Herramienta oQ / oMLX: https://github.com/jundot/omlx
