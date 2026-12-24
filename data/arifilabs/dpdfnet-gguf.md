# ArifiLabs/DPDFNet-GGUF

## Resumen

DPDFNet-GGUF es la conversión a formato GGUF del modelo de reducción de ruido de voz Ceva-IP/DPDFNet, un denoiser causal ultraligero basado en filtrado profundo (deep filtering) y máscaras ERB. Lo publica ArifiLabs empaquetando cinco checkpoints cuantizados a Q8_0 (variantes de 16 kHz y 48 kHz) en un único motor C++20 con kernels AVX-512 VNNI, AVX2 y NEON dentro de su runtime llama-voice.cpp, eliminando la dependencia de Python y ONNX Runtime del modelo original.

El modelo resuelve la limpieza de audio en tiempo real con un coste computacional mínimo: los ficheros GGUF ocupan entre 2,4 MiB y 4,2 MiB y funcionan íntegramente en CPU con 0 MiB de VRAM, alcanzando hasta 83x tiempo real en 16 kHz y 17,9x en 48 kHz según las mediciones del autor. Incluye además un post-filtro propietario llamado Natural Mode v3 y atenuación adaptativa causal por frame de 10 ms (0, 3,5 y 6,0 dB) orientada a pipelines de ASR.

Es relevante ahora porque permite integrar reducción de ruido neuronal en entornos edge sin GPU y sin pila Python, algo poco habitual en modelos de speech enhancement, y porque el ecosistema GGUF, hasta ahora centrado en LLM, empieza a cubrir también modelos de audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Deep filtering causal con mascaras ERB (DPDFNet, original en ONNX), empaquetado como GGUF y ejecutado con motor C++20 propio (AVX-512 VNNI / AVX2 / NEON) |
| Parametros totales | 2.150.319 (metadatos del Hub para los pesos completos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; procesa audio por frames causales de 10 ms con STFT adaptativa |
| Tipos de cuantizacion | Q8_0 (unica cuantizacion publicada, en los cinco checkpoints) |
| Idiomas soportados | en (etiqueta de idioma del Hub; el modelo opera sobre senal de voz, no sobre texto) |
| Licencia | Apache-2.0 para los pesos; runtime llama-voice.cpp bajo MITNC-1.0 |
| Formato de pesos | GGUF |

Checkpoints incluidos en el repositorio:

| Fichero | Tamano | Uso recomendado |
|---|---|---|
| dpdfnet-baseline-q8_0.gguf | 2,4 MiB | Denoiser 16 kHz ultraligero para CPU de baja potencia |
| dpdfnet2-48khz-hr-q8_0.gguf | 3,1 MiB | Denoiser 48 kHz compacto de banda completa |
| dpdfnet2-q8_0.gguf | 2,8 MiB | Denoiser 16 kHz en tiempo real (0 MiB VRAM) |
| dpdfnet8-48khz-hr-q8_0.gguf | 4,2 MiB | Opcion recomendada para estudio 48 kHz (con Natural Mode v3) |
| dpdfnet8-q8_0.gguf | 3,9 MiB | Opcion recomendada por defecto para ASR y voz en directo a 16 kHz |

## Arquitectura y entrenamiento

El modelo base es Ceva-IP/DPDFNet, descrito por el autor de la conversión como un denoiser de voz causal ultraligero que combina máscaras ERB (Equivalent Rectangular Bandwidth) con deep filtering. El original se distribuye como pesos ONNX y requiere Python y ONNX Runtime; ArifiLabs ha recompilado los cinco checkpoints a GGUF Q8_0 y los ha integrado en un motor C++20 con rutas optimizadas para AVX-512 VNNI, AVX2 y NEON dentro de llama-voice.cpp v0.7.3.

Sobre esa inferencia, el runtime añade dos componentes propietarios: una atenuación STFT adaptativa causal por frame de 10 ms con tres niveles (0, 3,5 y 6,0 dB) pensada para ASR, y un post-filtro denominado Natural Mode v3 que aplica regularización de ganancia por SNR invariante a la fase, regularización de ganancia por encima de 4,2 kHz, EQ de inclinación adaptativa y ruido de sala a -58 dB. No se dispone de información sobre el dataset de entrenamiento, el número de tokens o las técnicas de ajuste del modelo original.

## Capacidades

- Eliminación de ruido estacionario y cuasiestacionario: ventiladores, campanas extractoras, HVAC, ruido de carretera, ducha y ruido de fondo de micrófono.
- Procesamiento de voz a dos frecuencias de muestreo: 16 kHz (voz y ASR) y 48 kHz (banda completa de estudio).
- Procesamiento causal en tiempo real con frames de 10 ms, apto para streaming y limpieza siempre activa de micrófono.
- Post-filtro Natural Mode v3 para preservar el timbre y reducir el efecto de supresión agresiva de la máscara neuronal.
- Modo de atenuación adaptativa para ASR (`--audio-filter-adaptive`), que mantiene salas limpias en paso directo a 0 dB.
- Ejecución 100 % en CPU con 0 MiB de VRAM, sin dependencias de Python ni ONNX Runtime.
- No es un modelo de generación de texto, razonamiento, código ni visión; no soporta tool calling ni agentes.
- No separa voces humanas superpuestas: el autor recomienda combinarlo con VoxLock-GGUF cuando hay otra voz o televisión de fondo.

## Casos de uso

- Limpieza continua de micrófono en videollamadas y reuniones: el checkpoint dpdfnet8-q8_0.gguf procesa a 83x tiempo real en CPU con 0 MiB de VRAM, por lo que puede ejecutarse en el propio portátil o en un equipo de sala sin GPU.
- Preprocesado de audio para sistemas ASR: la atenuación adaptativa de 0/3,5/6,0 dB y la preservación de consonantes en campo lejano reducen el WER en entornos ruidosos sin degradar salas limpias.
- Captura de voz en dispositivos edge e IoT: los ficheros de 2,4 a 3,9 MiB caben en microcontroladores con CPU ARM y NEON, lo que permite integrar el denoiser en firmware de auriculares, intercomunicadores o cámaras.
- Limpieza de grabaciones de campo o entrevistas a 48 kHz: dpdfnet8-48khz-hr-q8_0.gguf con Natural Mode v3 recupera voz enterrada en ruido de ventilador a +5 dB manteniendo una respuesta plana de ±0,3 dB.
- Postproducción de podcast y locución: el modo de estudio a 48 kHz con el post-filtro Natural Mode v3 evita el oscurecimiento de agudos típico de las máscaras agresivas (-1,1 dB de rolloff en modo estándar frente a la respuesta regularizada).
- Pipelines de transcripción masiva en servidor sin GPU: al ser binarios GGUF ejecutados por llama-voice-cli, se puede lanzar el denoising en lotes dentro de contenedores ligeros sin instalar Python ni ONNX Runtime.
- Telefonía y centros de llamadas: el procesamiento por frames causales de 10 ms encaja con la latencia de un flujo RTP en directo y filtra ruido de fondo de agente sin añadir latencia de bloque.

## Benchmarks y rendimiento

El autor publica métricas de calidad y de rendimiento para el checkpoint de 48 kHz con Natural Mode v3 frente al modo estándar, medidas con DNSMOS P.835, PESQ, eSTOI y Bark-LSD sobre una grabación de estudio con ruido de ventilador a +5 dB y +10 dB.

| Metrica | Entrada ruidosa | DPDFNet-8 48k estandar | DPDFNet-8 48k Natural Mode v3 |
|---|---|---|---|
| DNSMOS OVRL (5 dB) | 1,19 | 3,13 | 3,17 |
| DNSMOS SIG (5 dB) | no disponible | no disponible | 3,35 |
| DNSMOS BAK (5 dB) | no disponible | no disponible | 4,21 |
| DNSMOS OVRL (10 dB) | no disponible | no disponible | 3,41 |
| Bark-LSD | no disponible | 12,00 | 11,78 |
| Inclinacion espectral | no disponible | -1,1 dB de rolloff en agudos | ±0,3 dB |

Rendimiento medido en llama-voice.cpp v0.7.3:

| Escenario | Throughput | VRAM |
|---|---|---|
| 16 kHz en CPU (frio) | 36,3x tiempo real | 0 MiB |
| 16 kHz en CPU (caliente) | 83x tiempo real | 0 MiB |
| 48 kHz HR en CPU | 17,9x tiempo real (19x en la demo de 48 kHz) | 0 MiB |

No se han publicado resultados de benchmarks comparativos con otros denoisers (DeepFilterNet, RNNoise, Demucs) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 MiB; toda la inferencia ocurre en CPU.
- GPU recomendadas: no aplica; el modelo no requiere GPU.
- Cabe en cualquier CPU consumer: el autor reporta ejecución con AVX-512 VNNI, AVX2 y NEON; los binarios ocupan entre 2,4 y 4,2 MiB, por lo que también caben en ARM de gama baja.
- Opciones de despliegue: llama-voice.cpp (CLI `llama-voice-cli` con descarga integrada de los modelos) y, al ser GGUF, cualquier runtime compatible con el formato; no se documentan despliegues en vLLM, TGI ni Ollama.
- Latencia y throughput: procesamiento causal por frames de 10 ms; 36,3x tiempo real en frío y 83x en caliente a 16 kHz, y 17,9-19x a 48 kHz, todo en CPU.
- Almacenamiento: cada checkpoint pesa entre 2,4 y 4,2 MiB, con checksums SHA-256 publicados en SHA256SUMS.txt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / frame | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ArifiLabs/DPDFNet-GGUF | 2.150.319 | frames causales de 10 ms; 16 y 48 kHz | DNSMOS OVRL 3,17 a +5 dB; 83x RT CPU (16 kHz) | Apache-2.0 (pesos), MITNC-1.0 (runtime) | GGUF en Hugging Face, runtime llama-voice.cpp |
| Ceva-IP/DPDFNet (original) | 2.150.319 | frames causales de 10 ms; 16 y 48 kHz | mismas prestaciones de calidad sin el post-filtro Natural Mode | Apache-2.0 | ONNX en Hugging Face, requiere Python y ONNX Runtime |
| Otros denoisers neuronales (DeepFilterNet, RNNoise, Demucs) | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

La comparativa con otros denoisers no se puede completar porque no constan datos de benchmarks ni de especificaciones en la información disponible. El par directo es el modelo original de Ceva IP, del que esta conversión GGUF hereda pesos y arquitectura y al que añade ejecución nativa en C++ sin Python.

## Limitaciones y advertencias

- Diseñado solo para ruido estacionario o cuasiestacionario; elimina vocalizaciones humanas ajenas solo parcialmente, por lo que el autor recomienda VoxLock-GGUF para separar voces.
- El modo estándar aplica una máscara agresiva con un rolloff de -1,1 dB en agudos; en producción de audio conviene activar Natural Mode v3 para evitar un timbre apagado.
- El modo de atenuación fija (0/3,5/6,0 dB) puede suprimir en exceso consonantes en campo lejano si no se usa `--audio-filter-adaptive`.
- El idioma declarado en el Hub es inglés, aunque al operar sobre señal de voz no se documenta evaluación multilingüe; el rendimiento fuera de inglés no está verificado.
- La licencia de los pesos es Apache-2.0, permisiva para uso comercial, pero el runtime llama-voice.cpp y los scripts de conversión se distribuyen bajo MITNC-1.0, por lo que hay que revisar sus condiciones si se usa el motor en producto.
- El modelo no genera texto ni comprensión semántica; no debe emplearse como filtro para voz sintética o cantada, cuyo comportamiento no está evaluado.
- Los datos de calidad (DNSMOS, PESQ, eSTOI, Bark-LSD) proceden de una única grabación de demostración reportada por el autor, no de un conjunto de evaluación completo.
- El repositorio tiene 0,0 GB declarados y 0 likes en el momento de la consulta; la adopción real es todavía limitada.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/ArifiLabs/DPDFNet-GGUF
- Modelo original Ceva-IP/DPDFNet: https://huggingface.co/Ceva-IP/DPDFNet
- Runtime llama-voice.cpp v0.7.3: https://github.com/ArifiLabs/llama-voice.cpp/releases/tag/v0.7.3
- Comparador de audio en vivo: https://arifilabs.com/llama-voice-cpp/benchmarks.html
- Space de demostración: https://huggingface.co/spaces/ArifiLabs/llama-voice-showcase
- Colección completa de voice GGUFs: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Product hub del runtime: https://arifilabs.com/llama-voice-cpp/
- Muestras de audio de demostración: https://huggingface.co/ArifiLabs/DPDFNet-GGUF/resolve/main/samples/
