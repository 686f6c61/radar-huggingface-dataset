# ArifiLabs/DPDFNet-GGUF

## Resumen

DPDFNet-GGUF es la cuantización en formato GGUF del modelo de mejora de voz Ceva-IP/DPDFNet, un denoiser de audio extremadamente compacto (unos 2,15 millones de parámetros) publicado por ArifiLabs. El modelo original de Ceva IP es un supresor de ruido causal basado en bandas ERB y deep filtering, distribuido como pesos ONNX que requieren Python y ONNX Runtime; ArifiLabs lo ha recompilado a C++20 puro (AVX-512 VNNI, AVX2 y NEON) para su motor de audio `llama-voice.cpp`, eliminando la dependencia de Python.

El paquete incluye cinco checkpoints (16 kHz y 48 kHz, en variantes baseline, 2 y 8) tanto en Q8_0 como en F32, con tamaños que van de 2,4 MiB a 13,8 MiB. La relevancia práctica está en el coste: funciona en CPU pura con 0 MiB de VRAM, alcanzando tasas declaradas de 36,3x en frío y 83x en caliente a 16 kHz, y 17,9x a 48 kHz HR, lo que lo hace apto para limpieza de micrófono siempre activa en dispositivos de borde.

El repositorio incluye además un post-filtro propietario denominado Natural Mode v3 y filtrado adaptativo de STFT por tramas de 10 ms. El autor ha marcado el proyecto como archivo histórico: prevé sustituir `llama-voice.cpp` por un motor Vulkan llamado Sada, que pasará estos modelos pequeños a pesos F16/F32 sin pérdida y deprecará los ficheros Q8_0 y Q5_0 actuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Denoiser causal de dominio espectral: bandas ERB + deep filtering (DPDFNet) |
| Parametros totales | 2.150.319 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa audio por tramas causales de 10 ms) |
| Tipos de cuantizacion | Q8_0 y F32 (los ficheros F32 se describen como canónicos sin pérdida) |
| Idiomas soportados | Inglés (etiqueta de idioma del Hub: en); el modelo opera sobre señal de voz, no sobre texto |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con `llama-voice.cpp`) |

## Arquitectura y entrenamiento

DPDFNet es un supresor de ruido causal que combina un banco de filtros en escala ERB con una etapa de deep filtering, es decir, filtrado adaptativo por banda estimado con una red neuronal pequeña. El modelo base Ceva-IP/DPDFNet se distribuye originalmente como pesos ONNX; la versión de ArifiLabs mantiene la arquitectura y compila los cinco checkpoints (16 kHz y 48 kHz, en variantes baseline, 2 y 8) dentro de un único motor C++20 con rutas SIMD AVX-512 VNNI, AVX2 y NEON.

El procesado es causal y trabaja con tramas de 10 ms, con una atenuación adaptativa de STFT configurable en 0, 3,5 y 6,0 dB para casos de reconocimiento automático del habla. Sobre la salida del denoiser se aplica Natural Mode v3, un post-filtro que combina una métrica de SNR invariante a la fase, regularización de ganancia por encima de 4,2 kHz, ecualización adaptativa de inclinación y una inyección de "aire de sala" a -58 dB. No se han publicado en la información disponible detalles sobre el dataset de entrenamiento, el número de tokens o el uso de RLHF o DPO.

## Capacidades

- Supresión de ruido estacionario en voz: ventiladores, campanas de cocina, HVAC, ruido de carretera y de ducha.
- Procesado dual en 16 kHz (voz en vivo y ASR) y 48 kHz full-band (estudio).
- Funcionamiento causal en tiempo real con tramas de 10 ms.
- Atenuación adaptativa de STFT seleccionable (0 / 3,5 / 6,0 dB) orientada a ASR.
- Post-filtro Natural Mode v3 para preservar timbre y evitar el oscurecimiento del agudo.
- Filtro adaptativo de audio (`--audio-filter-adaptive`) que mantiene paso directo a 0 dB en salas limpias.
- Ejecución en CPU pura sin VRAM (0 MiB de GPU) con retroceso automático entre AVX-512 VNNI, AVX2 y NEON.
- No es un modelo de generación de texto: no dispone de tool calling, agentes ni razonamiento multilingüe.

## Casos de uso

- Limpieza de micrófono siempre activa en dispositivos de borde: con 2,4–4,2 MiB de pesos Q8_0 y 0 MiB de VRAM, el denoiser se mantiene residente en un dispositivo IoT o en un portátil de baja potencia y procesa la señal de entrada de forma continua a 83x tiempo real en CPU.
- Preprocesado para pipelines de ASR: la atenuación adaptativa de 10 ms y el filtro adaptativo de audio reducen la supresión excesiva de consonantes en campo lejano, lo que mejora la transcripción sin tocar el resto del pipeline.
- Grabación de voz en entornos domésticos ruidosos: un 48 kHz HR con Natural Mode v3 (DNSMOS OVRL 3,17 a 5 dB de ruido, 3,41 a 10 dB) sirve para limpiar tomas de podcast o notas de voz grabadas con ventilación o campana extractora activa.
- Limpieza de audio en tiempo real para llamadas y conferencias: el modo causal suma 10 ms de latencia, compatible con VoIP y con aplicaciones de captura de micrófono sin búfer adicional.
- Postproducción de vídeo y audio sin Python: el CLI de `llama-voice.cpp` permite un flujo de dos comandos (`--download` y `--denoise --denoise-natural`) para limpiar un WAV en una máquina sin entorno Python ni ONNX Runtime.
- Reconocimiento de voz a bordo de vehículos: el modelo cubre ruido de carretera y de ventilación con un footprint de pocos megas, apto para head units con presupuesto de cómputo y memoria muy ajustado.
- Archivado y normalización de audio histórico: processar grabaciones con ruido de fondo constante (hum de HVAC, ventiladores) como paso previo a la transcripción y al archivo.

