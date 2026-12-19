# Magma-Studios/VERO-Voice

## Resumen

VERO-Voice es un modelo de texto a voz (TTS) conversacional en español e inglés desarrollado por Magma Studios (Angelo Fontela). Se trata de un ajuste fino mediante LoRA del modelo base ResembleAI/chatterbox, un T3 multilingüe de aproximadamente 0,5B de parámetros que cubre 23 idiomas. VERO-Voice concreta el entrenamiento en dos idiomas (español e inglés) y en dos voces propias listas para usar, con el objetivo de conseguir una prosodia más humana: pausas, respiraciones y frases que no suenen robóticas.

El modelo no se plantea como un sistema de clonación de voz para suplantar personas, sino como un motor TTS con voces de referencia incluidas (una en español, una en inglés) entrenadas sobre datos reales de VoxPopuli (CC0) y LibriTTS-R (CC-BY 4.0). Es relevante porque demuestra que un ajuste LoRA ligero (2.400 pasos, ~55 minutos en una única T4) sobre una base TTS multilingüe permite obtener un TTS conversacional bilingüe con prosodia cuidada y licencia MIT, lo que facilita su integración en aplicaciones de producción sin costes de licencia restrictivos.

El repositorio ocupa 2,2 GB e incluye el T3 con el LoRA fusionado en fp16, el decodificador de voz, el codificador de hablante, las condiciones de cada voz y muestras de verificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T3 multilingüe (base ResembleAI/chatterbox) con LoRA fusionado sobre proyecciones del T3 (210 capas) |
| Parametros totales | ~0,5B (según model card, para la base T3) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (TTS; se recomiendan frases cortas, <30 s) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16; safetensors) |
| Idiomas soportados | español (es) e inglés (en); la base cubre 23 idiomas pero solo estos dos se entrenaron aquí |
| Licencia | MIT |
| Formato de pesos | safetensors (`t3_mtl23ls_v2.safetensors`), PyTorch (`s3gen.pt`, `ve.pt`, `conds_es.pt`, `conds_en.pt`) |

## Arquitectura y entrenamiento

VERO-Voice parte de ResembleAI/chatterbox, un sistema TTS basado en un transformer T3 multilingüe de 23 idiomas y ~0,5B de parámetros, acompañado de un decodificador de voz (`s3gen.pt`) y un codificador de hablante (`ve.pt`). Sobre esa base se aplica un LoRA con rango 16 y alpha 32 sobre todas las proyecciones del T3 (210 capas fusionadas), con condicionamiento por hablante. El LoRA se entrena durante 2.400 pasos con batch efectivo 8, learning rate 1e-4 con warmup y decaimiento coseno, en precisión fp16, sobre una única NVIDIA T4 (15 GB) en Google Colab durante aproximadamente 55 minutos.

Los datos de entrenamiento son 2.101 clips que suman 4,1 horas reales: 2,6 horas de español procedentes de VoxPopuli (CC0) y 1,5 horas de inglés procedentes de LibriTTS-R (CC-BY 4.0). El dataset está publicado como MagmaStudios/VERO-Voice-Dataset. El decodificador de voz y el codificador de hablante son los de la base; lo que aprende el LoRA es el fraseo, la ubicación de las respiraciones y las pausas en español e inglés. La identidad de cada voz concreta proviene de las condiciones de referencia (`conds_es.pt` y `conds_en.pt`), que incluyen timbre y un prompt de 6 segundos.

## Capacidades

- Generación de voz (texto a voz) en español e inglés con prosodia conversacional: pausas, respiraciones y fraseo natural.
- Dos voces propias incluidas: una en español y otra en inglés, listas para usar mediante `conds_es.pt` y `conds_en.pt`.
- Condicionamiento por hablante: permite usar la voz incluida o una grabación propia de referencia.
- Salida de audio en formato WAV (según el uso mostrado con `ChatterboxMultilingualTTS.generate`).
- Integración con la interfaz VERO 3.0 MODELS (pestaña de voz) mediante carga local (`from_local()`).
- No incluye clonación de voz orientada a suplantación de personas ni entrenamiento con voces de personajes, actores o famosos.
- No se documenta soporte de tool calling, agentes, visión, audio de entrada ni modo de razonamiento (es un modelo TTS puro).

## Casos de uso

