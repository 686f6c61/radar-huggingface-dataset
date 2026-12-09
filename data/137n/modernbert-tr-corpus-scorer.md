# 137N/modernbert-tr-corpus-scorer

## Resumen

137N/modernbert-tr-corpus-scorer es un clasificador de cuatro cabezas construido sobre el backbone ModernBERT en turco (`ytu-ce-cosmos/modernbert-tr-base`) y entrenado para la curación de corpus de preentrenamiento. Lo desarrolla el usuario 137N y resuelve un problema concreto: puntuar automáticamente documentos en turco según su calidad, contenido NSFW, género textual y temática, para poder filtrar y seleccionar datos antes de entrenar modelos de lenguaje. Es relevante porque la curación de corpus es una de las palancas de calidad más importantes en el preentrenamiento, y las herramientas específicas para turco son escasas.

El modelo no genera texto: es un extractor de características con cabezas de clasificación que devuelve puntuaciones calibradas. Tiene 150.335.264 parámetros (unos 150M) y un tamaño de repositorio de 0,6 GB en safetensors. Se entrenó sobre el corpus `137N/zlm-corpus` (110,3 millones de documentos turcos) mediante destilación de un profesor de mayor tamaño, `baselabs/elephant-1` (Qwen3.5-9B).

La ventana efectiva de procesamiento es de 512 tokens, con una estrategia de recorte específica para documentos largos. Su licencia no está declarada en la información disponible, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder) con masked mean pooling y 4 cabezas paralelas MLP |
| Parametros totales | 150.335.264 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (con recorte CLS + head/middle/tail + SEP para documentos largos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El backbone es `ytu-ce-cosmos/modernbert-tr-base`, con 22 capas y tamaño oculto de 768. Sobre él se aplica masked mean pooling y cuatro cabezas paralelas con la estructura `LayerNorm -> Linear -> ReLU^2 -> Dropout -> Linear` y `mlp_dim=512`. El ajuste fino es completo, con la técnica LP-FT (linear probing seguido de fine-tuning) y decaimiento de learning rate por capas.

El entrenamiento se basa en destilación: 600.000 documentos turcos fueron etiquetados con distribuciones soft del profesor `baselabs/elephant-1` (Qwen3.5-9B). Los datos se dividieron en 560.000 para entrenamiento, 20.000 para calibración y 20.000 para test retenido. La calibración post-hoc se aplica con temperature scaling L-BFGS-B para las cabezas `quality`, `genre` y `topic`, y con Platt scaling para `nsfw`; los parámetros se almacenan en `config.json` y `calibration.json`. Para documentos de más de 512 tokens se usa un recorte que combina el token `[CLS]`, un tercio inicial, un tercio central, un tercio final y `[SEP]`.

Las cabezas producen: `quality` como puntuación esperada de 0,0 a 5,0 (6 niveles), `nsfw` como probabilidad binaria, `genre` con 10 clases (news, academic, reference, how_to, dialogue, literary, opinion, commercial, official_legal, other_unclear) y `topic` con 15 clases (science, mathematics, technology, programming, health, economy_business, law, politics_society, history_geography, culture_arts, sports, religion_philosophy, daily_life, education, other_unclear).

## Capacidades

- Puntuación de calidad de documentos turcos en escala continua 0,0–5,0.
- Detección de contenido NSFW (adulto explícito, apuestas ilegales, spam adulto) como probabilidad calibrada.
- Clasificación de género textual en 10 categorías.
- Clasificación temática en 15 categorías.
- Extracción de características (feature-extraction) mediante el backbone ModernBERT.
- Procesamiento por lotes con `score_texts`, con `batch_size` configurable.
- Manejo de documentos largos mediante recorte estructurado a 512 tokens.
- Salidas calibradas, aptas para umbrales operativos en pipelines de filtrado.
- No soporta tool calling, agentes, visión ni audio: es un clasificador, no un modelo generativo.

## Casos de uso

- Curación de corpus de preentrenamiento: filtrar documentos del corpus `137N/zlm-corpus` por `quality_score` antes de entrenar un modelo turco, descartando spam y texto de baja calidad.
- Filtrado de seguridad en datasets: usar `nsfw_prob` con umbral calibrado para excluir contenido adulto, apuestas ilegales y spam antes de publicar un corpus.
- Balanceo temático de datasets: usar la cabeza `topic` para muestrear proporciones controladas de ciencia, derecho, programación o cultura en el conjunto de entrenamiento.
- Segmentación por género para mezclas de datos: separar `news`, `academic`, `literary` o `dialogue` y aplicar pesos distintos por género en la mezcla de entrenamiento.
- Enrutamiento de documentos en pipelines de ingesta: clasificar cada documento entrante por género y tema para dirigirlo a índices o colas de procesamiento distintas.
- Auditoría de sesgos de corpus: analizar la distribución de temas y géneros en un corpus existente para detectar infrarrepresentación de dominios.
- Preetiquetado para anotación humana: generar etiquetas preliminares de género y tema que los anotadores revisan, reduciendo el coste de etiquetado manual.
- Moderación de contenido en plataformas turcas: usar la probabilidad NSFW como primera capa de filtrado en colas de revisión.

## Benchmarks y rendimiento

Evaluación sobre 20.000 documentos de test retenido, con calibración aplicada:

| Cabeza | Metrica | Valor calibrado |
|---|---|---:|
| quality | MAE de puntuación esperada (0–5) | 0,12496 |
| quality | Correlación de Spearman | 0,93710 |
| quality | Precisión top-1 | 0,88600 |
| quality | Divergencia KL soft | 0,02616 |
| nsfw | Precisión | 0,99740 |
| nsfw | F1 positiva | 0,95853 |
| nsfw | ECE | 0,01169 |
| genre | Precisión top-1 / F1 macro | 0,93140 / 0,87309 |
| topic | Precisión top-1 / F1 macro | 0,91615 / 0,89591 |

No se han publicado comparaciones con modelos alternativos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,6 GB de pesos; en fp16, alrededor de 0,3 GB. Con overhead de activaciones y lotes grandes, cabe holgadamente en 2–4 GB.
- GPU recomendadas: cualquier GPU consumer moderna sirve; RTX 3060, RTX 4090, A100 o H100 son más que suficientes. El modelo es pequeño y el cuello de botella será el throughput de tokens, no la memoria.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU con al menos 4 GB de VRAM, e incluso en CPU para lotes moderados.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requerido por el código personalizado del modelo); el formato safetensors es compatible con `vLLM` solo si se adapta como clasificador, y con `TGI` si se configura como text-classification. Para CPU, `transformers` en fp32 es viable.
- Latencia y throughput: no disponibles en la información proporcionada; dependerá del lote y del hardware. Con 150M de parámetros y 512 tokens, se espera un throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| 137N/modernbert-tr-corpus-scorer | 150M | 512 | Clasificación multietiqueta de corpus turco | no disponible | Hugging Face |
| ytu-ce-cosmos/modernbert-tr-base | no disponible | no disponible | Modelo base ModernBERT turco | no disponible | Hugging Face |
| baselabs/elephant-1 (Qwen3.5-9B) | ~9B | no disponible | Profesor generativo usado para destilación | no disponible | Hugging Face |

