# amirzandi/Chatterbox-Persian-TTS

## Resumen

Chatterbox-Persian-TTS es un ajuste fino completo (full fine-tune, FFT) del backbone T3 del modelo Chatterbox Multilingual de Resemble AI, especializado en síntesis de voz en persa (farsi). Lo desarrolla el usuario amirzandi y se distribuye con licencia MIT. El modelo parte de ResembleAI/chatterbox, un sistema TTS multilingüe con capacidad de clonación de voz, y se reentrena sobre el conjunto de datos Thomcles/Persian-Farsi-Speech, compuesto por aproximadamente 109.000 clips que suman 417 horas de audio a 16 kHz.

La propuesta principal es aceptar texto persa en crudo, sin necesidad de conversión grafema-fonema (G2P) ni de fonemas intermedios: el modelo tokeniza y sintetiza directamente la escritura persa. Esto simplifica el pipeline de integración y reduce las fuentes de error típicas de los sistemas TTS basados en fonemas para idiomas con ortografía opaca o alifato.

El modelo es relevante para quien necesite TTS en persa con clonación de voz a partir de una referencia corta (5-10 segundos) y con requisitos de licencia permisivos. No obstante, el propio autor advierte de que no reproduce un hablante concreto: mejora la clonación de voces persas en general, y la calidad final depende críticamente de la calidad del clip de referencia. El repositorio ocupa 2,1 GB y la librería de referencia es chatterbox.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Chatterbox Multilingual (backbone T3) con módulos ve y s3gen; ajuste fino completo del T3 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | persa (farsi) |
| Licencia | MIT (pesos ajustados y modelo base) |
| Formato de pesos | safetensors (t3_persian_v1.safetensors); el resto de módulos se cargan del repositorio base |
| Frecuencia de muestreo de salida | 16 kHz |
| Dataset de entrenamiento | Thomcles/Persian-Farsi-Speech (~109k clips, 417 h, 16 kHz, CC BY 4.0) |
| Tamaño del repositorio | 2,1 GB |

## Arquitectura y entrenamiento

El modelo se construye sobre Chatterbox Multilingual de Resemble AI, un sistema TTS que combina un backbone T3 (encargado de la modelización de la secuencia de texto y la generación de tokens acústicos) con módulos auxiliares `ve` y `s3gen` que se encargan de la parte de voz y de la síntesis final del waveform. En este ajuste solo se reentrena el T3: los módulos `ve` y `s3gen`, así como el tokenizador, se cargan automáticamente desde el repositorio oficial de Resemble AI. El checkpoint publicado contiene únicamente los pesos del T3 ajustado.

El entrenamiento es un full fine-tune sobre Thomcles/Persian-Farsi-Speech, un corpus de aproximadamente 109.000 clips y 417 horas de habla persa a 16 kHz, con licencia CC BY 4.0. No se documenta en la model card el número exacto de tokens de texto procesados, la composición detallada del dataset, ni si se aplicaron etapas de RLHF o DPO. La innovación principal es la eliminación del paso G2P: el modelo consume texto persa crudo, lo que simplifica el despliegue y evita errores de transliteración. El autor recomienda ajustar los parámetros de decodificación a `temperature=0.6` y `repetition_penalty=1.5`, valores que describe como superiores a los del sistema por defecto de la librería.

## Capacidades

- Síntesis de voz (text-to-speech) en persa a partir de texto crudo, sin G2P ni fonemas.
- Clonación de voz zero-shot a partir de un clip de referencia limpio de 5-10 segundos en persa.
- Manejo de párrafos largos mediante chunking interno, con normalización de puntuación (`punc_norm`).
- Pronunciación razonable de números, horas del reloj y palabras extranjeras, aunque el autor no lo garantiza.
- Generación de múltiples tomas por frase (best-of-N) para seleccionar la mejor salida.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada más allá del clip de referencia.
- Capacidad multilingüe limitada al persa: el ajuste está entrenado solo para farsi.

## Casos de uso

