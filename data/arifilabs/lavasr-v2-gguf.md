# ArifiLabs/LavaSR-v2-GGUF

## Resumen

LavaSR v2 (GGUF) es la version cuantizada en formato GGUF de LavaSR, un modelo neuronal de restauracion de ancho de banda de voz que convierte audio de baja tasa de muestreo (por ejemplo, 24 kHz) en audio de 48 kHz. El modelo original lo desarrolla Yatharth Sharma (YatharthS/LavaSR) y esta conversion a GGUF la publica ArifiLabs para su uso con el runtime nativo en C++20 llama-voice.cpp.

Con solo 14,07 millones de parametros, el modelo esta disenado para extension de banda y superresolucion de voz con latencia muy baja: segun la model card, alcanza 310,9x tiempo real en Vulkan y 153,8x tiempo real en CPU pura con 0 MiB de VRAM en la cuantizacion Q8_0 (14,95 MiB). Esto lo hace relevante para aplicaciones en tiempo real como asistentes de voz, domotica o pipelines de TTS donde se necesita pulir audio de 24 kHz a 48 kHz en menos de 10 ms.

La ficha cubre la variante GGUF publicada por ArifiLabs; el modelo base es YatharthS/LavaSR, con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de superresolucion de audio (detalles de arquitectura interna no disponibles) |
| Parametros totales | 14.071.378 (14,07 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo audio-to-audio; no disponible) |
| Tipos de cuantizacion | F16 (27,13 MiB) y Q8_0 (14,95 MiB) |
| Idiomas soportados | No disponible (procesa audio, no texto) |
| Licencia | Apache-2.0 (pesos); runtime y scripts de conversion de Arifi Labs: MITNC-1.0 |
| Formato de pesos | GGUF (nativo para ggml / llama-voice.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (tipo de bloques, capas, mecanismo de atencion o convoluciones). Se sabe que es una red de 14,07 millones de parametros orientada a restauracion de ancho de banda y superresolucion de voz a 48 kHz, publicada originalmente por Yatharth Sharma en YatharthS/LavaSR. La variante de ArifiLabs es una conversion a GGUF para el runtime llama-voice.cpp, con dos ficheros: F16 (referencia casi sin perdida, correlacion 0,99985 respecto al original segun la model card) y Q8_0 (opcion recomendada para uso en vivo).

No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens o pasos de entrenamiento, ni sobre si se aplicaron tecnicas de RLHF o DPO (en un modelo audio-to-audio estos terminos no aplican directamente; no disponible). La model card menciona un parametro de corte `--tts-restore-cutoff-hz` de 8,5 kHz que preserva el timbre del hablante clonado al restaurar audio TTS de 24 kHz a 48 kHz.

## Capacidades

- Superresolucion de voz: convierte audio de 24 kHz a 48 kHz.
- Extension de ancho de banda: reconstruye frecuencias altas ausentes en la senal original.
- Procesamiento audio-to-audio en tiempo real con latencia inferior a 10 ms segun la model card.
- Preservacion de timbre del hablante mediante el corte configurable a 8,5 kHz.
- Ejecucion nativa en C++20 via ggml, sin dependencias de Python.
- Ejecucion en CPU pura (0 MiB de VRAM) o en GPU con Vulkan.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni vision.
- No se documentan capacidades multilingues (es un modelo de procesamiento de audio, no de texto).

## Casos de uso

- Pulido de salida TTS en asistentes de voz: un TTS que genera a 24 kHz puede pasar por LavaSR v2 para entregar audio a 48 kHz en menos de 10 ms, con 311x tiempo real en Vulkan, manteniendo el timbre del hablante gracias al corte de 8,5 kHz.
- Domotica y altavoces inteligentes: el modelo cabe en 14,95 MiB y corre en CPU sin VRAM, por lo que puede integrarse en dispositivos embebidos para mejorar la calidad de la voz de respuesta en tiempo real.
- Pipelines de voz conversacional: combinado con un modelo de denoising como DPDFNet-8 (mencionado en la model card), se puede construir una cadena de limpieza y reconstruccion de audio para chat de voz de baja latencia.
- Restauracion de grabaciones de voz de baja tasa de muestreo: audio telefonico o de reuniones grabado a 16-24 kHz puede reescalarse a 48 kHz para su publicacion o archivado.
- Post-procesado de audiolibros y podcasts generados por TTS: mejora la calidad percibida del audio sintetico antes de distribuirlo.
- Prototipado rapido en local sin Python: el quickstart de dos comandos con llama-voice-cli permite descargar el GGUF y restaurar un WAV sin instalar dependencias Python, adecuado para pruebas de concepto en equipos de desarrollo.
- Integracion en pipelines de produccion de audio: al ser un GGUF ejecutable con ggml, puede embeberse en aplicaciones C++ existentes que ya usen llama-voice.cpp.

## Benchmarks y rendimiento

La model card proporciona datos de rendimiento del runtime, no benchmarks academicos estandar:

| Metrica | Q8_0 | F16 |
|---|---|---|
| Tamano del fichero | 14,95 MiB | 27,13 MiB |
| Velocidad Vulkan (GPU) | 310,9x tiempo real (en caliente); 159,1x en frio | No disponible |
| Velocidad CPU pura | 153,8x tiempo real (en caliente); 91,8x en frio | No disponible |
| VRAM requerida | 0 MiB | No disponible |
| Correlacion con el original | No disponible | 0,99985 |

Datos adicionales de la model card (verificados en llama-voice.cpp v0.7.3): en el ejemplo de audio con ruido de ventilador a +5 dB (DNSMOS OVRL 1,08), tras DPDFNet-8 48 kHz Natural Mode v3 se obtiene DNSMOS OVRL 3,28, y tras DPDFNet-8 + LavaSR v2 48 kHz se obtiene DNSMOS OVRL 3,29.

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo de audio.

## Requisitos de hardware

- VRAM estimada: 0 MiB en CPU (Q8_0); el modelo completo ocupa 14,95 MiB en disco y cabe holgadamente en memoria RAM de cualquier dispositivo.
- GPU recomendadas: la model card cita Vulkan como backend GPU verificado; no se especifican modelos de GPU concretos.
- Cabe en cualquier GPU consumer: con 14,95 MiB, es viable en GPUs integradas, moviles o incluso sin GPU (CPU pura).
- Opciones de despliegue: llama-voice.cpp v0.7.3 (runtime nativo C++20 con ggml); el formato GGUF tambien es compatible con el ecosistema ggml/llama.cpp, aunque la model card solo verifica llama-voice.cpp.
- Latencia y throughput: menos de 10 ms por procesamiento segun la model card; 310,9x tiempo real en Vulkan y 153,8x en CPU (Q8_0, en caliente).
- Almacenamiento: menos de 30 MiB para ambos ficheros GGUF juntos.

## Comparativa con modelos similares

La model card menciona dos modelos hermanos de la misma coleccion de ArifiLabs, sin datos numericos detallados:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LavaSR v2 GGUF (este) | 14,07 M | No aplica | 310,9x RT Vulkan / 153,8x RT CPU, <10 ms | Apache-2.0 (pesos) | Hugging Face (ArifiLabs/LavaSR-v2-GGUF) |
| AP-BWE-GGUF | No disponible | No disponible | No disponible; orientado a mastering offline de maxima fidelidad | No disponible | Coleccion ArifiLabs Local Voice AI (GGUF) |
| Overtone-GGUF | No disponible | No disponible | No disponible; orientado a mastering offline de maxima fidelidad | No disponible | Coleccion ArifiLabs Local Voice AI (GGUF) |

La model card recomienda LavaSR v2 GGUF para casos de baja latencia en vivo (domotica, chat de voz) y AP-BWE-GGUF u Overtone-GGUF para mastering offline donde la fidelidad maxima prima sobre la velocidad inferior a 10 ms. No se dispone de comparativa con modelos de otras organizaciones.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: en modelos de superresolucion de audio, existe el riesgo de artefactos o reconstruccion erronea de frecuencias altas; la model card no documenta evaluaciones especificas de artefactos.
- Limitaciones de idioma: no disponibles; el modelo procesa audio, no texto, por lo que el idioma del hablante no se documenta.
- Restricciones de licencia: los pesos son Apache-2.0, lo que permite uso comercial; el runtime y los scripts de conversion de Arifi Labs usan MITNC-1.0, una licencia no comercial, por lo que el uso comercial del runtime debe revisarse por separado.
- El corte `--tts-restore-cutoff-hz` de 8,5 kHz es un parametro clave para preservar el timbre; valores distintos pueden alterar la voz clonada.
- La model card solo verifica el funcionamiento en llama-voice.cpp v0.7.3; no se garantiza compatibilidad con otras herramientas GGUF.
- Los datos de rendimiento (310,9x RT, <10 ms) provienen del autor y no de una evaluacion independiente.
- El repo tiene 649 descargas y 0 likes en el momento de la consulta; es un proyecto reciente (creado el 12 de diciembre de 2026).
- No se detalla la arquitectura interna ni el proceso de entrenamiento del modelo original, lo que limita la evaluacion tecnica en profundidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArifiLabs/LavaSR-v2-GGUF
- Modelo base (upstream): https://huggingface.co/YatharthS/LavaSR
- Runtime llama-voice.cpp v0.7.3: https://github.com/ArifiLabs/llama-voice.cpp/releases/tag/v0.7.3
- Comparador de audio en vivo: https://arifilabs.com/llama-voice-cpp/benchmarks.html
- Space interactivo en Hugging Face: https://huggingface.co/spaces/ArifiLabs/llama-voice-showcase
- Coleccion Local Voice AI (GGUF): https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Hub de producto: https://arifilabs.com/llama-voice-cpp/
