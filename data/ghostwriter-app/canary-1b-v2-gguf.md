# ghostwriter-app/canary-1b-v2-gguf

## Resumen

Canary-1b-v2-gguf es la conversión al formato GGUF del modelo nvidia/canary-1b-v2, un sistema de reconocimiento automático del habla (ASR) y traducción de voz (AST) desarrollado originalmente por NVIDIA. Esta versión, publicada por el usuario ghostwriter-app, está empaquetada para su uso con transcribe.cpp, una implementación en C++ pensada para inferencia local y eficiente sin dependencias de Python ni de frameworks de deep learning pesados.

El modelo resuelve dos tareas: transcripción de audio en 25 idiomas europeos y traducción de voz entre inglés y esos 24 idiomas restantes (en ambas direcciones). Se trata de una arquitectura multitask AED (Attention Encoder-Decoder) con un codificador FastConformer de 32 capas y un decodificador Transformer de 8 capas, sumando aproximadamente 980 millones de parámetros. La ventana de contexto de audio no está especificada en la información disponible, pero el modelo procesa segmentos de audio completos en modo offline (no streaming).

Su relevancia actual radica en que ofrece una alternativa ligera y desplegable en hardware de consumo (desde 735 MB en cuantización Q4_K_M) con una calidad competitiva: 1,91 % de WER en LibriSpeech test-clean con Q4_K_M, prácticamente idéntico al baseline F32 (1,92 %). Esto lo convierte en una opción atractiva para pipelines de transcripción locales, aplicaciones de escritorio y despliegues en entornos sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder multitask AED: FastConformer (32 capas) + Transformer decoder (8 capas) |
| Parametros totales | 980.046.848 (~980 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo offline, no streaming; procesa segmentos de audio completos) |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | 25: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, es, sv, ru, uk |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (para transcribe.cpp) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura encoder-decoder multitask AED. El codificador es un FastConformer de 32 capas, una variante eficiente del Conformer que reduce el coste computacional mediante subsampling y atención con profundidad variable. El decodificador es un Transformer de 8 capas que genera la secuencia de texto objetivo. El modelo base fue entrenado por NVIDIA; los detalles concretos sobre el número de tokens de audio, la composición del dataset y si se aplicaron técnicas de RLHF o DPO no están disponibles en la información proporcionada.

La innovación principal de esta ficha no reside en el modelo en sí, sino en su empaquetado: la conversión a GGUF permite ejecutar el modelo con transcribe.cpp en CPU (con soporte para Metal en macOS y Vulkan en Linux/Windows), eliminando la necesidad de NeMo, PyTorch o CUDA. La conversión fue validada numéricamente contra la referencia de NeMo en el commit db53eda de transcribe.cpp. El modelo no soporta streaming ni detección de idioma automática, y no expone timestamps a nivel de palabra o segmento en este port.

## Capacidades

- Transcripción automática del habla (ASR) en 25 idiomas europeos: búlgaro, croata, checo, danés, neerlandés, inglés, estonio, finés, francés, alemán, griego, húngaro, italiano, letón, lituano, maltés, polaco, portugués, rumano, eslovaco, esloveno, español, sueco, ruso y ucraniano.
- Traducción de voz (AST) desde inglés hacia los 24 idiomas restantes.
- Traducción de voz (AST) desde los 24 idiomas restantes hacia inglés.
- Procesamiento offline de audio en formato WAV mono a 16 kHz.
- No soporta streaming: el audio debe procesarse como segmento completo.
- No incluye detección automática de idioma: el idioma debe especificarse o inferirse externamente.
- No expone timestamps a nivel de palabra o segmento en esta versión del port.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje generativo, sino un sistema ASR/AST).

## Casos de uso

- Transcripción de reuniones y actas: el modelo puede procesar grabaciones completas en cualquiera de los 25 idiomas soportados y generar el texto correspondiente. Su tamaño reducido (735 MB en Q4_K_M) permite ejecutarlo localmente en un portátil sin conexión a internet, lo que resulta adecuado para entornos con requisitos de privacidad.

- Subtitulado automático de vídeo: integrado en un pipeline con ffmpeg para extraer el audio, convertir a WAV 16 kHz mono y transcribir con transcribe.cpp. Aunque no genera timestamps, puede combinarse con herramientas externas de alineación forzada para producir subtítulos sincronizados.

