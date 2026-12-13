# flashcoder/tweet-buy-intent

## Resumen

Tweet Buy-Intent Head es un cabezal de clasificación de intención de compra para publicaciones de X/Twitter, publicado por el usuario flashcoder. No es un modelo generativo autónomo, sino un clasificador binario ligero (MLP de 768→64→1, con 49.000 parámetros y 199 KB de pesos) que se apoya en un embedder congelado, google/embeddinggemma-2, de 768 dimensiones. Su función es puntuar entre 0 y 1 si un tuit expresa intención de compra o búsqueda de recomendación de producto o servicio ("¿hay alguna app que…?", "¿alguien recomienda…?", "ojalá existiera…").

El modelo se ha destilado a partir de un profesor Gemini 2.5 Flash sobre 7.866 publicaciones de X, de las cuales 2.850 se etiquetaron como positivas. La relevancia actual radica en su coste de despliegue: al ser un cabezal de 49.000 parámetros sobre embeddings precalculados, se ejecuta íntegramente en CPU, lo que permite filtrar grandes volúmenes de publicaciones en pipelines de lead mining sin GPU.

La licencia es MIT y el repositorio ocupa 0,0 GB. El autor advierte que las etiquetas de entrenamiento proceden del profesor y no de un conjunto humano de referencia, por lo que las métricas publicadas miden acuerdo con el profesor y no verdad fundamental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (768→64→1) sobre embeddings congelados de google/embeddinggemma-2 |
| Parametros totales | 49.000 (cabezal); embedder base no incluido en el recuento |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del embedder base) |
| Tipos de cuantizacion | no disponible (pesos en float32; ejecucion en CPU) |
| Idiomas soportados | no disponibles (el dataset de entrenamiento son publicaciones de X, presumiblemente multilingues) |
| Licencia | MIT |
| Formato de pesos | head.pt (PyTorch state_dict); el embedder base se distribuye por separado |

## Arquitectura y entrenamiento

La arquitectura es un clasificador de dos capas totalmente conectadas: Linear(768, 64), ReLU, Dropout(0.2) y Linear(64, 1), con activación sigmoide en inferencia. La entrada son embeddings normalizados de 768 dimensiones generados por google/embeddinggemma-2, cuyo congelamiento durante el entrenamiento hace que el coste computacional del cabezal sea mínimo. El modelo se entrenó sobre 7.866 publicaciones de X (2.850 con intención de compra) mediante destilación de un profesor Gemini 2.5 Flash, sin que se documenten fases de RLHF o DPO.

La innovación principal es la separación entre embedder y cabezal: una vez calculados los embeddings, el clasificador puede aplicarse en CPU con un coste despreciable, lo que habilita el filtrado masivo de flujos de publicaciones. El autor señala una limitación de diseño: la intención basada en quejas está infradetectada, lo que penaliza la exhaustividad (recall) pero preserva la pureza de las colas de leads.

## Capacidades

- Clasificación binaria de intención de compra en publicaciones de X/Twitter, con puntuación continua entre 0 y 1.
- Detección de patrones de búsqueda de recomendación ("anyone recommend…") y de deseo de producto ("I wish there was…").
- Ejecución en CPU sin GPU, apta para procesamiento por lotes de alto volumen.
- Embeddings reutilizables: al emplear el embedder base congelado, los vectores pueden cachearse y reutilizarse para otras tareas de clasificación.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No dispone de modo thinking, visión ni audio.
- Capacidades multilingües: no documentadas explícitamente.

## Casos de uso

- Filtrado de leads en tiempo real: el clasificador puntúa cada publicación entrante de X y solo las que superan un umbral (por ejemplo, 0,5) pasan a una cola de revisión comercial, reduciendo el ruido en el pipeline.
- Monitorización de menciones de marca: al procesar publicaciones que mencionan un producto, el cabezal identifica a usuarios que buscan alternativas o recomendaciones, señal de oportunidad comercial.
- Enriquecimiento de CRM: las puntuaciones de intención pueden añadirse como campo en registros de contacto para priorizar el seguimiento por parte de equipos de ventas.
- Investigación de mercado: el análisis agregado de puntuaciones sobre un corpus de publicaciones permite estimar la demanda latente de una categoría de producto.
- Moderación y curación de comunidades: filtrar publicaciones con intención comercial para separarlas de conversaciones puramente informativas.
- Prototipado rápido en CPU: al no requerir GPU, el modelo puede desplegarse en entornos de desarrollo o instancias pequeñas para validar un caso de negocio antes de invertir en infraestructura.
- Clasificación por lotes de archivos históricos: procesar grandes volúmenes de publicaciones ya almacenadas para construir conjuntos de leads retroactivos.

## Benchmarks y rendimiento

Datos publicados por el autor sobre un conjunto de test reservado (n=1.179):

| Metrica | Resultado |
|---|---|
| precision@5 | 1,00 |
| precision@10 | 1,00 |
| accuracy @0,5 | 0,877 |

El autor advierte que las etiquetas son generadas por Gemini 2.5 Flash, sin conjunto humano de referencia, y que una auditoría de 50 muestras sitúa el acuerdo humano en torno al 90 %. Por tanto, estos valores miden concordancia con el profesor, no rendimiento absoluto. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: no requiere GPU; el cabezal ocupa 199 KB y se ejecuta en CPU.
- GPU recomendadas: no aplica; el embedder base google/embeddinggemma-2 puede ejecutarse en CPU, aunque para grandes volúmenes conviene una GPU modesta (por ejemplo, T4 o RTX 3060) para acelerar el cálculo de embeddings.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU.
- Opciones de despliegue: PyTorch en CPU, sentence-transformers para el embedder, exportación a ONNX para servir el cabezal en producción; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; dependen principalmente del coste de generar embeddings con el embedder base.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, el modelo se apoya en google/embeddinggemma-2 (768 dimensiones, licencia Apache-2.0), pero no se han publicado comparaciones de rendimiento con otros clasificadores de intención.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tweet Buy-Intent Head | 49.000 (cabezal) | no disponible | precision@10 1,00; accuracy@0,5 0,877 (test n=1.179) | MIT | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las etiquetas de entrenamiento provienen de Gemini 2.5 Flash, no de anotación humana; las métricas reflejan acuerdo con el profesor y pueden no generalizar a verdad fundamental.
- La intención basada en quejas está infradetectada, lo que reduce la exhaustividad (recall) en ese subtipo.
- El rendimiento depende de la calidad y el dominio del embedder base; cambios en el embedder invalidan el cabezal.
- No se documentan sesgos específicos, pero al entrenarse sobre publicaciones de X puede heredar sesgos de plataforma, idioma y demografía de sus usuarios.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y negativos en la clasificación.
- No se especifican idiomas soportados; el comportamiento fuera del inglés o del idioma dominante del corpus es incierto.
- La licencia MIT permite uso comercial, pero el embedder base (Apache-2.0) debe cumplir sus propios términos.
- Para producción se recomienda validar con un conjunto humano de referencia y calibrar el umbral según el coste relativo de falsos positivos y negativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flashcoder/tweet-buy-intent
- Dataset de entrenamiento: https://huggingface.co/datasets/flashcoder/tweet-buy-intent-leads
- Pipeline: https://github.com/flashclub/x-lead-intent-pipeline
- Embedder base: https://huggingface.co/google/embeddinggemma-2
