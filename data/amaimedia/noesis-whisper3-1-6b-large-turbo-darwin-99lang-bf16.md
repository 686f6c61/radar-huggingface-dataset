# AMAImedia/NOESIS-Whisper3-1.6B-Large-Turbo-Darwin-99LANG-BF16

## Resumen
NOESIS-Whisper3-1.6B-Large-Turbo-Darwin-99LANG-BF16 es un modelo de reconocimiento automatico del habla (ASR) multilingue desarrollado por AMAImedia, un estudio independiente liderado por Ilia Bolotnikov. Se trata de un merge por promediado de encoder entre openai/whisper-large-v3 y openai/whisper-large-v3-turbo: conserva el encoder promediado de ambos modelos (32 capas, pesos 0.55/0.45) y retiene el decoder completo de 32 capas de large-v3, lo que le permite combinar la robustez multilingue del modelo completo con las representaciones destiladas de Turbo.

El modelo almacena 1.543.490.560 parametros reales (unos 1,543B), aunque Hugging Face muestra "2B" por redondeo automatico. Con 1280 dimensiones de modelo, vocabulario de 51.866 tokens y soporte para los 99 idiomas del conjunto Whisper, esta pensado como pieza auxiliar dentro de la plataforma NOESIS de doblaje multilingue: identificacion de idioma, timestamps a nivel de palabra, transcripcion base validada y transcripcion de respaldo.

Su relevancia practica esta en el coste: en BF16 ocupa aproximadamente 2,0 GB de VRAM y el repositorio pesa 3,091 GB, por lo que se ejecuta comodamente en una GPU de consumo de 6 GB. Se carga con `transformers.WhisperForConditionalGeneration.from_pretrained` sin modificaciones y se distribuye bajo licencia MIT, lo que facilita su integracion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | WhisperForConditionalGeneration (transformer encoder-decoder) |
| Parametros totales | 1.543.490.560 (~1,543B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | BF16 (version publicada); no se documentan otras en la informacion disponible |
| Idiomas soportados | 99 idiomas (conjunto multilingue de Whisper) |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16) |
| Capas de encoder | 32 (promediadas de large-v3 y Turbo, pesos 0.55/0.45) |
| Capas de decoder | 32 (retenidas de large-v3) |
| Dimension del modelo (d_model) | 1280 |
| Vocabulario | 51.866 |
| Tamano del repositorio | 3,091 GB decimal (2,879 GiB); model.safetensors 3,087 GB |
| VRAM estimada | ~2,0 GB en BF16 |
| Libreria | transformers |
| Fecha de publicacion | 2026-08-28 |

## Arquitectura y entrenamiento
La arquitectura es la de Whisper large-v3: un transformer encoder-decoder con 1280 dimensiones ocultas y vocabulario de 51.866 tokens. La innovacion del modelo no esta en el entrenamiento desde cero, sino en la fusion: el encoder se obtiene promediando los pesos de los encoders de whisper-large-v3 y whisper-large-v3-turbo con coeficientes 0.55 y 0.45 respectivamente, mientras que el decoder se mantiene integro desde large-v3. El resultado conserva la profundidad de representacion del modelo grande en la generacion y aprovecha las representaciones destiladas de Turbo en la codificacion del audio.

No se documenta en la informacion disponible un proceso de entrenamiento adicional, fine-tuning, RLHF ni DPO sobre el merge; el dataset declarado es openai/whisper-multilingual, heredado de los modelos base. El autor enmarca el modelo dentro del framework DHCF-FNO (Deterministic Hybrid Control Framework for Frozen Neural Operators) de su plataforma de doblaje, pero no se aportan detalles tecnicos sobre dicho framework ni sobre datos de entrenamiento propios.

## Capacidades
- Reconocimiento automatico del habla multilingue en los 99 idiomas del conjunto Whisper.
- Identificacion de idioma (language identification) dentro de pipelines de doblaje.
- Timestamps a nivel de palabra para alineacion y subtitulado.
- Transcripcion base validada y transcripcion de respaldo (fallback) para los idiomas cubiertos.
- Carga directa con transformers mediante `WhisperForConditionalGeneration.from_pretrained`.
- Inferencia en BF16 en GPU de consumo de 6 GB.
- Integracion como componente auxiliar en pipelines de doblaje automatizado (plataforma NOESIS).
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla del ASR en la informacion disponible.

## Casos de uso
- Doblaje automatizado multilingue: el modelo actua como ASR auxiliar en la plataforma NOESIS para transcribir el audio original antes de la traduccion y sintesis, cubriendo los 99 idiomas de Whisper con una sola instancia en ~2 GB de VRAM.
- Generacion de subtitulos con timestamps: sus marcas temporales a nivel de palabra permiten alinear subtitulos y sincronizar locuciones en postproduccion.
- Identificacion de idioma previa al enrutado: en un pipeline con varios motores ASR, el modelo detecta el idioma de entrada y deriva el audio al motor principal (por ejemplo, omniASR-CTC 7B) o lo procesa directamente.
- Transcripcion de respaldo: cuando el motor primario falla o no cubre un idioma concreto, este Whisper sirve como ruta de fallback validada dentro del bundle NOESIS.
- Transcripcion en local con hardware modesto: con ~2 GB de VRAM en BF16 cabe en portatiles con RTX 3060 de 6 GB, util para prototipado y despliegues en el borde sin GPU de datacenter.
- Investigacion en fusion de modelos: sirve como caso de estudio reproducible de promediado de encoders entre un modelo grande y su variante destilada, con pesos documentados (0.55/0.45).
- Preprocesado de corpus de audio: transcripcion por lotes de grabaciones para construir datasets de entrenamiento o indices de busqueda sobre audio.

