# cyttic/trocr-freefonts-s42-full250k

## Resumen

`cyttic/trocr-freefonts-s42-full250k` es un modelo de reconocimiento óptico de caracteres (OCR) basado en la arquitectura TrOCR (VisionEncoderDecoder de Hugging Face Transformers), afinado por el usuario cyttic a partir del checkpoint `cyttic/exp2-frozen-benyehuda-cont`. El modelo resuelve el problema de transcribir texto en imagen a secuencia de caracteres, con especial énfasis en tipografías libres («freefonts») y en la continuación del entrenamiento sobre un modelo previo congelado.

El checkpoint tiene 299.495.168 parámetros (aproximadamente 300 millones), se distribuye en formato safetensors con un tamaño de repositorio de 7,2 GB y se etiqueta con la tarea `image-text-to-text`. La licencia es CC BY-NC-SA 4.0, lo que restringe el uso comercial. El entrenamiento se realizó durante 3 épocas (46.488 pasos) con un learning rate de 2e-5, batch total de 16 y precisión de AdamW fused, alcanzando en el conjunto de evaluación una pérdida de 0,4009, un CER de 0,0212 y un WER de 0,0598.

Su relevancia radica en que ofrece una alternativa afinada para OCR sobre fuentes tipográficas abiertas con métricas de error publicadas en la propia model card, si bien la documentación del autor es mínima y no detalla el dataset de entrenamiento ni el conjunto de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VisionEncoderDecoder (TrOCR, encoder de visión + decoder de texto tipo transformer) |
| Parametros totales | 299.495.168 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TrOCR de tipo VisionEncoderDecoder: un encoder de visión procesa la imagen de entrada y un decoder autorregresivo genera la secuencia de texto reconocido, tal como indica la etiqueta `vision-encoder-decoder` del Hub. El checkpoint es un fine-tuning de `cyttic/exp2-frozen-benyehuda-cont`, lo que sugiere que el encoder o parte del modelo base se mantuvo congelado durante el proceso de ajuste, aunque la model card no detalla qué componentes se congelaron.

El entrenamiento se realizó con el Trainer de Transformers (versión 5.15.0, PyTorch 2.11.0+cu128, Datasets 5.0.1, Tokenizers 0.22.2) durante 3 épocas, con 46.488 pasos totales, batch de entrenamiento de 8 y acumulación de gradientes de 2 (batch efectivo de 16), learning rate de 2e-5 con scheduler lineal y 4.649 pasos de warmup, semilla 42 y optimizador AdamW fused. La evolución del entrenamiento muestra una reducción sostenida del CER desde 0,2114 en el paso 2.000 hasta 0,0212 en el paso final, y del WER desde 0,4229 hasta 0,0598. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Reconocimiento de texto en imágenes (OCR) mediante generación de secuencia, con métricas de CER y WER evaluadas.
- Procesamiento de tipografías libres («freefonts») como dominio principal de ajuste.
- Generación de texto condicionada a imagen de entrada (pipeline `image-text-to-text`).
- Compatibilidad con la librería Transformers y con endpoints de inferencia (`endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión general más allá del OCR ni modo de pensamiento.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Digitalización de documentos con tipografías abiertas: el modelo transcribe imágenes de texto renderizado con fuentes libres, escenario para el que fue específicamente afinado, con un WER de 0,0598 en evaluación.
- Extracción de texto en pipelines de OCR de bajo coste: al tener ~300 millones de parámetros, puede desplegarse en una GPU de gama media y usarse como etapa de reconocimiento en flujos de digitalización masiva.
- Procesamiento de carteles y materiales gráficos con fuentes tipográficas libres: útil en proyectos de accesibilidad o catalogación donde el texto aparece en fuentes abiertas.
- Generación de datasets sintéticos de OCR: el modelo puede servir para validar o anotar imágenes renderizadas con fuentes libres en procesos de etiquetado.
- Integración en aplicaciones de lectura asistida: transcripción de texto en imágenes capturadas por cámara en entornos controlados con tipografías conocidas.
- Evaluación comparativa de modelos OCR: sus métricas publicadas (CER 0,0212, WER 0,0598) permiten usarlo como línea base en experimentos de reconocimiento de texto.

## Benchmarks y rendimiento

La model card declara métricas en el conjunto de evaluación, pero el campo `results` del model-index está vacío, por lo que no hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Valor (conjunto de evaluacion) |
|---|---|
| Loss | 0,4009 |
| CER | 0,0212 |
| WER | 0,0598 |

Evolución destacada durante el entrenamiento: en el paso 2.000 el CER era 0,2114 y el WER 0,4229; en el paso 46.488 (época 3) se alcanzaron CER 0,0212 y WER 0,0598. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con ~300 millones de parámetros en fp32 el peso ronda los 1,2 GB, y en fp16/bf16 aproximadamente 0,6 GB, aunque no se confirma el tipo de precisión de despliegue.
- GPU recomendadas: no disponibles; por tamaño, cabría en GPUs consumer como RTX 3090, RTX 4090 o inferiores con suficiente VRAM, aunque no hay datos oficiales.
- Cabe en GPU consumer: previsiblemente sí por el tamaño del modelo, sin confirmación del autor.
- Opciones de despliegue: Transformers (librería declarada), endpoints compatibles del Hub; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos oficiales en la información proporcionada. Como referencia de categoría, el modelo pertenece a la familia TrOCR de ~300 millones de parámetros, pero no se han publicado comparativas con alternativas concretas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| cyttic/trocr-freefonts-s42-full250k | 299.495.168 | no disponible | cc-by-nc-sa-4.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas; no es apta para productos comerciales sin autorización.
- La model card está generada automáticamente y contiene secciones sin completar («More information needed»), por lo que faltan detalles sobre dataset, dominio exacto y limitaciones.
- El conjunto de evaluación y el dataset de entrenamiento no se describen, lo que impide verificar la generalización fuera de las tipografías libres.
- Riesgo de alucinación en la transcripción: como modelo generativo, puede producir caracteres o palabras no presentes en la imagen, especialmente con fuentes no vistas o imágenes degradadas.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento en alfabetos distintos del usado en el entrenamiento.
- El modelo está afinado sobre un checkpoint previo congelado; cambios en el encoder o en el preprocesado respecto al modelo base pueden afectar al rendimiento.
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/trocr-freefonts-s42-full250k
- Modelo base: https://huggingface.co/cyttic/exp2-frozen-benyehuda-cont
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
