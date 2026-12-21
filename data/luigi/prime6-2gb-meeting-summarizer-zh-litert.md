# Luigi/Prime6-2GB-meeting-summarizer-zh-LiteRT

## Resumen

Prime6 v2 RC2 es un modelo de resumen de reuniones en chino tradicional (zh-TW) desarrollado por el usuario Luigi, publicado en Hugging Face bajo el identificador `Luigi/Prime6-2GB-meeting-summarizer-zh-LiteRT`. Está diseñado para ejecutarse en dispositivos móviles (Android e iOS) mediante LiteRT, el runtime de inferencia en dispositivo de Google. El modelo toma transcripciones de reuniones con marcas de tiempo y genera resúmenes estructurados de 3 a 6 secciones temáticas, cada una de hasta 2.000 caracteres, además de títulos.

La versión actual, denominada v2 RC2 y alojada en el subdirectorio `v2-rc2/` del repositorio, utiliza una arquitectura de cuantización mixta por canal (2 bits y 4 bits, aproximadamente 3,0 bits por peso) con entrenamiento consciente de cuantización (QAT) y destilación de política en línea (OPD). El modelo deriva de `google/gemma-4-E4B-it` a través de `Nvidia Nemotron 3.5 Bolt 4GB`. Su relevancia radica en que ofrece resumen de reuniones con una ventana de contexto de 32.000 tokens completamente en dispositivo, sin depender de la nube, con un pico de memoria de 2,11 GiB en un Galaxy Note 10+.

El repositorio tiene un tamaño de 9,0 GB e incluye tanto la versión actual como archivos heredados de versiones anteriores (Prime6-2GB v1 y referencias a Prime6-3.5GB). La licencia es OpenMDW 1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 E4B Mobile (via Nvidia Nemotron 3.5 Bolt 4GB), con atencion de ventana deslizante (SWA) de 512 tokens y cache KV dividida |
| Parametros totales | No disponible (el modelo base es Gemma 4 E4B; no se especifica el recuento exacto de parametros) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.000 tokens (32k), con cache dividida y buffer circular SWA de 512 |
| Tipos de cuantizacion | Cuantizacion mixta por canal: 2 bits/canal + 4 bits/canal (aproximadamente 3,0 bpw), con QAT y OPD; KV cache INT8 por token y por cabeza |
| Idiomas soportados | Chino tradicional (zh-TW) y ingles (en); el objetivo principal es zh-TW |
| Licencia | OpenMDW 1.1 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | LiteRT-LM (`.litertlm`), TFLite (`.tflite`), con vocabulario reducido de 31.735 tokens en `.ids` |

## Arquitectura y entrenamiento

El modelo se basa en Google Gemma 4 E4B Mobile, pasado por Nvidia Nemotron 3.5 Bolt 4GB, y se ha optimizado para inferencia en dispositivo con LiteRT. Emplea una arquitectura de atención con ventana deslizante (SWA) de 512 tokens combinada con una caché KV dividida que permite manejar contextos de hasta 32.000 tokens. La cuantizacion es de tipo "Option C": un esquema mixto por canal que asigna 2 bits a algunos canales y 4 bits a otros, logrando una media de aproximadamente 3,0 bits por peso. El entrenamiento incluye cuantizacion consciente (QAT) y una fase de destilacion de politica en linea (Phase B OPD, `optC_phaseB_opd80`).

