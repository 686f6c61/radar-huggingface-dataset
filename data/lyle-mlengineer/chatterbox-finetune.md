# lyle-mlengineer/chatterbox-finetune

## Resumen

`lyle-mlengineer/chatterbox-finetune` es un ajuste fino (fine-tune) del modelo de síntesis de voz `ResembleAI/chatterbox`, especializado en swahili (`sw`). Lo desarrolla el usuario independiente lyle-mlengineer y se publica con licencia Apache 2.0. El modelo base Chatterbox es un sistema TTS autorregresivo de clonación de voz zero-shot; este checkpoint actualiza únicamente el transformador texto-a-token (T3) para mejorar la pronunciación, el ritmo y la naturalidad en swahili, manteniendo congelados el codificador de voz (VE) y el decodificador S3Gen del modelo original.

El modelo resuelve un problema clásico de los sistemas TTS multilingües: el rendimiento degradado en lenguas de bajos recursos. Al reentrenar solo el componente T3 sobre el dataset `lyle-mlengineer/kenyan-celebs`, se conserva la fidelidad de timbre del modelo base mientras se especializa la correspondencia texto-token para el swahili. El checkpoint tiene 535.989.248 parámetros (unos 536 M) y el repositorio ocupa 21,4 GB, lo que refleja los pesos en precisión fp32 junto con los componentes congelados.

