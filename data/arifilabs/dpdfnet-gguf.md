# ArifiLabs/DPDFNet-GGUF

## Resumen

DPDFNet-GGUF es la conversión a formato GGUF del modelo de supresión de ruido DPDFNet desarrollado originalmente por Ceva-IP, empaquetada por Arifi Labs para su motor de inferencia en C++ llama-voice.cpp. Se trata de un modelo de mejora de voz (speech enhancement) orientado a eliminar ruido de fondo —ventiladores de cocina, zumbidos de aire acondicionado, ruido de sala— de grabaciones de voz, operando en modo audio-a-audio. No es un modelo de lenguaje: es un denoiser neuronal especializado que procesa muestras de audio y devuelve audio limpio.

El paquete incluye cinco variantes del modelo base: tres para audio a 16 kHz (baseline, 2 y 8) y dos para 48 kHz de alta resolución (2 y 8), todas cuantizadas en Q8_0. Los tamaños oscilan entre 2,4 y 4,2 MiB por fichero, y el modelo base declara 2.150.319 parámetros totales. La propuesta de valor principal es la eficiencia extrema: procesa audio entre 15x y 184x en tiempo real sobre CPU pura, sin consumir VRAM, lo que lo hace apto para dispositivos embebidos, smart home y pipelines de voz en local.

La relevancia actual radica en su integración con un stack de voz local (STT, wake word, restauración de banda alta) y en la incorporación de un modo "Natural Mode v3" que reduce artefactos típicos de los denoisers agresivos (voz sumergida, sonido metálico) mediante regularización de ganancia por encima de 4,2 kHz y ecualización adaptativa. La licencia Apache-2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DPDFNet (red neuronal de supresión de ruido; detalles internos de capas no disponibles en la informacion proporcionada) |
| Parametros totales | 2.150.319 (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio, no de texto) |
| Tipos de cuantizacion | Q8_0 (unica publicada en el repo) |
| Idiomas soportados | en (ingles; el modelo opera sobre voz, el idioma afecta al material de entrenamiento) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (5 ficheros: baseline, 2 y 8 a 16 kHz; 2 y 8 a 48 kHz HR) |
| Frecuencias de muestreo | 16 kHz y 48 kHz (variantes HR) |
| Tamano por fichero | 2,4 a 4,2 MiB |
| VRAM requerida | 0 MiB (ejecucion en CPU) |
| Throughput | 15x a 184x tiempo real en CPU segun variante |
| Modelo base | Ceva-IP/DPDFNet |

## Arquitectura y entrenamiento

DPDFNet es un modelo de supresión de ruido de Ceva-IP del que la model card no detalla la arquitectura interna (número de capas, tipo de bloques, mecanismo de atención o convolución). Lo que sí se documenta es su comportamiento: aplica una máscara neural ERB (filtro de escala auditiva) sobre el espectro para atenuar componentes de ruido, con variantes optimizadas para 16 kHz y para 48 kHz de banda completa. La conversión de Arifi Labs a GGUF es la primera implementación nativa en C++20 + ggml del modelo original.

El entrenamiento original corresponde a Ceva-IP; la model card no aporta el número de tokens, la composición del dataset ni si hubo etapas de RLHF o ajuste fino supervisado. La innovación destacable no está en el entrenamiento sino en el post-procesado: el "Natural Mode v3" implementa una regularización de ganancia por encima de 4,2 kHz, una ecualización de inclinación adaptativa y una inyección de aire de sala a -58 dB, con el objetivo de preservar armónicos altos y evitar el efecto de voz "bajo el agua". Los datos de validación reportados incluyen DNSMOS P.835, PESQ, eSTOI y Bark-LSD.

## Capacidades

- Supresión de ruido de voz en tiempo real sobre audio mono, con variantes para 16 kHz y 48 kHz.
- Eliminación de ruido de banda ancha (ventiladores, HVAC, ruido de sala) con preservación de inteligibilidad.
- Modo estándar (máscara ERB agresiva) y modo natural (regularización de banda alta, ecualización adaptativa).
- Procesamiento audio-a-audio: entrada WAV ruidoso, salida WAV limpio.
- Ejecución en CPU sin VRAM, apto para dispositivos de bajos recursos.
- Integración con el ecosistema llama-voice.cpp (CLI, descarga de modelos, pipeline de voz).
- Complemento con LavaSR-v2-GGUF para restauración de armónicos por encima de 4 kHz.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un modelo de audio.

## Casos de uso

- Limpieza de pódcast y locución: la variante `dpdfnet8-48khz-hr-q8_0` procesa grabaciones de estudio a 48 kHz con el modo natural para eliminar ruido de sala y ventilación sin perder armónicos altos, manteniendo una inclinación espectral plana de ±0,3 dB.
- Preprocesado para STT: aplicar `dpdfnet8-q8_0` antes de un motor de reconocimiento de voz reduce la tasa de error de palabra (3,4% WER reportado sobre ruido de ventilador a -6 dB), lo que mejora la transcripción en entornos ruidosos.
- Atención al cliente y centros de llamadas: limpiar audio de operadores y clientes capturado con micrófonos de baja calidad antes de almacenarlo o analizarlo, con 35x tiempo real en CPU y sin coste de GPU.
- Dispositivos smart home y wake word: el modelo baseline a 16 kHz (184x tiempo real, 2,4 MiB) puede ejecutarse en un microcontrolador o SBC para acondicionar la señal de micrófono antes del detector de palabra de activación.
- Reuniones y videoconferencia en local: procesar pistas de audio de participantes con ruido doméstico (ventilador, aire acondicionado) en el propio dispositivo, sin enviar audio a la nube.
- Restauración de archivos de audio históricos: combinado con LavaSR-v2-GGUF, recuperar grabaciones de voz con ruido de fondo y banda alta degradada, restaurando armónicos por encima de 4 kHz.
- Pipelines de voz embebidos: integrar en el stack llama-voice.cpp junto a Cohere-Transcribe-2.0-Nano y openWakeWord para construir un asistente de voz completamente local.

