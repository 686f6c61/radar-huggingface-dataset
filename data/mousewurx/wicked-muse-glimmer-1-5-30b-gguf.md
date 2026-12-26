# MouseWurX/Wicked-Muse-Glimmer-1.5-30B-GGUF

## Resumen

Wicked-Muse-Glimmer-1.5-30B-GGUF es una cuantización en formato GGUF del modelo Muse-Glimmer-1.5-30B de Meta (27.854.794.240 parámetros según los metadatos del Hub), publicada por el usuario MouseWurX mediante su método propio denominado WickTrim, que combina cuantización de precisión mixta con una matriz de importancia (imatrix) para minimizar la divergencia respecto al modelo original. El objetivo es hacer viable la inferencia local de un modelo de 30B en GPUs de consumo, ofreciendo variantes desde 10,7 GB (IQ2_XXS) hasta 19,8 GB (Q5_K_M).

La relevancia de esta publicación radica en que cuantiza un modelo de Meta no distribuido oficialmente en GGUF y en que el autor publica métricas de error respecto al modelo completo (por ejemplo, 0,011 en texto de Wikipedia para el archivo Q4_K_M de 16,9 GB), además de comparaciones frente a cuantizaciones de Unsloth, Xylolabs e ISTA-DASLab a igualdad de tamaño. El repositorio tiene 213,5 GB y 13.145 descargas acumuladas, con licencia Apache 2.0.

No es un modelo nuevo sino un artefacto de distribución: la arquitectura, los datos de entrenamiento y las capacidades subyacentes corresponden al modelo base de Meta, sobre el que la model card no aporta detalles técnicos más allá de su tamaño y de que los archivos resultantes son solo de texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (heredada del modelo base Muse-Glimmer-1.5-30B de Meta; no se especifica en la model card) |
| Parámetros totales | 27.854.794.240 (~27,85B según metadatos del Hub; etiquetado como 30B) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | IQ2_XXS (10,7 GB), IQ3_XXS (11,5 GB), Q3_K_M (14,1 GB), IQ4_XS (15,3 GB), Q4_K_M (16,9 GB), Q5_K_M (19,8 GB); precisión mixta con imatrix (método WickTrim) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y aplicaciones basadas en él) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base Muse-Glimmer-1.5-30B ni sus datos de entrenamiento (número de tokens, composición del corpus, uso de RLHF/DPO). Toda la información técnica disponible se refiere al proceso de cuantización: WickTrim aplica precisión mixta guiada por una matriz de importancia (imatrix) y selecciona los tipos de cuantización por capa para reducir el error de predicción del siguiente token respecto al modelo de precisión completa. Los archivos resultantes están etiquetados como "text only".

El autor reporta métricas de error (divergencia en la predicción del siguiente token frente al modelo completo, donde 0 sería una copia perfecta) sobre tres dominios: texto de Wikipedia, código C y otro código. Para el archivo de 10,7 GB (IQ2_XXS) el error es de 0,108 / 0,084 / 0,091; para el de 16,9 GB (Q4_K_M), de 0,011 / 0,015 / 0,017; y para el de 19,8 GB (Q5_K_M), de 0,005 / 0,006 / 0,006. La model card advierte de que los tres archivos más pequeños se seleccionaron por estas puntuaciones y que en los archivos de 10,7 y 11,5 GB el último paso de escalado también se eligió con ellas.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Codificación: el autor evalúa el error de cuantización específicamente sobre código C y otro código, lo que indica que el modelo base maneja ambos dominios; no se detallan capacidades concretas más allá de esto.
- La model card indica que "These files handle text only": no hay soporte declarado de visión, audio ni otras modalidades.
- No se menciona soporte de tool calling, function calling, modo de razonamiento con etiquetas think, ni capacidades de agentes.
- Integración con aplicaciones basadas en llama.cpp mediante `llama-server` con la opción `--jinja` (soporte de plantilla de chat Jinja).
- El tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia tipo API.

## Casos de uso

