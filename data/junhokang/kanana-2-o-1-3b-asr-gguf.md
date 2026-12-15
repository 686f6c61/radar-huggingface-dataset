# JunhoKang/kanana-2-o-1.3b-asr-gguf

## Resumen

Kanana-2-o ASR GGUF es un empaquetado para inferencia local en Android del modelo multimodal kakaocorp/kanana-2-o-1.3b, orientado a reconocimiento automatico del habla (ASR) en coreano. Lo publica el usuario JunhoKang en Hugging Face y combina el decodificador de texto convertido a GGUF (cuantizacion Q4_K_M) con la torre de audio original en PyTorch, mas una libreria nativa `decoder.so` compilada sobre llama.cpp para aarch64.

El objetivo es ejecutar transcripcion de voz coreana completamente en un telefono (probado en un Samsung Galaxy Z Fold8 Ultra con Termux), sin conexion de red en tiempo de inferencia. Ademas del modo de transcripcion simple, incluye un modo de diarizacion de hablantes (`--diarize`) que etiqueta cada intervencion con un identificador de hablante y marcas temporales reutilizando el mismo conjunto de pesos.

Su relevancia radica en que demuestra un flujo de despliegue on-device de un modelo de ~1.455 millones de parametros en un dispositivo movil, con metricas medidas de tiempo real y memoria pico, y con una variante adicional para NPU Qualcomm Hexagon HTP v81 (Snapdragon 8 Elite Gen 5).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador de texto transformer (arquitectura `step35` en GGUF) con torre de audio multimodal; 32 capas en el decodificador |
| Parametros totales | 1.455.663.936 (segun metadatos del Hub) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32K tokens en el decodificador |
| Tipos de cuantizacion | Q4_K_M (decodificador GGUF); torre de audio en pesos PyTorch sin cuantizar |
| Idiomas soportados | Coreano (`ko`) |
| Licencia | Kanana Open License (`kanana-open-license`, etiqueta `other`) |
| Formato de pesos | GGUF (decodificador, 903 MB, 356 tensores) + PyTorch state dict (torre de audio, 254 MB) + libreria nativa `decoder.so` (aarch64) |

## Arquitectura y entrenamiento

El modelo base es kakaocorp/kanana-2-o-1.3b (revision `5112669c1f031c13c2e648c23fdaaa6e33ad88e3`), un modelo multimodal con torre de audio y decodificador de texto. En este empaquetado, el audio se procesa primero mediante la torre de audio de Kanana (pesos en `audio_pack/weights.pt`, con configuracion, filtros mel e ids de tokens de prompt en `prompt.json` y `prompts.json`) y despues el decodificador de texto cuantizado genera la transcripcion.

El decodificador se convirtio a GGUF con cuantizacion Q4_K_M (356 tensores, 32 capas, contexto de 32K) y se ejecuta mediante una libreria nativa `decoder.so` de 47 KB basada en llama.cpp, compilada para Android aarch64. El repositorio incluye scripts para recompilar (`build_decoder.sh`, `rebuild_so.sh`), re-descargar los pesos originales (`fetch_model.py`) y medir tiempo y memoria (`measure.py`). No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Reconocimiento automatico del habla en coreano a partir de audio, con salida de texto plano.
- Diarizacion de hablantes (`--diarize`): etiqueta cada intervencion con `speaker_N` y marcas temporales, usando el mismo conjunto de pesos que el modo normal.
- Procesamiento por fragmentos (`--chunk-length` de 1 a 60 segundos en modo normal; de 10 a 300 segundos en diarizacion).
- Limpieza conservadora de artefactos del decodificador en diarizacion (lineas duplicadas o solapadas), con opcion `--no-dedupe` para conservar la salida cruda.
- Ejecucion completamente on-device, sin red en tiempo de inferencia.
- Soporte de prompt de diarizacion en coreano o ingles (`--prompt-lang ko|en`).
- No se documentan capacidades de tool calling, agentes, vision, matematicas ni generacion de codigo en la informacion disponible.

## Casos de uso

- Transcripcion de clases y conferencias en coreano en el propio telefono: el modelo procesa clips de 30 segundos en ~45,8 segundos en un Galaxy Z Fold8 Ultra con Termux, lo que permite transcribir grabaciones largas por fragmentos sin enviar audio a la nube.
- Actas de reuniones con multiples participantes: el modo `--diarize` asigna hablantes y marcas temporales a cada intervencion, util para generar actas estructuradas de reuniones de hasta 120 segundos por ventana.
- Asistentes de voz offline en Android: al no usar red en inferencia, encaja en aplicaciones que requieren privacidad o funcionamiento sin conectividad, como notas de voz dictadas o comandos hablados.
- Subtitulado y transcripcion de contenido audiovisual coreano: el script `asr.py` acepta un fichero de audio y guarda la transcripcion en `out/<name>_KANANA.txt`, integrable en un flujo de postproduccion local.
- Investigacion en ASR on-device: el repositorio incluye `measure.py` para medir tiempo de reloj y RSS pico, lo que facilita reproducir y comparar experimentos de despliegue en movil.
- Despliegue en NPU Qualcomm: para dispositivos con Snapdragon 8 Elite Gen 5 (Hexagon HTP v81) existe una variante QNN con aplicacion Android instalable y tres variantes de decodificador (v4c, v4b, Full-FP16), segun se indica en el repositorio enlazado.
- Prototipado de diarizacion sin modelos adicionales: al reutilizar los mismos pesos, se puede anadir etiquetado de hablantes a un pipeline existente solo con los prompts de `prompts.json` y el codigo actualizado.