El runtime requiere un motor personalizado, `Luigi/Prime6-mfa-engine`, que implementa un operador propio `voxsum.split_attn`. Este motor gestiona la cache KV INT8 por token y por cabeza, mapea la constante magica 32003 a C = 32768, y aplica un softcap de logits de `30 · tanh(x / 30)` antes del muestreo. El muestreo utiliza SamplerProfile v2.1 con temperatura T = 0, penalizacion de repeticion que exime numeros y anclas temporales `[m:ss]`, DRY 0.8/1.75, enmascaramiento dinamico de `<eos>` por longitud minima y postprocesado `v2nocap`. No se han publicado detalles sobre el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de resumenes de reuniones en chino tradicional a partir de transcripciones con marcas de tiempo, en una sola pasada de hasta 32.000 tokens.
- Generacion de titulos tematicos (3 a 6 secciones) con un maximo de 2.000 caracteres por seccion.
- Procesamiento de contexto largo (32k tokens) sin fragmentacion en ventanas, gracias a la cache dividida y el buffer circular SWA.
- Ejecucion completamente en dispositivo (on-device) en Android e iOS mediante LiteRT y el motor `Prime6-mfa-engine`.
- Soporte de conversacion mediante plantilla de chat (`chat_template.jinja`) y tokenizador SentencePiece.
- Capacidad multilingue limitada a chino tradicional e ingles.
- No se menciona soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Resumen de reuniones en dispositivos moviles sin conexion: el modelo procesa transcripciones de hasta 32k tokens en una sola pasada y genera un resumen estructurado en chino tradicional, adecuado para aplicaciones de notas de reunion que deben funcionar sin acceso a la nube.
- Generacion automatica de actas con titulos: a partir de la transcripcion con marcas de tiempo, el modelo produce titulos tematicos y secciones de hasta 2.000 caracteres, util para aplicaciones de productividad que necesitan actas rapidas.
- Integracion en aplicaciones Android e iOS: el formato LiteRT y el motor `Prime6-mfa-engine` permiten incrustar el modelo en apps nativas con un pico de memoria de 2,11 GiB en un Galaxy Note 10+, lo que lo hace viable en telefonos de gama alta con 6-8 GB de RAM.
- Procesamiento de reuniones en entornos con privacidad estricta: al ejecutarse en dispositivo, los datos de la reunion no salen del telefono, lo que resulta adecuado para sectores con requisitos de confidencialidad.
- Resumen de reuniones en chino tradicional para equipos de Taiwan y regiones que usan zh-TW: el modelo esta especializado en este idioma, con soporte secundario de ingles.
- Generacion de notas para reuniones largas: la ventana de 32k tokens permite cubrir reuniones extensas sin dividir la transcripcion en fragmentos, reduciendo la perdida de contexto entre segmentos.
- Prototipado de asistentes de reunion en movilidad: el modelo puede integrarse en apps de grabacion y transcripcion (como Prime Minutes) para generar resumenes automaticos tras la transcripcion.

## Benchmarks y rendimiento

Los datos de evaluacion publicados por el autor se centran en metricas propias del proyecto (cobertura, contradicciones, repeticion), no en benchmarks estandar como MMLU o HumanEval.

| Metrica | Prime6 v2 RC2 | Prime6-3.5GB (retirado) | Prime6-2GB v1 (retirado) | Prime4 |
|---|---|---|---|---|
| Cobertura d3_43 (43 reuniones / 577 preguntas) | 0,6620 | 0,6980 | 0,6145 | 0,6940 |
| Contradicciones por cada 1.000 caracteres (Hydrogen) | 2,05 | 2,23 | 4,44 | 2,90 |
| Tasa de contradiccion por unidad (3 episodios, 2.206 unidades) | 8,12% | 7,64% | 14,37% | 9,04% |
| Afirmaciones sin fundamento | 0,32% | 0,14% | 0,56% | 0,12% |
| Finalizacion limpia (Clean stops) | 42/43 | No disponible | No disponible | No disponible |
| Repeticion de 4-gramas (rep4) | 0,0659 | No disponible | No disponible | No disponible |
| Pruebas de titulo / cita RAG / rechazo | 3/3 | No disponible | No disponible | No disponible |

Rendimiento en dispositivo (Galaxy Note 10+, Snapdragon 855, hilos A53):

