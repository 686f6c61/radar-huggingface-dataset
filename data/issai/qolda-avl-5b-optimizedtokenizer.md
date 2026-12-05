# issai/Qolda-AVL-5B-OptimizedTokenizer

## Resumen

Qolda-AVL-5B-OptimizedTokenizer es un modelo multimodal audio-vision-lenguaje de 5.260 millones de parametros desarrollado por ISSAI (Instituto de Sistemas Inteligentes y de Inteligencia Artificial de Kazajistan) y publicado en Hugging Face. Se construye sobre el modelo de chat Qwen3.5-4B con tokenizador optimizado para kazajo (issai/Qwen3.5-4B-Kazakh-OptimizedTokenizer) y anade una rama de audio mediante un encoder Whisper-large-v3-turbo afinado para kazajo, un conector entrenado y un adaptador LoRA especifico de audio. El modelo acepta texto, imagen y audio como entrada, y produce texto como salida.

La motivacion principal es cubrir las lenguas kazaja y rusa en un unico modelo compacto con capacidades de reconocimiento de voz, traduccion de voz, comprension de sonidos cotidianos y razonamiento visual, manteniendo el rendimiento del modelo de chat subyacente sin degradacion. La innovacion clave es que el modelo de lenguaje permanece congelado y los logits de texto e imagen son identicos bit a bit a los del modelo de chat cuando no hay audio en el prompt, gracias a que el LoRA de audio solo se activa en presencia de audio.

El modelo es relevante ahora porque reduce el coste de tokens de audio a 12,5 por segundo (frente a 50 del modelo anterior) y mejora el reconocimiento de voz en ruso e ingles, la traduccion de voz y el rendimiento en texto y vision respecto a Qolda-AVL-5B, con una licencia Apache 2.0 que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: Qwen3.5-4B (lenguaje + vision) + encoder Whisper-large-v3-turbo (audio) + conector + LoRA de audio |
| Parametros totales | 5.260 millones (4.580 millones en safetensors del modelo base; 0.640 millones encoder de audio; 13 millones conector; 30,5 millones LoRA) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16) |
| Idiomas soportados | kazajo (kk), ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura combina tres componentes. En primer lugar, el modelo de lenguaje y vision es issai/Qwen3.5-4B-Kazakh-OptimizedTokenizer (4.580 millones de parametros), que se mantiene congelado durante todo el entrenamiento. Este modelo incorpora un tokenizador optimizado para kazajo y ruso, de modo que el texto kazajo requiere 1,98 veces menos tokens que con Qwen3.5 estandar (1,76 tokens por palabra frente a 3,48). En segundo lugar, el encoder de audio es un Whisper-large-v3-turbo (0.640 millones de parametros) afinado por ISSAI para kazajo, tambien congelado, que produce 50 frames por segundo de audio. En tercer lugar, un conector entrenado de 13 millones de parametros transforma la salida del encoder: aplica average-pool x4, LayerNorm, Linear, GELU y Linear, de modo que cuatro frames de Whisper se convierten en un token de audio, resultando en 12,5 tokens por segundo de audio (125 tokens para un clip de 10 segundos). Adicionalmente, el conector lee la capa 18 de Whisper a traves de su propio LayerNorm y una proyeccion que arranca en cero, ya que las capas intermedias de Whisper conservan mas informacion del hablante (una sonda lineal alcanza un 93% de precision en genero del hablante desde la capa 18, frente a un 51% desde la ultima capa).

