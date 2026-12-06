# mahmudnosirov/uzbek-sentence-extractor-l6

## Resumen

Uzbek sentence extractor L6 es un cross-encoder compacto especializado en extracción de frases relevantes para una consulta (query-focused sentence extraction) en uzbeko y ruso. Lo desarrolla mahmudnosirov y se distribuye en Hugging Face bajo el pipeline de token-classification. El modelo recibe una consulta y un texto, y asigna una puntuación por token que, promediada por frase, indica qué frases del texto responden a la consulta. Su utilidad práctica inmediata es el filtrado y la compresión de textos largos antes de pasarlos a un LLM, así como el resaltado de pasajes relevantes en buscadores o asistentes documentales.

Arquitectura transformer de 6 capas y dimensión oculta 384, derivada por destilación de XLM-R Large a través de mMiniLMv2-L6-H384. Cuenta con 106.846.465 parámetros totales, de los cuales unos 96 millones corresponden al vocabulario de 250.000 tokens; el repositorio ocupa 0,4 GB y el modelo pesa 427 MB en float32. La ventana de entrada es de 512 tokens, con la consulta truncada a 64 tokens y el texto procesado en ventanas sucesivas cuando excede ese límite.

El modelo resulta relevante por su relación coste/velocidad: procesa aproximadamente 4 millones de caracteres (unos 1,4 millones de tokens) por segundo en una NVIDIA A40 en bfloat16, lo que supone 13 veces más rápido que XLM-R Large en las mismas condiciones. Está entrenado específicamente para uzbeko en alfabeto latino y cirílico, además de ruso, y admite consultas en un idioma o alfabeto distinto al del texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer cross-encoder, 6 capas, hidden size 384 (mMiniLMv2-L6-H384 destilado de XLM-R Large) |
| Parametros totales | 106.846.465 (≈96M corresponden al vocabulario de 250K tokens) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens de entrada; consulta truncada a 64 tokens; textos largos procesados en ventanas |
| Tipos de cuantizacion | no disponible (la model card solo menciona float32 en CPU y bfloat16 en GPU) |
| Idiomas soportados | uzbeko (latino y cirílico) y ruso; la consulta puede estar en otro idioma o alfabeto |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de 6 capas con dimensión oculta 384, inicializado desde mMiniLMv2-L6-H384, un modelo multilingüe destilado de XLM-R Large. Sobre esa base se aplica una cabeza de token-classification que emite un logit por token; la puntuación de una frase es la media de los logits de sus tokens, y un valor superior a cero indica relevancia respecto a la consulta. La entrada sigue el formato `<s> query </s></s> text </s>`, con la consulta limitada a 64 tokens y el texto a 512; los textos más largos se leen en varias ventanas, cada una precedida por la consulta.

El entrenamiento se realizó en tres fases. Primero, una pasada de masked-word training sobre 479 millones de tokens de textos públicos de Telegram y YouTube de Uzbekistán (dataset uzbekistan-media-2025-2026), con una composición de 51% uzbeko en latino, 21,5% uzbeko en cirílico y 27% ruso. Después, el ajuste para puntuación de frases con 16,2 millones de pares (consulta, texto): 97.423 consultas generadas por Gemini a partir de textos semilla (temas, nombres, en el mismo idioma, en el otro alfabeto, en otro idioma, con erratas o literales), recuperación de textos candidatos por similitud semántica con multilingual-e5-large-instruct, segmentación en partes de hasta unos 150 caracteres y etiquetado por Gemini de las partes que un respondedor usaría, asignando etiqueta 1 a los tokens de las partes seleccionadas.

## Capacidades

- Extracción de frases relevantes para una consulta dada, con una puntuación por token que se promedia por frase.
- Procesamiento de textos largos mediante ventanas sucesivas de 512 tokens, cada una con la consulta antepuesta.
- Soporte de consultas en un idioma o alfabeto distinto al del texto (por ejemplo, consulta en cirílico sobre texto en latino, o consulta en otro idioma).
- Manejo de uzbeko en alfabeto latino y cirílico, y de ruso.
- Robustez ante erratas y consultas coloquiales, según la composición del conjunto de entrenamiento.
- Salida interpretable: umbral en cero para decidir relevancia, sin necesidad de calibración adicional.
- No es un modelo generativo: no produce texto, solo puntuaciones de relevancia por token.
- No se documenta soporte de tool calling, agentes, visión ni audio.

## Casos de uso

