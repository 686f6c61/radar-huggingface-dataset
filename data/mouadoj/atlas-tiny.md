# mouadOJ/atlas-tiny

## Resumen

Atlas Tiny es un motor de búsqueda semántica educativo desarrollado por Mouad Benyaya (usuario mouadOJ) y publicado bajo el identificador `mouadOJ/atlas-tiny`. No es un modelo de lenguaje generativo, sino un codificador de frases de proposito especifico entrenado desde cero en PyTorch para emparejar preguntas de estudiantes con explicaciones educativas de una base de conocimiento, aun cuando no exista solapamiento lexico entre ambas. El proyecto demuestra de forma end-to-end como funciona la busqueda semantica sin recurrir a embeddings preentrenados, transformers externos, sentence-transformers ni APIs de embedding.

La arquitectura es deliberadamente minimalista: un tokenizador por expresion regular, un vocabulario de 951 tokens construido solo con el split de entrenamiento, una capa de embedding de 128 dimensiones, pooling de media enmascarado, una proyeccion lineal de 128 a 128 sin sesgo y normalizacion L2. El total asciende a 138.112 parametros entrenables. El entrenamiento usa Multiple Negatives Ranking Loss con negativos duros en el lote y temperatura 0,07, sobre 560 tripletas (ancla, positivo, negativo) que cubren 70 conceptos de machine learning.

Su relevancia es pedagogica, no productiva. El autor advierte explicitamente de que la calidad de recuperacion esta muy por debajo de los sistemas en produccion y de que las puntuaciones de similitud no representan confianza factual. El repositorio pesa 0,0 GB en Hugging Face y no declara licencia, idiomas ni pipeline en los metadatos de la plataforma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de frases con embedding + masked mean pooling + proyeccion lineal + normalizacion L2 |
| Parametros totales | 138.112 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (tokenizador con padding; sin ventana declarada) |
| Tipos de cuantizacion | no disponible (checkpoint en PyTorch, sin versiones GGUF/ONNX publicadas) |
| Idiomas soportados | no disponible (el tokenizador es regex alfanumerico en minusculas; el dataset esta en ingles) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (checkpoint PyTorch), `vocab.json`, `model_config.json` |

## Arquitectura y entrenamiento

El pipeline parte de un tokenizador regex que pasa el texto a minusculas y extrae tokens alfanumericos. El vocabulario reserva `[PAD]=0` y `[UNK]=1`, ordena el resto por frecuencia de entrenamiento y suma 951 tokens en total. El codificador aplica `Embedding(vocab, 128)`, pooling de media enmascarado, una capa `Linear(128, 128, bias=False)` y normalizacion L2. En inferencia, tanto la consulta como la base de conocimiento se codifican, se les resta la media del corpus y se calcula similitud coseno centrada, devolviendo el top 3. El centrado elimina la direccion comun que infla las puntuaciones de preguntas no relacionadas.

El entrenamiento usa Multiple Negatives Ranking Loss con B positivos en el lote y B negativos duros explicitos por ancla, con temperatura 0,07. Se aplica regularizacion mediante reemplazo aleatorio de tokens por `[UNK]` con probabilidad 0,10. Los datos provienen de `data/train.json` (560 tripletas) y se evaluan sobre 70 consultas de parafrasis retenidas (`eval.json`) contra una base de 70 entradas (`knowledge_base.json`). La generacion del dataset es determinista con semilla 1234; el entrenamiento usa semilla 42 y 60 epocas por defecto, con perdida que baja de 6,8666 a 0,6339. La cobertura tematica incluye fundamentos de aprendizaje por refuerzo (procesos de decision de Markov, politicas, Q-learning, exploracion) e interioridades de transformers (atencion multi-cabeza, codificacion posicional).

## Capacidades

- Recuperacion semantica de frases: mapea consultas y entradas de una base de conocimiento a un espacio vectorial de 128 dimensiones y las ordena por similitud coseno centrada.
- Emparejamiento de parafrasis: identifica equivalencia semantica con bajo solapamiento lexico, que es el objetivo central del proyecto.
- Filtrado por tema: la API `search(query, topic=...)` permite restringir la busqueda a una categoria de la base de conocimiento.
- Devolucion de top-k resultados con puntuacion: retorna rango, pregunta y score para cada coincidencia.
- Ejecucion en CPU: el entrenamiento y la inferencia funcionan por defecto en CPU; se admite `--device cuda`.
- Demo interactiva: incluye una interfaz Gradio (`app.py`) en el puerto 7860.
- No soporta generacion de texto, tool calling, razonamiento multi-paso, vision, audio ni capacidades multilingues declaradas.

## Casos de uso

