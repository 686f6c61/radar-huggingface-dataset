# farefaine/qal-xlarge

## Resumen

Qal xlarge es un modelo de lenguaje de tipo GPT entrenado desde cero para tigriña (ti), una lengua semítica meridional hablada principalmente en Eritrea y Etiopía. Lo desarrolla farefaine como parte de la serie *Building Qal*, una iniciativa centrada en modelos pequeños para lenguas de bajos recursos. Esta variante xlarge es la mayor de las cinco tallas entrenadas con el mismo corpus, tokenizador y receta, lo que permite comparaciones controladas entre escalas dentro de la familia.

El modelo cuenta con 69,4 millones de parámetros, 8 capas, 12 cabezas de atención y una dimensión de embedding de 768, con un vocabulario BPE de 8.192 tokens. Su ventana de contexto es de solo 128 tokens y los embeddings posicionales son absolutos aprendidos, una configuración propia de modelos pequeños orientados a modelado de lenguaje más que a conversación.

Su relevancia radica en cubrir una lengua con escasísima representación en el ecosistema de IA abierta: el corpus de entrenamiento ronda los 79 millones de tokens por época, extraídos de fuentes públicas de noticias y corpus lingüísticos. No está ajustado para seguir instrucciones ni para uso conversacional; su propósito es servir de base lingüística y de referencia experimental para la investigación en lenguas de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT |
| Parametros totales | 69.498.368 (69,4 M) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors y pytorch; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | tigriña (ti) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors y pytorch (librería pytorch) |

## Arquitectura y entrenamiento

Qal xlarge es un transformer decoder-only con 8 capas, 12 cabezas de atención, dimensión de modelo de 768 y embeddings posicionales absolutos aprendidos. Usa un tokenizador BPE con vocabulario de 8.192 tokens, adecuado para una lengua con morfología rica y alfabeto etíope. El entrenamiento se realizó sobre una versión limpiada del dataset `farefaine/tigrinya-pretraining`, de aproximadamente 79 millones de tokens por época, durante 120 épocas (385.116 pasos) con lotes de 192 secuencias de 128 tokens.

La receta emplea AdamW (betas 0,9 y 0,99), weight decay 0,1, dropout 0,1, precisión mixta BF16 y una única GPU. El schedule es warmup-stable-decay con pico de learning rate 0,0015: la tasa se mantiene hasta aproximadamente la época 96 y luego decae hasta el final. Las primeras 20 épocas provienen de una ejecución previa de 30 épocas (revisión `epoch-20`) desde la que se reanudó el entrenamiento largo. Según la model card, la mayor parte de la mejora se produce en la fase de decaimiento: la pérdida de validación pasa de unos 3,20 al inicio del decay a 2,79 al final.

## Capacidades

- Generación de texto en tigriña: modelado de lenguaje autoregresivo con decodificación por muestreo (temperatura, top-k/top-p mediante softmax).
- Continuación y finalización de texto: adecuado para completar fragmentos, frases o párrafos breves en tigriña.
- Modelado lingüístico de base: útil para calcular perplejidad, evaluar tokenizadores y estudiar dinámicas de entrenamiento en lenguas de bajos recursos.
- Capacidades multilingües: limitadas al tigriña; no se documenta transferencia a otras lenguas.
- Tool calling / function calling: no soportado.
- Razonamiento multi-paso y agentes: no soportado; el modelo no está ajustado para seguir instrucciones.
- Modo thinking, visión o audio: no disponible.
- Contexto: limitado a 128 tokens, sin mecanismos de extensión documentados.

## Casos de uso

- Investigación en lenguas de bajos recursos: sirve como punto de referencia reproducible (cinco tallas, misma receta) para estudiar el efecto de la escala en tigriña y comparar curvas de pérdida y perplejidad.
- Evaluación de tokenizadores: permite medir la eficiencia de un vocabulario BPE de 8.192 tokens sobre texto tigriña real mediante perplejidad por token.
- Generación de texto asistida para hablantes: completar titulares, frases o párrafos cortos en tigriña como apoyo a la redacción, siempre con revisión humana.
- Filtrado y aumento de corpus: usar la perplejidad del modelo para detectar texto anómalo o de baja calidad y para generar variantes sintéticas de frases cortas.
- Educación lingüística: ejemplos de continuación de texto y análisis de patrones morfológicos en tigriña en entornos docentes.
- Base para fine-tuning ligero: al ser un modelo de 69 M de parámetros, puede ajustarse en una sola GPU consumer para tareas concretas de clasificación o generación restringida, siempre que la tarea encaje en ventanas de 128 tokens.
- Prototipado de infraestructura: su tamaño reducido permite probar pipelines de inferencia (tokenizador, carga de safetensors, decodificación) antes de escalar a modelos mayores.

