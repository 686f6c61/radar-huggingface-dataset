# map-boy/wandaa-kin-gpt

## Resumen

wandaa-kin-gpt es un modelo de lenguaje de tipo GPT entrenado desde cero para kinyarwanda (rw) por el autor map-boy, en el marco del proyecto de investigacion VAF Ubwenge Tech. No es un fine-tune de un modelo existente, sino un entrenamiento propio sobre un corpus de texto en kinyarwanda, con el objetivo declarado de construir un modelo de lengua para un idioma de bajos recursos. El modelo actual (v3) tiene 9,7 millones de parametros, una ventana de contexto de 128 tokens y un vocabulario BPE de 8000 tokens, y su funcion es la continuacion de texto, no la conversacion ni la respuesta a preguntas.

El modelo es relevante como ejemplo de metodologia iterativa y transparente: el autor publica una tabla de versiones con metricas de validacion y bits por caracter sobre un conjunto fijo de frases cotidianas, y documenta explicitamente las limitaciones. La version recomendada es v3 (v3/best.pt), entrenada sobre un corpus de 6,6 millones de tokens procedente de noticias, web y libros de texto. La v4 elimina la fuente de libros de texto y mejora ligeramente en texto periodistico, pero empeora en texto de manual.

Se trata de un modelo de investigacion en fase temprana, sin benchmarks estandar publicados y sin licencia declarada. Su interes es principalmente linguistico y metodologico para el kinyarwanda, no su uso en produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT (pre-norm), 6 bloques |
| Parametros totales | 9,7 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch .pt) |
| Idiomas soportados | kinyarwanda (rw) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (.pt: best.pt, model.pt, checkpoint.pt) |

Detalles adicionales de arquitectura: embeddings de token y de posicion de 256 dimensiones con 128 posiciones, 6 bloques transformer pre-norm con 8 cabezas de 32 dimensiones, feed-forward 256-1024-256 con activacion GELU, LayerNorm final y cabeza lineal a 8000 tokens. Tokenizador BPE estilo GPT-2 con vocabulario de 8000 (repo map-boy/wandaa-kin-tokenizer).

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de tipo GPT con atencion multi-cabeza clasica, normalizacion previa a cada subcapa y embeddings learned de posicion (no rotatorios). La cabeza de salida proyecta a un vocabulario de 8000 tokens generado con un tokenizador BPE estilo GPT-2 entrenado especificamente para kinyarwanda. No incorpora mecanismos de atencion lineal, SSM ni decodificacion especulativa; es una implementacion directa y minimalista, cargable con un fichero model.py independiente.

El entrenamiento se realizo desde cero sobre un corpus propio (map-boy/wandaa-kin-traindata) de aproximadamente 6,6 millones de tokens en la version v3, compuesto por noticias, texto web y libros de texto, con un unico estilo de apostrofo normalizado. El autor documenta un proceso iterativo con conjuntos de validacion fijos: la v2 corrigio el split de validacion (val 2,757), la v3 amplio el corpus y obtuvo val 3,745 sobre un nuevo conjunto de validacion y 1,379 bits/caracter en el conjunto EVAL de 10 frases cotidianas fijas. No se menciona RLHF, DPO ni ajuste por instrucciones; el objetivo de entrenamiento es modelado de lenguaje autoregresivo puro.

## Capacidades

- Generacion y continuacion de texto en kinyarwanda: completa frases y parrafos a partir de un prefijo.
- Fluidez gramatical y de estilo: segun el autor, la salida es fluida en gramatica y estilo, aunque deriva en significado.
- Modelado de lenguaje base: util para calcular probabilidades y bits por caracter sobre texto en kinyarwanda.
- No responde preguntas ni mantiene dialogo: el propio autor indica que "no es un chatbot todavia".
- Sin soporte de tool calling ni function calling.
- Sin capacidades de agente ni razonamiento multi-paso.
- Sin vision, audio ni modo de razonamiento (thinking).
- Monolingue: unicamente kinyarwanda.

## Casos de uso

