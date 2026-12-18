# debdut/musci-asr-2.4b-mixed-4-8-tight

## Resumen

Musci-ASR-2.4B (`mixed_4_8_tight`) es una conversion cuantizada en formato MLX del modelo de reconocimiento automatico del habla Musci-research/Musci-ASR-2.4B, publicada por el usuario debdut. El objetivo de esta variante es ejecutar transcripcion de audio en ingles sobre Apple Silicon con un consumo de memoria reducido: el repositorio ocupa 1625,5 MB en disco y alcanza un pico de 2064,9 MB de memoria Metal durante la inferencia.

La conversion emplea una cuantizacion mixta de 4 y 8 bits (4,88 bits de media, 5,38 bits efectivos): las capas de encoder y LM en los extremos, el `audio_adapter` y `embed_tokens` se cuantizan a 8 bits, mientras que las capas internas de atencion y FFN se cuantizan a 4 bits; normas, convoluciones y sesgos se mantienen en `bfloat16`. El modelo conserva el frontend log-mel de 128 bins estilo Whisper a 16 kHz y la atencion de encoder con ventana (`n_window=50`, `n_window_infer=800`).

Es relevante porque demuestra que un modelo ASR de 2,4B de parametros nominales puede ejecutarse en un Mac con GPU integrada manteniendo un WER del 7,05 % en un conjunto de evaluacion en ingles, con un RTFx de 19,3x. La licencia Apache 2.0 facilita su uso tanto en investigacion como en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder ASR con frontend log-mel (128 bins, 16 kHz) y atencion de encoder con ventana; detalles internos no disponibles |
| Parametros totales | 446.452.096 (metadatos del Hub); el nombre comercial indica 2,4B en el modelo base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de atencion de audio: `n_window=50`, `n_window_infer=800`) |
| Tipos de cuantizacion | MLX `mixed_4_8_tight`: 4 y 8 bits mixtos (4,88 bits medios / 5,38 bits efectivos); `bfloat16` en normas, convoluciones y sesgos |
| Idiomas soportados | Ingles (`en`, alfabeto latino) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (`safetensors` + `custom_code`), libreria `mlx` |

## Arquitectura y entrenamiento

El modelo es una fina adaptacion del checkpoint base Musci-research/Musci-ASR-2.4B, un sistema de reconocimiento automatico del habla disenado para transcripcion en ingles. La arquitectura combina un encoder de audio con atencion por ventanas deslizantes (`n_window=50`, `n_window_infer=800`) y un decoder de lenguaje que genera la transcripcion token a token. El frontend de audio es un extractor log-mel de 128 bins a 16 kHz, compatible con la convencion de Whisper, almacenado en `feature_extractor.safetensors`.

La innovacion principal de esta variante es la cuantizacion mixta `mixed_4_8_tight`: se asignan 8 bits a las capas mas sensibles a la precision (encoder y LM en los extremos, `audio_adapter`, `embed_tokens`) y 4 bits a las capas internas de atencion y FFN, dejando en `bfloat16` las normas, convoluciones y sesgos. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens utilizados ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Transcripcion de audio en ingles (ASR) a partir de ficheros WAV a 16 kHz.
- Generacion de marcas temporales opcionales de 2 segundos mediante el flag `--time-markers`.
- Control del numero maximo de tokens generados con `--max-tokens`.
- Soporte de plantilla de chat (`chat_template_default.py`) para el formato de prompt.
- Ejecucion nativa en Apple Silicon mediante MLX, con carga rapida (0,27 s segun la model card).
- No se documentan capacidades de vision, audio generativo, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Transcripcion local en Mac: un desarrollador puede transcribir grabaciones de reuniones o notas de voz directamente en su portatil Apple Silicon sin enviar audio a la nube, gracias al bajo pico de memoria Metal (2064,9 MB) y al RTFx de 19,3x.
- Subtitulado y actas de reunion: el flag `--time-markers` permite generar marcas temporales cada 2 segundos, utiles para construir subtitulos o alinear transcripciones con el audio.
- Prototipado de pipelines ASR: el modelo sirve como componente de referencia para evaluar calidad de transcripcion en ingles antes de escalar a un despliegue en servidor.
- Investigacion en cuantizacion: permite estudiar el impacto de la cuantizacion mixta 4/8 bits sobre el WER (7,05 % en el conjunto de evaluacion) frente al modelo base sin cuantizar.
- Aplicaciones de accesibilidad: transcripcion en tiempo real de audio en ingles para generar texto en pantalla en entornos de escritorio con GPU integrada.
- Integracion en herramientas de linea de comandos: el script `infer_mlx.py` y la funcion `transcribe` permiten incorporar la transcripcion a scripts de procesamiento por lotes de ficheros de audio.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre `eval_data/manifest.json` (ingles, 8 muestras):

| Metrica | Valor |
|---|---:|
| Formato / precision | MLX `mixed_4_8_tight` (4,88 bits medios / 5,38 bits efectivos) |
| Tamano en disco | 1625,5 MB |
| Pico de memoria Metal | 2064,9 MB |
| Tiempo de carga | 0,27 s |
| RTFx global | 19,3x |
| WER / CER global | 7,05 % / 3,17 % |
| WER / CER en `en` | 7,1 % / 3,2 % |

No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU o HumanEval, no aplicables a un modelo ASR) ni comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: pico de 2064,9 MB de memoria Metal durante la inferencia, con 1625,5 MB en disco.
- GPU recomendadas: Apple Silicon con soporte Metal (la libreria MLX requiere chips de la serie M de Apple); no se documenta soporte para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon que disponga de al menos 2 GB de memoria unificada libre.
- Opciones de despliegue: MLX (`infer_mlx.py` para CLI y `musci_mlx_infer.transcribe` para Python); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTFx de 19,3x y tiempo de carga de 0,27 s segun la model card.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base Musci-research/Musci-ASR-2.4B comparte arquitectura y licencia, pero esta variante anade la cuantizacion mixta MLX y reduce el tamano en disco a 1625,5 MB; no se han publicado cifras del modelo base para comparar WER o RTFx.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| debdut/musci-asr-2.4b-mixed-4-8-tight | 446.452.096 (metadatos) | no disponible | WER 7,05 %, RTFx 19,3x | Apache 2.0 | Hugging Face (MLX) |
| Musci-research/Musci-ASR-2.4B | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos ASR | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta cobertura multilingue.
- El conjunto de evaluacion tiene solo 8 muestras, por lo que las cifras de WER y CER tienen poca significancia estadistica.
- El modelo esta orientado exclusivamente a Apple Silicon mediante MLX; no hay pesos GGUF, safetensors estandar para transformers ni soporte documentado en CUDA.
- La cuantizacion a 4 bits en capas internas puede degradar la precision en audio con ruido, acentos marcados o vocabulario especializado; no se publican comparativas con el modelo sin cuantizar.
- Riesgo de alucinacion en pasajes de audio ininteligible o silencios, comun en modelos ASR encoder-decoder; se recomienda validar en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de mantenimiento ni issues publicos.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base Musci-research/Musci-ASR-2.4B por si imponen condiciones adicionales.
- No se documenta el dataset de entrenamiento ni sesgos conocidos del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/debdut/musci-asr-2.4b-mixed-4-8-tight
- Modelo base: https://huggingface.co/Musci-research/Musci-ASR-2.4B
