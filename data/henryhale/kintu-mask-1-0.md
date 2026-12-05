# henryhale/Kintu-Mask-1.0

## Resumen

Kintu-Mask-1.0 es un modelo de tipo masked language model (fill-mask) basado en la arquitectura RoBERTa, entrenado desde cero especificamente para el idioma luganda (codigo ISO `lg`). Lo desarrolla henryhale y se distribuye bajo licencia CC-BY-4.0. Con 27,4 millones de parametros, es un modelo pequeno orientado a tareas de puntuacion y validacion de texto en luganda, no a generacion libre.

El modelo resuelve un problema concreto: la falta de herramientas de calidad linguistica para luganda, un idioma con recursos limitados. Su proposito principal es puntuar texto en luganda y detectar palabras o construcciones que parecen incorrectas, por ejemplo en texto generado por modelos de lenguaje grandes. Tambien sirve como base para ajuste fino en tareas especificas de procesamiento del lenguaje natural en luganda.

La relevancia actual radica en que el luganda cuenta con escasos modelos dedicados y la mayoria de los modelos multilingues tienen una fertilidad de tokenizacion alta para este idioma. Kintu-Mask-1.0 incorpora su propio tokenizador SentencePiece entrenado especificamente, con una fertilidad de 1,70 piezas por palabra frente a 2,67 de XLM-RoBERTa, lo que reduce el coste computacional y mejora la representacion del idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (`RobertaForMaskedLM`) |
| Parametros totales | 27.456.130 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 piezas (posiciones de embedding: 132, incluyendo offset) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | luganda (lg) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Kintu-Mask-1.0 es un transformer encoder de tipo RoBERTa con 6 capas, tamano oculto de 512, 8 cabezas de atencion y tamano de feed-forward de 2.048. Emplea embeddings posicionales de 132 posiciones (128 piezas mas un offset para `<pad>`). El tokenizador es SentencePiece unigram con 16.000 piezas mas `<pad>` y `<mask>`, totalizando 16.002 tokens. Los tokens especiales son `<unk>` (0), `<s>` (1), `</s>` (2), `<pad>` (3) y `<mask>` (4).

El entrenamiento se realizo desde cero sobre texto en luganda escrito por humanos, con un total de 4,15 millones de frases. La composicion del dataset abarca una amplia variedad de fuentes: Wikipedia en luganda, corpus de noticias, corpus medicos, textos religiosos, pares de traduccion ingles-luganda, corpus de preguntas y respuestas, datos de reconocimiento de entidades y etiquetado gramatical de Masakhane, y corpus multilingues como Glot500, GlotCC-V1, fineweb-2, HPLT2.0 y madlad-91-african, entre otros. No se especifica en la informacion disponible si se aplicaron tecnicas de RLHF o DPO, algo por otra parte inusual en un modelo masked LM.

## Capacidades

- Relleno de mascaras (fill-mask): predice la pieza mas probable para una posicion oculta en una frase en luganda.
- Puntuacion de texto: asigna log-probabilidades a cada pieza de una frase, permitiendo identificar palabras o construcciones de baja probabilidad.
- Deteccion de texto danado: identifica errores tipicos como augmentos incorrectos tras `mu`/`ku`, elision ausente, duplicacion de letras (l/r/w/y), erratas de una letra y palabras adyacentes intercambiadas.
- Base para ajuste fino: puede adaptarse a tareas especificas de luganda como clasificacion, NER o POS.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al luganda; no se declaran otros idiomas.
- No dispone de modo de razonamiento (thinking mode), vision ni audio.

## Casos de uso

