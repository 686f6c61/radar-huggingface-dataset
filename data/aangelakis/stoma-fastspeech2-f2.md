# aangelakis/stoma-fastspeech2-F2

## Resumen

STOMA voice F2 es un modelo de síntesis de voz (text-to-speech) para griego moderno, desarrollado por el autor de Hugging Face `aangelakis`, que combina un modelo acústico FastSpeech2 con un vocoder HiFi-GAN. Se trata de una voz femenina obtenida mediante ajuste fino (finetune) del modelo base `aangelakis/stoma-fastspeech2-F`, entrenado a partir de grabaciones de estudio del corpus STOMA.

El modelo resuelve la generación de audio inteligible en griego moderno a partir de texto con fonemas de espeak-ng, con una salida mono a 22.050 Hz. Con 51,08 millones de parámetros en total y un tamaño de repositorio de 0,2 GB, es un modelo ligero y desplegable en hardware modesto, lo que lo hace relevante para aplicaciones de accesibilidad, lectores de pantalla y asistentes de voz en griego.

La ficha se apoya en la información publicada en la model card y en los metadatos del repositorio de Hugging Face; los datos no disponibles se indican explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastSpeech2 (modelo acústico) + HiFi-GAN (vocoder) |
| Parametros totales | 51,08 M (FastSpeech2: 37,16 M; generador HiFi-GAN: 13,93 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS no autoregresivo, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | griego moderno (el) |
| Licencia | CC BY 4.0 |
| Formato de pesos | pesos de ESPnet (repositorio de 0,2 GB; no se especifica safetensors ni GGUF) |

Datos adicionales de la model card: entrada de fonemas de espeak-ng en griego con marcas de acento; salida de audio mono a 22.050 Hz; datos de entrenamiento de 1.301 clips y 1:27:38 de voz leída; F0 media de 187,29 Hz.

## Arquitectura y entrenamiento

El modelo acústico es FastSpeech2, un transformer no autoregresivo que predice mel-espectrogramas a partir de fonemas, con duraciones derivadas de un profesor Tacotron2. El vocoder es un generador HiFi-GAN entrenado con la hablante principal femenina. El modelo F2 se obtiene por ajuste fino desde el modelo base F, que a su vez se entrenó desde cero con 4.674 clips y 7:46:21 de audio.

Los datos de entrenamiento de F2 son 1.301 clips con 1:27:38 de voz leída procedentes del corpus STOMA, un corpus multi-hablante de griego. La model card no detalla el número de tokens ni si hubo etapas de RLHF o DPO, algo esperable en un modelo TTS no generativo de texto. La innovación técnica destacable es el uso de duraciones destiladas de Tacotron2 en FastSpeech2 y el ajuste fino rápido de voces adicionales a partir de un modelo base ya entrenado.

## Capacidades

- Síntesis de voz en griego moderno a partir de texto, con salida de audio mono a 22.050 Hz.
- Conversión de texto a fonemas mediante espeak-ng en griego, con marcas de acento.
- Generación de audio con prosodia basada en duraciones predichas por el modelo acústico.
- Voz femenina con F0 media de 187,29 Hz.
- Integración en Python mediante la librería ESPnet (`Text2Speech`) y `parallel_wavegan`.
- No dispone de tool calling, function calling, capacidades de agente ni razonamiento multi-paso.
- No dispone de capacidades multilingües: solo griego moderno.
- No dispone de visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Lectores de pantalla y accesibilidad: el modelo puede convertir texto en griego en audio inteligible para personas con discapacidad visual, con un coste computacional bajo gracias a sus 51,08 M de parámetros.
- Atención al cliente automatizada en griego: puede generar respuestas habladas para IVR y asistentes telefónicos, aunque limitado a voz leída y no conversacional.
- Locución de contenidos educativos: permite narrar materiales didácticos en griego moderno a partir de texto, con la ventaja de ser un modelo ligero desplegable en servidores modestos.
- Generación de avisos y anuncios públicos: útil para producir mensajes de megafonía o notificaciones en griego con una voz consistente.
- Prototipado de aplicaciones TTS: sirve como base para experimentar con ajuste fino de nuevas voces a partir del modelo F, como demuestra la propia existencia de F2.
- Investigación en síntesis de voz: el modelo y el corpus STOMA permiten reproducir experimentos de FastSpeech2 con vocoder HiFi-GAN en griego.
- Automatización de audiolibros o pódcast de nicho: puede narrar textos largos en griego leído, aunque no es adecuado para interpretación emocional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, coherente con un modelo de 51,08 M de parámetros y un repositorio de 0,2 GB; no se proporciona una cifra exacta en la model card.
- GPU recomendadas: no disponible; por el tamaño del modelo, cualquier GPU consumer moderna debería ser suficiente, aunque no se confirma en la documentación.
- Cabe en GPU consumer: sí, por el tamaño de los pesos (204,71 MB en disco), aunque no se especifica el modelo concreto.
- Opciones de despliegue: inferencia en Python con ESPnet (`espnet2.bin.tts_inference.Text2Speech`), `parallel_wavegan`, `phonemizer`, `pyworld`, `soundfile` y `espeak-ng`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| STOMA F2 (este modelo) | 51,08 M | no aplica | sin benchmarks publicados | CC BY 4.0 | Hugging Face, librería ESPnet |
| STOMA F1 | no disponible (misma arquitectura) | no aplica | sin benchmarks publicados | CC BY 4.0 | Hugging Face, librería ESPnet |
| STOMA M1 / M2 | no disponible (misma arquitectura) | no aplica | sin benchmarks publicados | CC BY 4.0 | Hugging Face, librería ESPnet |
| STOMA F (base) | no disponible (misma arquitectura) | no aplica | sin benchmarks publicados | CC BY 4.0 | Hugging Face, librería ESPnet |

Las alternativas más directas son las otras cinco voces del mismo autor (F, M, F1, M1, M2), con la misma arquitectura FastSpeech2 + HiFi-GAN y licencia CC BY 4.0. F2 se distingue por ser una voz femenina con F0 media de 187,29 Hz, ajustada desde F con 1.301 clips y 1:27:38 de audio. No se dispone de benchmarks comparativos entre ellas ni frente a otros sistemas TTS en griego.

## Limitaciones y advertencias

- Solo griego moderno: palabras en inglés, abreviaturas y números inusuales pueden pronunciarse incorrectamente.
- Entrenado con voz leída, por lo que no es adecuado para entrega conversacional ni altamente emocional.
- La voz pertenece a una hablante real: no debe usarse para suplantar identidades ni para engañar, y conviene indicar que el audio es sintético al compartirlo.
- Riesgo de alucinación no aplica en el sentido habitual de modelos de lenguaje, pero sí existe riesgo de pronunciación errónea en entradas fuera de dominio.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución; es necesario citar el corpus STOMA según el BibTeX de la model card.
- Caveat de producción: requiere `espeak-ng` instalado y, en Windows, configurar `PHONEMIZER_ESPEAK_LIBRARY` con la ruta de `libespeak-ng.dll`.
- La model card advierte de un parche necesario en `scipy.signal.kaiser` para compatibilidad con `parallel_wavegan`.
- No se documentan cuantizaciones ni formatos alternativos de pesos, lo que limita opciones de despliegue fuera de ESPnet.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aangelakis/stoma-fastspeech2-F2
- Modelo base F: https://huggingface.co/aangelakis/stoma-fastspeech2-F
- Voz F1: https://huggingface.co/aangelakis/stoma-fastspeech2-F1
- Voz M: https://huggingface.co/aangelakis/stoma-fastspeech2-M
- Voz M1: https://huggingface.co/aangelakis/stoma-fastspeech2-M1
- Voz M2: https://huggingface.co/aangelakis/stoma-fastspeech2-M2
- Corpus STOMA: https://huggingface.co/datasets/aangelakis/STOMA
- espeak-ng: https://github.com/espeak-ng/espeak-ng
- Cita del corpus: Raptakis et al., "STOMA: A Multi-Speaker Greek Speech Corpus", Language Resources and Evaluation, Springer, 2026 (aceptado para publicación).
