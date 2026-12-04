# AdarshSingh7647/HETU-Qwen3-8B-PassageReranking-CotGen

## Resumen

HETU-Qwen3-8B-PassageReranking-CotGen (publicado internamente como Std-SFT-Passage-8B) es un modelo de reranking pointwise de pasajes construido mediante ajuste fino supervisado del modelo base Qwen3-8B. Lo desarrolla AdarshSingh7647 como parte del proyecto EKLAV, presentado en el articulo "EKLAV: Elicited Key CoT Learning via Answer-Only Supervision" (arXiv:2607.25182). El modelo resuelve una tarea concreta: dada una consulta y un pasaje, emitir un juicio binario de relevancia precedido de una traza de razonamiento.

La particularidad tecnica de esta variante es que se entrena con "full-trace distillation" (std-CoT): la funcion de perdida se aplica tanto sobre la traza de razonamiento completa generada por el profesor como sobre el veredicto final. Esto lo convierte en la linea base del modelo Eklav-Passage-8B, que emplea la misma receta y datos pero solo supervisa la respuesta. Es relevante porque permite comparar directamente el efecto de supervisar la cadena de pensamiento completa frente a estrategias de destilacion mas selectivas.

El modelo tiene 8.190.735.360 parametros, se distribuye en safetensors con licencia Apache 2.0 y esta pensado para integrarse como segunda etapa de un pipeline de recuperacion de informacion (retrieval + reranking). Su salida se interpreta como la probabilidad del token "true" en la posicion final, lo que lo hace compatible con motores de inferencia como vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible de forma explicita; el ejemplo de uso configura max_model_len=20000 y el entrenamiento usa corte de 2.500 tokens |
| Tipos de cuantizacion | no disponible (repositorio con pesos safetensors en bf16; no se documentan GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only denso de aproximadamente 8.200 millones de parametros. El ajuste se realiza con LoRA de rango 32 y alpha 64 aplicado a todas las capas lineales, con tasa de aprendizaje 1e-4 (cosine, 5% de warmup), batch efectivo de 128, precision bf16 y dos epocas. El repositorio contiene el modelo ya fusionado (merged), no el adaptador LoRA. La longitud de corte durante el entrenamiento es de 2.500 tokens.

La innovacion metodologica es la destilacion de traza completa: a diferencia de la variante Eklav (que supervisa solo la respuesta final), aqui la perdida cubre toda la traza de razonamiento del profesor mas el veredicto. El modelo aprende a producir razonamiento dentro de etiquetas think y a cerrar con "true" o "false". En inferencia no se utiliza el contexto del profesor: el modelo genera su propia traza. La coleccion incluye ablaciones controladas (Naive-SFT, control de posicionamiento, std-CoT con longitud emparejada, ponderaciones de perdida 1.0 y 0.3, prefijos de pista al 10/25/75/100% y profesores alternativos DeepSeek-R1 y gpt-oss-120b) que permiten aislar el efecto de cada decision de diseno.

## Capacidades

- Reranking pointwise de pasajes: emite un juicio binario de relevancia (true/false) para un par consulta-pasaje.
- Razonamiento explicito: genera una traza interna delimitada por etiquetas think antes del veredicto.
- Puntuacion calibrada: la relevancia se obtiene como probabilidad del token "true" en la ultima posicion, lo que permite ordenar pasajes, no solo clasificarlos.
- Formato conversacional: usa plantilla de chat de Qwen3 con enable_thinking=True.
- Evaluado en dominios diversos: biomedicina, ciencias de la tierra, economia, psicologia, robotica, StackOverflow, sostenibilidad, LeetCode, Pony, AoPS y cuestiones teoricas.
- Capacidades generales heredadas de Qwen3-8B (generacion de texto, codigo, matematicas y multilingueismo), aunque no estan validadas ni documentadas para esta variante.
- No se documenta soporte de tool calling, vision ni audio en esta ficha.

## Casos de uso

- Segunda etapa de pipelines RAG: tras una recuperacion dense o BM25 de, por ejemplo, 100 candidatos, el modelo reordena cada pasaje con una puntuacion de relevancia calibrada, mejorando el nDCG@10 del contexto que se pasa al generador.
- Busqueda cientifica y biomedica: con nDCG@10 de 45,25 en el dominio Bio de BRIGHT, es adecuado para reordenar articulos y resumenes en herramientas de literatura cientifica.
- Asistencia a desarrolladores: su rendimiento en StackOverflow (30,53) y LeetCode (21,59) lo hace util para reordenar respuestas tecnicas y fragmentos de codigo en buscadores internos de documentacion.
- Filtrado de contexto en agentes: antes de inyectar pasajes en la ventana de un agente, el reranker descarta los irrelevantes, reduciendo tokens y alucinaciones en cadenas multi-paso.
- Evaluacion de calidad de recuperacion: al devolver probabilidades, sirve para auditar y comparar indices de busqueda o embeddings en produccion sin anotacion humana adicional.
- Analisis financiero y economico: con 29,27 en el dominio Econ de BRIGHT, puede reordenar informes y noticias para paneles de analistas.
- Investigacion en destilacion de CoT: como linea base publica con ablaciones pareadas, es util para estudiar el efecto de supervisar la traza completa frente a solo la respuesta.

## Benchmarks y rendimiento

Resultados publicados en el articulo (metrica nDCG@10 x100):

| Benchmark | Resultado |
|---|---|
| BRIGHT promedio (12 dominios) | 31,51 |
| Eklav-Passage-8B (modelo pareado) | 34,24 |

Desglose BRIGHT por dominio (nDCG@10 x100):

| Bio | Earth | Econ | Psych | Rob | StackOv | Sus | Leet | Pony | AoPS | TheoQ | TheoT |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 45,25 | 43,13 | 29,27 | 35,77 | 24,18 | 30,53 | 34,92 | 21,59 | 33,45 | 9,66 | 26,96 | 43,37 |

Colecciones BEIR retenidas, sin reentrenamiento (tabla 24 del articulo):

| TREC-COVID | Touche-2020 | NFCorpus | SciFact | FiQA-2018 | DBPedia | SCIDOCS | Promedio |
|---|---|---|---|---|---|---|---|
| 88,96 | 24,99 | 36,02 | 74,60 | 38,43 | 43,07 | 17,85 | 46,27 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni GSM8K para esta variante.

## Requisitos de hardware

- VRAM estimada en bf16: unos 16,4 GB solo para pesos, mas cache KV; en la practica se recomienda una GPU de 24 GB o superior.
- Cuantizacion a 8 bits: aproximadamente 8-9 GB de pesos; a 4 bits, unos 5 GB, aunque no se distribuyen pesos cuantizados oficiales y habria que generarlos.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para bf16; RTX 3090/4090 viables con cuantizacion.
- Cabe en GPU de consumo (RTX 4090, 3090, 4080) si se cuantiza o se limita la longitud de contexto; en bf16 con contexto de 20.000 tokens conviene una GPU profesional.
- Despliegue: el ejemplo oficial usa vLLM con max_model_len=20000; tambien es compatible con TGI (tag text-generation-inference) y transformers. No se documenta soporte GGUF/Ollama.
- Latencia y throughput: no disponibles. Al generar una traza de razonamiento antes del veredicto, el coste por par es mayor que el de un clasificador cross-encoder clasico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BRIGHT (nDCG@10 x100) | Licencia | Notas |
|---|---|---|---|---|---|
| Std-SFT-Passage-8B (este) | 8,19 B | no disponible (uso a 20k) | 31,51 | Apache 2.0 | Destilacion de traza completa |
| Eklav-Passage-8B | 8,19 B | no disponible | 34,24 | Apache 2.0 | Misma receta, solo supervision de respuesta |
| Std-SFT-Passage-4B | ~4 B | no disponible | no disponible | Apache 2.0 | Variante menor de la coleccion |
| Std-SFT-Passage-14B | ~14 B | no disponible | no disponible | Apache 2.0 | Variante mayor de la coleccion |
| Std-SFT-Passage-9B | ~9 B | no disponible | no disponible | Apache 2.0 | Basado en GLM-Z1-9B |

## Limitaciones y advertencias

- El modelo pareado Eklav-Passage-8B supera a esta variante en BRIGHT (34,24 frente a 31,51), por lo que esta version es principalmente una linea base de investigacion.
- Rendimiento muy bajo en dominios de razonamiento matematico y algoritmico (AoPS 9,66, LeetCode 21,59), lo que limita su uso en busqueda de problemas tecnicos.
- El rendimiento en BEIR retenido es desigual: SCIDOCS (17,85) y Touche-2020 (24,99) quedan muy por debajo de TREC-COVID (88,96).
- Al generar una traza de razonamiento completa, el coste computacional y la latencia por par son elevados; para grandes volumenes conviene cachear o limitar max_tokens.
- Riesgo de alucinacion en la traza de razonamiento: el veredicto debe extraerse de la probabilidad del token, no del texto generado sin validacion.
- No se documentan sesgos conocidos, idiomas soportados ni evaluaciones de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero no se garantiza idoneidad para produccion sin evaluacion propia en el dominio objetivo.
- El repositorio tiene 0 likes y 3.765 descargas, lo que sugiere validacion externa limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdarshSingh7647/HETU-Qwen3-8B-PassageReranking-CotGen
- Modelo pareado Eklav-Passage-8B: https://huggingface.co/AdarshSingh7647/Eklav-Passage-8B
- Articulo: https://arxiv.org/abs/2607.25182
- Codigo y resultados: https://github.com/AdarshSingh7647/Eklavya
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
