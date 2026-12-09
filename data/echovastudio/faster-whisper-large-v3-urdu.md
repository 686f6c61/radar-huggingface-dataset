# echovastudio/faster-whisper-large-v3-urdu

## Resumen

faster-whisper-large-v3-urdu es una conversion al formato CTranslate2 del modelo kingabzpro/whisper-large-v3-urdu, un Whisper large-v3 afinado para reconocimiento automatico del habla en urdu sobre el corpus Common Voice 17.0. Lo publica el usuario echovastudio como artefacto listo para inferencia con faster-whisper, la implementacion basada en CTranslate2 que reduce el consumo de memoria y acelera la decodificacion frente a la implementacion original de OpenAI. El modelo hereda la arquitectura encoder-decoder transformer de Whisper large-v3 (aproximadamente 1550 millones de parametros) y una ventana de audio de 30 segundos por segmento.

El problema que resuelve es concreto: permitir desplegar ASR en urdu con un pipeline rapido y de baja latencia sin tener que convertir manualmente los pesos desde el formato Transformers. El repositorio incluye los pesos en FP16 y el tokenizer de openai/whisper-large-v3, ya que el modelo de origen no lo incluia. La licencia es Apache 2.0 y el repositorio ocupa 3,1 GB.

Es relevante para equipos que necesitan transcripcion en urdu en produccion y prefieren CTranslate2 por su soporte de cuantizacion (int8, int8_float16, float16) y su integracion con faster-whisper. No obstante, es un artefacto de conversion: no aporta entrenamiento nuevo ni evaluacion propia, y su calidad depende enteramente del modelo de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3 (encoder-decoder transformer) convertido a CTranslate2 |
| Parametros totales | aproximadamente 1550 millones (heredados de Whisper large-v3; no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 30 segundos por segmento (caracteristica de Whisper; no detallado en la model card) |
| Tipos de cuantizacion | pesos guardados en FP16; convertible en carga via `compute_type` (float32, float16, int8_float16, int8) |
| Idiomas soportados | urdu (ur) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (modelo binario); incluye preprocessor_config.json y tokenizer.json |

## Arquitectura y entrenamiento

La arquitectura subyacente es Whisper large-v3 de OpenAI: un transformer encoder-decoder con atencion completa, entrenado originalmente para transcripcion y traduccion multilingue sobre audio de 30 segundos. El modelo de origen kingabzpro/whisper-large-v3-urdu es un fine-tuning de large-v3 sobre el split en urdu de Common Voice 17.0. La model card no detalla hiperparametros, numero de pasos, composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion remite a la model card del modelo fuente.

La contribucion de este repositorio es puramente de infraestructura: la conversion se realizo con `ct2-transformers-converter` copiando preprocessor_config.json y aplicando cuantizacion float16. Como el repositorio fuente no incluia tokenizer.json, se copio el de openai/whisper-large-v3, verificado como identico mediante added_tokens.json. No hay innovaciones de decodificacion especulativa ni atencion lineal; la ganancia viene del runtime CTranslate2.

## Capacidades

- Reconocimiento automatico del habla en urdu a partir de audio.
- Transcripcion con marcas temporales por segmento (start/end) mediante faster-whisper.
- Procesamiento de audio en CPU, GPU CUDA o Apple Silicon (MPS), segun el parametro `device`.
- Ajuste de precision en tiempo de carga (`compute_type`) para equilibrar velocidad y memoria.
- Deteccion de idioma heredada de Whisper, aunque el modelo esta especializado en urdu.
- No soporta tool calling, function calling ni razonamiento multi-paso; es un modelo puramente ASR.
- No dispone de modo thinking, vision ni audio generativo.

## Casos de uso

- Transcripcion de reuniones en urdu: integrar faster-whisper con este modelo para generar actas con marcas temporales, aprovechando el runtime CTranslate2 para procesar horas de audio en lote.
- Subtitulado de video: generar subtitulos SRT/VTT en urdu a partir de la salida por segmentos con timestamps, adecuado para plataformas de contenido.
- Atencion al cliente en urdu: transcribir llamadas o notas de voz antes de pasarlas a un modulo de analisis o traduccion, con latencia reducida gracias a la cuantizacion int8.
- Investigacion linguistica: construir corpus transcritos de urdu hablado para estudios foneticos o de dialectologia, ejecutando el modelo en CPU con cuantizacion int8 para abaratar costes.
- Accesibilidad: convertir audio en urdu a texto para personas con discapacidad auditiva en entornos educativos o institucionales.
- Pipelines de datos: preprocesar grandes volumenes de audio en urdu para entrenar otros modelos (por ejemplo, traduccion automatica urdu-espanol), usando procesamiento por lotes en GPU.

## Benchmarks y rendimiento

La model card de este repositorio no publica benchmarks propios. El unico dato disponible es el que cita del modelo fuente: WER de 26,0 sobre el split de test de Common Voice 17.0 en urdu. No se dispone de comparaciones con otros modelos en la informacion proporcionada.

| Metrica | Valor | Fuente |
|---|---|---|
| WER en Common Voice 17.0 urdu (test) | 26,0 | model card del modelo fuente (kingabzpro/whisper-large-v3-urdu) |

## Requisitos de hardware

- VRAM estimada: aproximadamente 3 GB en FP16 para los pesos; con overhead de activaciones y decodificacion, entre 4 y 6 GB en GPU. En int8 se reduce a unos 1,6-2 GB de pesos.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090); A100 y H100 para procesamiento por lotes de alto throughput.
- Cabe en GPU de consumo: si, en RTX 3060/4060 en adelante con float16 o int8_float16.
- CPU: viable con cuantizacion int8; el ejemplo de la model card usa `device="cpu"`.
- Apple Silicon: soportado via `device="mps"` segun el ejemplo de la model card.
- Opciones de despliegue: faster-whisper (recomendado), CTranslate2 directamente; no es compatible con vLLM ni llama.cpp por ser un modelo de audio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| faster-whisper-large-v3-urdu (este) | ~1550 M | 30 s por segmento | urdu | Apache 2.0 | CTranslate2 |
| kingabzpro/whisper-large-v3-urdu (origen) | ~1550 M | 30 s por segmento | urdu | no indicada en la informacion disponible | Transformers (safetensors/bin) |
| openai/whisper-large-v3 | ~1550 M | 30 s por segmento | multilingue (99 idiomas) | Apache 2.0 | Transformers, CTranslate2 (via conversion) |

