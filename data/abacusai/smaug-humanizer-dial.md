# abacusai/Smaug-Humanizer-Dial

## Resumen

Smaug-Humanizer-Dial es un modelo derivado de Qwen/Qwen3.5-9B desarrollado por Abacus.AI cuyo objetivo es reescribir texto generado por IA para que se lea como escrito por una persona, preservando los hechos. A diferencia de un fine-tune convencional, no se distribuye una copia completa de los pesos: el autor aplica una técnica propia denominada DIAL (Dynamic Inference-time Activation Levels), un conjunto de 393.216 números (uno por unidad de las capas feed-forward) que modula la intensidad de activación de cada unidad durante la inferencia, dejando los pesos del modelo intactos.

La innovación principal es que la intensidad del efecto se elige por petición: el valor 0 equivale al Qwen3.5-9B sin modificar, 1.5 es el valor por defecto y 1.75 el que mejor puntuó en la evaluación del autor. Esto permite que un mismo servidor atienda peticiones con distintas intensidades (y peticiones sin DIAL) en el mismo lote. El fichero del DIAL ocupa 1,5 MB y se entrenó en unos 5 minutos sobre una A100 con solo 449 ejemplos de reescritura.

El modelo es relevante porque aborda el problema de la detección de texto generado por IA con un coste de entrenamiento y distribución muy inferior al de un fine-tune: según la evaluación del autor, supera a un LoRA entrenado con los mismos datos y se aproxima a fine-tunes de humanización publicados de 12B con un modelo base más pequeño. Está publicado con licencia Apache 2.0 y soporta únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base: Qwen3.5-9B); modulación DIAL sobre las capas feed-forward en tiempo de inferencia |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; el autor no documenta cuantizaciones) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); el DIAL se distribuye como fichero de 1,5 MB; compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-9B, un transformer de 9.653 millones de parámetros. Sobre él se aplica DIAL: un vector de 393.216 números, uno por unidad de las capas feed-forward, que fija cuánto se propaga la activación de cada unidad. La modulación se aplica en tiempo de inferencia, de modo que los pesos del modelo permanecen congelados y la intensidad puede variar entre peticiones. El repositorio incluye además una versión fusionada (dial plegado en los pesos a intensidad 1.5) que se carga como cualquier modelo con `AutoModelForImageTextToText` y se sirve con vLLM estándar.

El entrenamiento del DIAL se realizó con el modelo congelado y solo 449 ejemplos de reescritura, seleccionados a partir de las salidas del propio Smaug-Humanizer (fine-tune de 12B del mismo autor), en unos 5 minutos sobre una A100. No se documenta en la información disponible el volumen de tokens de preentrenamiento del modelo base, la composición de su dataset ni si hubo RLHF o DPO en Qwen3.5-9B. La comparación del autor con un LoRA de rango 16 sobre todas las capas lineales (43 millones de parámetros entrenados con los mismos 449 ejemplos) muestra que el DIAL obtiene mejores resultados con unas 100 veces menos parámetros entrenados.

## Capacidades

- Reescritura de texto generado por IA para reducir su detectabilidad, preservando el contenido factual según la evaluación del autor.
- Control de intensidad por petición mediante el parámetro de fuerza del DIAL (0 = modelo base, 1.5 = valor por defecto, 1.75–2 = más humano con más errores).
- Servicio mixto en un mismo lote: peticiones con DIAL a distintas intensidades y peticiones sin DIAL.
- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Capacidad multimodal heredada del modelo base: la etiqueta `image-text-to-text` y la clase `AutoModelForImageTextToText` indican soporte de entrada imagen-texto.
- Compatibilidad con endpoints y con vLLM.
- Modo thinking desactivable (el autor indica enviar el prompt con thinking off).
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Humanización de borradores en flujos editoriales: un CMS puede enviar el texto generado por un LLM a Smaug-Humanizer-Dial con fuerza 1.5 antes de la revisión humana, reduciendo la detectabilidad sin reescribir manualmente cada párrafo.
- Ajuste de tono por canal: el mismo servidor atiende correos formales y respuestas de foro con intensidades distintas (1.5 frente a 1.75) en el mismo lote, lo que simplifica el despliegue en aplicaciones con varios estilos.
- Generación de contenido de marketing asistida: reescritura de textos promocionales para que no suenen a plantilla, manteniendo cifras, nombres y afirmaciones del original, con revisión posterior de las erratas factuales (el autor reporta un 30% de textos con algún desliz a fuerza 1.75).
- Preprocesado en pipelines de publicación: integración con vLLM para procesar lotes de artículos, descripciones de producto o notas de prensa antes de su publicación, aprovechando que el DIAL añade solo 1,5 MB al modelo base.
- Prototipado e investigación sobre control de activaciones: el DIAL sirve como caso de estudio reproducible de modulación de activaciones en inferencia con modelo congelado, útil para experimentar con intensidades y medir el compromiso entre naturalidad y fidelidad.
- Atención al cliente con respuestas menos mecánicas: reescritura de respuestas generadas por un LLM en un chatbot para que suenen más naturales, manteniendo la información de la respuesta original; requiere validación de que no se alteren datos sensibles.
- Evaluación de detectores de IA: uso del modelo a distintas intensidades para generar corpus de prueba y calibrar detectores comerciales o académicos.

## Benchmarks y rendimiento