- Inferencia local en GPU de consumo: ejecutar un modelo de ~27,85B parámetros en tarjetas de 12 GB con el archivo IQ2_XXS de 10,7 GB (10,1 GB de memoria ocupada) o en tarjetas de 16 GB con el Q3_K_M de 14,1 GB (13,3 GB ocupados), según las estimaciones del autor.
- Asistente conversacional en estación de trabajo con 24 GB de VRAM: usar el archivo Q4_K_M de 16,9 GB (16,2 GB ocupados), que presenta un error de 0,011 en Wikipedia y 0,015 en C, dejando margen para el contexto de chat.
- Generación y revisión de código en local sin conexión: los archivos Q4_K_M y Q5_K_M mantienen errores por debajo de 0,02 en código C y otros lenguajes, lo que permite usarlos en tareas de autocompletado o explicación de código con degradación controlada respecto al modelo completo.
- Servidor de inferencia propio con `llama-server --jinja -ngl 99`: desplegar el GGUF detrás de una API compatible con OpenAI para aplicaciones internas, aprovechando la etiqueta `endpoints_compatible` y la plantilla de chat Jinja.
- Comparación experimental de métodos de cuantización: investigadores que estudien precisión mixta e imatrix pueden reproducir las métricas de error publicadas (Wikipedia, C, otros lenguajes) frente a las cuantizaciones de Unsloth, Xylolabs e ISTA-DASLab.
- Evaluación de trade-offs tamaño/calidad en pipelines de CI: elegir entre variantes desde 10,7 GB hasta 19,8 GB según la memoria disponible del runner, con datos objetivos de error para cada nivel de compresión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval, GSM8K ni similares). Las únicas métricas publicadas son de error de cuantización respecto al modelo completo, en una escala donde 0 es una copia perfecta y menor es mejor:

| Archivo | Descarga | Memoria GPU estimada | Error Wikipedia | Error código C | Error otro código |
|---|---|---|---|---|---|
| 10.7GB-IQ2_XXS | 10,7 GB | 10,1 GB | 0,108 | 0,084 | 0,091 |
| 11.5GB-IQ3_XXS | 11,5 GB | 10,9 GB | 0,079 | 0,062 | 0,066 |
| 14.1GB-Q3_K_M | 14,1 GB | 13,3 GB | 0,034 | 0,026 | 0,032 |
| 15.3GB-IQ4_XS | 15,3 GB | 14,5 GB | 0,024 | 0,031 | 0,034 |
| 16.9GB-Q4_K_M | 16,9 GB | 16,2 GB | 0,011 | 0,015 | 0,017 |
| 19.8GB-Q5_K_M | 19,8 GB | 18,9 GB | 0,005 | 0,006 | 0,006 |

Comparación con cuantizaciones alternativas a igualdad de tamaño (error en Wikipedia / C / otro código, según los datos de la model card):

| Tamaño aprox. | WickTrim | Unsloth | Xylolabs GSQ-RCO | ISTA DASLab GSQ-RCO |
|---|---|---|---|---|
| ~10 GB | 0,108 / 0,084 / 0,091 | 0,121 / 0,109 / 0,115 | 0,118 / 0,117 / 0,130 | 0,169 / 0,163 / 0,189 |
| ~11 GB | 0,079 / 0,062 / 0,066 | 0,085 / 0,077 / 0,082 | 0,085 / 0,093 / 0,101 | 0,107 / 0,111 / 0,128 |
| ~13 GB | 0,034 / 0,026 / 0,032 | 0,036 / 0,036 / 0,039 | 0,031 / 0,035 / 0,038 | no disponible en el rango mostrado |

El autor indica que en 10,7 GB su archivo tiene un 11 % menos de error que el UD-IQ2_XXS de Unsloth en Wikipedia, un 22 % menos en C y un 21 % menos en otros lenguajes; frente al IQ2_XXS de Xylolabs, un 8 %, 28 % y 30 % menos respectivamente.

## Requisitos de hardware

