# beshoy1612/whisper-medium-egyptian

## Resumen

whisper-medium-egyptian es un ajuste fino (fine-tuning) de openai/whisper-medium, el modelo de reconocimiento automatico del habla (ASR) de OpenAI de 764 millones de parametros, realizado por el usuario beshoy1612. El objetivo declarado por el nombre del repositorio es adaptar Whisper medium al arabe egipcio (dialecto egipcio), una variante del arabe con vocabulario, pronunciacion y gramatica propios que los modelos multilingues genericos suelen transcribir con alta tasa de error.

El modelo se publica bajo licencia Apache 2.0 en formato safetensors compatible con la libreria transformers y con el pipeline automatic-speech-recognition. Es relevante porque los dialectos arabes estan poco cubiertos por los modelos ASR de proposito general, y los ajustes finos comunitarios como este son la via habitual para mejorar la transcripcion en dominios y variantes linguisticas concretas.

La informacion publicada es escasa: la model card se genero automaticamente con el Trainer y no detalla el conjunto de datos de entrenamiento ni el conjunto de evaluacion. El unico dato de rendimiento declarado es un WER de 26,5654 y una perdida de validacion de 0,3029 sobre un conjunto de evaluacion no especificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper, openai/whisper-medium) |
| Parametros totales | 763.857.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper medium admite ventanas de audio de 30 segundos por segmento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion a 8 y 4 bits mediante herramientas externas) |
| Idiomas soportados | no disponible (el nombre del repositorio indica arabe egipcio; la model card no declara lista de idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 30.6 GB |
| Modelo base | openai/whisper-medium |
| Pipeline | automatic-speech-recognition |
| Libreria | transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper medium: un transformer encoder-decoder con 764 millones de parametros que procesa audio en ventanas de 30 segundos convertidas a espectrogramas log-Mel y genera texto autoregresivamente. El ajuste fino se realizo con el Trainer de Hugging Face (etiqueta generated_from_trainer) sobre el checkpoint openai/whisper-medium.

Los hiperparametros declarados son: learning rate de 1e-05, tamano de lote de entrenamiento de 8 con 4 pasos de acumulacion de gradiente (lote total efectivo de 32), semilla 42, optimizador AdamW con bitsandbytes (ADAMW_BNB) y betas (0,9; 0,999), planificador lineal, precision mixta nativa (Native AMP) y un total de 1.000.000 de pasos configurados. El registro de entrenamiento muestra 10 puntos de evaluacion entre los pasos 108 y 875, con una perdida de entrenamiento que desciende de 3,3746 a 2,0221 y un WER de validacion que oscila entre 25,1244 (paso 523) y 35,4120 (paso 361). El conjunto de datos de entrenamiento no se especifica ("unknown dataset" en la model card) y no se documenta el uso de RLHF, DPO ni tecnicas adicionales.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) mediante el pipeline automatic-speech-recognition de transformers.
- Especializacion declarada en arabe egipcio por el nombre del repositorio, aunque la model card no detalla la cobertura linguistica real.
- Transcripcion multilingue potencial heredada del modelo base Whisper medium, no verificada en esta version ajustada.
- No se documentan capacidades de traduccion, deteccion de idioma, marcas de tiempo, tool calling, agentes, razonamiento multi-paso, vision ni audio bidireccional.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripcion de llamadas de atencion al cliente en arabe egipcio: el modelo convierte grabaciones de centros de contacto en texto para analisis de calidad, busqueda y cumplimiento, aprovechando el ajuste fino sobre la variante dialectal que Whisper medium generico transcribe peor.
- Subtitulado de contenido audiovisual egipcio: series, videos de YouTube y podcast en arabe egipcio pueden transcribirse con el pipeline de ASR para generar subtitulos revisables por un editor humano.
- Actas y notas de reuniones en arabe egipcio: transcripcion de grabaciones internas para generar resumenes posteriores con un modelo de lenguaje, siempre con revision humana dado el WER declarado del 26,5654 %.
- Investigacion en dialectologia arabe: generacion de transcripciones de referencia para comparar el rendimiento de distintos modelos ASR sobre el dialecto egipcio.
- Prototipado de asistentes de voz regionales: integracion del modelo como componente ASR en un pipeline de voz a texto para aplicaciones dirigidas a usuarios egipcios.
- Evaluacion comparativa de ajustes finos comunitarios: uso del checkpoint como linea base en experimentos de fine-tuning adicional sobre corpus propios de arabe egipcio.
- Accesibilidad: transcripcion automatica de audios en arabe egipcio para personas con discapacidad auditiva, con supervision humana por la tasa de error.

