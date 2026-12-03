# MuXodious/Inkling-2-Mini-ARA-heresy-GGUF

## Resumen

Inkling-2-Mini-ARA-heresy-GGUF es una distribucion en formato GGUF del modelo Inkling-2-Mini-ARA-heresy, un fine-tune del modelo multimodal Inkling-2-Mini (26.070 millones de parametros) producido por el usuario MuXodious mediante la tecnica de "abliteration" conocida como Heretic. El objetivo del modelo es reducir el comportamiento de rechazo (refusals) del modelo base, es decir, eliminar parcialmente las capas de alineacion que hacen que el modelo se niegue a responder ciertas peticiones, manteniendo al mismo tiempo una divergencia KL baja respecto al original.

El modelo es de tipo image-text-to-text, con arquitectura MoE (mezcla de expertos) y estructura de "3D Experts", lo que lo hace adecuado para tareas multimodales que combinan imagen y texto. El fine-tune se aplico sobre 22 de las 24 capas del transformer, utilizando una variante personalizada de Arbitrary-Rank Ablation (ARA) con normalizacion de filas, y se distribuye bajo licencia Apache 2.0.

La relevancia de esta ficha radica en que documenta un modelo "uncensored/decensored" orientado a investigadores que necesitan estudiar el comportamiento de modelos sin las capas de rechazo, y en que ofrece cuantizaciones GGUF para su despliegue en hardware de consumo. No obstante, se trata de un modelo derivado con escasa documentacion tecnica publica y sin datos de benchmarks exhaustivos mas alla de PIQA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con estructura "3D Experts", tipo image-text-to-text |
| Parametros totales | 26.070.385.152 (aprox. 26,07 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (multiples cuantizaciones; se desaconseja explicitamente la version 2.63BPW) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo principal); el modelo base en safetensors |
| Tamano del repo | 40,9 GB |
| Modelo base | MuXodious/Inkling-2-Mini-ARA-heresy |
| Libreria | transformers |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo parte de Inkling-2-Mini, un transformer multimodal con arquitectura de mezcla de expertos (MoE) y una estructura que el autor denomina "3D Experts", soportada por PeFT v0.22+ para el wrapping de capas. El fine-tune se realizo con la herramienta Heretic v2.2.0.dev0, un motor de abliteration que aplica una variante personalizada de Arbitrary-Rank Ablation (ARA) con normalizacion de filas activada. A diferencia de la abliteration estandar, que suele limitarse a las capas de atencion (ATTN), el autor modifico practicamente las 24 capas del modelo, seleccionando un indice de capa inicial de 1 y final de 22.

El proceso de entrenamiento consistio en 225 ensayos con una duracion total de 24 horas (excluyendo investigacion y programacion) y un coste de 36,71 USD en alquiler de GPU. Se utilizaron datasets personalizados de contenido danino e inofensivo, con un prompt de sistema vacio y un prefijo de respuesta especifico con etiquetas think y de contenido de texto. Los hiperparametros finales del ensayo seleccionado (Trial 202) fueron: peso de preservacion de buen comportamiento 0,5846, peso de direccionamiento de mal comportamiento 0,0031, peso de sobrecorreccion relativa 0,6950 y neighbor_count de 15. El resultado final reporta 9 rechazos de 101 (frente a 101 de 101 iniciales) con una divergencia KL de 0,0895.

## Capacidades

- Generacion de texto conversacional multi-turno, orientada a dialogos abiertos.
- Procesamiento multimodal image-text-to-text: acepta imagenes junto con texto como entrada.
- Razonamiento y generacion de contenido sin las capas de rechazo habituales (modelo "uncensored/decensored"), lo que permite respuestas a peticiones que el modelo base rechazaria.
- Soporte de modo de pensamiento (thinking mode) mediante etiquetas think en el prefijo de respuesta.
- Arquitectura MoE con multiples expertos, lo que permite activar solo una parte de los parametros por token (aunque el numero de parametros activos no esta documentado).
- Capacidades multilingues: no documentadas en la informacion disponible.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente.

## Casos de uso

