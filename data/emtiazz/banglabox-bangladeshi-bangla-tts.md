# EMTIAZZ/banglabox-bangladeshi-bangla-tts

## Resumen

BanglaBox es un adaptador LoRA para síntesis de voz (text-to-speech) en bangla de Bangladesh con capacidad de clonación de voz zero-shot. Lo desarrolla el usuario EMTIAZZ y se construye sobre el modelo T3 de Resemble AI Chatterbox, un modelo de generación de tokens de audio. El adaptador se entrena con PEFT sobre los pesos base en inglés, extiende el tokenizador con 2.530 tokens bangla y repara dos grafemas que estaban infraentrenados en el modelo original.

El modelo resuelve un problema concreto: la mayoría de sistemas TTS de calidad están optimizados para inglés y otros idiomas mayoritarios, dejando el bangla de Bangladesh con cobertura pobre en fonética, números, direcciones y vocabulario fuera de dominio. BanglaBox aborda esto con un corpus fonéticamente equilibrado de 300.782 clips (47,8 GB) y un ajuste eficiente de parámetros que no requiere reentrenar el modelo completo.

Es relevante ahora porque demuestra que la adaptación data-efficient de un modelo fundacional TTS a un idioma de bajos recursos es viable con LoRA, manteniendo clonación de voz zero-shot y publicando artefactos reproducibles: corpus, conjunto de evaluación, scripts de puntuación y checkpoints intermedios. El repositorio pesa 3,5 GB e incluye el adaptador, el tokenizador, los pesos base de Chatterbox y el código de entrenamiento e inferencia bajo licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Chatterbox T3 (generación de tokens de audio) + S3Gen + voice encoder, con adaptador LoRA sobre T3 |
| Parámetros totales | no disponible (adaptador LoRA: r=96, alpha=192, dropout=0.05) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | bn (bangla de Bangladesh) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador y pesos base), PEFT |
| Tokenizador | 2.530 tokens (extendido desde el original en inglés) |
| Checkpoint | checkpoint-14385-fixedALL (paso final, 3 épocas) |
| Tamaño del repositorio | 3,5 GB |
| Librería | peft |

## Arquitectura y entrenamiento

BanglaBox no es un transformer de texto sino un sistema TTS que combina el modelo T3 de Chatterbox (que convierte texto en tokens de audio), el decodificador S3Gen y un voice encoder para la clonación de voz. Sobre el T3 base en inglés se aplica un adaptador LoRA con r=96, alpha=192 y dropout=0,05, entrenado con Hugging Face Trainer. El tokenizador se extiende con 2.530 tokens bangla mediante `add_bangla_tokens.py`, y el vocabulario se redimensiona con inicialización por media (`src/model.py`). Además, se repara un par de grafemas infraentrenados con `fix_bangla_graphemes.py`, ya aplicado al adaptador final.

El entrenamiento usa un corpus propio de 300.782 clips (47,8 GB en parquet con columnas `id`, `audio`, `text`), descrito como fonéticamente equilibrado. El adaptador final corresponde al paso 14.385 de 14.385, tras 3 épocas de un run de clonación de voz. Los checkpoints intermedios cada 500 pasos están publicados en el repositorio de checkpoints de entrenamiento. El modelo soporta clonación de voz zero-shot: con un clip de referencia (`voices/reference_merged.wav` por defecto) genera voz en el timbre del hablante de referencia. La inferencia usa ajustes de generación bloqueados en `infer.py` para reproducibilidad.

## Capacidades

- Síntesis de voz en bangla de Bangladesh a partir de texto.
- Clonación de voz zero-shot: replica el timbre de un clip de referencia sin entrenamiento adicional por hablante.
- Normalización de texto específica para TTS (`bn_norm.py`, función `for_tts()`) y para puntuación CER (`for_cer()`).
- Manejo de texto code-mixed con inglés, direcciones, numerales, nombres propios y clústeres consonánticos complejos (*juktakkhor*).
- Reparación de grafemas bangla concretos que el modelo base no cubría bien.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta razonamiento multi-paso ni agentes.
- Capacidades multilingües limitadas al bangla; el inglés aparece solo como code-mixing dentro del texto bangla.
- No dispone de modo thinking, visión ni audio de entrada más allá del clip de referencia para clonación.

## Casos de uso

- Audiolibros y narración en bangla: el modelo genera voz natural a partir de texto largo con clonación de un narrador de referencia, adecuado por su CER del 2,4% en el conjunto de estrés y 0,5% en texto en dominio.
- Atención al cliente automatizada en bangla: permite convertir respuestas de texto en voz con un timbre corporativo fijo usando un clip de referencia, con buen rendimiento en numerales (1,0% CER) y direcciones (5,2% CER).
- Accesibilidad para personas con discapacidad visual: lectura en voz alta de contenido web o documentos en bangla, con normalización integrada de números y texto code-mixed.
- Doblaje y localización de contenido: clonación de la voz de un actor o presentador para generar versiones en bangla de guiones, manteniendo el timbre original.
- Asistentes de voz embebidos: integración en aplicaciones móviles o de escritorio que necesiten TTS bangla de calidad sin depender de servicios en la nube, dado que el adaptador es pequeño y se distribuye con pesos base.
- Generación de material educativo: síntesis de lecciones y ejercicios en bangla con voces consistentes, apoyándose en el manejo de vocabulario fuera de dominio y términos técnicos.
- Investigación en TTS de bajos recursos: el repositorio incluye corpus, conjunto de evaluación con clips y puntuaciones, y scripts para recomputar CER y SECS, lo que facilita la reproducción y comparación de resultados.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card. CER medido con un modelo ASR (por lo que incluye errores del propio ASR) y SECS como similitud de hablante. Cada frase se sintetizó 3 veces.