El entrenamiento se realiza en dos etapas con el modelo de lenguaje y el encoder de audio congelados. En la etapa 1 se entrena solo el conector con una pasada sobre 2,22 millones de ejemplos, learning rate 1e-4 con schedule cosine, y el 50% de las respuestas incluyen etiquetas think. En la etapa 2 se entrenan el conector, la entrada de la capa 18 y un adaptador LoRA (r=16, alpha=32, 30,5 millones de parametros) sobre las proyecciones de atencion, atencion lineal y MLP de las 32 capas del modelo de lenguaje, con 425.000 ejemplos y learning rates de 5e-5 (conector) y 1e-4 (LoRA). El LoRA se activa solo cuando el prompt contiene audio; con el desactivado, los logits de texto e imagen son identicos bit a bit al modelo de chat (diferencia maxima 0,0 en kazajo, ruso, ingles e imagenes). Los datos de entrenamiento incluyen reconocimiento de voz en ingles (652.000 ejemplos, 29%), ruso (558.000, 25%) y kazajo (132.000, 12%), identificacion de idioma en 17 lenguas (244.000, 11%), traduccion de voz ingles a kazajo (134.000, 6%), instrucciones habladas autodestiladas (134.000, 6%), sonidos cotidianos y musica (63.000 x2 y 44.000; 6% y 2%), y genero, emocion y sonidos de animales (30.000 x3, 4%). El 1% de las filas se reservo para test y se eliminaron los clips de entrenamiento que aparecen en el conjunto de test SAKURA.

## Capacidades

- Generacion de texto y razonamiento con modo thinking (etiquetas think) en kazajo, ruso e ingles.
- Comprension de imagenes y razonamiento visual, heredada del modelo Qwen3.5-4B subyacente.
- Reconocimiento automatico de voz (ASR) en kazajo, ruso e ingles.
- Traduccion de voz, incluyendo traduccion de ingles a kazajo.
- Identificacion de idioma hablado en 17 lenguas.
- Comprension de sonidos cotidianos y musica.
- Deteccion de genero del hablante, emocion y sonidos de animales.
- Respuesta a instrucciones habladas (spoken question answering) con respuestas generadas por el modelo de chat a partir de la transcripcion.
- Entrada de audio de un solo clip por prompt, con duracion de 0,3 a 30 segundos y cualquier frecuencia de muestreo (se remuestrea a 16 kHz).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada (el modo thinking sugiere razonamiento, pero no se detalla soporte de agentes).

## Casos de uso

- Transcripcion de reuniones y actas en kazajo y ruso: el modelo acepta clips de hasta 30 segundos y transcribe con el encoder Whisper afinado para kazajo, adecuado para entornos corporativos y administrativos en Kazajistan.
- Traduccion de voz ingles-kazajo en atencion al ciudadano: permite a hablantes de ingles comunicarse con servicios publicos kazajos mediante traduccion de voz a texto, con soporte de las tres lenguas del modelo.
- Asistencia accesible para personas con discapacidad visual: el modelo combina vision y audio para describir imagenes y responder preguntas habladas, con el modo thinking para razonamiento mas elaborado.
- Analisis de llamadas de centro de contacto: identificacion de idioma, genero del hablante y emocion en grabaciones cortas, util para enrutamiento y control de calidad en ruso y kazajo.
- Moderacion de contenido multimedia: deteccion de sonidos de animales, musica y sonidos cotidianos en clips cortos para clasificacion automatica de audio en plataformas.
- Asistente educativo multimodal: el estudiante puede enviar una imagen de un problema y una pregunta hablada; el modelo responde en kazajo o ruso con razonamiento paso a paso.
- Procesamiento de audio en dispositivos con recursos limitados: al ser un modelo de 5.260 millones de parametros y 12,5 tokens de audio por segundo, reduce el coste computacional frente a alternativas con 50 tokens por segundo, lo que facilita su despliegue en GPUs de gama media.

## Benchmarks y rendimiento

Los datos disponibles en la model card comparan tres modelos en medias agregadas. No se detallan resultados individuales por benchmark en la informacion proporcionada.

| Metrica | Qwen3.5-4B | Qolda-AVL-5B | Qolda-AVL-5B-OptimizedTokenizer |
|---|---|---|---|
| Tokens por palabra, kazajo | 3,48 | no disponible | 1,76 |
| Tokens por palabra, ruso | 1,89 | no disponible | 1,72 |
| Tokens por palabra, ingles | 1,25 | no disponible | 1,25 |
| Tokens de audio por segundo | no aplica | 50 | 12,5 |
| Media de texto en kazajo (7 benchmarks) | 76,44 | 70,88 | 78,33 |
| Media de vision (9 benchmarks) | 74,2 | 68,2 | 74,2 |
| Question answering de audio (SAKURA, SpokenMQA) | no aplica | referencia | 2,7 puntos por debajo de Qolda-AVL-5B |