No se dispone de comparaciones directas de rendimiento con otros clasificadores de curación de corpus turcos en la información proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor o verificar el repositorio antes de usarlo en producción.
- Solo turco: no está entrenado ni evaluado para otros idiomas; su uso en textos multilingües no está respaldado.
- Ventana de 512 tokens con recorte heurístico: documentos largos se truncan y la puntuación de calidad puede no reflejar el documento completo.
- Riesgo de alucinación no aplica (no genera texto), pero sí de errores de clasificación: la precisión top-1 de `genre` es 0,9314 y la de `topic` 0,9162, por lo que un porcentaje no trivial de documentos se etiqueta incorrectamente.
- Dependencia del profesor: las etiquetas se destilaron de `baselabs/elephant-1`; los sesgos de ese profesor se propagan al clasificador.
- El modelo está marcado como `not-for-all-audiences` por su cabeza NSFW; conviene revisar el uso en contextos sensibles.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; hay que auditar el código antes de desplegarlo en entornos controlados.
- No hay datos publicados sobre cuantización ni sobre latencia en producción; habrá que medirlos en el hardware objetivo.
- La calibración está ajustada al dominio del corpus `137N/zlm-corpus`; en otros dominios las probabilidades pueden no estar bien calibradas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/137N/modernbert-tr-corpus-scorer
- Modelo base: https://huggingface.co/ytu-ce-cosmos/modernbert-tr-base
- Dataset de entrenamiento: https://huggingface.co/datasets/137N/zlm-corpus
- Profesor de destilación: https://huggingface.co/baselabs/elephant-1