## Benchmarks y rendimiento

| Métrica | Valor declarado |
|---|---|
| Velocidad CPU 16 kHz (cold / warm) | 36,3x / 83x tiempo real |
| Velocidad CPU 48 kHz HR | 17,9x tiempo real |
| Huella Q8_0 | 2,4 a 4,2 MiB de pesos, 0 MiB de VRAM |
| DNSMOS OVRL entrada ruidosa (+5 dB ventilador) | 1,19 |
| DNSMOS OVRL DPDFNet-8 48k estándar | 3,13 |
| DNSMOS SIG / BAK / OVRL Natural Mode v3 a 5 dB | 3,35 / 4,21 / 3,17 |
| DNSMOS OVRL Natural Mode v3 a 10 dB | 3,41 |
| Bark-LSD Natural Mode v3 vs estándar | 11,78 vs 12,00 |
| Inclinación espectral Natural Mode v3 | ± 0,3 dB |

Las cifras proceden de la model card del autor y están verificadas, según la misma, en `llama-voice.cpp v0.7.3`. La comparación frente a los otros 24 modelos del proyecto se publica en la página de benchmarks de ArifiLabs. No hay en la información disponible resultados de benchmarks MMLU, HumanEval o GSM8K, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM: 0 MiB; la inferencia es completamente en CPU.
- Memoria: 2,4 a 13,8 MiB de pesos según variante y cuantización (Q8_0 frente a F32).
- GPU: no se requiere ninguna; no se documenta ruta GPU en esta versión (la ruta GPU llegará con el motor Vulkan Sada).
- CPU: x86 con AVX-512 VNNI o AVX2, o ARM con NEON; el motor selecciona la ruta disponible.
- Cabe en cualquier dispositivo de consumo, incluidos microcontroladores con CPUs ARM modernas y portátiles de gama baja.
- Despliegue: `llama-voice.cpp` (CLI `llama-voice-cli`) es el único runtime documentado; no se listan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de audio-to-audio.
- Latencia y throughput: tramas causales de 10 ms; 36,3x en frío y 83x en caliente a 16 kHz, y 17,9x a 48 kHz HR, en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / tramas | Licencia | Runtime | Rendimiento declarado |
|---|---|---|---|---|---|
| ArifiLabs/DPDFNet-GGUF (Q8_0) | 2,15 M | 10 ms causal | Apache-2.0 | `llama-voice.cpp` (C++20, CPU) | 36,3x / 83x RT 16 kHz; 17,9x RT 48 kHz |
| Ceva-IP/DPDFNet (ONNX original) | 2,15 M | 10 ms causal | Apache-2.0 | ONNX Runtime + Python | No disponible en esta ficha |
| ArifiLabs/VoxLock-GGUF | No disponible | No disponible | No disponible | `llama-voice.cpp` | Enfocado a separación de voces concurrentes (TV, voz humana), no comparable en la misma métrica |
| Sada (motor Vulkan anunciado) | No disponible | No disponible | No disponible | Vulkan (clean-room) | No disponible; sustituirá a `llama-voice.cpp` con pesos F16/F32 |

La diferencia principal frente al modelo base es el runtime: DPDFNet-GGUF elimina Python y ONNX Runtime y añade Natural Mode v3, que el original no incluye. Frente a VoxLock, la propia model card indica que los denoisers estacionarios como DPDFNet conservan todas las voces humanas por diseño; VoxLock se plantea como complemento cuando hay una segunda voz o un televisor de fondo.

## Limitaciones y advertencias

- Deprecación anunciada: los ficheros Q8_0 y Q5_0 se marcarán como obsoletos cuando se publique Sada, que usará F16/F32 sin pérdida; el repositorio permanecerá como archivo histórico.
- No elimina voz humana concurrente: cualquier hablante adicional o una TV de fondo se conserva por diseño del modelo; para esos casos hay que combinarlo con VoxLock.
- Orientado a ruido estacionario: ventiladores, campanas, HVAC, carretera y ducha son el ámbito documentado; no hay evidencia en la información disponible sobre ruido impulsivo o no estacionario.
- Sesgos por idioma: la etiqueta del Hub es solo inglés; no hay evaluación publicada en castellano ni en otros idiomas.
- Riesgo de artefactos: el modo estándar presenta un rolloff de agudo de -1,1 dB según el autor; sin Natural Mode v3 el timbre puede oscurecerse.
- Métricas autopublicadas: los DNSMOS, PESQ, eSTOI y Bark-LSD proceden de la evaluación del propio autor, no de una revisión independiente.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar la cadena de licencias del modelo base Ceva-IP/DPDFNet, también Apache-2.0 según el Hub.
- Ficha del modelo en el Hub con 0 likes y 915 descargas: no hay validación de la comunidad recogida en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ArifiLabs/DPDFNet-GGUF
- Modelo base: https://huggingface.co/Ceva-IP/DPDFNet
- Benchmarks en vivo frente a 25 modelos: https://arifilabs.com/llama-voice-cpp/benchmarks.html
- Muestras de audio del repositorio: https://huggingface.co/ArifiLabs/DPDFNet-GGUF/resolve/main/samples/01_noisy_fan_48khz_5db.wav, https://huggingface.co/ArifiLabs/DPDFNet-GGUF/resolve/main/samples/02_dpdfnet8_48khz_standard.wav, https://huggingface.co/ArifiLabs/DPDFNet-GGUF/resolve/main/samples/03_dpdfnet8_48khz_natural_v3.wav
- Modelo hermano VoxLock-GGUF: no disponible (enlace no incluido en la información proporcionada)
