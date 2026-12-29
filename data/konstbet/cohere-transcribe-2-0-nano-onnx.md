# konstbet/cohere-transcribe-2.0-nano-ONNX

## Resumen
Cohere Transcribe 2 Nano es un modelo de reconocimiento automático del habla (ASR) de pesos abiertos con 450 millones de parametros, desarrollado por Cohere y Cohere Labs. La ficha describe la conversion a ONNX realizada por el usuario konstbet (a partir de la conversion de onnx-community) para su uso con Transformers.js, orientada a inferencia en navegador y en local mediante WebGPU o WASM.

El modelo resuelve transcripcion de audio en 14 idiomas con deteccion automatica de lengua, marcas de tiempo a nivel de palabra, transcripcion literal o limpia y funcionalidad de alineacion forzada. Es el hermano pequeno de Cohere Transcribe 2 y, segun el autor, supera en promedio a la version anterior `cohere-transcribe-03-2026` en los 14 idiomas con una cuarta parte de los parametros.

La relevancia de esta variante concreta radica en su empaquetado: pesos cuantizados q4f16 y q4 en formato ONNX, con copias comprimidas en zstd, lo que permite ejecutar un modelo ASR de 450M en el cliente sin enviar audio a servidores externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder basado en Conformer (FastConformer + decoder Transformer con grouped-query attention) |
| Parametros totales | 450M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | q4f16 (WebGPU con shader-f16) y q4 (CPU o WebGPU sin shader-f16); fp32 no incluido en este repo |
| Idiomas soportados | 14: ingles, frances, aleman, italiano, espanol, portugues, griego, neerlandes, polaco, chino mandarin, japones, coreano, vietnamita y arabe |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`.onnx` + `.onnx_data`, tambien en `.onnx_data.zst`) |

Datos adicionales del repositorio: libreria `transformers.js`, pipeline `automatic-speech-recognition`, tamano del repo 1,6 GB, modelo base `CohereLabs/cohere-transcribe-2.0-nano`. La entrada es audio en forma de onda convertido a espectrograma log-Mel (remuestreo a 16 kHz y mezcla a mono); la salida es texto transcrito con marcas de tiempo opcionales por palabra.

## Arquitectura y entrenamiento
El modelo emplea un encoder FastConformer con rotary position embeddings, normalizacion QK, SwiGLU y RMSNorm para extraer representaciones acusticas, y un decoder Transformer ligero con grouped-query attention para generar los tokens. Sobre el encoder se anaden dos cabezas pequenas que estiman los tiempos de las palabras.

El entrenamiento se realizo desde cero con objetivo de entropia cruzada supervisada sobre los tokens de salida, complementado con Bayes-risk CTC y entropia cruzada binaria para las dos cabezas de marcas de tiempo. La model card indica que el modelo cubre 14 idiomas y que ofrece deteccion automatica de lengua, modo literal (conserva muletillas y repeticiones) o modo limpio, y capacidad de alineacion forzada. No se indica el numero de tokens de entrenamiento ni la composicion del dataset, y no se menciona RLHF ni DPO.

## Capacidades
- Reconocimiento automatico del habla en 14 idiomas (europeos, APAC y arabe).
- Deteccion automatica del idioma hablado o seleccion manual de la lengua.
- Marcas de tiempo a nivel de palabra.
- Alineacion forzada (forced alignment) sobre texto y audio.
- Dos modos de transcripcion: literal (verbatim) y limpio (clean), este ultimo elimina disfluencias.
- Conversion ONNX lista para ejecucion en navegador con Transformers.js (WebGPU o WASM).
- Copias de pesos comprimidas con zstd para descarga y descompresion en cliente (`fzstd`).
- No se documentan capacidades de vision, audio generativo, tool calling ni razonamiento multi-paso; el modelo es especificamente ASR.