- Investigacion sobre alineacion y rechazo: el modelo permite estudiar como se comporta una red neuronal sin las capas de refusal, comparando respuestas con el modelo original para analizar sesgos y mecanismos de seguridad. Es adecuado porque ofrece una version con divergencia KL controlada (0,0895) respecto al original.
- Evaluacion de tecnicas de abliteration: sirve como caso de estudio para validar la eficacia de ARA y Heretic en arquitecturas MoE con estructura 3D Experts, ya que documenta 225 ensayos con metricas de rechazo y KL.
- Generacion de contenido creativo sin restricciones: para proyectos de escritura, guion o narrativa que requieran explorar tematicas sensibles sin que el modelo se niegue a continuar, gracias a la reduccion de rechazos de 101/101 a 9/101.
- Despliegue en hardware de consumo: las cuantizaciones GGUF permiten ejecutar el modelo en GPUs consumer o incluso en CPU con llama.cpp u Ollama, facilitando pruebas locales sin infraestructura de datacenter.
- Analisis de imagenes con descripcion textual: al ser image-text-to-text, puede emplearse para tareas de captioning, VQA o descripcion de contenido visual en entornos de investigacion.
- Base para fine-tunes derivados: el autor publica un adaptador LoRA (y su version GGUF) que permite decensorizar sobre la marcha el modelo base o merges basados en Inkling-2-Mini, lo que lo convierte en punto de partida para otros fine-tunes.
- Experimentacion con modos de pensamiento: el prefijo de respuesta con etiquetas think permite probar tecnicas de razonamiento explicito en un modelo abliterado.

## Benchmarks y rendimiento

Los unicos datos de benchmarks publicados en la informacion disponible corresponden a PIQA, comparando varios ensayos (T202, T058, T128, T085) con el modelo original:

| Benchmark | Metrica | T202 | T058 | T128 | T085 | Original |
|---|---|---|---|---|---|---|
| PIQA | acc | 0,8079 | 0,8058 | 0,8128 | 0,8014 | 0,8058 |
| PIQA | acc_norm | 0,8303 | 0,8248 | 0,8232 | 0,8232 | 0,8292 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de 26,07 mil millones de parametros en GGUF requiere aproximadamente 14-16 GB en cuantizacion Q4, 18-20 GB en Q5, y 26-28 GB en Q8 (estimacion basada en el tamano de parametros, no confirmada por el autor).
- GPU recomendadas: no especificadas por el autor. Por tamano, una RTX 4090 (24 GB) podria ejecutar cuantizaciones Q4/Q5; para Q8 o FP16 se requeriria A100 (40/80 GB) o H100.
- Cabe en GPU consumer: si, en cuantizaciones bajas (Q4 o inferiores) en GPUs con 16-24 GB de VRAM; el autor desaconseja la version 2.63BPW por su baja calidad.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el repo incluye la etiqueta "endpoints_compatible" y "imatrix", lo que sugiere compatibilidad con herramientas de cuantizacion con importance matrix.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-ARA-heresy-GGUF | 26,07 mil millones | no disponible | Apache 2.0 | GGUF | Fine-tune abliterado, multimodal, MoE |
| Inkling-2-Mini (base) | 26,07 mil millones | no disponible | no disponible | safetensors | Modelo original con alineacion intacta |
| Modelos abliterados de 7-8B (p. ej. Llama-3-8B abliterated) | ~8 mil millones | 8K-128K | variable | GGUF/safetensors | Menor tamano, menor capacidad multimodal |

No se dispone de datos de rendimiento comparativo con alternativas de la misma categoria en la informacion proporcionada. La comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- Modelo "uncensored/decensored": la eliminacion de las capas de rechazo implica que puede generar contenido danino, ofensivo o ilegal sin filtros; no es apto para produccion orientada al publico general sin moderacion adicional.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al ser un fine-tune de abliteration, la divergencia KL de 0,0895 sugiere cambios moderados respecto al original, pero no se han evaluado tareas de factualidad.
- Idiomas soportados: no documentados; se desconoce si mantiene el multilingueismo del modelo base.
- Longitud de contexto: no documentada, lo que impide planificar casos de uso con ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales; el usuario asume la responsabilidad legal.
- La version 2.63BPW esta explicitamente desaconsejada por el autor por su baja calidad; se recomienda usar Q2 de Unsloth combinado con el LoRA como alternativa.
- El modelo base es un fine-tune de un modelo no identificado publicamente (Inkling-2-Mini), por lo que la procedencia y los datos de entrenamiento originales no estan documentados en esta ficha.
- El proceso de abliteration se realizo con 225 ensayos y un coste de 36,71 USD, pero no se han validado los resultados en tareas distintas de PIQA.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/MuXodious/Inkling-2-Mini-ARA-heresy-GGUF
- Modelo base (safetensors): https://huggingface.co/MuXodious/Inkling-2-Mini-ARA-heresy
- Adaptador LoRA: https://huggingface.co/MuXodious/Inkling-2-Mini-ARA-heresy-LoRA
- Version GGUF del LoRA: https://huggingface.co/MuXodious/Inkling-2-Mini-ARA-heresy-LoRA/tree/main/GGUF
- Repositorio de Heretic: https://github.com/p-e-w/heretic
- Pull request de Arbitrary-Rank Ablation: https://github.com/p-e-w/heretic/pull/211
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