- VRAM estimada para inferencia (según la model card): 10,1 GB (IQ2_XXS), 10,9 GB (IQ3_XXS), 13,3 GB (Q3_K_M), 14,5 GB (IQ4_XS), 16,2 GB (Q4_K_M) y 18,9 GB (Q5_K_M), sin contar el margen adicional para el contexto de chat.
- GPU recomendadas: el autor sugiere empezar por el archivo de 10,7 GB en tarjetas de 12 GB y por el de 14,1 GB en tarjetas de 16 GB, si bien aclara que esas recomendaciones se calcularon por tamaño y no se han probado en esas tarjetas. No se mencionan A100, H100 ni RTX 4090 de forma explícita.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB o más con las variantes pequeñas; en 24 GB (por ejemplo, RTX 3090/4090) encajan Q4_K_M (16,2 GB) y Q5_K_M (18,9 GB) con margen para contexto.
- Opciones de despliegue: cualquier aplicación basada en llama.cpp que soporte Muse Glimmer 1.5; el ejemplo oficial es `llama-server -m Wicked-Muse-Glimmer-1.5-30B-11.5GB-IQ3_XXS.gguf --jinja -ngl 99`. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo / artefacto | Parámetros | Contexto | Calidad de cuantización (error Wikipedia, ~10-11 GB) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wicked-Muse-Glimmer-1.5-30B-GGUF (WickTrim) | ~27,85B | No disponible | 0,108 (10,7 GB) / 0,079 (11,5 GB) | Apache 2.0 | GGUF en HF, 13.145 descargas |
| Muse-Glimmer-1.5-30B-GGUF de Unsloth | ~27,85B (mismo base) | No disponible | 0,121 (10 GB) / 0,085 (11 GB) | No disponible (modelo base Apache 2.0) | GGUF en HF |
| Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF (Xylolabs) | ~27,85B (mismo base) | No disponible | 0,118 (10 GB) / 0,085 (11 GB) | No disponible | GGUF en HF |
| Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF (ISTA DASLab) | ~27,85B (mismo base) | No disponible | 0,169 (10 GB) / 0,107 (11 GB) | No disponible | GGUF en HF |

Todas las alternativas cuantizan el mismo modelo base de Meta, por lo que parámetros y capacidades son equivalentes; la diferencia está en la técnica de cuantización y en el error resultante. A partir de 13 GB, la model card reconoce que los archivos de otros autores pueden ser mejores (Xylolabs obtiene 0,031 frente a 0,034 en el rango de 13 GB), y que Unsloth obtiene 0,007 frente a 0,005 en ~18,5 GB.

## Limitaciones y advertencias

- La cuantización reduce la fidelidad: el propio autor advierte de que "shrinking a model always makes its answers a little different from the original's"; en el archivo de 10,7 GB el error es de 0,108 en Wikipedia, más de diez veces el del Q4_K_M.
- No es una release oficial de Meta: la model card indica explícitamente que Meta no respalda esta versión.
- Solo texto: los archivos handle text only; no hay visión ni otras modalidades.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento en castellano ni en otros idiomas distintos del inglés sin evaluarlo.
- Longitud de contexto no disponible: no hay datos para dimensionar conversaciones largas o RAG con ventanas extensas.
- Recomendaciones de VRAM no verificadas: el autor señala que las estimaciones para tarjetas de 12 y 16 GB se calcularon por tamaño y no se probaron en esas GPUs.
- Métricas de error sesgadas por selección: los tres archivos más pequeños se eligieron usando las mismas puntuaciones que se reportan, y en 10,7 y 11,5 GB también el último paso de escalado, por lo que esas cifras concretas pueden estar optimizadas frente al conjunto de evaluación.
- Las métricas de error no predicen el rendimiento en tareas (razonamiento, código ejecutable, seguimiento de instrucciones); no hay benchmarks de calidad del propio modelo base en la información disponible.
- Licencia Apache 2.0 del artefacto: permite uso comercial, pero el cumplimiento debe verificarse también frente a la licencia del modelo base de Meta, no detallada en la model card.
- Repositorio grande (213,5 GB) con múltiples archivos: conviene descargar solo la variante necesaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MouseWurX/Wicked-Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Código en GitHub: https://github.com/MouseWurX/WickTrim
- Paper técnico (Space): https://huggingface.co/spaces/MouseWurX/WickTrim-paper
- Perfil del autor: https://huggingface.co/MouseWurX
- Vídeo explicativo: https://www.youtube.com/watch?v=_x4YjVZVz5Q
- Cuantización GSQ-RCO de Xylolabs: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Cuantización GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Cuantización GGUF de Unsloth: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Referencia arXiv 2505.22988: https://arxiv.org/abs/2505.22988
- Referencia arXiv 2611.26157: https://arxiv.org/abs/2611.26157