## Casos de uso
- Transcripcion en el navegador sin servidor: usando Transformers.js con `dtype: 'q4f16'` y `device: 'webgpu'`, el audio del usuario se procesa localmente, lo que reduce el envio de datos personales a terceros.
- Subtitulado con marcas de tiempo: las dos cabezas del encoder proporcionan tiempos por palabra, utiles para generar subtitulos SRT/VTT sincronizados.
- Atencion al cliente con transcripcion limpia: el modo `transcript_mode: 'clean'` elimina muletillas y repeticiones, produciendo texto apto para registro de llamadas o analitica.
- Alineacion de audiolibros o conferencias: la funcionalidad de forced alignment permite sincronizar un texto conocido con un audio grabado.
- Aplicaciones web sin backend ASR: el empaquetado q4 con WASM permite ejecutar transcripcion en equipos sin GPU o con navegadores sin `shader-f16`.
- Generacion de actas y notas de reunion multilingues: la deteccion automatica de idioma y el soporte de 14 lenguas facilitan la transcripcion cuando los participantes cambian de lengua o son de distintos paises.
- Procesamiento por lotes en pipelines de contenido: la inferencia con Transformers.js o con `transformers` en Python 3.11+ permite integrar la transcripcion en flujos de generacion de subtitulos o indexacion de podcasts.

## Benchmarks y rendimiento
No se han publicado resultados numericos de benchmarks en la informacion disponible. La unica afirmacion cuantitativa de la model card es que el modelo supera en promedio a `cohere-transcribe-03-2026` en los 14 idiomas con una cuarta parte de los parametros, sin detallar cifras por idioma ni metricas concretas (WER, etc.).

## Requisitos de hardware
- VRAM estimada para inferencia: el repo ocupa 1,6 GB; los pesos q4 y q4f16 reducen sustancialmente el consumo respecto a fp32, aunque no se proporcionan cifras de memoria exactas.
- GPU recomendadas: no se especifican; con WebGPU se ejecuta en GPU de navegador con soporte `shader-f16` (por ejemplo, GPUs integradas modernas o dedicadas en Chrome/Edge actuales).
- Consumo en GPU de consumo: no hay detalle sobre modelos concretos como RTX 4090 o similares; el diseno q4/WASM esta pensado para ejecucion en CPU y en equipos modestos.
- Opciones de despliegue: Transformers.js `@huggingface/transformers` 4.4 o superior (WebGPU o WASM), inferencia en Python con `transformers` 3.11+, y ficheros ONNX directos para otros runtimes.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cohere-transcribe-2.0-nano (esta variante ONNX) | 450M | No disponible | 14 | Apache-2.0 | Repo ONNX en HF |
| Cohere Transcribe 2 | No disponible | No disponible | 14 | No disponible en esta ficha | HF: CohereLabs/cohere-transcribe-2.0 |
| cohere-transcribe-03-2026 | ~4 veces los parametros de nano (inferido de la afirmacion "una cuarta parte") | No disponible | 14 | No disponible en esta ficha | HF: CohereLabs/cohere-transcribe-03-2026 |

La comparacion se limita a la familia Cohere, porque la informacion proporcionada no incluye otros modelos ASR de referencia (como Whisper) con datos verificables en esta ficha.

## Limitaciones y advertencias
- El repositorio es una copia autoalojada de la conversion de onnx-community, no la conversion original del autor; conviene verificar actualizaciones en el repositorio upstream.
- Los pesos fp32 de precision completa no estan incluidos; solo q4 y q4f16. Perder precision puede afectar a la calidad de transcripcion en audio ruidoso.
- No se publican benchmarks numericos, por lo que la calidad real por idioma no puede verificarse en esta ficha.
- La entrada se remuestrea a 16 kHz y se convierte a mono; audio con multiples hablantes o canales no se documenta.
- El soporte de idiomas esta limitado a los 14 entrenados; audio en otros idiomas no tiene garantia de calidad.
- La model card no documenta sesgos, tasas de alucinacion ni restricciones adicionales a la licencia Apache-2.0; en produccion conviene evaluar con datos propios.
- Requiere `@huggingface/transformers` 4.4 o superior, que puede no estar disponible en entornos conversionados o congelados.

## Enlaces
- Ficha en Hugging Face (esta variante): https://huggingface.co/konstbet/cohere-transcribe-2.0-nano-ONNX
- Conversion ONNX upstream: https://huggingface.co/onnx-community/cohere-transcribe-2.0-nano-ONNX
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Modelo hermano mayor: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Release anterior: https://huggingface.co/CohereLabs/cohere-transcribe-03-2026
- Demo: https://huggingface.co/spaces/CohereLabs/cohere-transcribe-2.0
- Web de Cohere: https://cohere.com y https://cohere.com/research