## Benchmarks y rendimiento

Los datos disponibles en la model card son métricas de calidad de audio y throughput, no benchmarks de NLP.

| Metrica | Valor | Condiciones |
|---|---|---|
| DNSMOS OVRL (entrada ruidosa) | 1,19 | Ruido de ventilador +5 dB, 48 kHz |
| DNSMOS OVRL (DPDFNet-8 48k estandar) | 3,13 | Rolloff de banda alta de -1,1 dB |
| DNSMOS OVRL (Natural Mode v3) | 3,17 | A 5 dB de SNR |
| DNSMOS SIG / BAK (Natural Mode v3) | 3,35 / 4,21 | A 5 dB de SNR |
| DNSMOS OVRL (Natural Mode v3) | 3,41 | A 10 dB de SNR |
| Bark-LSD (Natural Mode v3 vs estandar) | 11,78 vs 12,00 | Menor es mejor |
| WER STT tras denoise | 3,4% | DPDFNet-8 16 kHz, ruido de ventilador -6 dB |
| Throughput baseline 16 kHz | 184x tiempo real | CPU, 0 MiB VRAM |
| Throughput dpdfnet2 16 kHz | 76x tiempo real | CPU, 0 MiB VRAM |
| Throughput dpdfnet8 16 kHz | 35x tiempo real | CPU, 0 MiB VRAM |
| Throughput dpdfnet2 48 kHz HR | 35x tiempo real | CPU, 0 MiB VRAM |
| Throughput dpdfnet8 48 kHz HR | 15x a 19x tiempo real | CPU, 0 MiB VRAM |

## Requisitos de hardware

- VRAM: 0 MiB en todas las variantes; la inferencia es exclusivamente en CPU.
- Almacenamiento: entre 2,4 y 4,2 MiB por fichero GGUF, más el binario de llama-voice.cpp.
- GPU: no requiere GPU. El modo Vulkan se menciona solo para el modelo complementario LavaSR-v2 (310,9x tiempo real en Vulkan0), no para DPDFNet.
- CPU: cualquier procesador moderno es suficiente; el baseline alcanza 184x tiempo real y la variante de máxima calidad 48 kHz baja a 15x tiempo real, todavía holgado para uso en tiempo real.
- Consumer GPU: irrelevante, el modelo no las usa.
- Despliegue: llama-voice.cpp (CLI con `--denoise` y `--denoise-natural`). No se documenta soporte en vLLM, llama.cpp estándar, Ollama ni TGI, ya que es un modelo de audio y no de lenguaje.
- Latencia: no se reporta latencia absoluta; el throughput en tiempo real permite inferir latencias de decenas de milisegundos por fragmento en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Frecuencia | VRAM | Throughput CPU | Licencia | Formato |
|---|---|---|---|---|---|---|
| DPDFNet-GGUF (este) | 2,15 M (base) | 16 y 48 kHz | 0 MiB | 15x a 184x RT | Apache-2.0 | GGUF |
| Ceva-IP/DPDFNet (original) | 2,15 M | 16 y 48 kHz | no disponible | no disponible | Apache-2.0 | pesos originales (no disponible el formato exacto) |
| LavaSR-v2-GGUF (complementario) | no disponible | 48 kHz (restauracion) | 0 MiB en CPU | 153,8x RT CPU / 310,9x RT Vulkan0 | Apache-2.0 | GGUF |

No se dispone de datos de otros denoisers comparables (por ejemplo, RNNoise o DeepFilterNet) en la informacion proporcionada, por lo que no se incluyen cifras de comparacion con ellos.

## Limitaciones y advertencias

- Modelo exclusivamente de audio: no genera texto, no razona y no soporta tool calling ni agentes.
- Idioma de entrenamiento declarado: inglés; el rendimiento sobre otros idiomas no está documentado.
- El modo estándar introduce un rolloff de banda alta de -1,1 dB y puede producir voz apagada o metálica; el modo natural mitiga el problema pero no lo elimina por completo.
- Riesgo de sobre-suprimir componentes de voz en condiciones de SNR muy baja; los datos de validación se centran en ruido de ventilador y HVAC, no en ruidos no estacionarios complejos.
- La model card no documenta sesgos específicos ni evaluación sobre voces diversas (edad, género, acento).
- Aunque la licencia es Apache-2.0, conviene verificar la licencia del modelo base Ceva-IP/DPDFNet para uso comercial en producción.
- Dependencia del motor llama-voice.cpp: no hay soporte documentado en otros runners, lo que limita la portabilidad.
- La cuantización disponible es solo Q8_0; no se ofrecen variantes Q4 o Q5 para reducir aún más el tamaño.
- Las cifras de DNSMOS y Bark-LSD provienen del propio autor y no de una evaluación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/ArifiLabs/DPDFNet-GGUF
- Modelo base: https://huggingface.co/Ceva-IP/DPDFNet
- Motor de inferencia: https://github.com/ArifiLabs/llama-voice.cpp
- Modelo complementario de restauración: https://huggingface.co/ArifiLabs/LavaSR-v2-GGUF
- STT complementario: https://huggingface.co/ArifiLabs/Cohere-Transcribe-2.0-Nano-GGUF
- Wake word complementario: https://huggingface.co/ArifiLabs/openWakeWord-GGUF
- Bundle smart home: https://huggingface.co/ArifiLabs/llama-voice-gguf
