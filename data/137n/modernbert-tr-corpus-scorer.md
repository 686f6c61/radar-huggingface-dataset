# 137N/modernbert-tr-corpus-scorer

## Resumen

137N/modernbert-tr-corpus-scorer es un clasificador de texto en turco basado en ModernBERT-TR, desarrollado por el usuario 137N y afinado a partir del modelo base ytu-ce-cosmos/modernbert-tr-base. Su proposito es puntuar documentos de un corpus de preentrenamiento turco de 123,9 millones de documentos (137N/zlm-turkish-pretrain) con cuatro cabeceras calibradas: calidad (escala 0-5), NSFW (probabilidad binaria), genero (10 clases) y tema (15 clases).

El modelo resuelve el problema de la curacion y filtrado de datos a gran escala para entrenamiento de LLM en turco: permite descartar spam, contenido adulto o de baja calidad, y etiquetar genero y tema de forma automatica. Es relevante porque la mayoria de los clasificadores de calidad disponibles estan orientados al ingles, y este modelo ofrece una alternativa especifica para turco con metricas de evaluacion publicadas sobre un conjunto de test retenido de 20.000 documentos.

Arquitectura ModernBERT con 150,3 millones de parametros totales, 22 capas y tamano oculto de 768, con pooling medio enmascarado y cuatro cabeceras MLP paralelas. El contexto efectivo de procesamiento es de 512 tokens mediante recorte por secciones (inicio, medio y final).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) con 4 cabeceras MLP paralelas |
| Parametros totales | 150.335.264 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (recorte por secciones para documentos mas largos) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | Turco (tr) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El backbone es ytu-ce-cosmos/modernbert-tr-base, un encoder ModernBERT de 22 capas y tamano oculto 768, afinado completamente con la tecnica LP-FT (linear probing seguido de fine-tuning) y decaimiento de learning rate por capa. Sobre la representacion obtenida mediante pooling medio enmascarado se aplican cuatro cabeceras paralelas con la estructura LayerNorm -> Linear -> ReLU^2 -> Dropout -> Linear, con dimension intermedia de 512.

El entrenamiento se realizo por destilacion de un profesor baselabs/elephant-1 (Qwen3.5-9B) que etiqueto 600.000 documentos turcos con distribuciones de etiquetas suaves. Los datos se dividieron en 560.000 documentos de entrenamiento, 20.000 de calibracion y 20.000 de test retenido. Tras el entrenamiento se aplico calibracion post-hoc: escalado de temperatura con L-BFGS-B para las cabeceras de calidad, genero y tema, y escalado de Platt para la cabecera NSFW, con parametros almacenados en config.json y calibration.json. Los documentos de mas de 512 tokens se procesan mediante recorte por secciones: [CLS] + primer tercio + tercio central + ultimo tercio + [SEP].

## Capacidades

- Puntuacion de calidad de texto en escala continua 0,0-5,0 como suma ponderada de la distribucion de probabilidad sobre 6 niveles.
- Deteccion de contenido NSFW (adulto, apuestas ilegales, spam adulto) como probabilidad binaria.
- Clasificacion de genero en 10 clases: news, academic, reference, how_to, dialogue, literary, opinion, commercial, official_legal y other_unclear.
- Clasificacion de tema en 15 clases: science, mathematics, technology, programming, health, economy_business, law, politics_society, history_geography, culture_arts, sports, religion_philosophy, daily_life, education y other_unclear.
- Extraccion de caracteristicas (feature-extraction) mediante el backbone ModernBERT.
- Procesamiento por lotes con el metodo score_texts del modelo.
- Capacidad multilingue limitada al turco; no se documentan otras lenguas.
- No soporta generacion de texto, tool calling ni razonamiento multi-paso: es un modelo discriminativo de clasificacion.

## Casos de uso

- Curacion de corpus de preentrenamiento: filtrar documentos de baja calidad (puntuacion de calidad por debajo de un umbral) antes de incluirlos en el dataset de entrenamiento de un LLM en turco, usando la salida continua 0-5 para aplicar umbrales ajustables.
- Moderacion de contenido en plataformas turcoparlantes: la cabecera NSFW con F1 positivo de 0,9585 y ECE de 0,0117 permite bloquear automaticamente contenido adulto o spam con probabilidades bien calibradas.
- Etiquetado automatico de genero y tema para construir indices de busqueda o sistemas de recomendacion documental en turco, aprovechando las 10 clases de genero y 15 de tema.
- Filtrado de spam y contenido comercial no deseado: la puntuacion de calidad 0 identifica documentos inutilizables o spam, lo que permite descartar anuncios y contenido promocional en pipelines de datos.
- Analisis de mezcla de dominios en datasets: agregar las distribuciones de tema y genero de un corpus para auditar su composicion (por ejemplo, porcentaje de contenido academico frente a noticias) antes de entrenar.
- Enrutamiento de documentos en pipelines RAG o de recuperacion: asignar tema y genero a cada fragmento para dirigir consultas a la particion adecuada del indice.
- Deteccion de documentos legales u oficiales: la clase official_legal del genero permite separar documentacion normativa del resto del corpus para tratamientos especificos.

