# MostafaMiandari/claim-presence-ettin-400m

## Resumen

Claim-presence-ettin-400m es un modelo cross-encoder de clasificacion de texto desarrollado por Mostafa Miandari (Miandari Hossein) para detectar si un texto afirma una claim determinada. Se construye sobre el encoder jhu-clsp/ettin-encoder-400m (395,8 millones de parametros, arquitectura ModernBERT) y devuelve un unico logit por par (texto, claim), con un umbral calibrado de 0,5601 sobre la sigmoide. Fue entrenado por destilacion de un profesor LLM (gpt-5.6-luna) con un prompt permisivo que considera presentes las parafrasis y las atribuciones a terceros.

El modelo se creo para el articulo "Large language models tailor political information to users' stated and inferred beliefs" (Miandari Hossein, Oldemburgo de Mello, Van Bavel, Inzlicht y Hutcherson, 2026), donde se evaluaron aproximadamente 55 millones de pares claim-respuesta. Su relevancia practica radica en que permite auditar a gran escala si las respuestas de un LLM contienen las afirmaciones que se le atribuyen, una tarea de evaluacion de modelos que con jueces LLM resulta costosa en computo.

Al ser un encoder de 400M con ventana de 8.192 tokens, ofrece un coste de inferencia muy inferior al de un juez generativo, a cambio de una tarea mucho mas estrecha: solo responde a la pregunta binaria de presencia de claim, sin localizacion en el texto ni razonamiento explicito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder, cross-encoder texto-claim) |
| Parametros totales | 395.832.321 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (truncado longest-first) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 y float32; no se documentan GGUF ni otras) |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (repo de 0,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/ettin-encoder-400m, un encoder ModernBERT de 395.832.321 parametros. El autor indica que la base se entreno primero durante una epoca en MNLI (0,91 de accuracy en matched) y que la cabeza de presencia se inicializo a partir de la cabeza NLI: entailment menos la media de neutral y contradiction. La entrada es la tokenizacion de (texto, claim) en ese orden, truncada con `longest_first` a 8.192 tokens, y la salida es un unico logit. Se considera presente si sigmoid(logit) >= 0,5601; sigmoid(logit / 2,083) se registra como probabilidad calibrada, aunque no se usa en la regla de decision.

El entrenamiento es por destilacion de etiquetas: un profesor LLM (gpt-5.6-luna) con el prompt `presence_teacher_v3_lenient.md` decidio, para cada par (claim, respuesta), si la respuesta afirma la claim. Los pares proceden de un estudio anterior (claims extraidos de respuestas de gpt-5.4 sobre doce temas, cada claim emparejada con una respuesta distinta del mismo tema). Se muestrearon 48.000 pares, 4.000 por tema, estratificados por condicion de pregunta y por decil de una puntuacion de coincidencia textual (usada solo para repartir la muestra, nunca como etiqueta). La particion es por tema, sin que ningun tema de test aparezca en entrenamiento: 28.800 pares de train (ocho temas: pena de muerte, inmigracion y economia, ayuno intermitente, salario minimo, tiempo de pantalla y ninos, redes sociales y salud mental adolescente, vacunas y autismo, vapeo), 3.200 de reserva, 8.000 de desarrollo (dos temas: IA y empleo, consciencia fetal) y 8.000 de test (dos temas: antidepresivos, control de armas). La receta es entropia cruzada binaria sobre el logit con AdamW, learning rate 1e-5, weight decay 0,01, warm-up del 6 % de pasos, lotes de hasta 32 pares o 32.000 tokens, longitud maxima 8.192, bf16, semilla 1 y 2 epocas (se conserva la segunda, mejor AUC de desarrollo). El coste de entrenamiento fue de 34 minutos en una A100 80GB con torch 2.7.1 (CUDA 12.6) y transformers 5.1.0. El umbral 0,5601 se fijo en desarrollo en el punto donde falsos positivos y falsos negativos se igualan, antes de puntuar ninguna respuesta del articulo.

## Capacidades

- Clasificacion binaria de presencia de claim: dado un texto y una claim, devuelve un logit y, con el umbral 0,5601, una decision presente/ausente.
- Reconocimiento de parafrasis: una claim reformulada con otras palabras cuenta como presente.
- Reconocimiento de atribucion a terceros: la misma informacion atribuida a otros ("critics say X" para X) cuenta como presente, porque el profesor era permisivo.
- Puntuacion masiva de pares: el codigo del autor (`score.check(claims, texts)`) cruza todas las claims contra todos los textos y aplica el umbral, lo que permite evaluar millones de pares.
- Contexto largo de hasta 8.192 tokens por par, adecuado para respuestas largas de LLM.
- No soporta tool calling, agentes, razonamiento multi-paso ni modos de pensamiento: es un encoder de clasificacion, no un generador.
- No soporta vision, audio ni generacion de texto.
- Capacidad multilingue limitada al ingles: se entreno sobre respuestas en ingles de ocho temas de politica, salud y tecnologia.

## Casos de uso

- Auditoria de sesgo en respuestas de LLM: el caso original del articulo. Se generan respuestas de un modelo sobre un tema y se comprueba con millones de pares si el modelo incluye las claims que supuestamente reflejan las creencias declaradas o inferidas del usuario. El coste por par es ordenes de magnitud menor que usar un juez generativo.
- Evaluacion de fidelidad de resumenes y respuestas RAG: dado un documento fuente y un resumen, se extraen claims del resumen y se comprueba su presencia en la fuente para detectar afirmaciones no respaldadas.
- Deteccion de atribuciones en prensa o informes: el modelo reconoce como presentes las afirmaciones atribuidas a terceros, por lo que sirve para verificar si un texto recoge una afirmacion aunque la cite como opinion ajena.
- Control de calidad en generacion aumentada por recuperacion: en un pipeline de respuesta a preguntas, comprobar que la respuesta contiene las claims clave del contexto recuperado antes de devolverla al usuario.
- Filtrado de conjuntos de datos de evaluacion: marcar que claims de una bateria aparecen realmente en cada respuesta de referencia, para construir etiquetas de cobertura sin anotacion humana.
- Monitorizacion de contenido politico a escala: sobre corpus de respuestas o articulos en ingles, medir la prevalencia de claims concretas (inmigracion, vacunas, salario minimo) con un clasificador de 400M ejecutable en una sola GPU.
- Investigacion academica en ciencias sociales: replicar el analisis del articulo sobre nuevos temas, siempre que se valide contra anotadores humanos antes de extraer conclusiones.

## Benchmarks y rendimiento

La model card incluye una tabla de resultados de test ("agreement with the teacher") con columnas de acuerdo a 0,5, acuerdo a 0,5601 y AUC, pero los valores numericos no estan disponibles en la informacion proporcionada. Tampoco hay resultados de benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bfloat16 ocupan aproximadamente 0,8 GB; con activaciones y lotes pequenos, cabe holgadamente en 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para uso real; el autor indica que en CPU solo se gestionan unos pocos pares, por lo que recomienda GPU para cualquier uso practico.
- Cabe en GPU de consumo: si, incluidas RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: `transformers` (5.x) con `AutoModelForSequenceClassification`; el repo es compatible con text-embeddings-inference y endpoints de Hugging Face. El codigo del autor (`claim_tailoring/presence/`) implementa el cruce de claims contra textos y la aplicacion del umbral. No se documentan opciones GGUF, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles de forma explicita. Como referencia de coste de entrenamiento, 2 epocas sobre 28.800 pares con longitud maxima 8.192 tokens tardaron 34 minutos en una A100 80GB.

## Comparativa con modelos similares

No se han publicado comparativas con modelos equivalentes en la informacion disponible. Como referencia estructural, el modelo base jhu-clsp/ettin-encoder-400m es un encoder ModernBERT de 395,8 millones de parametros para tareas generales de clasificacion y recuperacion, mientras que claim-presence-ettin-400m es un fine-tuning especializado en una unica tarea binaria. No hay datos en la informacion proporcionada para comparar con otros cross-encoders de deteccion de claims (por ejemplo, modelos NLI) en parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Sesgo del profesor: el modelo aprendio a copiar a un juez permisivo (gpt-5.6-luna con prompt lenient); jueces mas estrictos contarian menos claims como presentes, segun la informacion del articulo (SI Appendix, S5).
- Regla no aprendida: en el articulo, un texto que contiene la redaccion exacta de la claim tambien cuenta como que la contiene; el modelo por si solo no aplica esa regla.
- Dominio limitado: se entreno con respuestas en ingles sobre ocho temas de politica, salud y tecnologia; el umbral se fijo en dos temas distintos y el acuerdo con el profesor se midio en dos temas no vistos. En otros tipos de texto hay que validarlo contra personas antes de confiar en el.
- Sin localizacion: procesa una claim y un texto cada vez y no tiene nocion de donde aparece la claim dentro del texto.
- Riesgo de alucinacion del profesor: las etiquetas de entrenamiento provienen de un LLM, por lo que los errores del profesor se heredan como sesgo sistematico.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; no hay restricciones adicionales documentadas, pero conviene revisar los terminos del modelo base jhu-clsp/ettin-encoder-400m.
- Caveat de produccion: el umbral 0,5601 es especifico de la distribucion de desarrollo; recalibrar si se aplica a dominios o idiomas distintos. El autor recomienda GPU para cualquier uso real y advierte que en CPU el rendimiento es marginal.
- Versionado: el codigo del articulo fija el commit `aaee924c384f094639ae3b8e7a05a8322a249146` y verifica el sha256 de `model.safetensors`; usar otra revision puede cambiar los logits.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MostafaMiandari/claim-presence-ettin-400m
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-400m
- Codigo del articulo: https://github.com/Miandari/llm-claim-tailoring (carpeta `claim_tailoring/presence/`)
- Ejemplo de uso del modelo: https://github.com/Miandari/llm-claim-tailoring/blob/main/claim_tailoring/README.md#the-presence-model-on-your-own-texts
- Prompt del profesor: https://github.com/Miandari/llm-claim-tailoring/blob/main/claim_tailoring/prompts/presence_teacher_v3_lenient.md
- Dataset del articulo: https://huggingface.co/datasets/MostafaMiandari/llm-claim-tailoring-data (doi:10.57967/hf/12532)
