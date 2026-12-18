# debdut/omniasr-ctc-3b-gguf-mixed_3_4

## Resumen

`omniasr-ctc-3b-gguf-mixed_3_4` es una conversión a GGUF con cuantización mixta del modelo de reconocimiento automático del habla `facebook/omniASR-CTC-3B`. Lo publica el usuario `debdut` en Hugging Face y está pensado para ejecutarse con el motor `transcribe.cpp`, que implementa la arquitectura `omniasr_ctc`.

El modelo original es un sistema CTC (Connectionist Temporal Classification) multilingüe de 3.080 millones de parámetros que cubre más de 1.600 idiomas mediante un vocabulario SentencePiece de 9.812 tokens embebido en el propio GGUF. La conversión aplica una mezcla de precisiones por capa: `Q8_0` en la proyección de entrada y la cabeza CTC, `Q4_K` en las capas extremas del encoder y la auto-atención, `Q3_K` en las capas FFN y `F32` en convoluciones y normalizaciones.

Su relevancia radica en que permite ejecutar un modelo ASR multilingüe de 3B en CPU con un único fichero de 1.620,5 MB y un tiempo de carga de 0,57 s, algo útil para despliegues locales o entornos sin GPU. No obstante, el rendimiento medido en CPU es bajo (RTFx de 0,3x) y el WER global en la evaluación de 64 muestras y 8 idiomas es del 25,88 %, con una gran variabilidad entre idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CTC ASR (encoder con auto-atención, capas FFN y convoluciones), variante `omniasr_ctc` en `transcribe.cpp` |
| Parametros totales | 3.080.423.508 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: `Q8_0` (proyección de entrada y cabeza CTC), `Q4_K` (primeras/últimas capas del encoder y auto-atención), `Q3_K` (capas FFN), `F32` (convoluciones y normalizaciones) |
| Idiomas soportados | 1.600+ idiomas (vocabulario SentencePiece de 9.812 tokens) |
| Licencia | no disponible |
| Formato de pesos | GGUF (fichero `omniasr-ctc-3b-mixed_3_4.gguf`, 1.620,5 MB) |

## Arquitectura y entrenamiento

La ficha del autor indica que se trata de una conversión GGUF del modelo `facebook/omniASR-CTC-3B`, con arquitectura `omniasr_ctc` soportada por `transcribe.cpp`. El modelo emplea decodificación CTC, lo que implica que la salida es una secuencia de tokens alineada con el audio sin necesidad de un decodificador autorregresivo, y que la cabeza CTC (`head.ctc`) se mantiene en `Q8_0` para preservar precisión en la proyección final.

La cuantización mixta `mixed_3_4` reparte la precisión según la sensibilidad de cada bloque: las capas de entrada y salida y la auto-atención conservan mayor precisión (`Q8_0`/`Q4_K`), mientras que las capas FFN se comprimen a `Q3_K`. Las convoluciones y normalizaciones quedan en `F32`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo original.

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe mediante decodificación CTC.
- Cobertura de más de 1.600 idiomas gracias a un vocabulario SentencePiece de 9.812 tokens integrado en el GGUF.
- Transcripción de audio en un único paso (no autorregresiva), lo que simplifica la integración en pipelines.
- Ejecución en CPU mediante `transcribe.cpp` con la arquitectura `omniasr_ctc`.
- Inspección de metadatos y tensores del GGUF mediante la librería `gguf` de Python.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripción local en CPU: el fichero GGUF de 1.620,5 MB permite transcribir audio en máquinas sin GPU usando `transcribe.cpp`, útil para entornos aislados o de privacidad.
- Subtitulado y actas de reuniones en varios idiomas: la cobertura de 1.600+ idiomas con un solo modelo evita mantener un pipeline distinto por idioma.
- Procesamiento por lotes de archivos de audio en servidores sin acelerador: la carga rápida (0,57 s) y el formato único simplifican el despliegue, aunque el throughput en CPU (RTFx 0,3x) limita el volumen.
- Evaluación comparativa de cuantizaciones: el esquema `mixed_3_4` sirve como referencia para medir el impacto de `Q3_K`/`Q4_K`/`Q8_0` en WER y CER frente al modelo original en `safetensors`.
- Integración en herramientas de línea de comandos: el binario `bench_gguf` permite transcribir un WAV indicando el idioma (`en`, `hi`, etc.) de forma directa.
- Investigación en ASR multilingüe de bajo recurso: los idiomas indios evaluados (`bn`, `hi`, `kn`, `ml`, `mr`, `ta`, `te`) permiten estudiar el comportamiento del modelo en lenguas con distintos niveles de recursos.

## Benchmarks y rendimiento

Evaluación del autor sobre 64 muestras en 8 idiomas con `/tmp/bench_gguf`:

| Metrica | Valor |
|---|---|
| Tamano en disco | 1.620,5 MB |
| Tiempo de carga | 0,57 s |
| RTFx (CPU) | 0,3x |
| WER global | 25,88 % |
| CER global | 7,89 % |

Desglose por idioma (WER % / CER %):

| `bn` | `en` | `hi` | `kn` | `ml` | `mr` | `ta` | `te` |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 23,0/5,9 | 10,9/3,9 | 16,8/4,7 | 23,8/5,7 | 25,8/4,6 | 42,9/10,0 | 51,2/23,5 | 20,9/3,5 |

No se han publicado resultados de benchmarks frente a modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el autor reporta ejecución en CPU con `transcribe.cpp`.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible; el tamaño del fichero (1.620,5 MB) sugiere que podría cargarse en GPUs con 4 GB o más, pero no hay datos confirmados.
- Opciones de despliegue: `transcribe.cpp` (arquitectura `omniasr_ctc`) y el binario de evaluación `bench_gguf`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTFx de 0,3x en CPU, es decir, aproximadamente 3,3 segundos de cómputo por segundo de audio; tiempo de carga de 0,57 s.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. La única referencia directa es el modelo original `facebook/omniASR-CTC-3B` en `safetensors`, del que esta ficha es una conversión GGUF cuantizada; no se han publicado métricas comparativas entre ambos en la información disponible.

## Limitaciones y advertencias

- El WER global del 25,88 % es alto y muy desigual: `en` (10,9 %) y `te` (20,9 %) rinden mejor que `mr` (42,9 %) y `ta` (51,2 %, con CER del 23,5 %).
- La evaluación se basa en solo 64 muestras y 8 idiomas, por lo que no es representativa de los 1.600+ idiomas declarados.
- El RTFx de 0,3x en CPU implica un throughput bajo; no es adecuado para transcripción en tiempo real en CPU.
- La cuantización `Q3_K` en las capas FFN puede degradar la precisión respecto al modelo original; no se aporta comparación con el modelo en `safetensors`.
- La licencia no está indicada en la información disponible, por lo que no se puede confirmar el uso comercial.
- No se documentan sesgos, riesgos de alucinación específicos ni limitaciones de contexto del modelo.
- El repositorio tiene 0 descargas y 0 likes, y no consta validación externa de la conversión.

## Enlaces

- Repositorio GGUF: https://huggingface.co/debdut/omniasr-ctc-3b-gguf-mixed_3_4
- Modelo original: https://huggingface.co/facebook/omniASR-CTC-3B
