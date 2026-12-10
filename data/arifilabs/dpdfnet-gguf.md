# ArifiLabs/DPDFNet-GGUF

## Resumen

DPDFNet-GGUF es la conversión a formato GGUF del modelo de supresión de ruido DPDFNet desarrollado originalmente por Ceva-IP, publicada por ArifiLabs para su motor de inferencia nativo en C++20 sobre ggml, llama-voice.cpp. No se trata de un modelo de lenguaje, sino de un modelo de mejora de voz (speech enhancement) que opera como pipeline audio-to-audio: recibe una señal de voz contaminada por ruido y devuelve la misma señal con el ruido atenuado, preservando la inteligibilidad y evitando artefactos metálicos o de "bajo el agua".

El modelo resuelve un problema concreto de la cadena de voz local: limpiar audio de micrófono antes de pasarlo a un sistema de reconocimiento de voz (STT), a un asistente por voz o a una grabación de podcast. Su relevancia práctica radica en que funciona íntegramente en CPU sin VRAM (0 MiB), con velocidades declaradas de entre 15x y 184x en tiempo real según la variante, y con un tamaño por fichero de entre 2,4 y 4,2 MiB. Esto lo hace desplegable en dispositivos de borde, Raspberry Pi o portátiles modestos.

El repositorio incluye cinco variantes cuantizadas en Q8_0: tres a 16 kHz (baseline, dpdfnet2 y dpdfnet8) y dos de banda completa a 48 kHz (dpdfnet2-48khz-hr y dpdfnet8-48khz-hr). El modelo base cuenta con aproximadamente 2,15 millones de parámetros, lo que confirma que es un modelo extremadamente compacto orientado a latencia y huella mínimas más que a calidad de estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DPDFNet (red neuronal de predicción/enmascaramiento espectral; detalles de capas no disponibles) |
| Parametros totales | 2.150.319 (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa audio por tramas; ventana no especificada) |
| Tipos de cuantizacion | Q8_0 (cinco variantes) |
| Idiomas soportados | en (ingles; el modelo es agnóstico al idioma en la práctica, pero la model card solo declara ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Frecuencias de muestreo | 16 kHz (tres variantes) y 48 kHz (dos variantes) |
| Tamano por fichero | 2,4 a 4,2 MiB |
| Pipeline | audio-to-audio (speech enhancement / denoise) |

## Arquitectura y entrenamiento

DPDFNet es un modelo de supresión de ruido que trabaja sobre representaciones espectrales tipo ERB (Equal Rectangular Bandwidth): la model card describe el modo estándar como una "máscara neural ERB agresiva". El modelo base procede de Ceva-IP y ArifiLabs solo realiza la conversión a GGUF y la integración en su motor llama-voice.cpp; no se documenta en la información disponible el número de tokens, la composición del dataset de entrenamiento ni si hubo etapas de ajuste fino con RLHF o DPO, algo por otra parte poco habitual en modelos de audio.

La innovación destacable no está en el modelo en sí, sino en el empaquetado: es la primera conversión nativa a C++20 + ggml de DPDFNet, lo que permite ejecutarlo sin Python ni dependencias de PyTorch. La variante "Natural Mode" del motor aplica un procesado adicional que, según el autor, aporta +3,0 dB de SI-SDR, +5,2 dB de claridad en banda alta y -50 dB de reducción de aire de sala respecto al modo estándar. Las cinco variantes cubren dos regímenes de frecuencia (16 kHz para telefonía y wake-word, 48 kHz para banda completa) y tres niveles de capacidad (baseline, 2 y 8).

## Capacidades

- Supresión de ruido de banda ancha: elimina ventiladores de cocina, zumbido de aire acondicionado (AC hum) y ruido de sala según los ejemplos de la model card.
- Mejora de voz para STT: declarado 3,4% de WER sobre ruido de ventilador a -6 dB usando dpdfnet8.
- Procesado a 16 kHz para pipelines de voz telefónica y detección de palabra de activación.
- Procesado a 48 kHz de banda completa para podcast, broadcast y grabación de micrófono.
- Modo estándar (máscara ERB agresiva) y modo natural (--denoise-natural) con menor agresividad espectral.
- Ejecución en CPU pura sin VRAM, integrable en dispositivos de borde.
- No soporta tool calling, agentes, visión ni razonamiento multi-paso: es un modelo audio-audio especializado.

## Casos de uso

- Limpieza previa a STT en asistentes locales: se pasa el audio del micrófono por dpdfnet8-q8_0 antes de enviarlo a un modelo de transcripción como Cohere-Transcribe-2.0-Nano, reduciendo el WER en entornos ruidosos (cocina, oficina compartida).
- Detección de palabra de activación (wake word): dpdfnet-baseline-q8_0 a 184x tiempo real en CPU permite limpiar la señal continua antes del detector openWakeWord sin consumir GPU.
- Grabación de podcast y locución: dpdfnet8-48khz-hr-q8_0 con --denoise-natural limpia tomas de micrófono de banda completa manteniendo el timbre de la voz.
- Reuniones y videollamadas: integración en el pipeline de captura para atenuar ventiladores de portátil y aire acondicionado antes de codificar el audio.
- Domótica y smart home: bundle llama-voice-gguf con denoiser, STT y wake word ejecutándose de forma continua en un mini-PC o Raspberry Pi sin GPU.
- Postproducción de audio de campo: limpieza de grabaciones con ruido HVAC o de sala antes de una edición manual, dado el bajo coste computacional de procesar horas de audio.
- Telefonía y call centers: preprocesado a 16 kHz de audio de cliente para mejorar la transcripción automática de llamadas.

## Benchmarks y rendimiento

La información disponible no incluye una tabla formal de benchmarks (MMLU, HumanEval, etc. no aplican). Los únicos datos de rendimiento declarados por el autor son:

| Metrica | Valor declarado |
|---|---|
| Velocidad dpdfnet-baseline (16 kHz) | 184x tiempo real en CPU |
| Velocidad dpdfnet2 (16 kHz) | 76x tiempo real en CPU |
| Velocidad dpdfnet8 (16 kHz) | 35x tiempo real en CPU |
| Velocidad dpdfnet2-48khz-hr | 35x tiempo real en CPU |
| Velocidad dpdfnet8-48khz-hr | 15x tiempo real en CPU |
| WER de STT con dpdfnet8 sobre ruido de ventilador a -6 dB | 3,4% |
| Mejora en Natural Mode (frente a estandar) | +3,0 dB SI-SDR, +5,2 dB claridad en banda alta, -50 dB aire de sala |

No se han publicado resultados de benchmarks comparativos con otros denoisers en la información disponible.

## Requisitos de hardware

- VRAM: 0 MiB en todas las variantes; la inferencia es exclusivamente en CPU.
- RAM: despreciable; los ficheros GGUF ocupan entre 2,4 y 4,2 MiB y el motor carga pesos mínimos.
- GPU recomendadas: no aplica; no requiere GPU. Puede ejecutarse en cualquier CPU x86-64 o ARM moderna.
- Cabe en cualquier dispositivo: Raspberry Pi, mini-PC, portátil de gama baja, routers con CPU capaz.
- Despliegue: motor ArifiLabs/llama-voice.cpp mediante el binario llama-voice-cli (descarga de modelos con --download y procesado con --denoise). No se documenta soporte en vLLM, llama.cpp estándar, Ollama o TGI, ya que es un fork específico para voz.
- Latencia y throughput: entre 15x y 184x tiempo real según variante, lo que implica latencias de decenas de milisegundos por segundo de audio procesado en CPU convencional.

## Comparativa con modelos similares

| Modelo | Parametros | Frecuencia | Licencia | Ejecucion | Notas |
|---|---|---|---|---|---|
| DPDFNet-GGUF (este) | 2,15 M | 16/48 kHz | Apache-2.0 | CPU, 0 VRAM | Conversion GGUF para llama-voice.cpp |
| Ceva-IP/DPDFNet (base) | 2,15 M | 16/48 kHz | Apache-2.0 | Requiere framework original | Modelo upstream sin empaquetar |
| Denoisers clasicos (p. ej. RNNoise) | no disponible | 48 kHz tipicamente | BSD/varias | CPU | No se dispone de comparacion directa en la informacion |

No se dispone de datos comparativos de rendimiento (SI-SDR, PESQ, WER) frente a RNNoise, DeepFilterNet u otros denoisers en la información proporcionada; la comparativa se limita a parámetros, licencia y modo de ejecución.

## Limitaciones y advertencias

- Modelo especializado en audio: no genera texto, no razona y no soporta tool calling; no debe evaluarse como un LLM.
- Idioma declarado: solo inglés en la model card, aunque el denoising es en gran medida independiente del idioma; no hay validación multilingüe documentada.
- Riesgo de artefactos: el modo estándar aplica una máscara ERB agresiva que puede introducir coloración espectral; el autor recomienda Natural Mode para preservar timbre.
- Sin benchmarks independientes: los datos de velocidad, WER y SI-SDR provienen del propio autor y no han sido replicados externamente.
- Dependencia de motor: requiere llama-voice.cpp; no es directamente cargable en llama.cpp estándar ni en Ollama, lo que limita la portabilidad.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Ceva-IP/DPDFNet y de los datos de entrenamiento originales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario inexistentes.
- No disponible información sobre sesgos, robustez frente a ruidos no vistos ni comportamiento en dominios distintos de voz humana.

## Enlaces

- Hugging Face: https://huggingface.co/ArifiLabs/DPDFNet-GGUF
- Modelo base: https://huggingface.co/Ceva-IP/DPDFNet
- Motor: https://github.com/ArifiLabs/llama-voice.cpp
- STT complementario: https://huggingface.co/ArifiLabs/Cohere-Transcribe-2.0-Nano-GGUF
- Wake word complementario: https://huggingface.co/ArifiLabs/openWakeWord-GGUF
- Bundle smart home: https://huggingface.co/ArifiLabs/llama-voice-gguf