## Benchmarks y rendimiento
La model card unicamente reporta una medicion propia: WER de aproximadamente 5-7% en ruso sobre Common Voice 25.0 RU dev, ejecutado en una RTX 3060 de 6 GB el 2026-05-08. No se publican resultados de MMLU, HumanEval, GSM8K ni de benchmarks ASR estandar (LibriSpeech, FLEURS, MLS) en la informacion disponible.

| Modelo | Formato | Tamano | VRAM pico | Inferencia | Cobertura |
|---|---|---:|---:|---|---:|
| omniASR-CTC 300M NF4 | NF4 | 0,20 GB | 0,41 GB | CER 14,81% | 1600+ idiomas |
| omniASR-CTC 1B NF4 | NF4 | 0,57 GB | 0,84 GB | CER 11,11% | 1600+ idiomas |
| omniASR-CTC 3B NF4 | NF4 | 1,79 GB | 2,18 GB | CER 4,63% | 1600+ idiomas |
| omniASR-CTC 7B NF4 | NF4 | 3,72 GB | 4,02 GB | CER 3,70% | 1600+ idiomas |
| Whisper3 Darwin BF16 (este modelo) | BF16 | 3,091 GB | ~2,0 GB | WER ~5-7% RU | 99 idiomas |

Nota: las metricas de la tabla no son directamente comparables entre si (CER frente a WER, y distintos conjuntos de evaluacion segun el autor).

## Requisitos de hardware
- VRAM estimada: aproximadamente 2,0 GB para inferencia en BF16.
- GPU recomendadas: cualquier GPU con 6 GB o mas; el autor valida el modelo en una RTX 3060 Laptop de 6 GB.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060, RTX 4070 y superiores; tambien en GPUs de datacenter (A100, H100) sin aprovechar su capacidad.
- Opciones de despliegue: transformers (ruta oficial documentada). No se confirman en la informacion disponible integraciones con vLLM, llama.cpp, Ollama ni TGI para este modelo concreto.
- Latencia y throughput: no disponibles; solo se reporta el WER de referencia en ruso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NOESIS-Whisper3 Darwin (este) | 1,543B | ventana Whisper de 30 s | 99 | MIT | Hugging Face, 83 descargas |
| openai/whisper-large-v3 | ~1,55B | ventana Whisper de 30 s | 99 | MIT | Hugging Face, ampliamente adoptado |
| openai/whisper-large-v3-turbo | ~809M | ventana Whisper de 30 s | 99 | MIT | Hugging Face |
| NOESIS-omniASR-CTC 7B NF4 | 7B (aprox.) | no disponible | 1600+ | no disponible | Hugging Face (mismo autor) |

Frente a whisper-large-v3, este modelo intercambia parte de la fidelidad del encoder original por las representaciones destiladas de Turbo, manteniendo el decoder grande; frente a Turbo, duplica aproximadamente el numero de parametros pero conserva la calidad de generacion del decoder completo. Frente a omniASR-CTC 7B del mismo autor, ofrece mucha menor cobertura idiomatica pero un coste de VRAM cuatro veces menor.

## Limitaciones y advertencias
- Modelo de merge sin entrenamiento adicional documentado: el rendimiento puede degradarse en dominios o acentos no cubiertos por los modelos base.
- El unico benchmark publicado es un WER de 5-7% en ruso; no hay evidencia publica de calidad en el resto de los 99 idiomas.
- Riesgo de alucinacion tipico de Whisper en audio con ruido, silencios largos o habla no nativa; conviene validar las transcripciones en produccion.
- Ventana de audio de 30 segundos por pasada, propia de la arquitectura Whisper; los audios largos requieren segmentacion externa.
- La cobertura real de idiomas depende de los ficheros de tokenizer y processor de Whisper; los 30 idiomas listados en los metadatos locales son solo los principales de operacion de NOESIS.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo se distribuye como investigacion independiente.
- El modelo esta disenado como ruta auxiliar dentro del bundle NOESIS; el propio autor recomienda omniASR-CTC 7B para transcripcion primaria en 1600+ idiomas.
- No se documentan versiones cuantizadas (GGUF, NF4) de este modelo concreto en la informacion disponible.

## Enlaces
- Hugging Face: https://huggingface.co/AMAImedia/NOESIS-Whisper3-1.6B-Large-Turbo-Darwin-99LANG-BF16
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset: https://huggingface.co/datasets/openai/whisper-multilingual
- Web de la organizacion: https://www.amaimedia.com
- X (Twitter): https://x.com/AMAImediacom
- LinkedIn del autor: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram: https://t.me/AMAImediacom
