# AdarshSingh7647/HETU-Qwen3-8B-PassageReranking-CotCond

## Resumen

HETU-Qwen3-8B-PassageReranking-CotCond es un modelo de reranking de pasajes en modo pointwise, desarrollado por AdarshSingh7647 (proyecto Eklav) y publicado en Hugging Face bajo licencia Apache 2.0. Se construye mediante un ajuste fino supervisado del modelo base Qwen/Qwen3-8B, un transformer denso de 8.190.735.360 parámetros, y su función no es la generación de texto libre sino la evaluación binaria de relevancia entre una consulta y un pasaje.

La innovación principal reside en su receta de entrenamiento, denominada Eklav y descrita en el artículo "EKLAV: Elicited Key CoT Learning via Answer-Only Supervision" (arXiv:2607.25182). Durante el entrenamiento, el prompt incluye la primera mitad del razonamiento generado por un modelo profesor, con las frases de veredicto eliminadas, mientras que la pérdida se calcula únicamente sobre el veredicto final verdadero/falso. En inferencia, ese contexto de profesor no se utiliza: el modelo genera su propio razonamiento entre etiquetas think y termina emitiendo `true` o `false`, cuya probabilidad en el último token se interpreta como puntuación de relevancia.

El modelo resulta relevante para pipelines de recuperación de información que necesitan un reranker de segunda etapa con capacidad de razonamiento explícito. Frente a su pareja de entrenamiento con CoT estándar (Std-SFT-Passage-8B), mejora el promedio de nDCG@10 en BRIGHT de 31,51 a 34,24, y mantiene un rendimiento razonable en colecciones BEIR no vistas durante el entrenamiento. Su tamaño de 8B y su licencia permisiva lo sitúan en un punto intermedio entre rerankers ligeros tipo cross-encoder y soluciones basadas en modelos de 30B o superiores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), ajuste fino supervisado con LoRA fusionado |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso configura `max_model_len=20000` en vLLM |
| Tipos de cuantizacion | no disponible (el repositorio contiene pesos safetensors en bf16; no se publican GGUF ni AWQ) |
| Idiomas soportados | no disponible (el modelo base Qwen3-8B es multilingue, pero la model card no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only denso de aproximadamente 8.190 millones de parámetros. El ajuste fino se realizó con LoRA de rango 32 y alpha 64 aplicado a todas las capas lineales, con tasa de aprendizaje 1e-4, scheduler coseno con 5 % de warmup, batch efectivo de 128, precisión bf16, dos épocas y un corte de secuencia de 2.500 tokens. El repositorio contiene el modelo con los adaptadores LoRA ya fusionados en los pesos base.

La receta Eklav, que da nombre a la familia, consiste en condicionar el prompt de entrenamiento con la primera mitad del razonamiento del profesor, eliminando las frases que contienen el veredicto, y supervisar exclusivamente el token final de veredicto (`true` o `false`). Esto contrasta con el ajuste fino con CoT estándar, que supervisa toda la cadena de razonamiento. La variante principal de este repositorio usa un prefijo filtrado del 50 %; la colección incluye ablaciones con prefijos del 10 %, 25 % (recomendada por el autor), 75 % y 100 %, así como controles de posición, longitud emparejada y pesos de pérdida alternativos. También se exploran profesores alternativos (DeepSeek-R1 y gpt-oss-120b) con 10.000 filas. En inferencia no se inyecta contexto de profesor: el modelo razona por sí mismo y emite el veredicto.

## Capacidades

- Reranking pointwise de pasajes: dada una consulta y un pasaje, emite un veredicto binario de relevancia y una probabilidad asociada al token `true`.
- Razonamiento explícito antes del veredicto, generado entre etiquetas think, lo que permite auditar la decisión del modelo.
- Evaluación en dominios científicos y técnicos: biología, ciencias de la tierra, economía, psicología, robótica, StackOverflow, sostenibilidad, código (Leet), matemáticas de competición (AoPS) y cuestiones teóricas.
- Capacidad de generalización a colecciones BEIR no vistas durante el entrenamiento, sin reentrenamiento.
- Soporte de plantilla de chat de Qwen3 con `enable_thinking=True`.
- Integración con vLLM para inferencia de alto rendimiento y extracción de logprobs del token de veredicto.
- No se documentan capacidades de tool calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Reranking en pipelines RAG: tras una recuperación inicial con un retriever denso o BM25, el modelo reordena los candidatos calculando la probabilidad de `true` para cada par consulta-pasaje; su ventana de hasta 20.000 tokens en la configuración de ejemplo permite pasajes largos o varios fragmentos concatenados.
- Búsqueda científica y académica: los resultados en BRIGHT (50,0 en Bio, 49,25 en Earth, 42,42 en Psych) lo hacen adecuado para motores de búsqueda especializados donde la relevancia depende de vocabulario técnico y matices conceptuales.
- Verificación de hechos y atribución: dado un enunciado y un documento fuente, el veredicto binario puede usarse como señal de soporte para sistemas de fact-checking, con el razonamiento intermedio como traza auditable.
- Filtrado de contexto para asistentes conversacionales: seleccionar qué fragmentos de memoria o documentos recuperados entran en la ventana del modelo generador, reduciendo ruido y coste de tokens en el prompt final.
- Evaluación de calidad de bases de conocimiento: puntuar pares consulta-documento para detectar entradas mal indexadas o desalineadas en catálogos internos.
- Búsqueda en documentación técnica y código: el rendimiento en StackOverflow (32,41) y Leet (25,7) permite usarlo en asistentes de desarrollo que recuperan fragmentos de repositorios o foros.
- Reranking de tablas: aunque este repositorio es de pasajes, la colección incluye variantes específicas de tablas (Eklav-Table-8B) para pipelines de datos estructurados.

## Benchmarks y rendimiento

Resultados publicados en el artículo para este modelo (nDCG@10 multiplicado por 100):

| Metrica | Valor |
|---|---|
| BRIGHT promedio (12 dominios) | 34,24 |
| Std-SFT-Passage-8B (pareja de comparación) | 31,51 |

Desglose por dominio en BRIGHT:

| Bio | Earth | Econ | Psych | Rob | StackOv | Sus | Leet | Pony | AoPS | TheoQ | TheoT |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 50,0 | 49,25 | 30,88 | 42,42 | 27,87 | 32,41 | 35,59 | 25,7 | 37,6 | 9,7 | 28,46 | 40,95 |

Colecciones BEIR retenidas, sin reentrenamiento (tabla 24 del artículo):

| TREC-COVID | Touché-2020 | NFCorpus | SciFact | FiQA-2018 | DBPedia | SCIDOCS | Promedio |
|---|---|---|---|---|---|---|---|
| 86,5 | 29,82 | 36,14 | 73,82 | 41,05 | 44,85 | 18,0 | 47,17 |

## Requisitos de hardware

- VRAM estimada: en bf16, los 8.190 millones de parámetros ocupan aproximadamente 16,4 GB de pesos, por lo que se necesitan unos 18-20 GB de VRAM para inferencia con overhead de activaciones y caché KV.
- Cuantización: no se publican versiones GGUF, AWQ ni GPTQ en el repositorio; una cuantización a 8 bits reduciría los pesos a unos 8,2 GB y a 4 bits a unos 4,1 GB, pero requeriría generarlas por cuenta propia.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 6000 Ada para despliegues en bf16 con concurrencia. En GPUs de consumo, una RTX 4090 (24 GB) puede alojar el modelo en bf16 con contexto moderado; una RTX 3090 (24 GB) también es viable. Tarjetas de 16 GB (RTX 4080, 4070 Ti Super) requerirían cuantización a 8 bits.
- Despliegue: el ejemplo oficial usa vLLM con `max_model_len=20000` y extracción de logprobs. También es compatible con TGI (etiqueta `text-generation-inference` en el repositorio) y con transformers estándar. Para llama.cpp u Ollama sería necesario convertir los pesos a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada. Al ser un modelo de 8B con generación de razonamiento antes del veredicto, la latencia por par consulta-pasaje será mayor que la de un cross-encoder ligero, ya que emite varios tokens de CoT antes del token final.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BRIGHT promedio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HETU-Qwen3-8B-PassageReranking-CotCond (Eklav) | 8,19B | no disponible (ejemplo con 20k) | 34,24 | Apache 2.0 | Hugging Face |
| Std-SFT-Passage-8B | 8,19B | mismo base | 31,51 | Apache 2.0 | Hugging Face |
| Eklav-Passage-8B-Hint25 | 8,19B | mismo base | no disponible en esta ficha (recomendado por el autor) | Apache 2.0 | Hugging Face |
| Eklav-Passage-14B | ~14B | mismo base | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Eklav-Passage-32B | ~32B | mismo base | no disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparación más directa es con Std-SFT-Passage-8B, entrenado con el mismo base y receta de CoT estándar, donde Eklav supera en 2,73 puntos de nDCG@10. Las variantes de mayor tamaño de la misma familia permiten escalar la calidad a costa de más VRAM.

## Limitaciones y advertencias

- El rendimiento en dominios matemáticos es bajo: AoPS obtiene 9,7 en nDCG@10, muy por debajo del resto de dominios de BRIGHT, lo que desaconseja su uso como reranker principal en consultas matemáticas de competición.
- El rendimiento en SCIDOCS (18,0) y Touché-2020 (29,82) es limitado, lo que indica menor robustez en colecciones con estilos de relevancia distintos a los del entrenamiento.
- La generación de razonamiento antes del veredicto incrementa la latencia y el coste por par consulta-pasaje en comparación con cross-encoders sin CoT.
- Riesgo de alucinación en el razonamiento intermedio: la traza think puede contener afirmaciones incorrectas aunque el veredicto final sea correcto; no debe usarse como explicación factual sin verificación.
- La model card no declara idiomas soportados; el uso en castellano u otros idiomas distintos del inglés no está validado empíricamente, aunque el base Qwen3-8B sea multilingüe.
- No se publican datos sobre sesgos demográficos, geográficos o de dominio; se recomienda evaluar en el corpus objetivo antes de producción.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen3-8B, cuyos términos deben respetarse igualmente.
- El contexto máximo real no está documentado; el valor de 20.000 tokens del ejemplo es una configuración de despliegue, no una especificación oficial.
- El modelo está diseñado exclusivamente para reranking pointwise; no debe emplearse como generador de texto general ni como asistente conversacional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdarshSingh7647/HETU-Qwen3-8B-PassageReranking-CotCond
- Artículo EKLAV: https://arxiv.org/abs/2607.25182
- Código y resultados: https://github.com/AdarshSingh7647/Eklavya
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Eklav-Passage-4B: https://huggingface.co/AdarshSingh7647/Eklav-Passage-4B
- Std-SFT-Passage-4B: https://huggingface.co/AdarshSingh7647/Std-SFT-Passage-4B
- Std-SFT-Passage-8B: https://huggingface.co/AdarshSingh7647/Std-SFT-Passage-8B
- Eklav-Passage-9B: https://huggingface.co/AdarshSingh7647/Eklav-Passage-9B
- Std-SFT-Passage-9B: https://huggingface.co/AdarshSingh7647/Std-SFT-Passage-9B
- Eklav-Passage-14B: https://huggingface.co/AdarshSingh7647/Eklav-Passage-14B
- Std-SFT-Passage-14B: https://huggingface.co/AdarshSingh7647/Std-SFT-Passage-14B
- Eklav-Passage-32B: https://huggingface.co/AdarshSingh7647/Eklav-Passage-32B
- Std-SFT-Passage-32B: https://huggingface.co/AdarshSingh7647/Std-SFT-Passage-32B
- Eklav-Passage-0.6B: https://huggingface.co/AdarshSingh7647/Eklav-Passage-0.6B
- Std-SFT-Passage-0.6B: https://huggingface.co/AdarshSingh7647/Std-SFT-Passage-0.6B
- Naive-SFT-Passage-8B: https://huggingface.co/AdarshSingh7647/Naive-SFT-Passage-8B
- Placement-Control-Passage-8B: https://huggingface.co/AdarshSingh7647/Placement-Control-Passage-8B
- Std-SFT-LenMatched-Passage-8B: https://huggingface.co/AdarshSingh7647/Std-SFT-LenMatched-Passage-8B
- Remain-W1-Passage-8B: https://huggingface.co/AdarshSingh7647/Remain-W1-Passage-8B
- Remain-W03-Passage-8B: https://huggingface.co/AdarshSingh7647/Remain-W03-Passage-8B
- Eklav-Passage-8B-Hint10: https://huggingface.co/AdarshSingh7647/Eklav-Passage-8B-Hint10
- Eklav-Passage-8B-Hint25: https://huggingface.co/AdarshSingh7647/Eklav-Passage-8B-Hint25
- Eklav-Passage-8B-Hint75: https://huggingface.co/AdarshSingh7647/Eklav-Passage-8B-Hint75
- Eklav-Passage-8B-Hint100: https://huggingface.co/AdarshSingh7647/Eklav-Passage-8B-Hint100
- Eklav-Passage-8B-R1-10k: https://huggingface.co/AdarshSingh7647/Eklav-Passage-8B-R1-10k
- Std-SFT-Passage-8B-R1-10k: https://huggingface.co/AdarshSingh7647/Std-SFT-Passage-8B-R1-10k
- Eklav-Passage-8B-GPTOSS-10k: https://huggingface.co/AdarshSingh7647/Eklav-Passage-8B-GPTOSS-10k
- Std-SFT-Passage-8B-GPTOSS-10k: https://huggingface.co/AdarshSingh7647/Std-SFT-Passage-8B-GPTOSS-10k
- Eklav-Table-8B: https://huggingface.co/AdarshSingh7647/Eklav-Table-8B
- Std-SFT-Table-8B: https://huggingface.co/AdarshSingh7647/Std-SFT-Table-8B
- Naive-SFT-Table-8B: https://huggingface.co/AdarshSingh7647/Naive-SFT-Table-8B
