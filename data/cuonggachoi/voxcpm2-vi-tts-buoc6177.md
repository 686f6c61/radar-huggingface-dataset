# cuonggachoi/VoxCPM2-vi-tts-buoc6177

## Resumen

VoxCPM2-vi-tts-buoc6177 es un modelo de síntesis de voz (text-to-speech) para vietnamita, obtenido mediante ajuste fino completo del modelo base openbmb/VoxCPM2. Lo desarrolla el usuario de Hugging Face cuonggachoi y se publica bajo licencia Apache 2.0. El modelo convierte texto en voz a 48 kHz, con capacidad de leer vietnamita y también inglés y coreano, y admite control mediante etiquetas insertadas en la frase y descripciones de estilo en inglés.

El interés del modelo radica en el control expresivo y prosódico: permite insertar sonidos no léxicos como risas, suspiros o vacilaciones con etiquetas específicas y modular el tono o la actitud mediante descripciones entre paréntesis. Incluye además clonación de voz a partir de una muestra de audio de referencia, funcionalidad heredada del modelo base y no entrenada específicamente en este ajuste fino.

Con 2.290.004.544 parámetros totales y un tamaño de repositorio de 5,0 GB, el modelo está orientado a aplicaciones de doblaje, locución, audiolibros y asistentes por voz en vietnamita. El identificador indica que corresponde al paso de entrenamiento 6177.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base VoxCPM2; arquitectura concreta no especificada en la model card) |
| Parametros totales | 2.290.004.544 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vietnamita (vi), inglés (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo. Se trata de un ajuste fino completo (full fine-tuning) de openbmb/VoxCPM2, orientado a la tarea de text-to-speech y ejecutado mediante la librería voxcpm. El tamaño total de parámetros es de 2.290.004.544 y los pesos se publican en formato safetensors, con un repositorio de 5,0 GB.

El autor indica que el ajuste fino se realizó sobre vietnamita e incorporó en los datos etiquetas de estilo y sonidos no léxicos. Cuatro etiquetas están presentes en los datos de ajuste fino: `[laughing]`, `[sigh]`, `[Uhm]` y `[Dissatisfaction-hnn]`. El resto de etiquetas —`[Shh]`, `[Surprise-wa]`, `[Surprise-yo]`, `[Question-ah]`, `[Question-ei]`, `[Question-en]` y `[Question-oh]`— se heredan del modelo base. Lo mismo ocurre con las descripciones de estilo entre paréntesis: la model card enumera varias (por ejemplo `(cheerful and upbeat)`, `(warm and friendly)` o `(warm, friendly customer-service voice)`) como presentes en los datos de ajuste fino. No se aportan datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Síntesis de texto a voz a 48 kHz, con salida en formato de audio WAV.
- Lectura de vietnamita como idioma principal, con capacidad de leer también inglés y coreano, y de manejar palabras extranjeras o fuera de vocabulario (OOV) en frases vietnamitas, según los ejemplos de la model card.
- Inserción de sonidos no léxicos mediante etiquetas dentro de la frase: `[laughing]`, `[sigh]`, `[Uhm]`, `[Dissatisfaction-hnn]`, `[Shh]`, `[Surprise-wa]`, `[Surprise-yo]`, `[Question-ah]`, `[Question-ei]`, `[Question-en]` y `[Question-oh]`, colocadas al inicio o en medio de la frase.
- Modulación de la actitud o el estilo de lectura mediante descripciones en inglés entre paréntesis al comienzo de la frase, combinables con las etiquetas.
- Clonación de voz a partir de un clip de referencia (`reference_wav_path`), funcionalidad disponible en el modelo base pero no entrenada específicamente en este ajuste fino. El autor advierte de usar solo voces de personas que hayan dado su consentimiento.
- Selección automática de voz masculina o femenina cuando no se proporciona una muestra de referencia.
- Control de generación mediante parámetros `cfg_value` (valor mostrado en los ejemplos: 2,0), `inference_timesteps` (10 en los ejemplos) y `seed`, que permite obtener voces distintas.

No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de visión o audio de entrada aparte de la muestra de referencia.

## Casos de uso

- Locución y doblaje de contenido en vietnamita: el modelo genera audio a 48 kHz y permite ajustar la actitud mediante descripciones entre paréntesis, lo que resulta adecuado para vídeos, pódcast o audiolibros donde se requiere variar el tono entre escenas.
- Atención al cliente por voz: las descripciones como `(warm, friendly customer-service voice)` y la etiqueta `[Uhm]` permiten generar respuestas sintéticas con un registro cercano al de un agente humano, útiles para prototipos de IVR o asistentes telefónicos.
- Generación de audiolibros y narración de textos largos: la voz se puede fijar con una muestra de referencia común para todo el capítulo y alternar descripciones de estilo en las distintas secciones.
- Contenido para redes sociales y publicidad: las etiquetas `[laughing]` o `[sigh]` y descripciones como `(playful and teasing)` permiten producir piezas breves con matices expresivos sin grabación humana.
- Prototipado de interfaces de voz y accesibilidad: integración con la librería voxcpm mediante Python para generar avisos o lecturas de pantalla en vietnamita a partir de texto dinámico.
- Doblaje de material multilingüe: el modelo lee inglés y coreano además de vietnamita, lo que permite generar versiones de un guion con nombres de marca o términos extranjeros sin recurrir a otro sistema.
- Pruebas de calidad de audio y prosodia: la combinación de parámetros `cfg_value` e `inference_timesteps` facilita experimentar con el equilibrio entre calidad y velocidad de generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Con 2.290.004.544 parámetros y pesos en safetensors, una estimación orientativa en precisión nativa (FP16/BF16) rondaría los 4,6 GB solo de pesos, más el sobrecoste de activaciones y del codificador de audio; no se dispone de cifras oficiales de cuantización ni de memoria medida.
- GPU recomendadas: no disponible. No se mencionan modelos concretos de GPU en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible. No se indica si cabe en tarjetas como la RTX 4090.
- Opciones de despliegue: la vía documentada es la librería oficial `voxcpm`, instalada con `pip install soundfile "git+https://github.com/OpenBMB/VoxCPM.git@300e4260b509066151d623dc9c0aa922cf82232b"` sobre Python 3.10 o superior. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Los ejemplos de la model card usan `inference_timesteps=10`, pero no se publican tiempos de generación ni métricas de segundo de audio por segundo de cómputo.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| cuonggachoi/VoxCPM2-vi-tts-buoc6177 | 2.290.004.544 | vi, en, ko | no disponible | Apache 2.0 | Hugging Face (130 descargas, 1 like) | Ajuste fino de VoxCPM2 con control expresivo por etiquetas |
| openbmb/VoxCPM2 | no disponible | no disponible | no disponible | no disponible | Hugging Face | Modelo base del que deriva; no se detallan sus especificaciones en la información disponible |
| Alternativas de TTS comparables | no disponible | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos de otros modelos TTS en la información disponible |

## Limitaciones y advertencias

- La clonación de voz (`reference_wav_path`) no se entrenó en este ajuste fino; su calidad con voces vietnamitas puede ser inferior a la del modelo base y depende del comportamiento heredado. El autor recomienda usarla solo con voces de personas que hayan dado su consentimiento.
- Las etiquetas y descripciones de estilo deben escribirse con la capitalización exacta indicada; cualquier variación puede no ser interpretada correctamente por el modelo.
- Las descripciones de estilo se escriben en inglés, aunque el texto leído sea vietnamita, lo que añade una dependencia de idioma en la interfaz de control.
- Solo cuatro etiquetas (`[laughing]`, `[sigh]`, `[Uhm]`, `[Dissatisfaction-hnn]`) forman parte de los datos de ajuste fino; el resto se hereda del modelo base y su comportamiento en vietnamita no está garantizado por el autor.
- El autor indica que las voces de muestra publicadas en los ejemplos son generadas por IA y no corresponden a voces humanas reales.
- La longitud de contexto y los límites de extensión del texto de entrada no están documentados.
- El dataset de ajuste fino, el número de tokens de entrenamiento y los posibles sesgos de las voces y prosodias no se describen en la model card.
- La licencia Apache 2.0 permite uso comercial, pero no se añaden condiciones adicionales específicas del ajuste fino.
- El modelo tiene un uso reducido en el Hub (130 descargas y 1 like en el momento de la consulta) y la fecha de creación es reciente (2026-12-29), por lo que no hay validación comunitaria extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cuonggachoi/VoxCPM2-vi-tts-buoc6177
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Repositorio de la librería VoxCPM: https://github.com/OpenBMB/VoxCPM
- Muestra de voz de referencia: https://huggingface.co/cuonggachoi/VoxCPM2-vi-tts-buoc6177/resolve/main/demo/giong_mau.wav
- Ejemplos de audio: https://huggingface.co/cuonggachoi/VoxCPM2-vi-tts-buoc6177/resolve/main/demo/uhm_2.wav, https://huggingface.co/cuonggachoi/VoxCPM2-vi-tts-buoc6177/resolve/main/demo/cuoi_1.wav, https://huggingface.co/cuonggachoi/VoxCPM2-vi-tts-buoc6177/resolve/main/demo/tho_dai_1.wav, https://huggingface.co/cuonggachoi/VoxCPM2-vi-tts-buoc6177/resolve/main/demo/oov_1.wav