- Audiolibros y narración en persa: el modelo acepta párrafos largos con chunking y mantiene una prosodia natural en texto narrativo, lo que permite generar capítulos completos a partir de texto plano con una única voz de referencia.
- Locución para vídeo y pódcast: con un clip de referencia de 5-10 segundos del locutor deseado se puede generar voz consistente para guiones, útil para productoras que necesiten iterar guiones sin regrabar.
- Asistentes de voz en persa: integración en pipelines de atención al cliente o asistentes conversacionales donde se requiere salida de voz en farsi sin depender de servicios en la nube, gracias a la licencia MIT.
- Accesibilidad y lectura de pantalla: conversión de contenido web o documentos a audio en persa para usuarios con discapacidad visual, con la ventaja de no requerir diccionarios de pronunciación adicionales.
- Doblaje y localización de contenido: generación de pistas de voz en persa para vídeos educativos o corporativos, manteniendo la identidad de una voz de referencia concreta.
- Prototipado rápido de interfaces de voz: al ser un ajuste sobre Chatterbox con licencia MIT y pesos safetensors, se puede desplegar en entornos de desarrollo para validar experiencias de voz en persa antes de invertir en soluciones comerciales.
- Investigación en TTS para lenguas de bajos recursos: sirve como punto de partida para experimentos de clonación y síntesis en farsi, con métricas CER reproducibles mediante Whisper large-v3-turbo.

## Benchmarks y rendimiento

El autor publica evaluación mediante CER (character error rate) transcrito con Whisper large-v3-turbo, en modalidad best-of-8:

| Tipo de texto | CER |
|---|---|
| Persa natural (incluidos párrafos largos) | 0,01-0,09 |
| Conjunto de estrés de 22 frases (números, horas, palabras extranjeras, trabalenguas) | 0,038-0,062 |
| Trabalenguas artificiales | ≈ 0,3 (punto más débil) |

No se han publicado resultados de benchmarks comparativos con otros modelos TTS en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa 2,1 GB en safetensors y los módulos auxiliares se cargan del modelo base, por lo que se requiere espacio adicional para el checkpoint completo de Chatterbox.
- GPU recomendadas: el ejemplo de uso emplea `device="cuda"`; el autor ofrece una notebook de Colab con GPU gratuita, lo que indica que el modelo cabe en GPUs de consumo con suficiente memoria.
- Cabe en GPU de consumo: sí, según la disponibilidad de la demo en Colab con GPU gratuita; no se especifica el modelo exacto de GPU ni el consumo de VRAM.
- Opciones de despliegue: librería `chatterbox` (instalación desde el repositorio de GitHub de resemble-ai), con dependencias `transformers==4.46.3`, `safetensors` y `soundfile`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Clonación de voz | Disponibilidad |
|---|---|---|---|---|---|---|
| Chatterbox-Persian-TTS (este) | no disponible | no disponible | persa | MIT | Sí, zero-shot con clip de 5-10 s | Hugging Face |
| ResembleAI/chatterbox (base) | no disponible | no disponible | multilingüe | MIT | Sí | Hugging Face |
| Otros TTS persa open source | no disponible | no disponible | persa | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada.

## Limitaciones y advertencias

- Salida a 16 kHz: la calidad de la clonación depende enteramente del clip de referencia, que debe ser limpio, mono y de 5-10 segundos.
- Números y palabras extranjeras funcionan en la mayoría de casos, pero no están garantizados.
- Entrenado sobre 417 horas de habla general: mejora la clonación de voces persas, pero no reproduce un hablante concreto de forma fiable.
- Los trabalenguas artificiales son el punto más débil, con CER cercano a 0,3.
- El autor advierte de que la alucinación ocasional es inherente a la arquitectura base; recomienda generar 2-3 tomas por frase y quedarse con la mejor.
- El modelo solo está ajustado para persa; no debe esperarse calidad en otros idiomas.
- Riesgo de sesgos: no se documentan análisis de sesgo de género, acento o dialecto en el corpus de entrenamiento.
- Licencia MIT tanto para los pesos ajustados como para el modelo base, lo que permite uso comercial; el dataset de entrenamiento es CC BY 4.0 y requiere atribución.
- No se documentan requisitos de VRAM ni latencias, lo que dificulta la planificación de producción sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amirzandi/Chatterbox-Persian-TTS
- Modelo base: https://huggingface.co/ResembleAI/chatterbox
- Dataset de entrenamiento: https://huggingface.co/datasets/Thomcles/Persian-Farsi-Speech
- Repositorio de la librería chatterbox: https://github.com/resemble-ai/chatterbox
- Notebook de Colab: https://colab.research.google.com/drive/12OU6ynF9b7gOVSRn2HHG8dLgSwBPRIkt
- Demos de audio: https://huggingface.co/amirzandi/Chatterbox-Persian-TTS/resolve/main/demo/voice1.wav y https://huggingface.co/amirzandi/Chatterbox-Persian-TTS/resolve/main/demo/voice2.wav