No se han publicado resultados individuales de benchmarks como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 10,5 GB solo para pesos (5.260 millones de parametros x 2 bytes), mas overhead de activaciones y cache KV; se recomienda un minimo de 16 GB de VRAM.
- GPU recomendadas: A100 (40 GB o 80 GB), H100, L40S o RTX 4090 (24 GB) para inferencia en bfloat16 sin cuantizar.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y potencialmente en RTX 3090 (24 GB) en bfloat16; en GPUs de 16 GB requeriria cuantizacion, aunque los tipos de cuantizacion no estan disponibles en la informacion proporcionada.
- Opciones de despliegue: no se especifican en la model card; al estar basado en Qwen3.5 y usar safetensors, es compatible con frameworks estandar de Hugging Face Transformers, y previsiblemente con vLLM y TGI, aunque no se confirma en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qolda-AVL-5B-OptimizedTokenizer | 5.260 M | no disponible | Si (12,5 tok/s) | kk, ru, en | Apache 2.0 | Hugging Face |
| Qolda-AVL-5B | no disponible | no disponible | Si (50 tok/s) | kk, ru, en | no disponible | Hugging Face |
| Qwen3.5-4B | 4.000 M (aproximado) | no disponible | No | multiidioma (incluye en, ru) | no disponible | Hugging Face |

El modelo optimizado supera a Qolda-AVL-5B en texto kazajo (78,33 frente a 70,88) e iguala a Qwen3.5-4B en vision (74,2), con mejor reconocimiento de voz en ruso e ingles y mejor traduccion de voz, aunque queda 2,7 puntos por debajo en question answering de audio. La comparativa con modelos de audio-vision-lenguaje de otros fabricantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo queda 2,7 puntos por debajo de Qolda-AVL-5B en question answering de audio (SAKURA, SpokenMQA), por lo que no es la mejor opcion para tareas puramente de comprension auditiva compleja.
- Solo admite un clip de audio por prompt, con duracion maxima de 30 segundos; no soporta audio largo ni multiples clips en una misma consulta.
- La longitud de contexto no se detalla en la informacion proporcionada, lo que impide planificar despliegues con documentos o conversaciones largas.
- Los idiomas soportados se limitan a kazajo, ruso e ingles; el rendimiento en otras lenguas no esta garantizado.
- Riesgo de alucinacion en respuestas generadas, especialmente en el modo thinking y en tareas de razonamiento visual o spoken QA; no se han publicado tasas de alucinacion.
- Sesgos conocidos: no se documentan en la informacion proporcionada; el modelo puede heredar sesgos de los datos de entrenamiento de Qwen3.5 y de los corpus de audio de ISSAI.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las licencias de los modelos base (Qwen3.5-4B y Whisper-large-v3-turbo) antes de un despliegue en produccion.
- El adaptador LoRA de audio debe activarse solo con prompts que contengan audio; un uso incorrecto puede degradar las respuestas de texto e imagen.
- No se especifican tipos de cuantizacion ni opciones de despliegue oficiales, lo que limita la planificacion de inferencia en hardware restringido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/issai/Qolda-AVL-5B-OptimizedTokenizer
- Modelo base de lenguaje y vision: https://huggingface.co/issai/Qwen3.5-4B-Kazakh-OptimizedTokenizer
- Modelo predecesor: https://huggingface.co/issai/Qolda-AVL-5B
- Modelo Qwen3-VL-4B-Thinking: https://huggingface.co/Qwen/Qwen3-VL-4B-Thinking
- Modelo Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Encoder Whisper-large-v3-turbo: https://huggingface.co/openai/whisper-large-v3-turbo
- Sitio de ISSAI: https://www.issai.org/
- No se han encontrado en la busqueda web papers, blogs, repositorios o demos adicionales especificos de este modelo.