- Demostracion docente de busqueda semantica: sirve para explicar en un aula o tutorial como se construye un recuperador contrastivo desde cero, con tokenizador, vocabulario, pooling y loss de ranking, sin dependencias de modelos preentrenados.
- Prototipo de FAQ educativo: con una base de 70 conceptos de machine learning, permite consultar explicaciones con reformulaciones y ver el top 3 con puntuaciones, util para validar el enfoque antes de invertir en un sistema real.
- Banco de pruebas de recuperacion: sus metricas medidas (Recall@1 0,4857, Recall@3 0,7286, MRR 0,6153) frente a TF-IDF (0,1571 / 0,2571 / 0,2549) permiten comparar empiricamente enfoques lexicos y semanticos en un corpus pequeno y controlado.
- Base para ejercicios de ajuste de hiperparametros: el script `tools/tune.py` y las opciones de linea de comandos (epocas, dimension de embedding, temperatura, dropout de tokens) permiten experimentar con el compromiso entre coste y calidad.
- Referencia de implementacion limpia: la estructura modular (`tokenizer.py`, `vocabulary.py`, `model.py`, `dataset.py`, `train.py`, `search.py`) sirve como plantilla para proyectos de recuperacion de tamano reducido.
- Validacion de pipelines de evaluacion: el par `evaluate.py` + `EVALUATION.md` ejemplifica como generar informes de metricas reproducibles con splits retenidos y comparativas contra una linea base.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre 70 consultas de parafrasis retenidas contra la base completa de 70 entradas:

| Sistema | Recall@1 | Recall@3 | MRR |
|---|---|---|---|
| Atlas Tiny (desde cero) | 0,4857 | 0,7286 | 0,6153 |
| Baseline TF-IDF | 0,1571 | 0,2571 | 0,2549 |
| Expectativa aleatoria | 0,0143 | 0,0429 | 0,0690 |

Datos adicionales: perdida de entrenamiento de 6,8666 a 0,6339 en 60 epocas; 138.112 parametros entrenables. El autor senala que los hiperparametros se eligieron usando el mismo conjunto retenido, lo que introduce un sesgo de seleccion en estas cifras.

## Requisitos de hardware

- VRAM: practicamente nula; el modelo tiene 138.112 parametros (del orden de 0,5 MB en float32), por lo que cabe en cualquier GPU e incluso en CPU.
- GPU recomendadas: ninguna en particular; CPU es suficiente y es el modo por defecto. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) acelera el entrenamiento sin ser necesaria.
- GPU consumer: si, cabe en cualquier GPU consumer e integrada.
- Despliegue: no hay integracion con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo. El despliegue se hace via el paquete Python `atlas_tiny` o la demo Gradio (`app.py`).
- Latencia y throughput: no disponibles de forma medida; por el tamano del modelo y del corpus (70 entradas) la inferencia es del orden de milisegundos en CPU.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con otros modelos en la informacion proporcionada. Como referencia interna, el propio autor compara contra una linea base TF-IDF sobre el mismo corpus (ver tabla de benchmarks). Para alternativas de codificadores de frases de proposito general (por ejemplo, familias sentence-transformers o E5) no hay datos comparativos medidos en este repositorio: no disponible.

## Limitaciones y advertencias

- Ambito educativo: el autor declara explicitamente que es un proyecto pedagogico diminuto y que su calidad de recuperacion esta muy por debajo de los sistemas en produccion.
- Corpus minimo: 560 tripletas de entrenamiento y 70 conceptos; la cobertura tematica es muy estrecha (refuerzo y transformers basicos).
- Puntuaciones no calibradas: los scores de similitud no representan confianza factual y no deben interpretarse como tal.
- Sesgo de seleccion en metricas: los hiperparametros se eligieron sobre el mismo conjunto retenido usado para reportar resultados, lo que puede sobreestimar el rendimiento real.
- Idioma: el dataset y el tokenizador estan orientados a ingles; no hay soporte multilingue declarado.
- Licencia ausente: los metadatos de Hugging Face no declaran licencia, lo que impide determinar condiciones de uso comercial; conviene contactar con el autor antes de cualquier uso fuera de lo educativo.
- Sin cuantizaciones ni formatos de despliegue estandar: solo se publica el checkpoint PyTorch y los artefactos auxiliares.
- Sin garantias de produccion: no hay tests de robustez, manejo de entradas largas ni limites de contexto documentados.

## Enlaces

- Hugging Face: https://huggingface.co/mouadOJ/atlas-tiny
- Repositorio GitHub: https://github.com/Mouadbenyaya/Atlas-Tiny
- Demo Gradio local: http://localhost:7860 (tras ejecutar `python app.py`)