## Benchmarks y rendimiento

La model card solo publica métricas de pérdida y perplejidad sobre los splits de validación y test, sin benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

| Split | Loss | Perplejidad |
|---|---|---|
| Validación | 2,786 | 16,2 |
| Test | 2,805 | 16,5 |

Resultados por revisión:

| Revision | Descripcion | Loss de validacion |
|---|---|---|
| `main` | Modelo final tras 120 epocas | 2,786 |
| `pre-decay` | Epoca 90 de la ejecucion de 120, antes del decaimiento | ~3,21 |
| `30ep-final` | Modelo final de la ejecucion de 30 epocas | 2,935 |
| `epoch-20` | Epoca 20 de la ejecucion de 30; punto de reanudacion | ~3,32 |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 69,4 M de parámetros en BF16, los pesos ocupan aproximadamente 0,14 GB; en FP32, unos 0,28 GB. La inferencia completa cabe holgadamente en cualquier GPU consumer con más de 1 GB de VRAM, incluidas GTX 1050, RTX 2060, RTX 3060, RTX 4090, así como en CPU.
- GPU recomendadas: no hay requisitos específicos; cualquier GPU con soporte CUDA o incluso CPU es suficiente. Para entrenamiento o fine-tuning se usó una única GPU (modelo no especificado).
- Despliegue: la carga oficial requiere la clase `GPT` del repositorio `github.com/farefaine/qal` con PyTorch y el tokenizador de Hugging Face. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; al no haber pesos GGUF publicados, su uso en esos entornos requeriría conversión manual.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño y la ventana de 128 tokens, se espera una latencia muy baja en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables publicados para modelos de tigriña de tamaño similar en la información proporcionada. La comparación más directa es interna, entre las cinco tallas de la familia Qal, que comparten datos, tokenizador y receta.

| Modelo | Parametros | Contexto | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| Qal xlarge | 69,4 M | 128 | ti | CC BY-SA 4.0 | Esta ficha; loss de validación 2,786 |
| Qal (otras tallas de la familia) | no disponible | 128 | ti | CC BY-SA 4.0 | Misma receta y datos; cifras no incluidas en la información |
| Alternativas de tigriña de tamaño similar | no disponible | no disponible | ti | no disponible | No se han identificado en la información proporcionada |

## Limitaciones y advertencias

- No está ajustado para seguir instrucciones: no debe usarse como asistente conversacional ni para tareas de instrucción sin fine-tuning previo.
- Fiabilidad factual baja: la model card advierte explícitamente que produce tigriña fluida pero no es fiable para hechos; riesgo alto de alucinación.
- Contexto muy corto: 128 tokens limitan tareas de resumen, diálogo multi-turno o razonamiento sobre documentos largos.
- Sesgos heredados: entrenado sobre todo con texto periodístico, hereda los sesgos de esas fuentes.
- Cobertura lingüística: solo tigriña; no se documenta calidad en otras lenguas ni en variantes dialectales.
- Licencia CC BY-SA 4.0: permite uso comercial con atribución y obliga a compartir obras derivadas bajo la misma licencia; conviene revisar implicaciones antes de integrarlo en productos propietarios.
- Madurez y adopción: 90 descargas y 0 likes en el momento de la consulta; ecosistema de herramientas limitado al repositorio del autor.
- Tokenizador y clase de modelo personalizados: la integración con `transformers` no está documentada; requiere instalar el paquete desde GitHub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/farefaine/qal-xlarge
- Dataset de preentrenamiento: https://huggingface.co/datasets/farefaine/tigrinya-pretraining
- Repositorio de código: https://github.com/farefaine/qal
- Serie *Building Qal*: https://farefaine.substack.com
- TLMD (Gaim, Yang & Park, 2021): https://zenodo.org/records/5139094
- Tigrinya NLP Corpus (SeReT Foundation): https://github.com/TigrinyaNLP/corpus
- TiQuAD (Gaim, Yang, Park & Park, 2023): https://github.com/fgaim/TiQuAD