| Conjunto de prueba | Cobertura | Clips | CER medio | Clips sin errores | SECS |
|---|---|---|---|---|---|
| Stress set | direcciones, inglés code-mixed, *juktakkhor* complejos, numerales, OOV, nombres propios, errores ortográficos, en dominio | 120 | 2,4% | 55% | 0,714 |
| Register | bangla escrito por LLM vs bangla natural | 360 | 4,2% | 40% | 0,738 |
| Benchmarks externos | interno, entidades nombradas, enunciados cortos y frases estímulo | 687 | 8,8% | 34% | 0,651 |

Detalles del stress set: 0,5% CER en texto en dominio, 0,7% en clústeres *juktakkhor* complejos y 1,0% en numerales. Los casos más difíciles son enunciados muy cortos (19,3% CER) y direcciones (5,2% CER). No se han publicado comparaciones directas con otros modelos TTS bangla en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el autor recomienda una GPU CUDA. El repositorio completo pesa 3,5 GB, por lo que los pesos base más el adaptador caben en GPUs consumer con suficiente memoria.
- GPU recomendadas: no disponibles de forma explícita. Por el tamaño del modelo base Chatterbox, es razonable esperar que funcione en RTX 3090, RTX 4090 y GPUs de datacenter como A100 o H100, pero el autor no publica requisitos concretos.
- Cabe en GPU consumer: probablemente sí en GPUs con 8-16 GB de VRAM, aunque no está confirmado en la información disponible.
- Opciones de despliegue: inferencia vía `inference/infer.py` (clase `BanglaTTS` y CLI) con PyTorch y CUDA; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Idioma | Clonación zero-shot | Licencia | Contexto / tokens | Disponibilidad |
|---|---|---|---|---|---|---|
| BanglaBox | Chatterbox T3 + LoRA | bn | Sí | MIT | tokenizador 2.530 tokens | Hugging Face, pesos y código |
| Chatterbox (Resemble AI) | propio | en (principalmente) | Sí | MIT (según el proyecto base) | no disponible | GitHub y Hugging Face |
| Otros TTS bangla | no disponible | bn | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con alternativas TTS bangla en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- El CER se mide con un modelo ASR, por lo que incorpora los errores del propio ASR y puede sobreestimar el error real del TTS.
- Rendimiento débil en enunciados muy cortos (19,3% CER) y en direcciones (5,2% CER).
- Solo soporta bangla de Bangladesh; no está pensado para otros dialectos bengalíes ni para otros idiomas.
- Riesgo de alucinación acústica y de pronunciación incorrecta en vocabulario fuera de dominio, nombres propios poco frecuentes y texto code-mixed.
- La clonación de voz zero-shot plantea riesgos de suplantación y uso indebido; conviene aplicar controles de consentimiento y marcas de agua en producción.
- La licencia MIT permite uso comercial, pero el modelo base Chatterbox y los clips de referencia pueden tener condiciones propias que deben verificarse.
- No es un modelo de lenguaje: no soporta tool calling, agentes ni razonamiento; su única función es TTS.
- Los requisitos de hardware y latencia no están documentados, lo que dificulta planificar despliegues en producción.
- El paper está en revisión (ACL Rolling Review) y los resultados pueden cambiar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EMTIAZZ/banglabox-bangladeshi-bangla-tts
- Paper (arXiv 2610.09211): https://arxiv.org/abs/2610.09211
- Hub de TTS bangla: https://huggingface.co/spaces/EMTIAZZ/bangladeshi-bangla-tts-hub
- Corpus de entrenamiento: https://huggingface.co/datasets/EMTIAZZ/banglabox-bangladeshi-bangla-corpus
- Conjunto de evaluación: https://huggingface.co/datasets/EMTIAZZ/banglabox-bangladeshi-bangla-eval
- Checkpoints de entrenamiento: https://huggingface.co/EMTIAZZ/bangladeshi-bangla-tts-training-checkpoints
- Demo en navegador: https://huggingface.co/spaces/EMTIAZZ/bangladeshi-bangla-tts-demo-chatterbox
- Repositorio base Chatterbox: https://github.com/resemble-ai/chatterbox
- Colección BanglaBox: https://huggingface.co/collections/EMTIAZZ/banglabox-bangladeshi-bangla-tts-6b0d97172f6a1d4f6c086f81
- Colección de modelos: https://huggingface.co/collections/EMTIAZZ/bangladeshi-bangla-tts-models-6b0d97175c1b5c9c938d15aa
- Colección de datasets: https://huggingface.co/collections/EMTIAZZ/bangladeshi-bangla-tts-datasets-6b0d9718e2c810a7026a8450
- Colección de demos: https://huggingface.co/collections/EMTIAZZ/bangladeshi-bangla-tts-demos-6b0d9718c36da65b88947689
- Todos los repos del autor: https://huggingface.co/EMTIAZZ
