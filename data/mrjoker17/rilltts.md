# mrjoker17/RillTTS

## Resumen

RillTTS es un sistema de sintesis de voz (text-to-speech) con clonacion de voz desarrollado por mrjoker17, disenado para generar audio de 24 kHz mono en ingles y mandarin a partir de una grabacion corta de referencia, su transcripcion y un texto nuevo. El componente principal es un generador por flow matching de 58 millones de parametros que produce el audio en bloques (streaming), mientras que el decodificador RedAE convierte cada bloque nuevo en audio PCM a medida que la generacion continua.

El modelo se distribuye exclusivamente en formato ONNX (bundle completo con vocabulario, tabla de rotacion, checksums y grafos del codec) y esta optimizado para inferencia en CPU mediante ONNX Runtime 1.23.2 o superior. Se ofrecen dos variantes: `rilltts-base` (8 pasos con classifier-free guidance, orientada a calidad) y `rilltts-dmd4` (4 pasos con modelo destilado, orientada a latencia en CPU).

Es relevante ahora porque propone un TTS de clonacion de voz con licencia Apache 2.0, streaming de baja latencia (primer audio de 172 a 334 ms en CPU) y un peso reducido (58M de parametros en el generador, repo de 4,3 GB), lo que facilita su despliegue en entornos sin GPU. Anteriormente el proyecto se denomino LeanTTS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Generador por flow matching (58M de parametros) con decodificador RedAE; ventanas de convolucion dinamicas y RoPE intercalado fusionado |
| Parametros totales | 58M en el generador de flujo (parametros totales del bundle no disponibles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se indica distribucion en ONNX, sin cuantizaciones documentadas) |
| Idiomas soportados | Ingles (en) y mandarin (zh) |
| Licencia | Apache 2.0 (pesos originales; ver MODEL_LICENSE.md y THIRD_PARTY_NOTICES.md para RedAE y otros componentes) |
| Formato de pesos | ONNX (bundles con vocabulario, tabla de rotacion, checksums y grafos del codec) |

## Arquitectura y entrenamiento

RillTTS combina un generador de flujo (flow matching) de 58M de parametros que sintetiza representaciones latentes en bloques con un decodificador RedAE que convierte cada bloque en audio de 24 kHz mono. La generacion es en streaming: el primer bloque contiene hasta 8 frames latentes (320 ms) y los siguientes bloques hasta 32 frames, lo que permite emitir audio mientras la sintesis continua. Los bundles de esquema 2 emplean ventanas de convolucion dinamicas y RoPE intercalado fusionado, y requieren ONNX Runtime 1.23.2 o superior. Existe una instantanea anterior de esquema 1 (v1) bajo el nombre LeanTTS.

La variante `rilltts-base` usa 8 pasos de muestreo con classifier-free guidance, mientras que `rilltts-dmd4` emplea un modelo destilado de 4 pasos (DMD) para reducir la latencia en CPU. No se proporcionan en la informacion disponible datos sobre el numero de horas de audio de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Se menciona un paper asociado (arXiv:2612.38755) como referencia tecnica.

## Capacidades

- Sintesis de voz (text-to-speech) en ingles y mandarin a 24 kHz mono.
- Clonacion de voz a partir de una grabacion corta de referencia y su transcripcion exacta.
- Generacion en streaming por bloques, con emision de primer audio antes de completar la sintesis.
- Dos modos de rendimiento: 8 pasos con classifier-free guidance (calidad) y 4 pasos destilados (baja latencia).
- Inferencia exclusivamente en CPU mediante ONNX Runtime (sin dependencia de GPU documentada).
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada distinto de la referencia o modo de razonamiento.

## Casos de uso

- Clonacion de voz para locuciones personalizadas: a partir de una grabacion limpia y su transcripcion, el modelo genera nuevas frases en la voz del usuario, util para audiolibros o narraciones con voz propia.
- Atencion al cliente con voz sintetica en ingles o mandarin: el streaming por bloques (primer audio de 172,4 ms P50 en la variante DMD4) permite respuestas habladas de baja latencia en entornos sin GPU.
- Integracion en aplicaciones de accesibilidad: la inferencia en CPU con ONNX Runtime facilita ejecutar TTS en equipos de usuario final sin tarjeta grafica.
- Generacion de audio para prototipos y demos interactivas: el repositorio incluye una pagina de muestras y scripts de inferencia (`infer_onnx.py`) para validar rapidamente voces y textos.
- Doblaje o localizacion de contenido corto entre ingles y mandarin: el soporte bilingue permite sintetizar el mismo guion en ambos idiomas con una voz de referencia.
- Investigacion en flow matching aplicado a TTS: el modelo y el paper asociado sirven como base reproducible de 58M de parametros en ONNX para experimentos de destilacion (comparando base frente a DMD4).
- Despliegue en servidores de bajo coste: el RTF de 0,1912 en la variante DMD4 con cuatro hilos de CPU permite servir peticiones secuenciales sin acelerador hardware.

