# dell-streich/mossy-bert-base-uncased

## Resumen

mossy-bert-base-uncased es un fork del modelo google-bert/bert-base-uncased publicado por el usuario dell-streich en Hugging Face. Se trata de una copia de los pesos y la configuracion del BERT base original de Google, con 110.106.428 parametros y una revision fuente fijada en el commit `86b5e0934494bd15c9632b12f734a8a67f723594` del repositorio base. La model card no documenta ningun cambio de arquitectura, dataset adicional ni proceso de ajuste fino respecto al original.

El modelo hereda la arquitectura BERT base (transformer encoder de 12 capas, 768 dimensiones ocultas y 12 cabezas de atencion) y una licencia Apache 2.0. Su relevancia practica es limitada: al no existir pipeline declarado ni idiomas documentados, y con cero descargas y cero likes en el momento de la consulta, debe tratarse como un artefacto derivado sin validacion propia. Resulta util unicamente como espejo del BERT base o como punto de partida para experimentos que requieran fijar una revision concreta del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), 12 capas, 768 dimensiones ocultas, 12 cabezas de atencion |
| Parametros totales | 110.106.428 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el BERT base original admite 512 tokens) |
| Tipos de cuantizacion | el tag `base_model:quantized:google-bert/bert-base-uncased` indica que existe una variante cuantizada del base; los metodos concretos no estan documentados |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors; el repositorio incluye ficheros compatibles con PyTorch, TensorFlow, JAX, Rust, CoreML y ONNX |

## Arquitectura y entrenamiento

Arquitectura BERT base: transformer encoder bidireccional con 12 capas, 768 dimensiones ocultas y 12 cabezas de atencion, con 110.106.428 parametros en pesos completos segun los metadatos del Hub. No es un modelo MoE ni hibrido; no incorpora mecanismos de atencion lineal ni decodificacion especulativa documentados.

El fork no documenta entrenamiento propio: la model card se limita a indicar que se trata de un fork de google-bert/bert-base-uncased con la revision fuente `86b5e0934494bd15c9632b12f734a8a67f723594`. No hay informacion sobre numero de tokens, composicion del dataset, RLHF, DPO ni ajuste fino posterior. Cualquier dato de pretraining debe consultarse en la model card del modelo original.

## Capacidades

- Generacion de representaciones contextuales de texto (embeddings) para tareas de comprension, no para generacion autoregresiva.
- Clasificacion de secuencias, etiquetado de tokens (NER, POS) y preguntas y respuestas extractivas tras ajuste fino.
- Rellenado de mascaras (masked language modeling) como tarea de preentrenamiento.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el modelo base es uncased en ingles, pero la ficha no documenta idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Clasificacion de texto en pipelines de NLP: el modelo sirve como encoder base para ajustar clasificadores de sentimiento, spam o topicos sobre corpus en ingles, aprovechando la arquitectura BERT base bien conocida.
- Extraccion de entidades nombradas: tras ajuste fino, puede etiquetar tokens para NER en documentos estructurados y no estructurados.
- Busqueda semantica y recuperacion: los embeddings de las capas ocultas pueden indexarse con FAISS o similares para motores de busqueda vectorial.
- Preguntas y respuestas extractivas: ajustado sobre SQuAD o datasets propios, devuelve el span de respuesta en un contexto dado.
- Filtrado previo en pipelines de moderacion: clasificacion binaria de contenido para descartar casos antes de pasar a modelos mas grandes.
- Pruebas de reproduccion de experimentos: al fijar la revision fuente del base, permite replicar resultados academicos sobre BERT base de forma determinista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP32: aproximadamente 440 MB solo para pesos (110 M parametros); en FP16 unos 220 MB; en INT8 unos 110 MB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; cabe en RTX 3060, RTX 4090, A100 y H100 sin problemas.
- Cabe en GPU de consumo y en CPU; el cuello de botella sera el throughput, no la memoria.
- Opciones de despliegue: transformers (PyTorch/TensorFlow/JAX), ONNX Runtime, CoreML, llama.cpp no aplica (no es un modelo GGUF), vLLM y TGI no estan orientados a encoders BERT; Ollama tampoco.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| dell-streich/mossy-bert-base-uncased | 110.106.428 | no disponible | apache-2.0 | Hugging Face (0 descargas) |
| google-bert/bert-base-uncased | 110 M aprox. | 512 tokens (segun base) | apache-2.0 | Hugging Face (modelo original) |
| google-bert/bert-base-cased | 110 M aprox. | 512 tokens (segun base) | apache-2.0 | Hugging Face |
| roberta-base | 125 M aprox. | 512 tokens | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Al ser un fork sin documentacion propia, no hay garantia de que los pesos coincidan exactamente con la revision citada; conviene verificar los hashes frente al modelo original.
- No se documentan sesgos conocidos; el BERT base original presenta sesgos de genero y origen en datos de entrenamiento en ingles.
- Riesgo de alucinacion: no aplica de forma directa al ser un encoder, pero los ajustes posteriores para generacion o QA pueden producir respuestas incorrectas.
- Limitaciones de contexto: la model card no documenta longitud de contexto; el BERT base original soporta 512 tokens.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; revise las obligaciones de redistribucion.
- El repositorio ocupa 3,5 GB por incluir multiples formatos (PyTorch, TF, JAX, Rust, CoreML, ONNX); para produccion conviene descargar solo el formato necesario.
- Pipeline no definido y cero descargas: no hay evidencia de uso ni de calidad en la comunidad.
- Caveat para produccion: use el modelo original google-bert/bert-base-uncased salvo que necesite fijar esta revision concreta del fork.

## Enlaces

- Hugging Face: https://huggingface.co/dell-streich/mossy-bert-base-uncased
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Revision fuente: https://huggingface.co/google-bert/bert-base-uncased/tree/86b5e0934494bd15c9632b12f734a8a67f723594
