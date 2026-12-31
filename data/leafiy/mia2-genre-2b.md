# leafiy/mia2-genre-2b

## Resumen
Mia2-Genre-2B es un clasificador de genero textual (estilo o tipo de registro) en chino, desarrollado por el usuario leafiy y afinado a partir del modelo base Qwen/Qwen3.5-2B. Devuelve, en una sola pasada, un vector de diez probabilidades correspondientes a diez generos: articulo academico, noticia, documento administrativo, copy de marketing, ensayo literario, novela, poesia, divulgacion cientifica, conversacion oral y documentacion tecnica. La clase con mayor probabilidad funciona como prediccion y su probabilidad asociada como confianza.

El modelo esta orientado a tareas de clasificacion, no a generacion abierta: el pipeline declarado es text-classification y el idioma soportado es unicamente el chino (zh). El repositorio ocupa 3,8 GB e incluye el modelo base y adaptadores, y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Es relevante porque combina un backbone de 2.000 millones de parametros con una tarea muy especifica, permitiendo clasificar textos chinos completos sin proceso generativo y con una sola evaluacion forward. El autor publica ademas un conjunto de 50 textos etiquetados (genre50.jsonl), los resultados por muestra y metricas por clase, lo que facilita la reproducibilidad.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3.5-2B (base: Qwen/Qwen3.5-2B), afinado con adaptadores para clasificacion de texto |
| Parametros totales | Alrededor de 2.000 millones (2B), segun el nombre y el modelo base; alcance de parametros no verificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, admiten cuantizacion posterior pero no se documenta) |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte del backbone de texto Qwen/Qwen3.5-2B. Sobre ese backbone se han anadido adaptadores para realizar clasificacion de 10 clases sobre textos en chino. La inferencia se hace en una sola pasada forward: el modelo no genera tokens, sino que produce directamente las diez probabilidades de clase (clasificacion con cabeza o mediante adaptador). La model card menciona el uso de CUDA con soporte BF16 por defecto.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset de entrenamiento, si hubo fine-tuning con tecnicas de RLHF/DPO ni innovaciones como decodificacion especulativa o atencion lineal. Se sabe que existe una evaluacion sobre 50 textos escritos en diez generos, cinco temas y una muestra por genero y tema, y que el modelo alcanza un 100% de exactitud y F1 macro en ese conjunto, segun el autor. Tambien se menciona una variante paralela, Mia2-Genre-BERT, con resultados equivalentes en ese conjunto.

## Capacidades
- Clasificacion de textos en chino en diez generos: articulo academico, noticia, documento administrativo, copy de marketing, ensayo literario, novela, poesia, divulgacion cientifica, conversacion oral y documentacion tecnica.
- Devolucion de probabilidades por clase (vector de 10), no solo etiqueta.
- Confianza derivada de la probabilidad maxima.
- Procesamiento por lotes de multiples textos (predict acepta una lista).
- Ejecucion en GPU CUDA con BF16 por defecto.
- No soporta generacion de texto, tool calling ni agentes multi-paso.
- Capacidad multilingue: solo chino.
- No dispone de modo thinking ni capacidades de vision o audio.

## Casos de uso
- Clasificacion de grandes volumenes de textos editoriales: el modelo puede procesar lotes de articulos chinos en una sola pasada y etiquetarlos por genero, simplificando el procesamiento previo de archivos y corpus.
- Filtrado de contenido para plataformas: detectar si un texto es divulgacion, noticia o marketing permite enrutarlo a revisores humanos o a sistemas de recomendacion distintos.
- Corpus de investigacion: etiquetar colecciones de documentos chinos en categorias de estilo para estudios linguisticos o de analisis estilistico, con solo una inferencia por documento.
- Deteccion de documentos administrativos: identificar comunicaciones oficiales o politicas dentro de cientos de textos entrantes para priorizacion o archivado.
- Clasificacion de resenas y conversaciones para analisis de opinion: distinguir conversacion oral frente a otros estilos en transcripciones o chats.
- Enrutamiento en pipelines de RAG o de gestion documental: al determinar el genero antes de la recuperacion, se pueden aplicar politicas de chunking o de indexacion distintas segun el tipo de contenido.
- Control de calidad en generacion de contenido: usar el clasificador para comprobar que un texto generado cumple con el estilo esperado (por ejemplo, detectar si un texto descrito como divulgacion resulta en realidad novelado).

## Benchmarks y rendimiento
| Conjunto | Metrica | Resultado | Referencia |
|---|---|---|---|
| genre50.jsonl (50 textos, 10 generos) | Exactitud | 100% | Mia2-Genre-BERT: 100% |
| genre50.jsonl | F1 macro | 100% | Mia2-Genre-BERT: 100% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos numericos son los de la evaluacion interna de 50 textos, y debe interpretarse como un conjunto pequeno y disenado por el autor, no como una medida de generalizacion.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa derivada de un backbone de 2.000 millones de parametros, se maneja el orden de 4 a 5 GB en BF16 o FP16, pero la model card no lo documenta.
- GPU recomendadas: el material indica que se usa CUDA con BF16 por defecto; no especifica modelos recomendados (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; por el tamano del backbone sera compatible con GPUs de consumo con memoria suficiente para un modelo de 2B en BF16, aunque no esta verificado por el autor.
- Opciones de despliegue documentadas: el repositorio incluye el modulo Python `mia2_genre` con la clase `Mia2Genre` (parametro `device="cuda"`) y un script `evaluate.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card solo indica que cada texto requiere una unica evaluacion forward.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mia2-Genre-2B | ~2B | No disponible | Clasificacion de 10 generos en chino | Apache 2.0 | Hugging Face y ModelScope |
| Mia2-Genre-BERT | No disponible | No disponible | Clasificacion de 10 generos en chino | No disponible | No disponible en la informacion |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | Generacion de texto | No disponible | Hugging Face |

No se dispone de informacion suficiente para comparar con otros clasificadores especificos de genero publicados.

## Limitaciones y advertencias
- El idioma soportado es unicamente chino; el uso con textos en castellano u otros idiomas no esta respaldado por la documentacion.
- La evaluacion de 100% de exactitud y F1 macro se realizo sobre un conjunto de 50 textos disenado por el propio autor; no hay evidencia de generalizacion a datos reales, dominios ruidosos o textos mixtos.
- No se documentan sesgos conocidos, riesgo de alucinacion (la tarea no es generativa, pero las probabilidades pueden ser sobreconfiadas) ni limitaciones de contexto.
- No se detallan datos de entrenamiento, por lo que no se puede evaluar la cobertura de generos, dominios ni distribuciones fuera del conjunto de evaluacion.
- La licencia Apache 2.0 permite uso comercial y modificacion, pero conviene revisar los terminos del modelo base Qwen/Qwen3.5-2B, que no se detallan en la informacion disponible.
- El repositorio tiene un tamano de 3,8 GB y descargas e interacciones registradas a cero en el momento de la consulta, lo que sugiere un uso naciente y poco contraste externo de su comportamiento en produccion.
- No se han publicado requisitos de hardware ni opciones de cuantizacion; la integracion en produccion requerira validar el consumo real de VRAM y el rendimiento.

## Enlaces
- Hugging Face: https://huggingface.co/leafiy/mia2-genre-2b
- ModelScope: https://modelscope.cn/models/leafiy2/mia2-genre-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