- Investigacion linguistica sobre kinyarwanda: el modelo permite estudiar la estructura estadistica del idioma y evaluar la calidad de corpus mediante bits por caracter sobre frases fijas, con una metrica reproducible.
- Generacion de texto sintetico para aumento de datos: se pueden generar continuaciones de prefijos reales para ampliar corpus de entrenamiento de otros modelos, filtrando posteriormente por calidad.
- Punto de partida para fine-tuning: al ser un modelo pequeno entrenado desde cero en el idioma, sirve como inicializacion para tareas posteriores (clasificacion, QA, dialogo) cuando se disponga de datos etiquetados, tal como plantea la hoja de ruta del autor.
- Evaluacion de tokenizadores para lenguas de bajos recursos: el par tokenizador BPE de 8000 tokens y modelo permite medir el impacto del vocabulario en la compresion y en la perplejidad del kinyarwanda.
- Educacion y docencia: su tamano (9,7 M de parametros) y su cargador independiente lo hacen adecuado para ensenar el funcionamiento interno de un transformer y el ciclo completo de entrenamiento desde cero.
- Pruebas de infraestructura de despliegue: por su reducido tamano, sirve para validar pipelines de inferencia en CPU o GPU de gama baja antes de escalar a modelos mayores.
- Prototipado de autocompletado en kinyarwanda: integrable en editores o interfaces como sugeridor de continuaciones, siempre con revision humana dada la deriva semantica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor unicamente reporta metricas internas de validacion y bits por caracter sobre un conjunto fijo de 10 frases cotidianas:

| Version | Cambio | Score held-out | EVAL bits/char |
|---|---|---|---|
| model.pt | primera ejecucion, paso 5000, corpus de manuales | no comparable | 2,382 |
| checkpoint.pt | epoca 299 | no comparable | 1,981 |
| v2 | reanudado desde checkpoint.pt, split de validacion corregido | val 2,757 | 1,768 |
| v3 | corpus v3: 6,6 M tokens (noticias, web, manuales), un estilo de apostrofo | val 3,745 (nuevo conjunto de validacion) | 1,379 |
| v4 | receta v3 sin la fuente de manuales | val 3,941 (validacion noticias/web) | 1,423 |

Nota del autor: los conjuntos de validacion difieren entre versiones, por lo que solo son comparables dentro del mismo grupo de filas. Menor bits/char es mejor. El mejor modelo actual es v3.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 (9,7 M de parametros, aproximadamente 39 MB de pesos mas estados de activacion y embeddings); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna, incluidas GTX 1050, RTX 3050, RTX 4090, A100 o H100; el modelo no aprovecha la capacidad de GPU de gama alta por su tamano.
- CPU: la inferencia es viable en CPU sin problemas; el ejemplo de la model card carga los pesos con map_location="cpu".
- Opciones de despliegue: el autor proporciona un cargador independiente (v3/model.py) con PyTorch y el tokenizador de Hugging Face. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos en GGUF ni safetensors, estos runners no son directamente aplicables sin conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia muy baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas por el autor. A continuacion se comparan caracteristicas estructurales con alternativas de la misma categoria (modelos pequenos para lenguas de bajos recursos), indicando cuando un dato no esta disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| wandaa-kin-gpt (v3) | 9,7 M | 128 | no disponible | Hugging Face, pesos .pt |
| Modelos GPT-2 pequenos reentrenados en lenguas africanas | variable (tipicamente 124 M) | 1024 | variable | no disponible |
| Modelos multilingues de proposito general (p. ej. familia mT5 small) | cientos de millones | 512 | variable | Hugging Face |

La comparacion cuantitativa de rendimiento no esta disponible: no existen resultados de benchmarks publicados para wandaa-kin-gpt ni una evaluacion comun con las alternativas citadas.

## Limitaciones y advertencias

- Tamano muy reducido (9,7 M de parametros) y contexto de solo 128 tokens: no puede manejar documentos largos ni conversaciones multi-turno.
- Deriva semantica: el autor advierte que la salida es fluida en gramatica y estilo pero pierde coherencia de significado.
- No responde preguntas ni mantiene dialogo; no debe presentarse como asistente conversacional.
- Corpus de entrenamiento limitado (6,6 M de tokens), lo que provoca infraentrenamiento y sesgos derivados de las fuentes (noticias, web, manuales).
- Monolingue en kinyarwanda; no soporta castellano ni otros idiomas.
- Licencia no declarada: no hay autorizacion explicita para uso comercial; debe contactarse con el autor antes de cualquier uso en produccion.
- Riesgo de alucinacion y de generar contenido facticamente incorrecto, especialmente en continuaciones largas.
- Modelo de investigacion sin benchmarks estandar ni validacion externa; su uso en produccion no esta recomendado en su estado actual.
- El formato de pesos (.pt) requiere cargar codigo Python del repositorio, lo que implica riesgos de seguridad si no se audita el fichero model.py.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/map-boy/wandaa-kin-gpt
- Tokenizador: https://huggingface.co/map-boy/wandaa-kin-tokenizer
- Corpus de entrenamiento: https://huggingface.co/map-boy/wandaa-kin-traindata
- Repositorio de pesos y cargador: incluido en el propio repositorio del modelo (v2/, v3/, v4/, model.pt, checkpoint.pt)
- Paper, blog o demo: no disponibles en la informacion proporcionada