- Traducción de contenido audiovisual: para material en inglés que necesita subtítulos en cualquiera de los 24 idiomas europeos, o viceversa, el modelo realiza traducción de voz directa sin pasar por un sistema de traducción de texto intermedio, lo que reduce la latencia y la propagación de errores.

- Atención al cliente multilingüe: transcripción de llamadas o mensajes de voz en centros de soporte que operan en varios países europeos. El modelo cubre los principales idiomas de la UE y puede desplegarse en servidores sin GPU dedicada gracias a su bajo requisito de memoria.

- Investigación lingüística y corpus orales: transcripción de grabaciones de campo en lenguas europeas menos representadas (maltés, estonio, esloveno, letón) con un WER que oscila entre el 10 % y el 26 % según el idioma, suficiente para tareas de anotación asistida y búsqueda de palabras clave.

- Aplicaciones de accesibilidad: dictado por voz y transcripción en tiempo casi real (procesamiento por segmentos) en aplicaciones de escritorio para personas con discapacidad motora, ejecutándose íntegramente en el dispositivo del usuario sin enviar audio a la nube.

- Archivado y búsqueda de audio: indexación de grandes volúmenes de grabaciones (podcasts, entrevistas, archivos históricos) mediante transcripción por lotes. La naturaleza offline del modelo y su bajo coste computacional permiten procesar horas de audio en hardware modesto.

## Benchmarks y rendimiento

Resultados de WER (%) en LibriSpeech test-clean (2.620 enunciados, batch size 1, decodificación greedy, sin LM externo):

| Cuantizacion | Tamano | WER LibriSpeech test-clean |
|---|---:|---:|
| F32 | 3,92 GB | 1,92 % |
| F16 | 1,97 GB | 1,92 % |
| Q8_0 | 1,14 GB | 1,91 % |
| Q6_K | 932 MB | 1,94 % |
| Q5_K_M | 837 MB | 1,93 % |
| Q4_K_M | 735 MB | 1,91 % |

El baseline F32 del port (1,92 %) mejora ligeramente el valor reportado por NVIDIA en su model card original (2,18 %), una diferencia de −0,26 pp atribuida a diferencias en el método de puntuación.

WER por idioma en FLEURS con cuantización Q8_0:

| Idioma | WER (%) | Idioma | WER (%) |
|---|---:|---|---:|
| bg | 9,22 | lt | 13,45 |
| cs | 8,56 | lv | 10,41 |
| da | 11,34 | mt | 19,75 |
| de | 4,46 | nl | 6,28 |
| el | 26,02 | pl | 6,88 |
| en | 4,47 | pt | 4,50 |
| es | 3,10 | ro | 6,87 |
| et | 12,72 | ru | 7,83 |
| fi | 8,86 | sk | 6,84 |
| fr | 5,09 | sl | 12,76 |
| hr | 8,40 | sv | 9,74 |
| hu | 13,06 | uk | 10,58 |
| it | 3,10 | | |

Rendimiento en tiempo real (RTF, menor es mejor):

| Plataforma | Backend | RTF |
|---|---|---:|
| Apple M4 Max | CPU | 25,08 |
| Apple M4 Max | Metal | 98,25 |
| AMD Ryzen 7 4750U | CPU | 8,32 |
| AMD Ryzen 7 4750U | Vulkan | 14,13 |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 735 MB (Q4_K_M) y 3,92 GB (F32). Al ser un modelo pequeño, cabe holgadamente en memoria de sistemas integrados.
- GPU recomendadas: no requiere GPU dedicada. Funciona en CPU con buen rendimiento (RTF 8,32 en Ryzen 7 4750U). Con aceleración Metal en Apple M4 Max el RTF es de 98,25 y con Vulkan en Ryzen 7 4750U de 14,13.
- Cabe en cualquier GPU de consumo: RTX 4090, RTX 3060, GTX 1650 e incluso iGPU con Vulkan. También en Apple Silicon vía Metal.
- Opciones de despliegue: transcribe.cpp (CLI `transcribe-cli`), compilado desde fuente con CMake. Soporta backends CPU, Metal y Vulkan. No es compatible con vLLM, llama.cpp, Ollama ni TGI (son frameworks para LLM, no para ASR).
- Latencia y throughput: el RTF indica la relación entre tiempo de procesamiento y duración del audio. Un RTF de 8,32 en CPU significa que procesa audio aproximadamente 8 veces más rápido que tiempo real. En Metal alcanza 98 veces tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto audio | Licencia | Formato | WER LibriSpeech test-clean |
|---|---:|---|---|---|---|---:|
| Canary-1b-v2 (este port) | ~980 M | 25 | Offline, no streaming | CC-BY-4.0 | GGUF | 1,91 % (Q4_K_M) |
| Whisper large-v3 | ~1.550 M | ~99 | 30 s por segmento | MIT | Safetensors, GGUF (whisper.cpp) | ~1,8-2,0 % (referencia) |
| Whisper medium | ~769 M | ~99 | 30 s por segmento | MIT | Safetensors, GGUF | ~2,5-3,0 % (referencia) |
| NVIDIA Parakeet-TDT | ~600 M | 1 (inglés) | Offline | CC-BY-4.0 | NeMo | ~1,5-2,0 % (referencia) |