La diferencia principal frente al modelo de origen es el formato y el runtime: este repositorio esta listo para faster-whisper, mientras que el original requiere Transformers o una conversion manual. Frente a whisper-large-v3 sin afinar, este modelo esta especializado en urdu y probablemente obtiene mejor WER en ese idioma, aunque no se dispone de cifras comparativas en la informacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto de conversion, no un modelo entrenado por el autor del repositorio; cualquier defecto de calidad proviene del modelo fuente.
- WER de 26,0 en Common Voice 17.0 urdu indica un margen de error considerable; no es adecuado para transcripcion legal o medica sin revision humana.
- Especializado solo en urdu; el rendimiento en otros idiomas no esta garantizado pese a heredar el tokenizer multilingue de Whisper.
- Riesgo de alucinacion tipico de Whisper en segmentos con silencio, ruido o audio musical.
- Ventana de 30 segundos por segmento; audios mas largos requieren segmentacion por parte del pipeline.
- Sesgos desconocidos: la model card no documenta analisis de sesgos por genero, acento o dialecto.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo fuente y del dataset Common Voice 17.0.
- Repositorio con 0 descargas y 0 likes; sin validacion de la comunidad.
- El tokenizer se copio de openai/whisper-large-v3; aunque se verifico su identidad, es una dependencia externa al modelo fuente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/echovastudio/faster-whisper-large-v3-urdu
- Modelo fuente: https://huggingface.co/kingabzpro/whisper-large-v3-urdu
- Whisper large-v3 original: https://huggingface.co/openai/whisper-large-v3
- faster-whisper (GitHub): https://github.com/SYSTRAN/faster-whisper
- CTranslate2 (documentacion y cuantizacion): https://opennmt.net/CTranslate2/quantization.html