- Validacion de texto generado por LLM: el modelo puntua cada pieza de una frase en luganda y senala las palabras con baja probabilidad, lo que permite detectar y corregir errores en texto generado automaticamente por modelos multilingues que producen luganda de baja calidad.
- Correccion ortografica y gramatical: dado que el modelo distingue frases reales de frases danadas con una tasa superior al 85% en la mayoria de categorias de error, puede integrarse en un corrector que marque augmentos incorrectos, elisiones ausentes o duplicaciones de letras.
- Control de calidad en traduccion automatica: al puntuar las piezas de una traduccion al luganda, se pueden identificar segmentos sospechosos antes de publicarlos, usando la log-probabilidad por pieza como metrica de confianza.
- Preprocesamiento para pipelines de NLP en luganda: el modelo puede servir como base para ajuste fino en tareas como clasificacion de textos, reconocimiento de entidades nombradas o etiquetado gramatical, aprovechando su tokenizador especifico con fertilidad de 1,70 piezas por palabra.
- Filtrado de corpus: en la construccion de datasets en luganda, el modelo puede puntuar frases y descartar aquellas con probabilidad muy baja, mejorando la calidad del corpus de entrenamiento para otros modelos.
- Educacion y aprendizaje del luganda: el modelo puede sugerir la palabra mas probable en un hueco de una frase, sirviendo como herramienta de apoyo para estudiantes o hablantes que necesiten verificar construcciones.
- Investigacion linguistica: la puntuacion por pieza permite analizar que construcciones resultan mas probables en luganda y estudiar patrones gramaticales como el uso de augmentos o elisiones.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Valor |
|---|---|
| Perplexity (masked LM) | 24,1 |
| Accuracy@1 | 41,3% |
| Accuracy@5 | 60,7% |
| Loss | 3,18 |

Evaluacion sobre 2.000 frases con el 15% de las piezas enmascaradas (7.985 piezas), sobre frases reservadas para validacion pero procedentes de las mismas fuentes que el entrenamiento.

Deteccion de frases danadas (300 frases por categoria):

| Tipo de dano | Prefiere la real | Encuentra la palabra danada |
|---|---|---|
| Augmento incorrecto tras mu/ku | 100% | 51,7% (azar: 5,5%) |
| Elision ausente | 85,7% | 23,0% (azar: 6,3%) |
| Duplicacion de l/r/w/y | 100% | 62,7% (azar: 8,0%) |
| Errata de una letra | 99,3% | 60,3% (azar: 8,2%) |
| Palabras adyacentes intercambiadas | 96,0% | 53,3% (azar: 16,2%) |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (fp32), dado que el modelo tiene 27,4 millones de parametros. En fp16 o cuantizacion de 8 bits ocupa menos de 200 MB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en tarjetas como RTX 3060, RTX 4090 o incluso en CPU.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1 GB de VRAM; tambien funciona en CPU sin problemas.
- Opciones de despliegue: transformers (pipeline `fill-mask`), llama.cpp (previa conversion a GGUF), ONNX Runtime, TGI. No se dispone de datos de latencia o throughput especificos en la informacion proporcionada.
- El reducido tamano del modelo y su ventana de contexto de 128 piezas lo hacen adecuado para despliegues de bajo coste y procesamiento por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Kintu-Mask-1.0 | 27,4 M | 128 piezas | Luganda | CC-BY-4.0 | Tokenizador especifico, fertilidad 1,70 |
| XLM-RoBERTa (base) | 278 M | 512 piezas | 100 idiomas | MIT | Fertilidad 2,67 en luganda; mucho mayor y mas costoso |
| AfroXLMR-base | 125 M | 512 piezas | 17 idiomas africanos | MIT | Incluye luganda; mayor tamano y contexto |

No se dispone de resultados de benchmarks comparativos directos entre estos modelos en la informacion proporcionada. La comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre un corpus concreto de fuentes diversas, puede reflejar sesgos presentes en esos textos (por ejemplo, sesgos de genero o regionales). No se detallan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: como modelo masked LM, no genera texto libre, pero puede asignar alta probabilidad a construcciones incorrectas si aparecen en el corpus de entrenamiento.
- Limitaciones de contexto: la ventana es de solo 128 piezas, lo que restringe el analisis a frases cortas; no puede procesar documentos largos de una sola pasada.
- Limitaciones de idioma: solo soporta luganda; no se ha entrenado para otros idiomas.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribucion, pero requiere citar al autor y la licencia.
- Caveat para produccion: los resultados de evaluacion proceden de frases de las mismas fuentes que el entrenamiento, por lo que sobreestiman el rendimiento en textos de otros dominios. El propio autor lo advierte.
- El modelo es debil detectando elisiones ausentes (23,0% de acierto), ya que `na abaana` sigue siendo comun en texto real.
- No dispone de soporte para tool calling, agentes ni razonamiento multi-paso, lo que limita su uso en aplicaciones conversacionales complejas.

## Enlaces

- Hugging Face: https://huggingface.co/henryhale/Kintu-Mask-1.0
- Resultados de evaluacion: https://huggingface.co/henryhale/Kintu-Mask-1.0/blob/main/eval_results.json
- Paquete ganda-grammar en PyPI: https://pypi.org/project/ganda-grammar/
