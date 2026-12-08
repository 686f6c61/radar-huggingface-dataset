# ahsankhizar/verivox-aasist-x

## Resumen

VeriVox AASIST-X es un contramedida de anti-suplantación de voz (voice anti-spoofing countermeasure) basado en la arquitectura AASIST, publicado por Ahsan Khizar como parte de la fase de investigación de la plataforma VeriVox. Su función es clasificar una grabación de audio de 16 kHz como voz genuina (bonafide) o sintética (spoof), lo que lo hace útil para detección de deepfakes de audio y seguridad en sistemas de verificación de locutor.

El modelo se entrena sobre la partición de entrenamiento del corpus ASVspoof 2019 Logical Access (LA) y reporta un EER global del 0,4974 % y un min t-DCF de 0,016415 sobre el protocolo de evaluación oficial (ataques A07 a A19). El checkpoint incluido pesa 1,19 MB, lo que refleja una red compacta orientada a inferencia ligera más que a un modelo generativo de gran escala.

Es relevante porque publica los pesos exactos junto con el código de arquitectura y la configuración, de modo que los resultados declarados son reproducibles. No es un modelo de lenguaje ni un sistema multimodal: es un clasificador binario de audio con una ventana de entrada fija de 64.600 muestras (aproximadamente 4,04 segundos a 16 kHz).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | AASIST con front-end SincNet y capas de graph attention espectro-temporales heterogéneas |
| Parametros totales | no disponible (checkpoint de 1,19 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de entrada fija de 64.600 muestras, unos 4,04 s a 16 kHz) |
| Tipos de cuantizacion | no disponible (se distribuye en FP32 como state_dict de PyTorch) |
| Idiomas soportados | no disponible (el modelo clasifica senal de audio, no texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch state_dict (`best.pth`) |

## Arquitectura y entrenamiento

La red sustituye el extractor de mel-espectrogramas habitual por un front-end SincNet que aprende filtros paso-banda directamente sobre la forma de onda cruda a 16 kHz. Las características resultantes alimentan capas de graph attention espectro-temporales heterogéneas, que modelan de forma conjunta las relaciones en los ejes de frecuencia y de tiempo. La entrada se fija en 64.600 muestras (unos 4,04 segundos) y la salida es un par de logits (bonafide / spoof), con una puntuación CM derivada del logit de la clase spoof.

El entrenamiento se realizó durante 100 épocas con tamaño de lote 24 sobre la partición de entrenamiento de ASVspoof 2019 LA, compuesta por waveforms crudos a 16 kHz. La model card no documenta el número total de tokens ni de horas de audio, la composición exacta del dataset más allá del corpus citado, ni si se aplicaron etapas de ajuste fino adicionales. Tampoco se detalla el uso de aumentación de datos, aunque la propia model card advierte que el modelo se entrenó con corpus de estudio limpios y puede sobrerreaccionar a reverberación de sala, compresión Opus y control automático de ganancia de micrófonos de teléfono.

## Capacidades

- Clasificación binaria de audio como voz genuina (bonafide) o sintética (spoof) a partir de waveforms de 16 kHz.
- Detección de ataques de síntesis de voz (TTS) y conversión de voz (VC), incluidos los 13 ataques no vistos del protocolo de evaluación LA (A07 a A19).
- Puntuación CM continua (logit) que permite umbralizar según el coste operativo; la model card indica un umbral calibrado de 2,238991.
- Inferencia sobre audio crudo sin extracción externa de mel-espectrogramas, gracias al front-end SincNet.
- Integración como módulo PyTorch independiente (`AASIST.py`) cargable con `torch.load` y `load_state_dict`.
- Uso en modo ensemble junto a un motor Wav2Vec2 en el despliegue de producción de VeriVox.
- No soporta tool calling, function calling, razonamiento multi-paso, generación de texto, visión ni audio generativo.

## Casos de uso

- Verificación de locutor con defensa anti-spoofing: el modelo se coloca como filtro previo a un sistema de reconocimiento de locutor para rechazar grabaciones sintéticas antes de autenticar, usando la puntuación CM umbralizada a 2,238991.
- Detección de deepfakes en notas de voz: análisis de clips de unos 4 segundos procedentes de mensajería, remuestreados a 16 kHz mono, para marcar audios generados por TTS o VC.
- Auditoría forense offline de grabaciones WAV sin comprimir: la model card sitúa este checkpoint como motor de investigación para reproducir benchmarks ASVspoof 2019 LA y revisar evidencias de audio.
- Reproducción de resultados académicos: permite verificar el EER del 0,4974 % y el min t-DCF de 0,016415 cargando los pesos incluidos y el fichero `ASVspoof2019_LA_t-DCF_EER.txt`.
- Filtrado en pipelines de datos de voz: descarte automático de muestras sintéticas en la construcción de corpus de entrenamiento para modelos de ASR o TTS.
- Ensemble en producción: combinación con representaciones Wav2Vec2 y rasgos prosódicos (micro-jitter de F0, crest factor dinámico) para obtener veredictos en menos de un segundo en navegador y móvil.
- Investigación en robustez: evaluación de la degradación del detector frente a reverberación, compresión de voz y AGC telefónico, documentada como limitación práctica por el autor.

## Benchmarks y rendimiento

Resultados declarados sobre el protocolo oficial de evaluación de ASVspoof 2019 LA (ataques A07 a A19):

| Metrica | Valor |
|---|---|
| EER global | 0,4974 % |
| Min t-DCF | 0,016415 |

| Attack ID | Sistema | EER (%) |
|---|---|---|
| A07 | Neural vocoder TTS | 1,671 |
| A08 | Neural waveform TTS | 0,058 |
| A09 | Vocoder TTS | 0,017 |
| A10 | End-to-end neural TTS | 2,241 |
| A11 | Griffin-Lim neural TTS | 0,261 |
| A12 | WaveNet neural TTS | 0,879 |
| A13 | Neural VC + waveform filtering | 0,058 |
| A14 | Statistical VC + neural vocoder | 0,326 |
| A15 | WaveNet voice conversion | 2,078 |
| A16 | Concatenative waveform TTS | 0,180 |
| A17 | Waveform-filtering VC | 0,635 |
| A18 | Non-parallel i-vector VC | 2,241 |
| A19 | Spectral-filtering VC | 0,424 |
| Global | 13 ataques LA no vistos | 0,497 |

No se han publicado en la información disponible comparaciones directas con otros checkpoints AASIST ni resultados en corpus distintos de ASVspoof 2019 LA.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el checkpoint ocupa 1,19 MB y la red es compacta, por lo que cabe en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos 2 GB de memoria es suficiente (GTX 1650, RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU consumer: sí, en la práctica totalidad de tarjetas actuales, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: PyTorch nativo mediante `AASIST.py` y `best.pth`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: la model card advierte que el pooling de graph attention sobre múltiples ventanas añade latencia notable en CPU sin GPU dedicada; no se publican cifras concretas de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto de entrada | EER (ASVspoof 2019 LA) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VeriVox AASIST-X | AASIST + SincNet | 64.600 muestras (4,04 s) | 0,4974 % | MIT | Pesos y código en Hugging Face |
| AASIST original (Jung et al., 2022) | AASIST | 64.600 muestras | no disponible en la informacion | no disponible | Repositorio de los autores |
| RawNet2 | CNN + GRU sobre audio crudo | variable | no disponible en la informacion | no disponible | Repositorio de los autores |
| Wav2Vec2 + clasificador (motor de produccion VeriVox) | Self-supervised + cabecera | variable | no disponible | no disponible | Uso interno en verivox.studio |

No se dispone de datos comparativos verificados en la información proporcionada para cuantificar diferencias frente a estos sistemas.

## Limitaciones y advertencias

- Entrenado exclusivamente con ASVspoof 2019 LA; la generalización a otros corpus, idiomas y condiciones acústicas no está validada.
- Degradación documentada por el autor ante reverberación de sala, compresión Opus de notas de voz y control automático de ganancia de micrófonos de teléfono.
- Requiere audio a 16 kHz mono; un remuestreo incorrecto desplaza los cortes de los filtros SincNet.
- Ventana de entrada fija de 64.600 muestras: los clips más cortos se rellenan por repetición y los más largos se truncan, lo que puede alterar la puntuación.
- Riesgo de falsos positivos y negativos inherente a un clasificador binario; el umbral 2,238991 está calibrado para el protocolo LA y puede no ser óptimo en otros dominios.
- No se documentan análisis de sesgo por género, edad, acento o idioma.
- El modelo no genera texto ni ofrece explicaciones; la interpretabilidad depende de técnicas externas (la model card menciona LIME en el motor de producción, no en este checkpoint).
- Licencia MIT: permite uso comercial y modificación, pero no se ofrece garantía ni soporte.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; ecosistema de validación externa muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahsankhizar/verivox-aasist-x
- Repositorio GitHub del autor: https://github.com/ahsankhizar5/verivox-ai
- Plataforma VeriVox: https://verivox.studio
