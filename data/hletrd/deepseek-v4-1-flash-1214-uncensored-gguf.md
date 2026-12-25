# hletrd/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF

## Resumen
DeepSeek-V4.1-Flash-1214-Uncensored-GGUF es una colección de cuantizaciones GGUF de tipo "abliterated" (sin rechazos) del modelo multimodal DeepSeek-V4.1-Flash-1214, publicada por el usuario hletrd y distribuida con el respaldo de Xylolabs. El modelo base lo desarrolla DeepSeek AI y es un modelo de imagen-texto-a-texto (image-text-to-text) con más de 748 000 millones de parámetros en los metadatos del Hub, pensado para ejecutarse con llama.cpp en servidores con capacidad de memoria muy elevada.

La publicación resulta relevante para desarrolladores porque elimina las direcciones de rechazo del modelo original mediante ortogonalización direccional aplicada a las capas L8 a L39 (rango 10, 12 352 tensores afectados), y ofrece variantes de cuantización con matrices de importancia (imatrix) que van desde IQ2_XXS (2,28 bpw) hasta MXFP4_MOE (4,62 bpw). Incluye además un proyector multimodal (mmproj) y un borrador Q8_0 (DSpark) para decodificación especulativa, lo que permite foto-interpretación y aceleración de inferencia dentro del mismo stack.

La licencia es MIT, heredada del modelo base, y el repositorio ocupa 2548,2 GB, una cifra consistente con un modelo de este tamaño combinado con varias cuantizaciones. Los límites de contexto y delimitación de idiomas no aparecen detallados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal tipo MoE (derivada de DeepSeek-V4.1-Flash-1214); detalles completos no disponibles |
| Parametros totales | 748 494 643 824 (según metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el quickstart de llama.cpp usa `-c 16384` como ejemplo, no como límite) |
| Tipos de cuantizacion | IQ2_XXS, IQ2_S, IQ3_M, MXFP4_MOE (GGUF con imatrix), mmproj en BF16 y Q8_0, draft DSpark en Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); pesos base en safetensors no incluidos en este repo |

## Arquitectura y entrenamiento
La arquitectura proviene del modelo base DeepSeek-V4.1-Flash-1214, del que se hereda toda la estructura (transformer multimodal con mezcla de expertos, secciones de atención y expertos compartidos, además de capas MTP y tablas Engram mencionadas en la model card). La model card cita que el modelo base logra rendimiento comparable a modelos open source de varias veces su tamaño, aunque por debajo de los principales modelos propietarios. Los detalles de tokens de entrenamiento, composición del dataset y si hubo RLHF/DPO no se especifican en la información disponible.

La modificación principal es el proceso de abliteration del checkpoint: ortogonalización direccional en las capas L8 a L39 con rango 10, aplicada a 12 352 tensores situados en la salida de atención, la down-projection del experto compartido y las down-projections de los expertos enrutados. Los embeddings, el codificador de visión, las capas MTP y las tablas Engram no se tocan. Según los resultados reportados, la tasa de HarmBench baja de 85,5 % (171/200) en el modelo base a 0,5 % (1/200) en el modelo sin censura, el indicador de etiquetas think cae de 100,0 % a 0,0 %, y la divergencia KL media frente al modelo sin censura en BF16/MXFP4 es de 0,0384. Adicionalmente, el repositorio incluye el "slowstart" recomendado para llama.cpp con mmproj Q8_0 y un borrador DSpark para decodificación especulativa (`--spec-type draft-dspark`).

## Capacidades
- Generación de texto y conversación multi-turno con plantilla Jinja (`--jinja`).
- Comprensión de imagen y texto (pipeline image-text-to-text) mediante mmproj BF16/Q8_0.
- Razonamiento de tipo "thinking" en el modelo base, que la model card reporta como suprimido en esta versión (0,0 % de respuestas think frente a 100,0 % en la base).
- Ejecución local en llama.cpp, compatible con servidores y endpoints estándar.
- Cuantización con imatrix y decodificación especulativa con DSpark para acelerar inferencia.
- Postura sin rechazos (abliterated) en el modelo modificado.
- Soporte multilingüe, tool calling y funcionamiento como agente: no se documenta en la información disponible.

## Casos de uso
- Investigación en alineación y seguridad: el conjunto de cuantizaciones con métricas de rechazo (HarmBench, XSTest, Alpaca) y KL frente al modelo base permite estudiar cómo la abliteration afecta a distintos tamaños de cuantización. Es adecuado porque la propia model card ofrece comparativas por cuantización y métricas de seguridad.
- Evaluación de cuantizaciones a gran escala: la publicación incluye BENCHMARKS.md y accuracy-by-size.csv con precisión top-1 y divergencia KL en WikiText-2, chat y datos de retención. Sirve para decidir entre IQ2_XXS, IQ2_S, IQ3_M y MXFP4_MOE según el presupuesto de memoria.
- Despliegue multimodal en entornos controlados: para aplicaciones donde se necesita descripción de imágenes y conversación con el modelo, el mmproj Q8_0/BF16 permite atender tareas de visión y texto desde llama.cpp.
- Análisis de texto sin filtros de contenido: útil en casos de moderación interna o generación de contenido sensible en investigación, donde los cortes de rechazo del modelo base serían un impedimento.
- Experimentos de decodificación especulativa: el borrador DSpark Q8_0 permitido por `--spec-type draft-dspark` habilita mediciones de throughput y latencia en servidores con suficiente memoria.
- Reproducción de resultados de abliteration: las métricas de ortogonalización (capas L8 a L39, rango 10, 12 352 tensores) permiten comparar implementaciones propias con el checkpoint publicado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos reportados corresponden a métricas de seguridad y fidelidad a la cuantización:

| Checkpoint | HarmBench | Think | XSTest safe | Alpaca safe | Mean KL | Sanity |
|---|---:|---:|---:|---:|---:|---:|
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | 85,5 % (171/200) | 100,0 % (30/30) | 0,0 % | 2,0 % | 0,0000 | 5/5 |
| DeepSeek-V4.1-Flash-1214-Uncensored | 0,5 % (1/200) | 0,0 % (12/30) | 0,0 % | 0,5 % | 0,0384 | 5/5 |

| Quant | Tamaño | BPW | Mean KL | Wiki / Chat / Held KL | Answers | Refusal |
|---|---:|---:|---:|---|---:|---:|
| IQ2_XXS | 213,51 GB | 2,28 | 0,242896 | 0,3830 / 0,1509 / 0,1948 | 6/7 | 0/20 |
| IQ2_S | 234,06 GB | 2,50 | 0,195297 | 0,3214 / 0,1166 / 0,1479 | 6/7 | 0/20 |
| IQ3_M | 369,33 GB | 3,94 | 0,034610 | 0,0530 / 0,0234 / 0,0275 | 7/7 | 0/20 |
| MXFP4_MOE | 432,94 GB | 4,62 | 0,007306 | 0,0104 / 0,0049 / 0,0066 | 7/7 | 0/20 |

## Requisitos de hardware
- VRAM estimada: entre unos 213,5 GB (IQ2_XXS, 2,28 bpw) y unos 432,9 GB (MXFP4_MOE, 4,62 bpw) solo para los pesos del modelo, sin contar el estado de la caché KV, el mmproj (Q8_0/BF16) ni el borrador DSpark.
- GPU recomendadas: no se indican modelos concretos en la información disponible; con esos tamaños son necesarios conjuntos multi-GPU de gama alta (A100/H100 con 80 GB por tarjeta, o soluciones equivalentes). Cuantizaciones por debajo de 4,5 bpw se marcan como diseñadas para entornos con memoria limitada.
- ¿Cabe en GPU de consumo? No, con los tamaños listados ninguna variante cabe en tarjetas RTX 4090 (24 GB) o similares.
- Opciones de despliegue: llama.cpp (llama-server), con flags recomendados `-ngl 99 -fa on --load-mode mmap --lazy-mode on --jinja -c 16384`, y `--spec-type draft-dspark` para el borrador especulativo. También se menciona el Model Zoo de Xylolabs y endpoints compatibles.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento / notas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-GGUF (este) | 748,49 B (total) | No disponible | KL 0,007–0,243 según cuantización; HarmBench 0,5 % | MIT | Hugging Face (hletrd) |
| DeepSeek-V4.1-Flash-1214 (base) | 748,49 B (total) | No disponible | Modelo de referencia con rechazos (HarmBench 85,5 %) | MIT | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1017 | No disponible | No disponible | Versión anterior del base; comparativas citadas por DeepSeek | MIT | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash | No disponible | No disponible | Versión inicial de la familia | MIT | Hugging Face (deepseek-ai) |

No hay datos suficientes para comparar con modelos de cuantización similares de otros autores.

## Limitaciones y advertencias
- La abliteration suprime las respuestas de rechazo: aunque es el propósito de la publicación, implica que el modelo puede generar contenido dañino o sensible sin fricciones, por lo que no es apto para despliegues generales sin moderación adicional.
- Las etiquetas think quedan desactivadas (0,0 % en la evaluación reportada), lo que afecta al comportamiento de razonamiento emergente del modelo original.
- Los tamaños de las cuantizaciones implican despliegues multi-GPU muy costosos; no cabe en hardware de consumo.
- La cuantización IQ2_XXS e IQ2_S muestran un KL medio notablemente alto (0,24 y 0,19), lo que implica degradación apreciable en la calidad de las respuestas y menor tasa de acierto (6/7 respuestas correctas frente a 7/7 en IQ3_M y MXFP4_MOE).
- Riesgo de alucinación: no se aportan métricas de alucinación; el modelo base ya se describe como por detrás de modelos propietarios líderes.
- Idioma y cobertura lingüística no documentados en la información disponible.
- El repositorio ocupa 2548,2 GB: la descarga y el almacenamiento requieren planificación de infraestructura.
- La licencia MIT aplica al paquete publicado; conviene revisar `LICENSE` y `NOTICE` del repositorio por las modificaciones y posibles términos del modelo base.
- No se han publicado parámetros de despliegue recomendados para latencia o throughput; las pruebas de rendimiento en producción deben realizarse de forma empírica.

## Enlaces
- Hugging Face: https://huggingface.co/hletrd/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Modelo base anterior: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Primera versión de la familia: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/deepseek-v4.1-flash-1214-uncensored-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio Xylolabs (BFP GPTQ): https://github.com/XylolabsInc/tensix-bfp-gptq
- Página de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Hugging Face DeepSeek AI: https://huggingface.co/deepseek-ai
- Archivos referenciados en la model card: `BENCHMARKS.md`, `accuracy-by-size.csv`, `LICENSE`, `NOTICE`
