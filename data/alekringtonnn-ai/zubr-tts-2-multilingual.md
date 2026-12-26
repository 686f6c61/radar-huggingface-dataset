# alekringtonnn-ai/zubr-tts-2-multilingual

## Resumen

Zubr TTS 2 Multilingual es un sistema de síntesis de voz (text-to-speech) en cascada, desarrollado por Zubr-AI y publicado en Hugging Face bajo el identificador `alekringtonnn-ai/zubr-tts-2-multilingual`. Su propósito principal es ofrecer síntesis neuronal de alta calidad para bielorruso y otros diez idiomas (inglés, ruso, ucraniano, polaco, alemán, francés, español, italiano, portugués y turco), con especial énfasis en la prosodia natural y la gestión de pausas.

El sistema combina tres componentes: un modelo acústico principal de aproximadamente 0,6 mil millones de parámetros (612.577.288 según los metadatos del Hub), afinado a partir de `k2-fsa/OmniVoice`; una red convolucional de estimación de acento léxico para bielorruso (MiniStressNet, ~32K parámetros); y una red de predicción de pausas (ZubrPauseNet, ~45K parámetros). Esta arquitectura híbrida permite generar habla con pausas contextuales en lugar de retardos fijos por puntuación.

Es relevante ahora porque cubre un hueco poco atendido en TTS open source: el bielorruso como idioma de primera clase con soporte multilingüe real en la misma tubería, y lo hace con licencia Apache 2.0, pesos en formato safetensors y soporte de clonación de voz zero-shot.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cascada TTS neuronal: CNN de estrés léxico + CNN de predicción de pausas + modelo acústico generador de habla basado en `k2-fsa/OmniVoice` |
| Parámetros totales | 612.577.288 (metadatos del Hub); componentes auxiliares: ~32K (MiniStressNet) y ~45K (ZubrPauseNet) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no se documenta ventana de contexto de texto) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | 11: bielorruso (be), inglés (en), ruso (ru), ucraniano (uk), polaco (pl), alemán (de), francés (fr), español (es), italiano (it), portugués (pt), turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) + PyTorch (`stress_model.pt`, `pause_model.pt`); formato instalable GGUF no disponible |

## Arquitectura y entrenamiento

La arquitectura es una cascada de tres etapas. En primer lugar, MiniStressNet es una CNN a nivel de carácter (~32K parámetros) que predice el acento léxico de palabras bielorrusas, evitando errores de pronunciación típicos cuando el texto de entrada no lleva marcas de estrés. En segundo lugar, ZubrPauseNet es una red de prosodia (~45K parámetros) que predice la duración natural de las pausas entre 0,05 s y 0,85 s; recibe secuencias de caracteres alineadas a la derecha (`max_len = 64`, con soporte para cirílico, latino y diacríticos específicos), aplica dos capas `Conv1d` (`kernel_size = 5`, `hidden_dim = 64`, activación GELU), combina pooling por self-attention global con el estado oculto del último token, y termina en una cabeza de regresión densa (`128 -> 32 -> 1`) con Sigmoid. En tercer lugar, el modelo acústico principal es un generador de habla de ~0,6B parámetros, afinado a partir de `k2-fsa/OmniVoice`, que sintetiza cada segmento del texto.

El flujo de inferencia denominado `ZubrCascadeTTS` segmenta el texto en marcas de puntuación y conectores discursivos específicos de cada idioma (por ejemplo, «а як», «але», «however», «mais», «aber»), predice una duración de pausa para cada tramo mediante ZubrPauseNet, genera el audio de cada segmento con una referencia de hablante bloqueada para mantener un timbre coherente, recorta el silencio sobrante y ensambla los segmentos insertando las pausas neuronales predichas. El modelo permite además reentrenar ZubrPauseNet con pares `(texto_de_frase, pausa_objetivo_en_segundos)` usando pérdida `SmoothL1Loss` (Huber), optimizador Adam con `lr` entre 0,002 y 0,003, `batch_size = 32` y entre 20 y 40 épocas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Síntesis de voz neuronal (text-to-speech) en 11 idiomas con una misma tubería.
- Predicción automática de acento léxico para bielorruso (MiniStressNet).
- Predicción neuronal de pausas y prosodia contextual entre 0,05 s y 0,85 s (ZubrPauseNet), con soporte para signos como `,`, `.`, `!`, `?`, `—`, `...`, `¿` y `;`.
- Clonación de voz zero-shot (timbre e entonación) a partir de una muestra de referencia limpia de 3 a 10 segundos, con `ref_audio` y `ref_text`.
- Control de estilo de voz mediante instrucciones textuales (`instruct`): género, rango de tono y edad (por ejemplo, «male, very low pitch, elderly», «female, low pitch, young adult», «male, moderate pitch, teenager»).
- Generación de audio a 24 kHz, con salida en formato WAV.
- Soporte de discurso multilingüe con una sola voz de referencia.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio de entrada distinto de la referencia de clonación, ni modo de razonamiento.

## Casos de uso

