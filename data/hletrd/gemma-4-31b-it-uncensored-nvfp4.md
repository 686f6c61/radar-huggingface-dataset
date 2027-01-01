# hletrd/gemma-4-31B-it-Uncensored-NVFP4

## Resumen

Gemma-4-31B-it-Uncensored-NVFP4 es una cuantizacion en NVFP4 del modelo Gemma 4 31B Instruct de Google, publicada por el usuario hletrd el 19 de diciembre de 2026. Ademas de la cuantizacion a 4 bits en formato NVFP4 (compressed-tensors), el modelo ha sido sometido a un proceso de abliteration o "uncensoring" que elimina total o parcialmente las capas de rechazo del modelo base, orientandolo a usos creativos o de investigacion sin las restricciones conversacionales habituales.

El modelo mantiene las capacidades multimodal de la familia Gemma 4 (entrada image-text-to-text), es decir, acepta imagenes y texto como entrada y genera texto como salida. El repositorio ocupa 24,8 GB en disco y su acceso esta restringido (gated) en Hugging Face, lo que obliga a aceptar condiciones antes de descargarlo.

Su relevancia practica reside en que ofrece una alternativa cuantizada a 4 bits de un modelo multimodal de 31B, rebajando considerablemente los requisitos de VRAM frente al modelo original en precision completa, a la vez que remueve las salvaguardas de seguridad del original. No obstante, esa misma remocion lo hace inadecuado para despliegue en produccion con usuarios finales sin filtros adicionales, y la licencia Apache 2.0 declarada en el repo convive con las condiciones de uso de Gemma, que el autor ha sustituido sin justificacion tecnica conocida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Gemma 4 |
| Parametros totales | 31B (segun nombre del modelo; recuento sin verificar en la info) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits), compressed-tensors, etiqueta 8-bit |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), transformers |

## Arquitectura y entrenamiento

El modelo base, google/gemma-4-31B-it, es un transformer multimodal de 31.000 millones de parametros de la cuarta generacion de Gemma, desarrollada por Google DeepMind. Segun los tags del repositorio, la variante ha sido modificada con tecnicas de abliteration (eliminacion de direcciones de rechazo en los pesos) y posteriormente cuantizada a NVFP4 mediante compressed-tensors. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO.

La cuantizacion NVFP4 es el formato de 4 bits de NVIDIA para inferencia en GPU Blackwell, con escalas por bloque y un minimo de precision float4 de NVIDIA. El repositorio conserva las etiquetas de transformers e image-text-to-text, lo que indica que mantiene la entrada multimodal original de Gemma 4. No se dispone de informacion sobre tecnicas adicionales como decodificacion especulativa o atencion lineal en esta variante concreta.

## Capacidades

- Generacion de texto y conversaciones multi-turno con etiquetas think de razonamiento (heredadas de Gemma 4 instruct).
- Entrada de imagenes y texto (image-text-to-text): descripcion, interpretacion y preguntas sobre imagenes.
- Generacion de codigo y resolucion de problemas matematicos, segun las capacidades de la familia Gemma 4.
- Soporte de tool calling y function calling heredado del modelo Instruct de Google.
- Razonamiento en multiples pasos y uso en agentes, segun las capacidades del base.
- Capacidades multilingues: no disponible el detalle de idiomas en la ficha del repo.
- Ausencia de filtros de seguridad de salida (uncensored/abliterated): el modelo no rechaza solicitudes que el original filtraria.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo abliterated sirve para estudiar que cambia cuando se eliminan las capas de rechazo, comparando sus respuestas con las de google/gemma-4-31B-it en el mismo prompt.
- Generacion creativa sin restricciones editoriales: escritura de ficcion, guiones y contenido adulto o controvertido que los modelos alineados se niegan a producir.
- Evaluacion de cuantizacion NVFP4: comparar calidad de salida frente al modelo de 31B en bf16 para medir la perdida de precision de la cuantizacion a 4 bits en tareas concretas.
- Procesado multimodal de documentos escaneados: el modelo acepta imagenes y texto, por lo que puede extraer y comentar contenido de capturas o paginas, aunque los recortes de seguridad reducen el alcance.
- Desarrollo de juegos de rol y narrativa interactiva: conversaciones largas con personajes que no rechazan temas duros, aprovechando la ventana del modelo base (no disponible la cifra exacta).
- Despliegue en GPU Blackwell con vLLM: la cuantizacion NVFP4 esta pensada para inferencia con Tensor Cores de 4 bits en estas GPU, reduciendo el coste de memoria frente a bf16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: a 4 bits, el tamano de pesos seria del orden de 15-18 GB mas overhead de kv cache; el repo ocupa 24,8 GB, coherente con una cuantizacion NVFP4 de un modelo de 31B. Las cifras exactas no estan en la informacion disponible.
- GPU recomendadas: NVIDIA Blackwell (B100, B200, GB200) son el objetivo de NVFP4; con cuantizaciones compatibles tambien cabria en H100 (80 GB) o A100 (80 GB).
- Cabe en consumer GPU: si, potencialmente en RTX 5090 o tarjetas de 24-32 GB, but el formato NVFP4 requiere soporte de hardware/software de NVIDIA Blackwell para aprovecharse.
- Opciones de despliegue: transformers (etiqueta endpoints_compatible), vLLM con soporte NVFP4, TGI; llama.cpp/Ollama no estan documentados en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-31B-it-Uncensored-NVFP4 (este) | 31B | no disponible | no disponible | apache-2.0 (en el repo) | Gated en HF |
| google/gemma-4-31B-it | 31B | no disponible | no disponible | condiciones de Gemma | Disponible en HF |
| Otras variantes Gemma 4 31B cuantizadas (GPTQ/AWQ, 4 bits) | 31B | no disponible | no disponible | condiciones de Gemma | Disponible en HF |

## Limitaciones y advertencias

- Sesgo y riesgo de seguridad: la abliteration elimina los mecanismos de rechazo; el modelo puede producir contenido dañino, desinformacion o instrucciones peligrosas, por lo que no es apto para produccion sin un filtro de salida propio.
- Alucinacion: al igual que el modelo base, puede inventar hechos, citas o codigo; la cuantizacion a 4 bits agrava el problema en tareas de razonamiento.
- Licencia: aunque el repo declara apache-2.0, el modelo base google/gemma-4-31B-it se rige por las condiciones de uso de Gemma, que restringen uso comercial en algunos casos; combinar una abliteration con licencia Apache puede no ser conforme con los terminos del base.
- Acceso restringido: el repo es gated y requiere aceptar condiciones en Hugging Face.
- Idiomas: no disponibles en la ficha; no se garantiza el comportamiento multilingue tras la abliteration.
- Cuantizacion NVFP4: el soporte software es mas limitado que GGUF o GPTQ/AWQ; puede perder precision en tareas de codigo o matematicas.
- Contexto: no disponible la longitud exacta; no se puede asumir el del modelo base sin verificar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Paper referenciado en tags: arxiv:2607.02770 (https://arxiv.org/abs/2607.02770)
