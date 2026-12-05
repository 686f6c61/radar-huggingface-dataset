# bamnlp/emotionhub-xlmr-base-emotion-channels-experiencer

## Resumen

EmotionHub XLM-R Base Emotion Channels Experiencer es un clasificador de emociones multi-etiqueta desarrollado por BamNLP (Universidad de Bamberg) dentro del proyecto emotionanalysis.de. Se construye mediante fine-tuning del modelo base FacebookAI/xlm-roberta-base sobre el corpus de canales emocionales en fan fiction de Kim y Klinger (2019), y predice siete emociones: anger, disgust, fear, joy, sadness, surprise y trust.

El modelo resuelve la tarea de asignar, a un texto en ingles, una o varias emociones con probabilidad independiente por etiqueta (activacion sigmoide sobre los logits), usando umbrales ajustados por clase en lugar de un corte fijo de 0,5. Es relevante para investigadores que trabajan en analisis emocional de narrativa, estudios literarios computacionales y prototipado rapido de senales afectivas en texto, ya que ofrece pesos ligeros (278 M parametros, repositorio de 0,6 GB) y una licencia permisiva CC BY 4.0.

Se trata de un modelo encoder-only de la familia XLM-RoBERTa, con contexto de entrada limitado a 512 tokens (el ejemplo de la model card trunca a 256). Su rendimiento publicado es modesto: macro-F1 de 0,323 en validacion, lo que lo situa como una herramienta de investigacion o linea base mas que como un clasificador listo para produccion de alta precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (XLM-RoBERTa base) con cabeza de clasificacion multi-etiqueta |
| Parametros totales | 278.049.031 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (maximo de XLM-RoBERTa); el ejemplo de uso trunca a 256 |
| Tipos de cuantizacion | pesos publicados en float16; no se documentan otras cuantizaciones |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |
| Etiquetas | anger, disgust, fear, joy, sadness, surprise, trust (7) |
| Umbrales por clase | anger 0,35; disgust 0,40; fear 0,10; joy 0,30; sadness 0,25; surprise 0,30; trust 0,25 |
| Metrica de validacion | macro-F1 0,323 |
| Modelo base | FacebookAI/xlm-roberta-base |
| Tamano del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

El modelo parte de XLM-RoBERTa base, un transformer encoder-only preentrenado de forma multilingue con 278 M parametros, al que se anade una cabeza lineal de clasificacion sobre la representacion del token especial de clasificacion. La salida es un vector de siete logits, uno por emocion, sobre los que se aplica una sigmoide para obtener probabilidades independientes. La prediccion final es multi-etiqueta: se activan todas las emociones cuya probabilidad supera el umbral ajustado de su clase y, si ninguna lo supera, se devuelve la mas probable.

El fine-tuning se realizo sobre el corpus de canales emocionales en fan fiction de Kim y Klinger (2019), con semilla 13, en la variante "experiencer" (la emocion atribuida al experimentador del texto). Los pesos se publican en float16. La model card no documenta el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en un encoder de clasificacion). Los umbrales por clase se describen como "tuned", es decir, ajustados sobre el conjunto de validacion.

## Capacidades

- Clasificacion de emociones multi-etiqueta en texto en ingles con siete categorias: anger, disgust, fear, joy, sadness, surprise y trust.
- Salida de probabilidades calibradas por umbral especifico de cada emocion, lo que permite ajustar la sensibilidad por clase.
- Fallback a la emocion mas probable cuando ninguna supera su umbral, garantizando siempre al menos una etiqueta.
- Procesamiento por lotes con truncamiento configurable (hasta 512 tokens).
- Compatible con la libreria transformers y con text-embeddings-inference y endpoints compatibles segun los tags del repositorio.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking: es un clasificador discriminativo, no un modelo generativo.
- Capacidad multilingue limitada al ingles, pese a partir de un backbone multilingue.

## Casos de uso

- Analisis de narrativa y fan fiction: el modelo esta entrenado especificamente sobre canales emocionales en fan fiction, por lo que es adecuado para estudiar la expresion emocional en relatos de aficionados y comparar variantes "experiencer" frente a otras perspectivas.
- Investigacion en linguistica computacional: sirve como linea base reproducible (semilla 13, licencia CC BY 4.0) para experimentos sobre deteccion de emociones en textos narrativos.
- Etiquetado asistido de corpus: preanotar grandes volumenes de texto con emociones para revision humana posterior, aprovechando el bajo coste de inferencia de un encoder de 278 M parametros.
- Moderacion de contenido sensible: detectar senales de miedo, tristeza o enfado en comentarios y ficciones para priorizar revision manual, usando los umbrales por clase para calibrar falsos positivos.
- Analisis de experiencia de usuario en reseñas: clasificar reseñas o comentarios con etiquetas emocionales multiples para segmentar feedback por tono afectivo.
- Filtrado y recomendacion de contenido narrativo: indexar historias por perfil emocional y construir sistemas de recomendacion basados en la mezcla de emociones detectadas.
- Monitorizacion de comunidades online: agregar la distribucion emocional de hilos o foros a lo largo del tiempo para detectar cambios de tono.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 (validacion) | 0,323 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no son aplicables a un clasificador de emociones. No se dispone de comparaciones numericas con modelos similares en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en float16 y alrededor de 1,1 GB en float32; el modelo completo pesa 278 M parametros.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona bien en T4, L4, RTX 3060, RTX 4090, A100 y H100 sin aprovechar su capacidad completa.
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 3050, RTX 4060 y superiores.
- Tambien puede ejecutarse en CPU con latencias aceptables para lotes pequenos, dado su tamano reducido.
- Opciones de despliegue: transformers (Python), text-embeddings-inference, endpoints compatibles, ONNX Runtime y despliegue en contenedores ligeros. No se documenta soporte explicito de vLLM, llama.cpp ni Ollama, orientados a modelos generativos.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, se espera un throughput alto en GPU moderna para lotes de decenas de textos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EmotionHub XLM-R Base Emotion Channels Experiencer | 278 M | 512 | Clasificacion multi-etiqueta de 7 emociones en ingles | CC BY 4.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | 278 M | 512 | Modelo base multilingue (sin cabeza de emociones) | MIT | Hugging Face |
| Alternativas de clasificacion de emociones | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otros clasificadores de emociones en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento limitado: macro-F1 de 0,323 en validacion, insuficiente para aplicaciones de produccion que requieran alta precision sin revision humana.
- Entrenado exclusivamente sobre fan fiction en ingles; puede generalizar mal a otros dominios (noticias, redes sociales, texto tecnico) y a otros idiomas.
- Sesgos potenciales derivados del corpus de fan fiction: sobrerrepresentacion de ciertos generos narrativos y estilos de escritura.
- Riesgo de falsos positivos y negativos por la naturaleza multi-etiqueta y los umbrales ajustados; el umbral de fear (0,10) es especialmente bajo y puede disparar detecciones espurias.
- Contexto limitado a 512 tokens; textos mas largos deben truncarse o dividirse, perdiendo informacion.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero exige citar los papers de los corpus de entrenamiento (Kim y Klinger, 2019).
- No es un modelo generativo: no puede usarse para razonamiento, codigo, agentes ni tool calling.
- No se documentan procesos de calibracion mas alla de los umbrales por clase ni evaluaciones fuera del conjunto de validacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-emotion-channels-experiencer
- Proyecto emotionanalysis.de: https://www.emotionanalysis.de/
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Paper del corpus: Kim, Klinger (2019). An Analysis of Emotion Communication Channels in Fan-Fiction: Towards Emotional Storytelling. Storytelling Workshop.