Evaluación del autor sobre 100 textos escritos por IA en cinco géneros (correo, enciclopedia, ensayo, foro, noticias), de 150 a 400 palabras, reescritos por cada sistema con la misma instrucción. La detección la realizó Pangram (detector comercial) en noviembre de 2026; un juez LLM evaluó la fidelidad semántica y listó errores factuales.

| Sistema | Juzgado humano por Pangram | Humano y fiel | Textos con error factual |
|---|---:|---:|---:|
| Entrada escrita por IA (sin reescritura) | 0% | — | — |
| GPT-5.6 Sol, con prompt | 0% | 0% | 0% |
| Claude Opus 5.5, con prompt | 0% | 0% | 6% |
| Gemini 4 Argon, con prompt | 0% | 0% | 6% |
| Qwen3.5-9B, sin DIAL | 0% | 0% | 0% |
| jialinyyzz/humanizer (12B) | 20% | 12% | 16% |
| Smaug-Humanizer (fine-tune 12B) | 33% | 16% | 36% |
| Smaug-Humanizer-Dial, fuerza 1.75 | 28% | 14% | 30% |
| Original escrito por humano | 100% | — | — |

Comparación con fine-tuning (resultados Pangram de la tabla anterior):

| | Smaug-Humanizer-Dial | LoRA, mismo modelo y datos | Smaug-Humanizer | jialinyyzz/humanizer |
|---|---|---|---|---|
| Qué se entrena | 393.216 números; modelo congelado | 43 millones (LoRA r=16 en todas las capas lineales) | LoRA (r=64) sobre Gemma-4-12B, fusionado | Modelo 12B: SFT, DPO y RL |
| Datos de entrenamiento | 449 reescrituras | los mismos 449 | 3.676 pares, luego 200 pasos RL | 28.598 pares, 3.918 pares de preferencia, 500 pasos RL |
| Tiempo de entrenamiento | unos 5 minutos en una A100 | unos 8 minutos en una A100 | no publicado | no publicado |
| Descarga | 1,5 MB sobre Qwen3.5-9B | 87 MB sobre Qwen3.5-9B | 24 GB | 24 GB |
| Intensidad por petición | sí | solo con código propio | no | no |
| Juzgado humano por Pangram | 28% | 19% | 33% | 20% |
| Humano y fiel | 14% | 9% | 16% | 12% |

El autor advierte que, con 100 a 200 textos por fila, las diferencias de 3 a 5 puntos están dentro del ruido de muestreo.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: el modelo tiene 9.653 millones de parámetros, lo que supone aproximadamente 19,3 GB de pesos (tamaño del repo), más memoria para caché KV y activaciones; se necesita una GPU con al menos 24 GB para servirlo sin cuantizar.
- GPU recomendadas: A100 (el autor usó una A100 para entrenar el DIAL en unos 5 minutos) y H100 para mayor throughput; una RTX 4090 de 24 GB es el límite práctico para bfloat16 sin cuantización adicional.
- Cabe en GPU de consumo con 24 GB (RTX 4090, RTX 3090) en bfloat16 ajustado, o con cuantización adicional (no documentada por el autor).
- Opciones de despliegue: transformers (`AutoModelForImageTextToText` con `dtype='bfloat16'`), vLLM (`vllm serve abacusai/Smaug-Humanizer-Dial`) y endpoints compatibles. No se documentan opciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Detección humana (Pangram) | Humano y fiel | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Smaug-Humanizer-Dial | 9,65B | no disponible | 28% | 14% | apache-2.0 | Hugging Face; 1,5 MB de DIAL + base |
| Smaug-Humanizer | 12B (Gemma-4-12B) | no disponible | 33% | 16% | no disponible en la información | Hugging Face; 24 GB |
| jialinyyzz/humanizer | 12B | no disponible | 20% | 12% | no disponible en la información | Hugging Face; 24 GB |
| Qwen3.5-9B (base) | 9,65B | no disponible | 0% | 0% | no disponible en la información | Hugging Face |

## Limitaciones y advertencias

- Solo soporta inglés según la model card; no se documenta cobertura multilingüe.
- El autor reporta que a fuerza 1.75 el 30% de los textos contiene algún error factual (detalles inventados o cambiados, afirmaciones invertidas, citas alteradas, peticiones omitidas); a fuerza 1.5 el riesgo es menor pero no nulo.
- La evaluación se basa en un único detector comercial (Pangram) y en un juez LLM, con 100 a 200 textos por fila; las diferencias de 3 a 5 puntos están dentro del ruido de muestreo.
- No se documentan sesgos conocidos del modelo base ni del DIAL en la información disponible.
- No se documentan la longitud de contexto, los tipos de cuantización ni los requisitos de memoria del modelo base en la información proporcionada.
- El uso comercial está permitido por la licencia Apache 2.0, pero debe verificarse la licencia del modelo base Qwen3.5-9B, no detallada en la información disponible.
- La versión fusionada solo aplica la intensidad 1.5; para otras intensidades se requiere el código del DIAL.
- El prompt debe enviarse con thinking desactivado según las instrucciones del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abacusai/Smaug-Humanizer-Dial
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Fine-tune previo del mismo autor: https://huggingface.co/abacusai/Smaug-Humanizer
- Humanizer comparable: https://huggingface.co/jialinyyzz/humanizer
- Detector usado en la evaluación: https://www.pangram.com
