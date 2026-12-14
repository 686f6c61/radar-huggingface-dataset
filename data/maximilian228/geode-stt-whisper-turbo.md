# Maximilian228/Geode-STT-whisper-turbo

## Resumen

Geode-STT-whisper-turbo es un paquete de reconocimiento automatico del habla (ASR) derivado de openai/whisper-large-v3-turbo, convertido al formato ONNX de sherpa-onnx y publicado por Maximilian228 para su uso en la aplicacion Android Geode. No se trata de un modelo entrenado desde cero, sino de una redistribucion del export int8 oficial de sherpa-onnx, sin modificaciones respecto al original, empaquetada con los ficheros de tokenizador necesarios para su ejecucion en dispositivo (on-device) y sin conexion.

El modelo resuelve el problema de la transcripcion de voz multilingue en moviles y entornos con recursos limitados: al estar cuantizado a int8 y exportado a ONNX, puede ejecutarse en CPU de telefonos de gama media sin GPU ni acceso a red. Cubre 31 idiomas, con especial enfasis en las lenguas con mejor rendimiento medido (espanol, italiano, coreano, ingles, portugues, aleman).

Su relevancia practica esta en la combinacion de tamano contenido (1,0 GB de repositorio), licencia MIT y un formato listo para sherpa-onnx, lo que lo hace directamente desplegable en aplicaciones Android, escritorio o servidores ligeros. La model card publica errores medidos en FLEURS para cada idioma, lo que permite decidir con datos si el paquete es adecuado para un idioma concreto antes de integrarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder), exportado a ONNX en formato sherpa-onnx |
| Parametros totales | no disponible (deriva de whisper-large-v3-turbo; el autor no publica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (unica variante incluida en el paquete) |
| Idiomas soportados | 31: en, de, es, fr, it, pt, tr, id, vi, ko, ja, zh, uk, ru, ar, fa, tl, th, ur, hi, jv, sw, ha, bn, gu, kn, mr, pa, ta, te |
| Licencia | MIT |
| Formato de pesos | ONNX (encoder y decoder int8) mas fichero de tokens en texto |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper large-v3-turbo de OpenAI, un transformer encoder-decoder disenado para ASR multilingue y traduccion de voz. Geode-STT-whisper-turbo no introduce reentrenamiento ni ajuste fino: la model card indica explicitamente que la conversion es "sherpa-onnx's own int8 release, unchanged", es decir, el export int8 oficial de k2-fsa/sherpa-onnx sobre la revision `41f01f3fe87f28c78e2fbf8b568835947dd65ed9` de openai/whisper-large-v3-turbo.

El paquete contiene tres ficheros: `turbo-encoder.int8.onnx`, `turbo-decoder.int8.onnx` y `turbo-tokens.txt`. La cuantizacion int8 reduce el peso y acelera la inferencia en CPU, a costa de una perdida de precision que el autor documenta mediante mediciones en FLEURS. No se publican datos sobre el corpus de entrenamiento original, numero de tokens, ni sobre procesos de RLHF o DPO, ya que esa informacion corresponde a la model card de OpenAI y no se reproduce aqui.

## Capacidades

- Transcripcion de voz a texto en 31 idiomas, con soporte de escritura latina, cirilica, arabe, hangul, kanji y silabarios indios.
- Reconocimiento automatico del habla en modo offline y on-device, sin necesidad de conexion a red.
- Ejecucion en CPU mediante sherpa-onnx, sin requerir GPU.
- Manejo de audio de al menos 10 segundos por clip en las pruebas publicadas (RTF 2,25 en Snapdragon 720G).
- Idiomas con mejor rendimiento medido: es (WER 2,8 %), ko (CER 2,35 %), it (WER 3,01 %), ja (CER 5,35 %), en (WER 5,7 %).
- No se documentan capacidades de diarizacion, traduccion, tool calling ni agentes; es exclusivamente un modelo ASR.

## Casos de uso

- Transcripcion de notas de voz en aplicaciones Android: el paquete esta pensado para integrarse en Geode y puede usarse en cualquier app que adopte sherpa-onnx, transcribiendo audio en el propio telefono sin enviar datos a la nube.
- Dictado por voz en chats y asistentes: la model card menciona entrada de voz en el chat y conversacion manos libres, lo que encaja con interfaces de mensajeria que necesitan transcripcion en tiempo real.
- Subtitulado offline de grabaciones: con un RTF de 2,25 en un Snapdragon 720G, un clip de 10 segundos se procesa en unos 22,5 segundos, adecuado para transcripcion por lotes de audios cortos en movil.
- Procesamiento en servidores ligeros sin GPU: al ser ONNX int8, puede desplegarse en contenedores CPU o dispositivos edge (Raspberry Pi, mini-PC) para transcripcion de llamadas o reuniones.
- Aplicaciones de accesibilidad: lectura en voz alta y entrada por voz para usuarios con dificultades motoras o visuales, aprovechando el caracter offline del paquete.
- Investigacion en ASR multilingue de bajo recurso: los errores publicados por idioma permiten evaluar el comportamiento en lenguas como jv, sw o ha antes de integrar el modelo en un pipeline.
- Transcripcion en espanol para mercados hispanohablantes: con un WER del 2,8 % en FLEURS, es una de las opciones mas solidas del paquete para este idioma.

## Benchmarks y rendimiento

Errores medidos por el autor en el conjunto de test FLEURS (normalizado: sin mayusculas ni puntuacion), sobre los ficheros del paquete en int8 y CPU:

| Idioma | Metrica | Error % | Enunciados |
|---|---|---|---|
| es | WER | 2,8 | 30 |
| it | WER | 3,01 | 30 |
| en | WER | 5,7 | 30 |
| pt | WER | 6,16 | 30 |
| de | WER | 6,9 | 30 |
| uk | WER | 7,25 | 30 |
| tr | WER | 7,75 | 30 |
| ru | WER | 7,95 | 30 |
| fr | WER | 8,32 | 30 |
| id | WER | 5,99 | 30 |
| vi | WER | 10,02 | 30 |
| ar | WER | 10,03 | 30 |
| tl | WER | 14,19 | 30 |
| ur | WER | 22,17 | 30 |
| fa | WER | 25,81 | 30 |
| sw | WER | 35,98 | 30 |
| jv | WER | 54,17 | 30 |
| ha | WER | 127,61 | 30 |
| ko | CER | 2,35 | 30 |
| ja | CER | 5,35 | 30 |
| zh | CER | 10,31 | 30 |
| th | CER | 27,88 | 30 |

Rendimiento en dispositivo (Redmi Note 9 Pro, Snapdragon 720G, sherpa-onnx v2.0.1 CLI, 4 hilos):

| Metrica | Valor |
|---|---|
| Tiempo de carga | 4,5 s |
| RTF (clip de 10 s) | 2,25 |
| RSS pico (VmHWM) | 1716 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta pensado para CPU. En GPU podria ejecutarse via ONNX Runtime, pero no se documenta.
- Memoria RAM: aproximadamente 1,7 GB de RSS pico en las pruebas del autor (Snapdragon 720G), lo que condiciona su uso en telefonos con 4 GB o mas.
- GPU recomendadas: no disponibles; el paquete esta optimizado para CPU.
- Cabe en GPU de consumo (RTX 4090, etc.) sin problema por tamano, pero no es el escenario objetivo ni se publican metricas.
- Opciones de despliegue: sherpa-onnx (CLI, Android, Python, C++), ONNX Runtime. No se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI, que no estan orientados a ASR.
- Latencia y throughput: RTF 2,25 en Snapdragon 720G con 4 hilos; tiempo de carga 4,5 s. No se publican datos para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Geode-STT-whisper-turbo | no disponible | no disponible | 31 | MIT | ONNX int8 | Paquete ASR on-device para sherpa-onnx |
| openai/whisper-large-v3-turbo | no disponible en la informacion | no disponible | ~99 | MIT | safetensors, etc. | Modelo base original; mas idiomas y precision sin cuantizar |
| openai/whisper-large-v3 | no disponible en la informacion | no disponible | ~99 | MIT | safetensors, etc. | Mayor coste computacional, sin turbo |

No se dispone de datos de benchmarks comparativos con otros modelos ASR en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas de licencia, formato e idiomas.

## Limitaciones y advertencias

- Rendimiento muy desigual por idioma: el propio autor advierte que los idiomas por encima del 10 % de error se incluyen "por honestidad" y que la app solo recomienda el paquete para los idiomas marcados como `recommended_for`. En ha (127,61 % WER), jv (54,17 %) o sw (35,98 %) el modelo es practicamente inutilizable.
- Las mediciones se hicieron sobre solo 30 enunciados por idioma en FLEURS, una muestra pequena que puede no representar el rendimiento en dominios reales (ruido, acentos, audio telefonico).
- Cuantizacion int8: la reduccion de precision puede degradar la transcripcion respecto al modelo original en float; no se publica comparacion int8 vs float.
- Riesgo de alucinacion en ASR: como todo modelo basado en Whisper, puede generar texto plausible en segmentos de silencio o ruido.
- Sesgos: no se documentan analisis de sesgo por acento, genero o variedad dialectal.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte; el mantenimiento depende de una unica persona.
- Dependencia de sherpa-onnx: el paquete solo es directamente usable con esa libreria o con ONNX Runtime; no es un checkpoint estandar de transformers.
- Sin datos de contexto maximo ni de longitud de audio soportada mas alla de los clips de 10 segundos probados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maximilian228/Geode-STT-whisper-turbo
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Revision del modelo base citada: `41f01f3fe87f28c78e2fbf8b568835947dd65ed9`
- sherpa-onnx (k2-fsa): https://github.com/k2-fsa/sherpa-onnx
- Aplicacion Geode: https://geode.tifu.xyz
- Geode en Google Play: https://play.google.com/store/apps/details?id=xyz.tifu.geode