- Audiolibros y narración en bielorruso: el sistema predice acentos léxicos y pausas naturales entre frases, lo que reduce la necesidad de revisar manualmente el texto antes de la síntesis y mantiene un timbre coherente mediante una referencia de hablante bloqueada.
- Sistemas de atención al cliente multilingües: con 11 idiomas cubiertos y una única tubería, se pueden generar respuestas habladas en español, inglés, ruso, polaco o turco sin desplegar modelos separados por idioma.
- Clonación de voz para accesibilidad: a partir de una muestra de 3 a 10 segundos del propio usuario, se puede generar un sintetizador personal con su timbre y ritmo, útil para personas con pérdida del habla.
- Doblaje y locución publicitaria: el control de estilo mediante `instruct` (edad, género, tono) permite generar varias versiones de una misma locución para pruebas A/B sin regrabar.
- Protección del patrimonio lingüístico: proyectos de documentación y revitalización del bielorruso pueden generar corpus de audio sintético con prosodia controlada para materiales educativos y aplicaciones de aprendizaje.
- Generación de audio para contenidos e-learning: los textos de cursos se segmentan por puntuación y se sintetizan con pausas calibradas, lo que mejora la comprensión en secuencias didácticas largas.
- Integración en pipelines de generación de contenido multilingüe: al ser una tubería Python con pesos safetensors y descarga desde el Hub, puede invocarse en procesos batch para producir anuncios o notificaciones en varios idiomas con la misma voz.
- Ajuste del ritmo de locución por narrador: ZubrPauseNet puede reentrenarse con datos propios para imitar el ritmo de un narrador concreto (lectura rápida de noticias o declamación poética lenta).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~612M parámetros de pesos completos en precisión de 16 bits, la huella aproximada de pesos es de ~1,2 GB, a la que hay que sumar el coste de las activaciones y del procesamiento de audio.
- GPU recomendadas: no disponible en la información proporcionada.
- Ajuste en GPU de consumo: no se documenta; por el tamaño de los pesos (~612M), es razonable esperar que quepa en GPU de consumo con suficiente VRAM, pero el autor no lo declara.
- Opciones de despliegue: la model card documenta uso mediante Python con `pip install -U omnivoice soundfile librosa torch huggingface_hub` y el script `inference_prosody.py` descargado del Hub. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que además no son directamente aplicables a un modelo TTS.
- Latencia y throughput estimados: no disponible. Solo se indica que ZubrPauseNet se ejecuta en menos de 1 ms en CPU.
- Tamaño del repositorio en el Hub: 7,4 GB, según los metadatos, lo que incluye el modelo acústico, los modelos auxiliares y los archivos de ejemplo.

## Comparativa con modelos similares

No se proporciona información sobre modelos comparables en la documentación disponible; los datos de benchmarks y de rendimiento de alternativas de la misma categoría no están incluidos en la información suministrada.

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zubr TTS 2 Multilingual | 612.577.288 (+ ~77K en modelos auxiliares) | No disponible | 11 | Apache 2.0 | Hugging Face (`alekringtonnn-ai/zubr-tts-2-multilingual`) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo de síntesis de voz, puede heredar sesgos acústicos de los datos de entrenamiento de `k2-fsa/OmniVoice`.
- Riesgo de alucinación: no se documenta para TTS en la información disponible; el riesgo principal en esta categoría es de pronunciación incorrecta o prosodia antinatural en palabras fuera del vocabulario o con estrés no cubierto por MiniStressNet.
- Limitaciones de contexto o idioma: el énfasis y el modelo de estrés léxico están orientados al bielorruso; en los otros diez idiomas no se documenta un componente específico de predicción de estrés. No se especifica la longitud máxima de texto de entrada.
- Restricciones de licencia: la licencia es Apache 2.0, con uso comercial permitido siempre que se respeten las obligaciones de atribución y aviso de la licencia. El modelo base `k2-fsa/OmniVoice` debe verificarse para confirmar compatibilidad de licencias antes de un despliegue comercial.
- Caveat de producción: la model card describe ZubrPauseNet como «proprietary prosody and pause duration predictor», aunque los pesos se distribuyen en el repositorio; conviene revisar los términos exactos del autor antes de reutilizar ese componente.
- El repositorio es reciente (creado el 2026-12-23) y con pocas descargas (63) y likes (1) en el momento de la consulta, por lo que la validación comunitaria es limitada.
- Los ejemplos de la model card descargan el script `inference_prosody.py` y referencian el repositorio `Zubr-AI/zubr-tts-2-multilingual`, distinto del ID `alekringtonnn-ai/zubr-tts-2-multilingual`; deben verificarse las rutas antes de desplegar.
- No se documenta el comportamiento con audio de referencia de baja calidad ni con textos muy largos.

## Enlaces

- Hugging Face: https://huggingface.co/alekringtonnn-ai/zubr-tts-2-multilingual
- Modelo base: https://huggingface.co/k2-fsa/OmniVoice
- Repositorio citado en la model card (a verificar): https://huggingface.co/Zubr-AI/zubr-tts-2-multilingual
- Script de inferencia citado en la model card: `inference_prosody.py` (disponible en la pestaña Files and versions del repositorio)
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código ni demostraciones adicionales.