## Benchmarks y rendimiento

Los unicos resultados publicados son los declarados por el autor en la model card y en el model-index (que no incluye entradas de resultados estructurados). No hay comparacion con otros modelos.

| Metrica | Valor | Conjunto |
|---|---|---|
| WER (evaluacion final) | 26,5654 | Conjunto de evaluacion no especificado |
| Perdida de validacion (evaluacion final) | 0,3029 | Conjunto de evaluacion no especificado |
| Perdida de entrenamiento (ultimo registro, paso 875) | 2,0221 | Entrenamiento |
| Mejor WER intermedio (paso 523) | 25,1244 | Conjunto de evaluacion no especificado |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 3,1 GB solo para pesos, mas memoria de activaciones y buffers de audio; en la practica entre 4 y 6 GB.
- En fp16/bf16: aproximadamente 1,5 GB de pesos, con un total estimado de 2 a 4 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente para inferencia; en entornos de servidor, A100, H100, L4 o T4 funcionan sin problemas.
- Cabe en GPU consumer: si, en tarjetas con 6 GB o mas de VRAM en fp16; con cuantizacion a 8 bits puede ejecutarse en GPUs de 4 GB.
- Opciones de despliegue: transformers (pipeline automatic-speech-recognition), vLLM no aplica directamente por ser un modelo de audio, llama.cpp/whisper.cpp (requiere conversion de pesos a GGUF), Faster-Whisper (CTranslate2), Hugging Face Inference Endpoints (el tag endpoints_compatible indica compatibilidad).
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | WER declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beshoy1612/whisper-medium-egyptian | 763.857.920 | Ventanas de 30 s | 26,5654 (conjunto no especificado) | apache-2.0 | Hugging Face, 10 descargas |
| openai/whisper-medium | 763.857.920 | Ventanas de 30 s | No disponible en esta ficha | apache-2.0 | Hugging Face, ampliamente usado |
| openai/whisper-large-v3 | 1.550 millones | Ventanas de 30 s | No disponible en esta ficha | apache-2.0 | Hugging Face |
| whisper-small | 244 millones | Ventanas de 30 s | No disponible en esta ficha | apache-2.0 | Hugging Face |

La comparativa se limita a datos de arquitectura y licencia; no hay resultados de benchmarks comparables publicados en la informacion disponible para este ajuste fino.

## Limitaciones y advertencias

- La model card esta generada automaticamente y no documenta el conjunto de datos de entrenamiento, el conjunto de evaluacion ni la composicion linguistica real; el WER de 26,5654 % no es interpretable sin conocer el corpus de evaluacion.
- El WER declarado es alto para produccion sin revision humana; implica aproximadamente una palabra erronea de cada cuatro.
- Sesgos conocidos: no disponibles; al ser un ajuste fino sobre un corpus no documentado, pueden existir sesgos de dominio y de hablantes no representados.
- Riesgo de alucinacion en transcripcion: Whisper tiende a generar texto plausible en segmentos de silencio o ruido; este riesgo no se ha evaluado en esta version.
- Limitacion de contexto: Whisper procesa audio en ventanas de 30 segundos; audios mas largos requieren troceado y pueden perder coherencia en los bordes.
- Cobertura de idiomas no declarada; el uso fuera del arabe egipcio no esta garantizado y puede degradar respecto al modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base openai/whisper-medium tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas; conviene verificar la procedencia del corpus de entrenamiento, que no se documenta.
- El repositorio ocupa 30,6 GB para un modelo de 764 millones de parametros, lo que sugiere la presencia de multiples checkpoints o artefactos de entrenamiento; conviene revisar que archivos se descargan antes de desplegar.
- El numero de descargas (10) y de likes (0) indica que el modelo no ha sido validado por la comunidad; no se recomienda su uso en produccion sin evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/beshoy1612/whisper-medium-egyptian
- Modelo base: https://huggingface.co/openai/whisper-medium
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