| Metrica | Contexto 4k | Contexto 32k |
|---|---|---|
| Velocidad de prefill | 56,6 tok/s | 26,9 tok/s |
| Velocidad de decodificacion | 7,35 tok/s | 3,13 tok/s |
| Memoria pico (VmHWM) | No disponible | 2,11 GiB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: pico de 2,11 GiB en un Galaxy Note 10+ con contexto de 32k; el paquete completo `.litertlm` ocupa 3,68 GB y el grafo principal `.tflite` 1,90 GB.
- Dispositivos soportados: Android con 7 GiB o mas de memoria total (telefonos de 8 GB) e iPhone con 6 GB o mas. En dispositivos de 4 GB (como iPhone 13) el modelo no se ejecuta para resumen (solo grabacion y transcripcion) porque la paginacion de pesos reduce la decodificacion a unos 0,3 tok/s.
- GPU recomendadas: no aplica; el modelo esta disenado para CPU/NPU movil con XNNPACK nativo. No se mencionan GPU de escritorio.
- Cabe en GPU de consumo: no disponible (el modelo esta orientado a movil, no a GPU de escritorio).
- Opciones de despliegue: LiteRT-LM con el motor `Luigi/Prime6-mfa-engine` (operador `voxsum.split_attn`), en Android (x86_64/arm64) e iOS (arm64). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 56,6 tok/s (4k) y 26,9 tok/s (32k); decodificacion de 7,35 tok/s (4k) y 3,13 tok/s (32k) en Galaxy Note 10+.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prime6 v2 RC2 (este) | No disponible (base Gemma 4 E4B) | 32k | ~3,0 bpw (2b+4b por canal) | OpenMDW 1.1 | Hugging Face, LiteRT |
| Prime6-3.5GB | No disponible | No disponible | ~5 bpw | OpenMDW 1.1 | Hugging Face (retirado en 0.58.x) |
| Prime6-2GB v1 | No disponible | No disponible | Cuantizacion de baja precision inicial | OpenMDW 1.1 | Hugging Face (retirado) |
| Prime4 | No disponible | 4k (ventana dividida) | No disponible | OpenMDW 1.1 | Hugging Face |

La comparativa se limita a la propia familia Prime, ya que no se han identificado modelos comparables de resumen de reuniones en chino tradicional para dispositivo en la informacion disponible.

## Limitaciones y advertencias

- El modelo esta especializado en chino tradicional (zh-TW) y tiene soporte limitado de ingles; no se ha evaluado su rendimiento en otros idiomas.
- La licencia OpenMDW 1.1 (etiquetada como "other") debe revisarse antes de uso comercial; no se detallan las restricciones concretas en la informacion disponible.
- Requiere un motor de inferencia personalizado (`Luigi/Prime6-mfa-engine`) y un operador propio (`voxsum.split_attn`); no es compatible con runtimes estandar como vLLM o llama.cpp.
- En dispositivos con 4 GB de RAM (como iPhone 13) el modelo no ejecuta el resumen debido a la paginacion de pesos, con decodificacion de aproximadamente 0,3 tok/s.
- La tasa de contradicciones por unidad es del 8,12% y la cobertura d3_43 es de 0,6620, inferior a la de Prime6-3.5GB (0,6980) y Prime4 (0,6940); el modelo prioriza el tamano reducido sobre la calidad maxima.
- El modelo puede generar afirmaciones sin fundamento (tasa del 0,32%) y tiene una tasa de repeticion de 4-gramas de 0,0659.
- No se han publicado datos sobre sesgos, alucinaciones en dominios especificos ni evaluaciones de seguridad.
- El repositorio incluye archivos heredados de versiones retiradas; debe usarse el subdirectorio `v2-rc2/` para la version actual.

## Enlaces

- Hugging Face: https://huggingface.co/Luigi/Prime6-2GB-meeting-summarizer-zh-LiteRT
- Subdirectorio v2-rc2: https://huggingface.co/Luigi/Prime6-2GB-meeting-summarizer-zh-LiteRT/tree/main/v2-rc2
- Version fijada (commit 69436ad5): https://huggingface.co/Luigi/Prime6-2GB-meeting-summarizer-zh-LiteRT/tree/69436ad573f2ac386afe648ab8ee1032c179c588/v2-rc2
- Motor de inferencia: https://huggingface.co/Luigi/Prime6-mfa-engine
- Prime6-3.5GB: https://huggingface.co/Luigi/Prime6-3.5GB-meeting-summarizer-zh-LiteRT
- Prime4: https://huggingface.co/Luigi/gemma-4-E4B-meeting-agent-zh-LiteRT
- Informes de evaluacion (GitHub): https://github.com/vieenrose/meeting-summarizer/tree/main/reports/rc2
- PrimeMinutes PR #60: https://github.com/vieenrose/PrimeMinutes/pull/60
- PrimeMinutes PR #61: https://github.com/vieenrose/PrimeMinutes/pull/61