## Benchmarks y rendimiento

Rendimiento en CPU (ONNX Runtime, 109 peticiones en ingles y mandarin, 4 hilos de CPU, 5 peticiones de calentamiento, una peticion a la vez; el tiempo comienza tras registrar el audio de referencia; el primer audio mide hasta el primer bloque PCM, sin red ni reproduccion):

| Modelo | RTF (menor es mejor) | Primer audio P50 | Primer audio P95 |
|---|---:|---:|---:|
| 8-Step (base) | 0,3955 | 333,9 ms | 413,0 ms |
| 4-Step DMD | 0,1912 | 172,4 ms | 216,3 ms |

No se han publicado resultados de benchmarks de calidad (MOS, similitud de hablante, WER) en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU documentada con ONNX Runtime 1.23.2 o superior y Python 3.10 o superior; no se especifica VRAM porque el despliegue de referencia es en CPU.
- VRAM estimada para GPU: no disponible; el repo ocupa 4,3 GB en total (incluye ambos bundles y grafos del codec), por lo que el peso en memoria seria inferior a esa cifra, pero no hay datos oficiales.
- GPU recomendadas: no disponibles; el rendimiento publicado corresponde a 4 hilos de CPU.
- Compatibilidad con GPU de consumo: no documentada.
- Opciones de despliegue: ONNX Runtime (unica via documentada), con el script `infer_onnx.py` del repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de 0,3955 (base) y 0,1912 (DMD4) en CPU; primer audio P50 de 333,9 ms y 172,4 ms respectivamente; primer bloque de hasta 8 frames latentes (320 ms) y bloques posteriores de hasta 32 frames.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables (parametros, contexto, benchmarks, licencia y disponibilidad) para construir una comparativa fiable; por tanto, la comparativa se considera no disponible. Como referencia interna, las dos variantes del propio modelo se diferencian asi:

| Variante | Pasos de muestreo | RTF (CPU) | Primer audio P50 | Enfoque |
|---|---:|---:|---:|---|
| rilltts-base | 8 con classifier-free guidance | 0,3955 | 333,9 ms | Calidad de voz |
| rilltts-dmd4 | 4 (modelo destilado) | 0,1912 | 172,4 ms | Respuesta rapida en CPU |

## Limitaciones y advertencias

- Solo soporta ingles y mandarin; no hay datos sobre otros idiomas.
- Requiere una grabacion de referencia limpia y su transcripcion exacta; errores en la transcripcion pueden degradar la clonacion.
- Es obligatorio usar voces con permiso de reproduccion y divulgar que el audio es sintetico cuando pueda confundirse con una grabacion real.
- Riesgo de uso indebido para suplantacion de voz (deepfakes); la licencia Apache 2.0 no impone restricciones de uso, por lo que la responsabilidad recae en el despliegue.
- Riesgo de alucinacion o artefactos en la sintesis: no se publican metricas de calidad (MOS, WER) en la informacion disponible.
- Los bundles de esquema 2 requieren ONNX Runtime 1.23.2 o superior y el runtime actual de RillTTS; los bundles antiguos (esquema 1, snapshot v1) no son compatibles con el runtime actual y deben mantenerse en carpetas separadas.
- Redistribucion: deben conservarse los avisos y licencias incluidos (MODEL_LICENSE.md y THIRD_PARTY_NOTICES.md) para RedAE y otros componentes.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en la fecha de actualizacion, por lo que no hay validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mrjoker17/RillTTS
- Bundle rilltts-base: https://huggingface.co/mrjoker17/RillTTS/tree/main/rilltts-base
- Bundle rilltts-dmd4: https://huggingface.co/mrjoker17/RillTTS/tree/main/rilltts-dmd4
- Snapshot v1 (esquema 1): https://huggingface.co/mrjoker17/RillTTS/tree/v1
- Codigo fuente: https://github.com/11Jo17e/RillTTS
- Pagina de muestras: https://11jo17e.github.io/RillTTS-demo-page/
- Paper: https://arxiv.org/abs/2612.38755
- Licencia: https://huggingface.co/mrjoker17/RillTTS/blob/main/LICENSE
- Licencia del modelo: https://huggingface.co/mrjoker17/RillTTS/blob/main/MODEL_LICENSE.md
- Avisos de terceros: https://huggingface.co/mrjoker17/RillTTS/blob/main/THIRD_PARTY_NOTICES.md