## Benchmarks y rendimiento

Evaluacion sobre 20.000 documentos de test retenido, con calibracion aplicada:

| Cabecera | Metrica | Valor calibrado |
|---|---|---:|
| quality | MAE de puntuacion esperada (0-5) | 0,12496 |
| quality | Correlacion de Spearman | 0,93710 |
| quality | Precision top-1 | 0,88600 |
| quality | Divergencia KL suave | 0,02616 |
| nsfw | Precision (accuracy) | 0,99740 |
| nsfw | F1 positivo | 0,95853 |
| nsfw | ECE | 0,01169 |
| genre | Precision top-1 / F1 macro | 0,93140 / 0,87309 |
| topic | Precision top-1 / F1 macro | 0,91615 / 0,89591 |

Parametros de calibracion: quality_temp 1,0007, nsfw_scale 0,9955, nsfw_bias -0,0122, genre_temp 1,0039, topic_temp 1,0063.

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en fp32 para los pesos (150,3 millones de parametros); el uso real depende del tamano de lote y de la longitud de las secuencias (hasta 512 tokens).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el modelo cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores, y tambien en CPU para procesamiento por lotes.
- Cabe en GPU de consumo: si, con amplio margen.
- Opciones de despliegue: transformers con trust_remote_code=True (metodo documentado score_texts); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al ser un modelo de clasificacion con codigo personalizado no son opciones directas.
- Latencia y throughput estimados: no disponibles; el modelo esta pensado para procesar lotes (batch_size=32 en el ejemplo de la model card) sobre corpus de cientos de millones de documentos.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo se apoya en ytu-ce-cosmos/modernbert-tr-base (mismo backbone, sin cabeceras de clasificacion) y en el profesor de destilacion baselabs/elephant-1 (Qwen3.5-9B), pero no hay metricas publicadas de alternativas de clasificacion de calidad en turco para comparar.

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| 137N/modernbert-tr-corpus-scorer | 150,3 M | 512 tokens | Clasificacion multietiqueta (calidad, NSFW, genero, tema) | No disponible |
| ytu-ce-cosmos/modernbert-tr-base | No disponible | No disponible | Encoder base turco (feature-extraction) | No disponible |
| baselabs/elephant-1 (Qwen3.5-9B) | 9 B (aprox.) | No disponible | LLM generativo, usado como profesor | No disponible |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es un riesgo para produccion.
- El modelo solo soporta turco; su uso en otros idiomas no esta validado.
- La ventana de contexto es de 512 tokens y los documentos largos se truncan por secciones (inicio, medio y final), por lo que se pierde contenido intermedio y las puntuaciones pueden verse afectadas en documentos muy extensos.
- Las etiquetas se derivan por destilacion de un profesor (Qwen3.5-9B), por lo que el modelo hereda los sesgos y errores de etiquetado del profesor.
- La cabecera de calidad es una puntuacion esperada sobre 6 niveles; los umbrales de corte deben calibrarse segun el caso de uso.
- Riesgo de alucinacion no aplica en sentido generativo, pero si hay riesgo de clasificaciones erroneas en dominios poco representados en el corpus de entrenamiento.
- Requiere trust_remote_code=True para cargar el modelo, lo que implica ejecutar codigo personalizado del autor; conviene auditar el repositorio antes de usarlo en entornos sensibles.
- El repositorio tiene un numero muy bajo de descargas (123) y likes (1), por lo que la validacion por parte de la comunidad es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/137N/modernbert-tr-corpus-scorer
- Dataset de entrenamiento: https://huggingface.co/datasets/137N/zlm-turkish-pretrain
- Modelo base: https://huggingface.co/ytu-ce-cosmos/modernbert-tr-base
- Repositorio de codigo y pipeline: https://github.com/NeoAcar/ZLM
- Profesor de destilacion: https://huggingface.co/baselabs/elephant-1
