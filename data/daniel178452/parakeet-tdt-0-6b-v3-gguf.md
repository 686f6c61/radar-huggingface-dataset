# Daniel178452/parakeet-tdt-0.6b-v3-gguf

## Resumen

Parakeet TDT 0.6B v3 en GGUF es una conversión del modelo de reconocimiento automático del habla (ASR) Parakeet TDT 0.6B v3 de NVIDIA, empaquetado en formato GGUF para su ejecución con el motor transcribe.cpp. El modelo original emplea una arquitectura FastConformer con decodificación TDT (Token-and-Duration Transducer) y cuenta con 627 millones de parámetros, lo que lo sitúa en la gama ligera de modelos ASR capaces de ejecutarse en CPU sin GPU dedicada.

Este repositorio concreto es una copia fiel, sin modificaciones, de la conversión realizada por handy-computer, publicada por Daniel178452 para garantizar la disponibilidad de la descarga en la aplicación de dictado por voz surr para KDE Plasma. El modelo cubre 25 idiomas europeos con detección automática de idioma, puntuación y capitalización, y está pensado para transcripción local, privada y sin conexión.

Su relevancia actual radica en que ofrece transcripción multilingüe de calidad razonable en hardware de consumo, con un único fichero Q8_0 de 740 MB y un rendimiento medido de 7,5 veces tiempo real en la CPU de un Ryzen 7 4750U, lo que lo hace adecuado para aplicaciones de escritorio y dictado en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador TDT (Token-and-Duration Transducer) |
| Parametros totales | 627.052.166 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico fichero publicado) |
| Idiomas soportados | bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, ru, sk, sl, es, sv, uk (25 idiomas europeos) |
| Licencia | CC-BY 4.0 |
| Formato de pesos | GGUF (fichero parakeet-tdt-0.6b-v3-Q8_0.gguf, 740 MB) |

## Arquitectura y entrenamiento

El modelo base es Parakeet TDT 0.6B v3 de NVIDIA, construido sobre una arquitectura FastConformer, una variante eficiente del transformer convolucional diseñada para audio, combinada con un decodificador TDT (Token-and-Duration Transducer). El decodificador TDT predice conjuntamente tokens y duraciones, lo que permite una alineación más eficiente que los transductores clásicos y reduce el coste computacional en la decodificación. El modelo tiene 627 millones de parámetros y está entrenado para transcripción multilingüe en 25 idiomas europeos con detección automática de idioma, puntuación y capitalización.

No se dispone en la información proporcionada de detalles sobre el número de horas de audio de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de ajuste fino como RLHF o DPO. La conversión a GGUF fue realizada por handy-computer para el motor transcribe.cpp, que difiere del formato NeMo original de NVIDIA; el repositorio de Daniel178452 es una copia idéntica con el mismo SHA-256, creada para asegurar la disponibilidad de la descarga en surr.

## Capacidades

- Transcripción de voz a texto (ASR) en 25 idiomas europeos: búlgaro, croata, checo, danés, neerlandés, inglés, estonio, finés, francés, alemán, griego, húngaro, italiano, letón, lituano, maltés, polaco, portugués, rumano, ruso, eslovaco, esloveno, español, sueco y ucraniano.
- Detección automática de idioma durante la transcripción.
- Puntuación y capitalización automáticas en la salida.
- Funcionamiento totalmente local y sin conexión a internet.
- Ejecución en CPU sin necesidad de GPU dedicada.
- Soporte de entrada de audio en WAV mono a 16 kHz (el motor transcribe.cpp lee este formato; para otros formatos se requiere conversión previa con ffmpeg).
- Generación de subtítulos en formato SRT mediante la interfaz de línea de comandos de surr.
- No dispone de tool calling, function calling, capacidades de agente, visión ni audio más allá de la transcripción.

## Casos de uso