Canary-1b-v2 destaca frente a Whisper por su soporte nativo de traducción de voz directa (inglés ↔ 24 idiomas) y por su licencia CC-BY-4.0, aunque Whisper ofrece cobertura de más idiomas y una licencia más permisiva (MIT). Frente a Parakeet, Canary cubre 25 idiomas pero Parakeet está optimizado para inglés con menor latencia. Los valores de WER de los modelos comparados son aproximados y provienen de sus respectivas model cards; no se han verificado en el mismo entorno de evaluación.

## Limitaciones y advertencias

- No es un modelo de streaming: requiere el audio completo del segmento antes de transcribir, lo que impide su uso en aplicaciones de reconocimiento en tiempo real.
- No realiza detección automática de idioma: el idioma debe especificarse explícitamente o inferirse con un sistema externo.
- No expone timestamps a nivel de palabra o segmento en este port, lo que limita su uso directo para subtitulado sincronizado sin herramientas adicionales.
- El WER varía significativamente entre idiomas: desde el 3,10 % en español e italiano hasta el 26,02 % en griego y el 19,75 % en maltés. Los idiomas con menos recursos tienen una calidad notablemente inferior.
- Riesgo de alucinación: como todo modelo ASR, puede generar texto plausible pero incorrecto en segmentos de audio con ruido, silencios largos o habla solapada.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible, pero al entrenarse principalmente con datos de europeos, puede tener un rendimiento inferior con acentos no europeos o variantes dialectales.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución. Es necesario citar tanto el modelo original de NVIDIA como la conversión GGUF.
- Este port no ha sido validado más allá del commit db53eda de transcribe.cpp; cambios futuros en el formato GGUF o en el runtime pueden romper la compatibilidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una conversión reciente y sin validación comunitaria extensa.

## Enlaces

- Repositorio Hugging Face del port GGUF: https://huggingface.co/ghostwriter-app/canary-1b-v2-gguf
- Modelo base original de NVIDIA: https://huggingface.co/nvidia/canary-1b-v2
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Documentación del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/canary-1b-v2.md
- Commit de validación en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/db53eda
- Commit del modelo base utilizado: https://huggingface.co/nvidia/canary-1b-v2/commit/87bc526
- Licencia del port: https://huggingface.co/handy-computer/canary-1b-v2-gguf/blob/main/LICENSE
- Aviso de derivación: https://huggingface.co/handy-computer/canary-1b-v2-gguf/blob/main/NOTICE
- Paper de FastConformer (arXiv:2305.05084): https://arxiv.org/abs/2305.05084
- Paper de Transformer (arXiv:1706.03762): https://arxiv.org/abs/1706.03762
- Paper de Canary (arXiv:2406.00899): https://arxiv.org/abs/2406.00899
- Paper de NeMo (arXiv:2410.01036): https://arxiv.org/abs/2410.01036
- Paper de Conformer (arXiv:2005.08072): https://arxiv.org/abs/2005.08072
- Paper de SpecAugment (arXiv:1904.08779, referencia en tags como arXiv:2509.14128 y arXiv:2505.13404): https://arxiv.org/abs/2509.14128
