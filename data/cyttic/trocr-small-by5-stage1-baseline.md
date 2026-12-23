# cyttic/trocr-small-BY5-stage1-baseline

## Resumen

`cyttic/trocr-small-BY5-stage1-baseline` es un modelo de reconocimiento óptico de caracteres (OCR) basado en la arquitectura TrOCR (Vision Encoder Decoder de tipo transformer) y publicado por el usuario cyttic en Hugging Face. Se trata de un ajuste fino (fine-tuning) del modelo base `cyttic/trocr-hebrew-small-untrained`, orientado a la transcripcion de texto en imagenes, presumiblemente en escritura hebrea segun la nomenclatura del modelo base.

El modelo cuenta con 235.097.600 parametros y se distribuye en formato safetensors bajo la libreria transformers, con un tamano de repositorio de 2,8 GB. Su pipeline declarado es `image-text-to-text`, lo que lo situa en la categoria de modelos de vision-lenguaje especializados en OCR.

La relevancia de esta ficha es limitada: se trata de un checkpoint intermedio o linea base (stage1-baseline) con metricas de evaluacion pobres (CER de 0,7764 y WER de 1,2183), lo que indica que el modelo no esta listo para uso en produccion y debe entenderse como un punto de partida experimental dentro de una linea de entrenamiento mayor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Encoder Decoder (TrOCR, transformer encoder-decoder) |
| Parametros totales | 235.097.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TrOCR, un esquema vision-encoder-decoder en el que un codificador de vision procesa la imagen de entrada y un decodificador de texto genera la transcripcion correspondiente. El checkpoint parte de `cyttic/trocr-hebrew-small-untrained`, un modelo base sin entrenar de la misma familia, y ha sido ajustado mediante la libreria `transformers` con `Trainer`.

Los hiperparametros de entrenamiento documentados son: learning rate de 5e-05, tamano de batch de entrenamiento de 8 (con acumulacion de gradientes de 2, batch total de 16), semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal con 1550 pasos de warmup, una sola epoca y precision mixta nativa (AMP). El entrenamiento alcanzo el paso 15500 con una perdida de validacion final de 6,0938. No se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes: el pipeline declarado es `image-text-to-text`.
- Transcripcion de texto en imagenes, presumiblemente orientada a escritura hebrea por la nomenclatura del modelo base.
- Generacion de texto condicionada a imagen mediante arquitectura encoder-decoder.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta modo de razonamiento (etiquetas think) ni capacidades de audio.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Digitalizacion de documentos historicos en hebreo: el modelo podria emplearse como linea base para transcribir manuscritos o impresos escaneados, aunque sus metricas actuales (CER 0,7764) lo hacen inviable sin un ajuste adicional significativo.
- Investigacion en OCR de escrituras semiticas: sirve como punto de partida reproducible para experimentos de fine-tuning sobre el modelo base `trocr-hebrew-small-untrained`.
- Benchmark interno de pipelines de OCR: permite comparar el rendimiento de distintas configuraciones de entrenamiento frente a esta linea base.
- Extraccion de texto en imagenes para tareas de archivado: util como componente experimental en prototipos de indexacion documental, siempre que se valide el error de transcripcion.
- Generacion de datasets sinteticos de entrenamiento: el checkpoint puede usarse para producir transcripciones preliminares que luego se revisan manualmente.
- Educacion y docencia: ejemplo practico de fine-tuning de un modelo vision-encoder-decoder con la libreria transformers.

## Benchmarks y rendimiento

El autor declara en la model card los siguientes resultados en el conjunto de evaluacion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 6,0938 |
| CER | 0,7764 |
| WER | 1,2183 |

Evolucion durante el entrenamiento (seleccion de pasos):

| Paso | Epoch | Validation Loss | CER | WER |
|---|---|---|---|---|
| 2000 | 0,1290 | 6,5431 | 0,8336 | 1,3404 |
| 8000 | 0,5161 | 6,1883 | 0,7629 | 1,1179 |
| 15500 | 1,0 | 6,0938 | 0,7764 | 1,2183 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 235 millones de parametros en precision fp32 el modelo ocupa aproximadamente 0,94 GB de pesos, y en fp16 aproximadamente 0,47 GB, a lo que se suma la memoria de activaciones del encoder de vision.
- GPU recomendadas: no disponible; por tamano, el modelo cabe en GPU de consumo como RTX 3060, RTX 4070 o RTX 4090.
- Cabe en GPU de consumo: si, por el reducido numero de parametros.
- Opciones de despliegue: transformers (libreria declarada); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/trocr-small-BY5-stage1-baseline | 235.097.600 | no disponible | CER 0,7764; WER 1,2183 | cc-by-nc-sa-4.0 | Hugging Face |
| cyttic/trocr-hebrew-small-untrained | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| TrOCR small (Microsoft, original) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Rendimiento muy bajo en las metricas declaradas: CER de 0,7764 y WER de 1,2183 indican que la mayoria de caracteres y palabras se transcriben incorrectamente. No es apto para uso en produccion.
- Modelo etiquetado como `stage1-baseline`, lo que sugiere que es un checkpoint intermedio dentro de un proceso de entrenamiento mayor.
- La model card esta generada automaticamente y contiene secciones sin completar ("More information needed") en descripcion, usos previstos y datos de entrenamiento.
- Licencia cc-by-nc-sa-4.0: prohibido el uso comercial y obligatoria la atribucion y el compartir bajo la misma licencia.
- No se documentan los idiomas soportados ni la composicion del dataset de entrenamiento.
- Riesgo de alucinacion en la transcripcion: al ser un modelo generativo encoder-decoder, puede producir texto no presente en la imagen.
- No se documentan sesgos conocidos ni limitaciones de contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/trocr-small-BY5-stage1-baseline
- Modelo base: https://huggingface.co/cyttic/trocr-hebrew-small-untrained