- Dictado por voz en el escritorio: la aplicación surr integra este modelo en su modo Local; el usuario mantiene pulsada la tecla Pausa, habla y el texto se pega en la posición del cursor, sin que el audio salga del ordenador. Es adecuado por su bajo consumo de recursos y su funcionamiento en CPU.
- Transcripción de reuniones y notas de voz: desde la terminal, `surr --transcribe meeting.mp3 --provider local --model parakeet-tdt-0.6b-v3-q8_0 --language pt --output meeting.srt` genera subtítulos SRT de un fichero de audio o vídeo, útil para documentar reuniones sin subir datos a servicios en la nube.
- Subtitulado de vídeo multilingüe: al soportar 25 idiomas europeos con detección automática, permite generar subtítulos para contenido en distintos idiomas sin cambiar de modelo, lo que simplifica pipelines de accesibilidad.
- Transcripción privada en entornos sanitarios o legales: al ejecutarse completamente en local, cumple requisitos de confidencialidad donde no está permitido enviar audio a APIs externas; el modelo cabe en un fichero de 740 MB y corre en CPU.
- Integración en aplicaciones de escritorio KDE Plasma: surr lo utiliza como modelo de catálogo descargable con verificación SHA-256 y reanudación de descargas, lo que facilita su distribución como dependencia opcional en paquetes `.deb`.
- Procesamiento por lotes de archivos de audio: el motor transcribe.cpp permite invocar `transcribe-cli` sobre múltiples WAV de 16 kHz mono, adecuado para transcribir archivos de entrevistas o podcasts en una máquina sin GPU.
- Prototipado de ASR en investigación: con 627 millones de parámetros y licencia CC-BY 4.0, sirve como línea base ligera para experimentos de reconocimiento de habla multilingüe en hardware modesto.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| WER en portugués brasileño (media de tres conjuntos medidos por surr) | 13,64 % |
| Velocidad en CPU (Ryzen 7 4750U), medido por handy-computer | 7,5 veces tiempo real |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR. Tampoco se aportan cifras de WER para el resto de idiomas.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en modo CPU; el fichero Q8_0 ocupa 740 MB (705 MiB) y puede ejecutarse íntegramente en memoria RAM.
- GPU recomendadas: no se especifican; transcribe.cpp admite compilación con soporte Vulkan (`-DTRANSCRIBE_VULKAN=ON`) para aceleración por GPU, sin modelos concretos recomendados en la información disponible.
- Cabe en cualquier GPU de consumo con al menos 1 GB de memoria libre, aunque el caso de uso principal es CPU.
- Opciones de despliegue: transcribe.cpp (compilación con CMake, binario `transcribe-cli`), la aplicación surr (paquete `.deb` para Kubuntu) y descarga mediante Hugging Face CLI o curl. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato GGUF está adaptado específicamente a transcribe.cpp y no al formato NeMo de NVIDIA.
- Latencia y throughput: 7,5 veces tiempo real en la CPU de un Ryzen 7 4750U según la medición de handy-computer; no se aportan cifras para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Parakeet TDT 0.6B v3 (GGUF, este repo) | 627 M | no disponible | 25 europeos | CC-BY 4.0 | GGUF para transcribe.cpp |
| NVIDIA Parakeet TDT 0.6B v3 (original) | 627 M | no disponible | 25 europeos | CC-BY 4.0 | NeMo |
| Parakeet Ultra (GGUF, Moondream) | mismo tamano | no disponible | no disponible | no disponible | GGUF; version post-entrenada del mismo modelo con menor error segun la model card |

La información proporcionada solo permite comparar con el modelo original de NVIDIA y con Parakeet Ultra, citado en la propia model card como versión post-entrenada del mismo modelo con igual tamaño y menor error. No se dispone de datos de benchmarks comparativos con otros modelos ASR como Whisper.

## Limitaciones y advertencias

- Solo se publica una cuantización Q8_0; no hay variantes Q4, Q5 ni FP16 en este repositorio.
- El formato GGUF está pensado para transcribe.cpp y no es compatible con el formato NeMo de NVIDIA ni con motores como llama.cpp, vLLM u Ollama.
- La entrada debe ser WAV mono a 16 kHz; otros formatos requieren conversión previa con ffmpeg.
- El WER en portugués brasileño es del 13,64 %, lo que implica un nivel de error no despreciable en producción; no se aportan cifras para el resto de idiomas.
- No se dispone de información sobre sesgos, riesgo de alucinación específico ni limitaciones de contexto del modelo.
- La licencia CC-BY 4.0 permite uso comercial con atribución; es necesario citar a NVIDIA como autor del modelo y a handy-computer como autor de la conversión a GGUF.
- Este repositorio es una copia sin modificaciones del de handy-computer en la revisión `85ac09e`; cualquier actualización del modelo original no se reflejará automáticamente aquí.
- No se dispone de datos sobre rendimiento en GPU ni sobre latencia en otros procesadores distintos del Ryzen 7 4750U.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Daniel178452/parakeet-tdt-0.6b-v3-gguf
- Modelo original de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Conversión original a GGUF de handy-computer: https://huggingface.co/handy-computer/parakeet-tdt-0.6b-v3-gguf
- Motor transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Aplicación surr: https://github.com/DanielFreitasDev/surr
- Parakeet Ultra (GGUF): https://huggingface.co/Daniel178452/parakeet-ultra-gguf
- Model card en portugués de Brasil: https://huggingface.co/Daniel178452/parakeet-tdt-0.6b-v3-gguf/blob/main/README.pt-BR.md
- Licencia CC-BY 4.0: https://huggingface.co/Daniel178452/parakeet-tdt-0.6b-v3-gguf/blob/main/LICENSE
- Papers citados en los tags: arxiv:2509.14128, arxiv:2505.13404, arxiv:2304.06795, arxiv:2305.05084