- Asistentes conversacionales bilingües: el modelo puede generar respuestas habladas cortas en español o inglés con pausas y respiraciones naturales, adecuado para asistentes de voz de atención al cliente o interfaces de voz en aplicaciones.
- Lectura de respuestas de un chatbot: integrar VERO-Voice como capa TTS de un sistema de chat para convertir respuestas de texto en audio con prosodia humana, usando la voz de referencia del idioma correspondiente.
- Audiolibros y narración de contenido corto: generar fragmentos de narración en español o inglés con la voz incluida, siempre que se mantengan frases por debajo de 30 segundos para evitar pérdida de final de frase.
- Accesibilidad y lectura de pantalla: convertir notificaciones, mensajes o contenido de interfaz en audio para usuarios con discapacidad visual, aprovechando las dos voces incluidas y la licencia MIT para uso comercial.
- Prototipado de experiencias de voz en producto: al ser un LoRA ligero sobre una base MIT y con pesos en safetensors fp16, permite desplegar rápidamente un TTS bilingüe en entornos de desarrollo con una GPU consumer o una T4.
- Generación de avisos y locuciones para aplicaciones: producir mensajes de sistema, avisos de estado o locuciones de interfaz en español e inglés, con la ventaja de que el modelo está pensado para respuestas cortas y frases breves.
- Investigación en TTS con LoRA: el repositorio y el dataset publicados permiten reproducir el ajuste (2.400 pasos, T4, ~55 min) y estudiar el efecto del LoRA en prosodia y pausas sobre una base multilingüe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye un fichero `verification.json` con duración, RMS, tiempo de generación y transcripción automática de cada muestra, pero no se proporcionan métricas comparativas (MOS, WER, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento se realizó en una NVIDIA T4 de 15 GB, y el repo pesa 2,2 GB con pesos en fp16, por lo que la inferencia debería caber holgadamente en GPUs consumer de 8-16 GB (estimación orientativa, no confirmada en la model card).
- GPU recomendadas: NVIDIA T4 (usada en el entrenamiento), así como GPUs consumer tipo RTX 3060/4070/4090 por el tamaño reducido del modelo (~0,5B en la base T3).
- Cabe en GPU consumer: sí, previsiblemente en GPUs con 8 GB o más de VRAM, dado el tamaño del repo y la base de ~0,5B (no confirmado explícitamente).
- Opciones de despliegue: la model card muestra uso mediante `chatterbox.mtl_tts.ChatterboxMultilingualTTS.from_pretrained(device="cuda")` y carga local con `from_local()` en VERO 3.0 MODELS. No se documentan vLLM, llama.cpp, Ollama ni TGI (son orientados a LLM, no a TTS).
- Latencia y throughput estimados: no disponible; el entrenamiento tardó ~55 minutos en T4, pero no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VERO-Voice (Magma Studios) | ~0,5B (base T3) + LoRA | no disponible (frases <30 s) | es, en | MIT | Hugging Face (repo propio) |
| ResembleAI/chatterbox (base) | ~0,5B (T3) | no disponible | 23 idiomas | MIT | Hugging Face |
| Otros TTS open source bilingües | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con alternativas concretas no está disponible en la información proporcionada; el único comparable documentado es el modelo base ResembleAI/chatterbox, del que VERO-Voice hereda arquitectura, decodificador y codificador de hablante, y sobre el que añade el ajuste LoRA bilingüe y dos voces propias.

## Limitaciones y advertencias

- Frases largas (más de 30 segundos) pueden perder el final; el modelo está pensado para respuestas cortas.
- Números, siglas y nombres propios poco frecuentes pueden pronunciarse de forma irregular; se recomienda escribirlos tal como se dicen.
- No imita emociones a la carta; la expresividad depende del texto (comas, puntos, signos).
- Solo se entrenaron español e inglés; otras lenguas de la base pueden sonar peor.
- No está entrenado con datos de personajes, actores ni voces famosas, y no debe usarse para suplantar personas; hay que respetar los derechos de quien graba una voz de referencia.
- Riesgo de alucinación no aplicable en el sentido de LLM, pero sí existe riesgo de pronunciación incorrecta o truncamiento en entradas largas o con caracteres especiales.
- Licencia MIT: permite uso comercial, pero conviene revisar las licencias de los datos de entrenamiento (VoxPopuli CC0 y LibriTTS-R CC-BY 4.0) si se redistribuyen derivados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria extensa.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Magma-Studios/VERO-Voice
- Dataset de entrenamiento: https://huggingface.co/datasets/MagmaStudios/VERO-Voice-Dataset
- Modelo base: https://huggingface.co/ResembleAI/chatterbox
- Space VERO 3.0 MODELS: https://huggingface.co/spaces/MagmaStudios/VERO-3.0-Models