- Filtrado previo a un LLM: dado un documento largo y la pregunta del usuario, el modelo selecciona solo las frases relevantes (en el ejemplo de la model card reduce 24 frases a 2, un 10% del texto) y se reduce el coste y la latencia de la generación posterior.
- Búsqueda documental con resaltado: indexar documentos en uzbeko o ruso y usar el modelo para resaltar las frases que responden a la consulta, con la ventaja de admitir consultas en otro alfabeto o idioma.
- Atención al cliente en uzbeko y ruso: extraer de bases de conocimiento o historiales de conversaciones los pasajes relevantes antes de componer una respuesta, aprovechando el procesamiento por ventanas para hilos largos.
- Moderación y triaje de contenido: priorizar mensajes de grupos de Telegram o comentarios que coincidan con temas sensibles, usando la puntuación media por frase como señal.
- Resumen extractivo ligero: concatenar las frases con puntuación positiva para generar un resumen centrado en la consulta sin emplear un modelo generativo.
- Procesamiento de transcripciones de audio y subtítulos: el modelo fue entrenado con transcripciones de mensajes de voz y subtítulos, por lo que puede localizar fragmentos relevantes en transcripciones de YouTube o Telegram.
- Enriquecimiento de pipelines RAG: como etapa de reranking a nivel de frase entre la recuperación y la generación, con un coste computacional muy bajo (≈1,4M tokens/s en una A40).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta datos de velocidad y un ejemplo cualitativo: en una A40 en bfloat16 procesa unos 4 millones de caracteres (≈1,4 millones de tokens) por segundo, 13 veces más rápido que XLM-R Large en la misma GPU y con las mismas entradas.

## Requisitos de hardware

- VRAM estimada para inferencia: 427 MB en float32; aproximadamente la mitad en bfloat16 (unos 214 MB) más el overhead de activaciones de la ventana de 512 tokens.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el modelo fue medido en una NVIDIA A40.
- Cabe holgadamente en GPU de consumo: RTX 4090, RTX 3090, RTX 3060, e incluso en CPU en float32.
- Opciones de despliegue: transformers (AutoModelForTokenClassification), con soporte de endpoints_compatible; el repositorio incluye `predict.py` para segmentación y ventanas. No se documenta soporte explícito de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: ≈4M caracteres/s (≈1,4M tokens/s) en una A40 en bfloat16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| uzbek-sentence-extractor-l6 | 106,8M | 512 tokens | uz, ru | no disponible | Cross-encoder de extracción de frases; ≈1,4M tokens/s en A40 |
| XLM-R Large | ≈560M | 512 tokens | multilingüe | MIT (según el modelo original) | Referencia de la comparación de velocidad; 13 veces más lento según la model card |
| mMiniLMv2-L6-H384 (base) | ≈107M | 512 tokens | multilingüe | no disponible en la información | Modelo base destilado de XLM-R Large; no especializado en extracción de frases |

No se dispone de datos de benchmarks que permitan comparar la calidad de extracción con alternativas especializadas.

## Limitaciones y advertencias

- Modelo no generativo: solo puntúa tokens; requiere lógica externa para segmentar en frases y agregar puntuaciones.
- Ventana máxima de 512 tokens y consulta truncada a 64 tokens; consultas más largas se recortan sin aviso.
- Entrenado con frases de hasta unos 150 caracteres; el `predict.py` del repositorio une fragmentos muy cortos a sus vecinos, y usar otro segmentador puede degradar los resultados.
- Cobertura lingüística limitada a uzbeko (latino y cirílico) y ruso; el rendimiento en otros idiomas no está documentado.
- Riesgo de falsos negativos y positivos en frases ambiguas o con relevancia parcial; el umbral en cero es una heurística, no una probabilidad calibrada.
- Sesgos potenciales derivados del corpus de Telegram y YouTube de Uzbekistán y de las consultas y etiquetas generadas por Gemini, que pueden infrarepresentar registros formales o dominios especializados.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y mantenimiento no verificables.
- El etiquetado de relevancia depende de un modelo generativo (Gemini), lo que puede introducir sesgos sistemáticos en los criterios de selección.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mahmudnosirov/uzbek-sentence-extractor-l6
- Modelo base: https://huggingface.co/nreimers/mMiniLMv2-L6-H384-distilled-from-XLMR-Large
- Dataset de entrenamiento: https://huggingface.co/datasets/mahmudnosirov/uzbekistan-media-2025-2026
