# agbalu/Matoub-82M

## Resumen

Matoub-82M es un modelo de síntesis de voz (text-to-speech) de 81,7 millones de parámetros desarrollado por el usuario agbalu para el idioma cabilio (taqbaylit, código `kab`), una lengua bereber de bajos recursos. Está construido sobre la arquitectura StyleTTS2 e inicializado a partir de `hexgrad/Kokoro-82M`, y se ha ajustado con 21.953 clips restaurados de Common Voice cabilio, de los cuales 14.679 corresponden a un hablante masculino nativo seleccionado para la adaptación final.

El modelo sintetiza audio mono a 24 kHz reproduciendo la fonología distintiva del cabilio, incluyendo geminación, espirantización, consonantes enfáticas y fricativas faríngeas. Su front-end de grafema a fonema (G2P) convierte la ortografía latina cabilia en un inventario IPA verificado de 42 símbolos, y la tabla de tokens base de Kokoro se amplió con tres filas de embedding dedicadas a los símbolos faríngeos (`ˤ`, `ʕ`, `ħ`) para evitar eliminaciones de consonantes durante la conversión.

Su relevancia radica en cubrir una lengua de bajos recursos con un modelo ligero apto para inferencia en CPU y dispositivos de borde, con una licencia comunitaria que restringe el uso comercial sin acuerdo previo. El autor mantiene además un sucesor basado en códec de 4,2B parámetros (`agbalu/Matoub-4B`) para clonación de voz y mayor fidelidad acústica, mientras que Matoub-82M se conserva para inferencia ligera de un solo hablante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (PL-BERT de 12 capas, predictor de duración LSTM, vocoder iSTFTNet) |
| Parametros totales | 81.731.256 (81,7M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de síntesis de voz, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Cabilio (taqbaylit, `kab`) |
| Licencia | AƔBALU Community Model License 1.0 (uso no comercial; comercial con acuerdo) |
| Formato de pesos | safetensors (librería transformers, requiere `trust_remote_code=True`) |
| Frecuencia de muestreo | 24.000 Hz, audio mono |
| Vocoder | iSTFTNet (upsampling HiFi-GAN con cabeza inverse-STFT, FFT de 20 puntos, hop size 5) |
| Embedding de hablante | Vector de estilo único de 256 dimensiones (128 acústicas, 128 prosódicas) |
| Tabla de tokens | 178 tokens (ampliada con fonemas faríngeos cabilio) |
| Modelo base | hexgrad/Kokoro-82M |
| Tamaño del repo | 2,3 GB (pesos exportados ~327 MB tras eliminar módulos de entrenamiento) |

## Arquitectura y entrenamiento

Matoub-82M emplea la arquitectura StyleTTS2, un sistema de síntesis neuronal de extremo a extremo. El pipeline consta de tres etapas: primero, un front-end G2P convierte el texto latino cabilio en representaciones IPA con reglas contextuales de asimilación y espirantización; después, un modelo de lenguaje PL-BERT de 12 capas junto con un predictor de duración LSTM calculan duraciones de fonema, contornos de tono F0 y energía condicionados por el vector de estilo del hablante; finalmente, un vocoder iSTFTNet decodifica las representaciones alineadas en formas de onda mono a 24 kHz. El predictor de duración admite un máximo de 50 frames por fonema.

El entrenamiento se realizó en dos etapas secuenciales. La etapa 1 consistió en un preentrenamiento acústico multihablante conjunto de `text_encoder`, `decoder` y predictor de duración sobre 20.953 clips (batch size 4) durante 6 épocas. La etapa 2 fue una adaptación a un solo hablante, ajustando el modelo de lenguaje (`bert`, `predictor`) sobre 14.174 clips de `kab_male` (batch size 4) durante 4 épocas (13.944 iteraciones), con una pérdida de validación final de 0,3475. Los datos provienen de la partición restaurada de Common Voice cabilio: 14.679 clips limpios (~12,9 horas, longitud media 3,73 s) del hablante masculino seleccionado y 7.274 clips (~5,0 horas, longitud media 3,11 s) de la partición femenina, con normalización de amplitud, recorte de silencios y filtrado de clipping. Los módulos exclusivos de entrenamiento (discriminadores, pérdida WavLM y muestreadores de difusión) se eliminaron de los pesos exportados.

## Capacidades

- Síntesis de voz (text-to-speech) para cabilio con salida de audio mono a 24 kHz.
- Reproducción fiel de la fonología cabilia: geminación, espirantización, consonantes enfáticas y fricativas faríngeas.
- Conversión grafema a fonema (G2P) de la ortografía latina cabilia a un inventario IPA de 42 símbolos.
- Condicionamiento por vector de estilo de hablante de 256 dimensiones (un único hablante entrenado).
- Predicción de prosodia: duraciones de fonema, contorno de tono F0 y energía.
- Integración como etapa final de pipelines NLP cabilio, aceptando salida de transliteración (`Juba-27M`), restauración de mayúsculas (`Belaid-31M`) o normalización ortográfica (`Boulifa-48M`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje generativo de texto).
- No soporta visión, audio de entrada ni otros idiomas distintos del cabilio.

## Casos de uso

- Herramientas de accesibilidad para cabilio: el modelo puede convertir texto cabilio en voz sintética para lectores de pantalla y aplicaciones de accesibilidad, aprovechando su salida a 24 kHz y su G2P específico para la ortografía latina cabilia.
- Aplicaciones educativas: generación de narraciones y material didáctico en cabilio para escuelas y plataformas de aprendizaje de la lengua, con prosodia controlada mediante el predictor de duración y tono.
- Integración en pipelines NLP cabilio: como etapa terminal que recibe texto ya transliterado, con mayúsculas restauradas o normalizado ortográficamente por los modelos `Juba-27M`, `Belaid-31M` o `Boulifa-48M`, y lo convierte en audio.
- Lectura de contenido multimedia: síntesis de voz para vídeos, audiolibros o boletines en cabilio, con inferencia ligera apta para CPU y dispositivos de borde.
- Investigación en lenguas de bajos recursos: punto de partida reproducible para experimentos de TTS en bereber y otras lenguas con datos escasos, dado que el recetario de entrenamiento y la partición de datos están documentados.
- Prototipado de asistentes de voz comunitarios: desarrollo de interfaces de voz en cabilio para uso personal, educativo o comunitario, dentro de los términos no comerciales de la licencia.
- Evaluación comparativa de TTS de bajos recursos: uso como referencia StyleTTS2 frente a baselines como `mms-tts-kab` (VITS, 16 kHz) en métricas de distorsión acústica como Cycle-CER.

## Benchmarks y rendimiento

La model card incluye una comparativa de referencia con `mms-tts-kab` de Meta, medida mediante Cycle-CER (distorsión acústica transcribiendo el audio sintético con `agbalu/Fadhma-300M` frente al texto de referencia):

| Modelo | Arquitectura | Frecuencia de muestreo | Licencia | Cycle-CER | CER de control con audio real | Delta |
|---|---|---|---|---|---|---|
| `mms-tts-kab` | VITS | 16 kHz | CC-BY-NC-4.0 | 11,89% | 8,33% | +3,56% |
| Matoub-82M | StyleTTS2 | 24 kHz | AƔBALU Community Model 1.0 | Pendiente de ejecución | No disponible | No disponible |

El resultado de Cycle-CER de Matoub-82M está marcado como pendiente en la model card, por lo que no hay cifras de rendimiento propias publicadas. No se han publicado resultados de otros benchmarks (MOS, WER, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos exportados ocupan ~327 MB (el repositorio completo son 2,3 GB), por lo que la inferencia cabe en menos de 1 GB de memoria en precisión completa; no se dispone de cifras de cuantización.
- GPU recomendadas: no se especifican en la model card; por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) es sobrada, y el modelo está pensado también para CPU y dispositivos de borde.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño de 81,7M parámetros y los pesos de ~327 MB.
- Opciones de despliegue: librería transformers (>=5) con `AutoModelForTextToWaveform` y `AutoTokenizer`, ambos con `trust_remote_code=True`, más `torch` y `soundfile`. No se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS de este tipo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Frecuencia de muestreo | Licencia | Rendimiento (Cycle-CER) | Disponibilidad |
|---|---|---|---|---|---|---|
| Matoub-82M | StyleTTS2 | 81,7M | 24 kHz | AƔBALU Community Model 1.0 | Pendiente | Hugging Face (agbalu/Matoub-82M) |
| mms-tts-kab (Meta) | VITS | No disponible | 16 kHz | CC-BY-NC-4.0 | 11,89% | Hugging Face |
| agbalu/Matoub-4B | Modelo autoregresivo basado en códec | 4,2B | No disponible | No disponible | No disponible | Hugging Face (sucesor del autor) |
| hexgrad/Kokoro-82M | StyleTTS2 | 82M | No disponible | No disponible | No disponible | Hugging Face (modelo base) |

Matoub-82M se diferencia de `mms-tts-kab` por su mayor frecuencia de muestreo (24 kHz frente a 16 kHz) y por un G2P específico para cabilio con inventario IPA ampliado. Frente a su sucesor `Matoub-4B`, Matoub-82M es mucho más ligero y está orientado a inferencia en CPU y borde con un solo hablante, mientras que el modelo de 4,2B añade clonación de voz entre idiomas y voces de referencia seleccionables.

## Limitaciones y advertencias

- Licencia restrictiva: la AƔBALU Community Model License 1.0 permite uso personal no comercial, educativo, de investigación y comunitario, pero el uso empresarial, los servicios de pago, el trabajo para clientes y las salidas monetizadas requieren un acuerdo comercial separado; además aplican los términos upstream del modelo base.
- Un solo hablante: el modelo está adaptado a un hablante masculino nativo; no soporta otras voces ni variantes dialectales sin reentrenamiento.
- Solo cabilio: la síntesis de idiomas distintos del cabilio está explícitamente fuera de alcance.
- Clonación de voz sin consentimiento: declarada fuera de alcance en la model card.
- Riesgo de alucinación acústica: al ser un modelo TTS, puede producir pronunciaciones incorrectas o artefactos en texto fuera de dominio; no hay métricas publicadas de Cycle-CER propias que cuantifiquen este riesgo.
- Dependencia de `trust_remote_code=True`: la carga del modelo requiere ejecutar código personalizado del repositorio, lo que implica revisar dicho código antes de usarlo en producción.
- Datos de entrenamiento limitados: ~17,9 horas totales de Common Voice, con clips de longitud media de 3,1–3,7 s, lo que puede limitar la naturalidad en textos largos o estilos prosódicos poco representados.
- Sin benchmarks completos: no hay resultados publicados de MOS, WER ni Cycle-CER propio, lo que dificulta comparar su calidad objetiva frente a alternativas.
- Sesgos: no se documentan análisis de sesgo en la información disponible; el modelo refleja las características de la voz y el corpus de Common Voice utilizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agbalu/Matoub-82M
- Licencia del modelo: https://huggingface.co/agbalu/Matoub-82M/blob/main/LICENSE-MODEL
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Sucesor basado en códec: https://huggingface.co/agbalu/Matoub-4B
- Modelo de transcripción para evaluación: https://huggingface.co/agbalu/Fadhma-300M
- Modelo de transliteración: https://huggingface.co/agbalu/Juba-27M
- Modelo de restauración de mayúsculas: https://huggingface.co/agbalu/Belaid-31M
- Modelo de normalización ortográfica: https://huggingface.co/agbalu/Boulifa-48M
- Contacto para acuerdos comerciales: abderahmane.ainouche.ai@gmail.com