## Benchmarks y rendimiento

Rendimiento medido en Samsung Galaxy Z Fold8 Ultra (SM-F976N), Android 16, Termux, solo CPU:

| Prueba | Audio | Tiempo de reloj (incluye carga del modelo) | RSS pico |
|---|---|---|---|
| Clase en coreano | 30 s | 45,8 s | ~2,8 GB |
| Mismo clip repetido | 120 s | 164,8 s | ~2,8 GB |
| `--diarize` 60 s (un hablante) | 60 s | 111,8 s | 1,88 GiB |
| `--diarize` 120 s, 2 hablantes (4 cambios 0→1→0→1→0) | 120 s | 354,8 s | 2,40 GiB |
| Modo normal 30 s | 30 s | 39,8–51,0 s | ~2,4–2,8 GiB |

Throughput aproximado de 0,65–0,76× tiempo real en modo normal (una grabacion de 10 minutos tarda ~13–15 minutos). RTF de 1,86 en diarizacion de 60 s y 2,96 en diarizacion de 120 s con dos hablantes.

Calidad: en el clip de clase de 30 s la transcripcion es coreano fluido con errores ocasionales (una palabra corrupta y una duplicada en ~200 caracteres) y sin puntuacion. En la variante NPU QNN HTP v81 se reporta CER 0,00 % en real30/c16 y RTF 0,54–0,61 con el decodificador v4c.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: ~2,4–2,8 GB de RSS pico en modo normal en CPU; 1,88 GiB en diarizacion de 60 s y 2,40 GiB en diarizacion de 120 s con dos hablantes.
- GPU recomendadas: no disponible para GPU; el empaquetado esta orientado a CPU aarch64 (Android/Termux) y a NPU Qualcomm Hexagon HTP v81 (Snapdragon 8 Elite Gen 5) mediante el repositorio QNN enlazado.
- Cabe en GPU de consumo: no disponible; el diseno es on-device en movil.
- Opciones de despliegue: Termux en Android arm64 con `ffmpeg`, Python 3.13, `torch`, `numpy` y (solo para la ruta de respaldo) `transformers`; libreria nativa `decoder.so` basada en llama.cpp; scripts `kanana-asr`, `asr.py` y `mobile.py`; recompilacion con `build_decoder.sh` (requiere `cmake` y `clang++`).
- Latencia y throughput: 0,65–0,76× tiempo real en modo normal; RTF 1,33–1,70 en modo normal de 30 s; RTF 1,86–2,96 en diarizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kanana-2-o ASR GGUF (este) | 1.455.663.936 | 32K (decodificador) | Coreano | Kanana Open License | Hugging Face, empaquetado Android/Termux |
| kakaocorp/kanana-2-o-1.3b (base) | ~1,3B (segun el nombre) | No disponible | Coreano | Kanana Open License | Hugging Face |
| JunhoKang/kanana-2-o-1.3b-asr-qnn-htp-v81 | No disponible | No disponible | Coreano | No disponible | Hugging Face, app Android para NPU HTP v81 |

No se dispone de datos de benchmarks comparativos con otros modelos ASR en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta coreano (`--lang ko` es la unica opcion disponible actualmente).
- La transcripcion no incluye puntuacion y presenta errores ocasionales (palabras corruptas o duplicadas).
- En diarizacion, una interjeccion corta de otro hablante puede fusionarse en la linea del hablante principal.
- En diarizacion, las grabaciones mas largas que la ventana (120 s por defecto) se dividen en fragmentos: las marcas temporales son continuas, pero los identificadores `speaker_N` solo son consistentes dentro de cada fragmento.
- La limpieza de artefactos en diarizacion es conservadora y puede eliminar lineas; se listan en stderr y se puede desactivar con `--no-dedupe`.
- La licencia Kanana Open License no es una licencia open source estandar; es necesario revisar sus terminos antes de uso comercial.
- `decoder.so` es una compilacion para Android aarch64; para otras plataformas hay que recompilar con `build_decoder.sh`.
- El rendimiento medido corresponde a un dispositivo concreto (Galaxy Z Fold8 Ultra); en otros telefonos la latencia y el consumo de memoria pueden variar.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JunhoKang/kanana-2-o-1.3b-asr-gguf
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Variante NPU Qualcomm HTP v81: https://huggingface.co/JunhoKang/kanana-2-o-1.3b-asr-qnn-htp-v81