Es relevante ahora porque el swahili es una de las lenguas africanas con mayor número de hablantes (más de 200 millones) y la oferta de TTS de calidad sigue siendo escasa. Este fine-tune demuestra que un ajuste ligero sobre un TTS multilingüe abierto puede dar resultados razonables en una lengua de bajos recursos con un único epoch de entrenamiento y recursos de GPU modestos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS autorregresivo: T3 (transformer texto-a-token) + Voice Encoder + S3Gen (decodificador flow-matching) |
| Parametros totales | 535.989.248 (unos 536 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (max text len de entrenamiento: 256 tokens; max speech len: 800 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | swahili (`sw`); el modelo base soporta otros idiomas, pero este fine-tune está especializado en sw |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Frecuencia de muestreo de audio | 24 kHz |
| Duracion del prompt de voz | 5-10 segundos (audio prompt de 5,0 s en entrenamiento) |
| Libreria | chatterbox |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

Chatterbox es un sistema TTS autorregresivo zero-shot compuesto por tres módulos: T3 (Text-to-Token Transformer), que mapea tokens de texto más un prompt de voz a tokens discretos de habla; el Voice Encoder (VE), que genera un embedding de hablante a partir de una referencia corta; y S3Gen, un decodificador de flow-matching que convierte los tokens de habla en una forma de onda a 24 kHz. En este fine-tune solo se entrena T3; VE y S3Gen permanecen congelados, lo que preserva la fidelidad de timbre del modelo base.

El entrenamiento se realizó sobre el dataset `lyle-mlengineer/kenyan-celebs`, restringido a clips en swahili. Cada ejemplo empareja una transcripción con su audio, y un segmento corto del mismo clip se usa como prompt de condicionamiento para T3, de modo que el modelo aprende a hablar con la voz del prompt en lugar de memorizar un hablante fijo. Los hiperparámetros documentados son: 1 epoch, batch size 1, acumulación de gradiente 1, learning rate 0,0005, 100 pasos de warmup, max text len 256, max speech len 800, precisión fp32 y entrenamiento en CUDA. Se usó Hugging Face `transformers` con `Trainer`, PyTorch y safetensors, orquestado como un job de GPU efímero en Modal. El preprocesado incluye remuestreo al sample rate de Chatterbox, extracción de tokens de habla con el tokenizador S3 congelado y tokenización de texto con el tokenizador multilingüe (`mtl_tokenizer.json`).

## Capacidades

- Síntesis de voz en swahili para narración, lectura de accesibilidad y prototipado de locución.
- Clonación de voz zero-shot a partir de una grabación de referencia limpia de unos 5-10 segundos de un hablante que haya dado su consentimiento.
- Condicionamiento por prompt de voz: se puede pasar un clip de referencia distinto por petición para cambiar de hablante.
- Generación de audio a 24 kHz mediante el decodificador S3Gen.
- Investigación en síntesis de voz para lenguas de bajos recursos y en modelado de lenguaje sobre tokens de habla.
- Punto de partida para ajustes posteriores sobre más hablantes o dominios, o para destilación y cuantización orientadas a inferencia en dispositivo.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni visión; es un modelo exclusivamente de texto a voz.

## Casos de uso

- Narración de contenidos en swahili: el modelo convierte texto en audio natural para audiolibros, artículos o material educativo, aprovechando la especialización de T3 en pronunciación y ritmo del swahili.
- Lectura de accesibilidad: integración en lectores de pantalla o aplicaciones de accesibilidad para usuarios swahilihablantes, con la posibilidad de clonar la voz del propio usuario a partir de una muestra corta.
- Prototipado de locución y doblaje: generación rápida de voces en off para vídeos o anuncios en swahili antes de contratar una locución humana, usando un clip de referencia del estilo de voz deseado.
- Investigación en TTS de bajos recursos: servir de checkpoint base para experimentos de ajuste con más hablantes o dominios, dado que solo se entrena T3 y el resto de componentes queda congelado.
- Asistentes de voz en swahili: dotar de salida de voz a chatbots o asistentes conversacionales en esta lengua, con prompts de voz por petición para adaptar el timbre al contexto.
- Preservación y síntesis de voces documentadas: con consentimiento explícito, generar muestras de voz de hablantes concretos para archivos lingüísticos o proyectos de documentación del swahili.
- Preprocesado para pipelines de datos de voz: generar audio sintético en swahili para aumentar datasets de entrenamiento de reconocimiento automático del habla, siempre con las cautelas de calidad y sesgo indicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El checkpoint pesa unos 536 M de parámetros; el repositorio ocupa 21,4 GB, lo que sugiere pesos en fp32 junto con los componentes congelados. En fp16 el conjunto de pesos rondaría 1-1,1 GB, pero no se documentan cuantizaciones oficiales.
- VRAM estimada para inferencia: no disponible de forma oficial. Por el tamaño del modelo, una GPU consumer con 8-12 GB de VRAM debería ser suficiente para inferencia en fp16, aunque no hay cifras publicadas.
- GPU recomendadas: cualquier GPU CUDA con al menos 8 GB de VRAM para inferencia; el entrenamiento documentado se ejecutó en CUDA (Modal). No se especifica el modelo de GPU usado.
- Cabe en GPU consumer: previsiblemente sí, en tarjetas tipo RTX 3060/4060 o superiores, aunque no se confirma en la información disponible.
- Opciones de despliegue: la model card solo documenta inferencia con la implementación vendorizada de Chatterbox (`src/chatterbox`, `ChatterboxMultilingualTTS.from_checkpoint`), PyTorch, torchaudio, safetensors y `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS de este tipo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / prompt | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `lyle-mlengineer/chatterbox-finetune` | 536 M | prompt de voz 5-10 s; max text len 256 | sw (especializado) | Apache 2.0 | Fine-tune de T3 sobre Chatterbox; VE y S3Gen congelados |
| `ResembleAI/chatterbox` (base) | 536 M (aprox.) | prompt de voz corto | multilingüe | no disponible en la informacion | Modelo base del que deriva este checkpoint; sin especialización en sw |
| Otros TTS multilingües abiertos (p. ej. XTTS, Bark) | no disponible en la informacion | no disponible | varios | varía según modelo | No se dispone de comparación numérica en la información proporcionada |

No se han publicado comparaciones de rendimiento con alternativas en la información disponible.

## Limitaciones y advertencias

- Cobertura lingüística: el fine-tune está especializado en swahili; el code-switching y otros idiomas recaen en el comportamiento heredado del modelo base y pueden degradarse.
- Cobertura de datos: la variedad de hablantes, condiciones de grabación y vocabulario se limita al dataset de ajuste, por lo que nombres poco habituales, números y términos de dominio pueden pronunciarse mal.
- Riesgo de clonación de voz: como el modelo base, puede reproducir la voz de un objetivo a partir de un prompt corto; el uso para suplantación es posible y debe mitigarse con consentimiento, divulgación y marcado de procedencia.
- Artefactos de síntesis: en enunciados largos la prosodia puede desviarse, aparecer clics o respiraciones y, ocasionalmente, alucinar palabras.
- No es una fuente factual: el audio generado puede afirmar cosas falsas y no debe presentarse como grabación real.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el propio autor desaconseja usos de suplantación, fraude, desinformación o evasión de verificación de hablante.
- Entrenamiento muy ligero: 1 epoch, batch size 1 y learning rate 0,0005 sobre un único dataset; la calidad puede ser limitada y conviene evaluarla en el dominio objetivo antes de producción.
- Sin benchmarks publicados ni métricas objetivas de calidad (MOS, WER, similitud de hablante) en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lyle-mlengineer/chatterbox-finetune
- Modelo base: https://huggingface.co/ResembleAI/chatterbox
- Dataset de ajuste: https://huggingface.co/datasets/lyle-mlengineer/kenyan-celebs
