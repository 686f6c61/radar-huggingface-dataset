# cyttic/trocr-freefonts-s42-full250k

## Resumen

trocr-freefonts-s42-full250k es un modelo de reconocimiento óptico de caracteres (OCR) basado en la arquitectura TrOCR (vision-encoder-decoder) y publicado por el usuario cyttic en Hugging Face. Se trata de un ajuste fino del modelo cyttic/exp2-frozen-benyehuda-cont, orientado a la transcripción de texto en imágenes con un conjunto de datos de fuentes tipográficas variadas ("freefonts") y 250 000 muestras de entrenamiento, según indica el identificador del repositorio.

El modelo resuelve la tarea image-text-to-text: recibe una imagen que contiene texto y genera la secuencia de caracteres correspondiente. Con 299,5 millones de parámetros, es un modelo compacto que puede ejecutarse en hardware modesto, lo que lo hace adecuado para pipelines de digitalización documental a escala. La evaluación declarada por el autor reporta una pérdida de 0,4009, un CER de 0,0212 y un WER de 0,0598 sobre el conjunto de validación.

Es relevante ahora porque los modelos OCR especializados de tamaño reducido siguen siendo preferibles a los modelos multimodales generalistas cuando el objetivo es transcripción masiva con bajo coste por página y latencia predecible. La licencia MIT facilita su integración en productos comerciales, aunque la documentación del autor es mínima y no detalla la composición del corpus ni los idiomas cubiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (TrOCR: encoder de visión tipo ViT + decoder transformer de texto) |
| Parametros totales | 299.495.168 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (el decoder genera secuencias de texto; el límite práctico depende de la longitud de la transcripción) |
| Tipos de cuantizacion | No disponible en la model card; al ser safetensors estándar admite cuantización a FP16, INT8 e INT4 mediante herramientas externas |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 7,2 GB |
| Modelo base | cyttic/exp2-frozen-benyehuda-cont |
| Librería | transformers (versión declarada 5.15.0) |
| Pipeline | image-text-to-text |
| Fecha de creación | 2026-08-22 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TrOCR, un esquema encoder-decoder en el que un encoder de visión transforma la imagen en una secuencia de representaciones y un decoder autorregresivo genera los tokens de texto correspondientes. El checkpoint base, cyttic/exp2-frozen-benyehuda-cont, sugiere un preentrenamiento previo sobre un corpus hebreo (por la referencia "benyehuda") con componentes congelados, sobre el que se aplica este ajuste fino orientado a fuentes tipográficas sintéticas o de libre distribución.

El entrenamiento se realizó durante 3 épocas con un total de 46 488 pasos, batch efectivo de 16 (batch de 8 con acumulación de gradiente de 2), learning rate de 2e-05 con scheduler lineal y 4 649 pasos de calentamiento, optimizador AdamW fused y semilla 42. La pérdida de validación descendió de forma monotónica desde 2,2702 en el paso 2 000 hasta 0,4009 al final del entrenamiento, con el CER bajando de 0,2114 a 0,0212 y el WER de 0,4229 a 0,0598. No se documenta el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Transcripción de texto en imágenes (OCR) mediante generación autorregresiva de la secuencia de caracteres.
- Reconocimiento de texto renderizado en fuentes tipográficas variadas, según el nombre del conjunto de datos de ajuste fino.
- Procesamiento de imágenes en formato estándar de visión para transformers (preprocesado con processor asociado al modelo).
- Generación de texto condicionada a imagen a través del pipeline image-text-to-text.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documenta modo de razonamiento explícito, visión general, audio ni otras modalidades.

## Casos de uso

- Digitalización de documentos impresos: el modelo transcribe páginas escaneadas con texto en fuentes tipográficas estándar, con un CER declarado del 2,12 % que lo sitúa en rango útil para indexación y búsqueda posterior.
- Extracción de texto de capturas de pantalla: útil en herramientas de accesibilidad y en pipelines de automatización que necesitan leer interfaces gráficas, gracias a su tamaño compacto y baja latencia.
- Procesamiento de formularios y facturas: combinado con un detector de regiones de texto, permite extraer campos textuales de documentos estructurados en lotes de gran volumen.
- Enriquecimiento de archivos históricos digitalizados: para corpus con tipografías de imprenta limpias, el modelo puede generar capas de texto OCR que alimenten motores de búsqueda internos.
- Preprocesado en pipelines de RAG documental: la transcripción OCR de PDFs escaneados puede alimentar un indexador vectorial antes de la recuperación, reduciendo la dependencia de servicios OCR externos.
- Automatización de pruebas de regresión visual: lectura de texto renderizado en capturas de aplicaciones para verificar etiquetas e internacionalización en entornos de CI.
- Extracción de texto en dispositivos de borde: con 299,5 millones de parámetros y cuantización a INT8, puede desplegarse en GPUs de consumo o incluso en CPU para tareas de OCR de baja concurrencia.

## Benchmarks y rendimiento

El model-index del autor no declara resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Los únicos datos publicados son las métricas de validación del entrenamiento.

| Metrica | Valor final (paso 46 488) |
|---|---|
| Loss (validación) | 0,4009 |
| CER | 0,0212 |
| WER | 0,0598 |

Evolución de las métricas durante el entrenamiento (selección):

| Paso | Loss validación | CER | WER |
|---|---|---|---|
| 2 000 | 2,2702 | 0,2114 | 0,4229 |
| 10 000 | 0,8871 | 0,0604 | 0,1567 |
| 20 000 | 0,5863 | 0,0339 | 0,0952 |
| 30 000 | 0,4624 | 0,0250 | 0,0707 |
| 40 000 | 0,4148 | 0,0220 | 0,0609 |
| 46 488 | 0,4009 | 0,0212 | 0,0598 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada en FP16: aproximadamente 0,6 GB solo para los pesos (299,5 M de parámetros), más overhead de activaciones y del processor de visión; en la práctica, menos de 2 GB para inferencia por lotes pequeños.
- VRAM estimada en INT8: alrededor de 0,3 GB para pesos, con un consumo total inferior a 1,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas, aunque las dos últimas están sobredimensionadas para este modelo.
- Cabe holgadamente en GPU de consumo, incluidas GTX 1650, RTX 3050 y modelos integrados con suficiente memoria compartida.
- Opciones de despliegue: transformers con pipeline image-text-to-text, TGI (Text Generation Inference) para servir el modelo, y exportación a ONNX para inferencia en CPU. llama.cpp y Ollama no soportan de forma nativa arquitecturas vision-encoder-decoder de este tipo.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera procesamiento de decenas de imágenes por segundo en una GPU moderna, pero no hay medición publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| trocr-freefonts-s42-full250k | 299,5 M | No disponible | MIT | Hugging Face | Ajuste fino sobre base hebrea; métricas solo de validación propia |
| TrOCR-base (microsoft/trocr-base-printed) | ~334 M | No disponible | MIT | Hugging Face | Modelo de referencia para OCR impreso, ampliamente validado |
| TrOCR-large (microsoft/trocr-large-printed) | ~558 M | No disponible | MIT | Hugging Face | Mayor capacidad, mayor coste de inferencia |
| Tesseract (motor OCR clásico) | No aplica (no neuronal) | No aplica | Apache 2.0 | Local | Sin GPU, pero menor robustez en fuentes decorativas |

La comparación cuantitativa de rendimiento no está disponible: el autor no publica evaluaciones contra TrOCR-base ni contra otros sistemas OCR, por lo que el CER de 0,0212 debe interpretarse únicamente como referencia interna de validación.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta el conjunto de datos de entrenamiento, los idiomas cubiertos ni el dominio de aplicación previsto.
- El checkpoint base tiene un nombre que sugiere entrenamiento sobre corpus hebreo; el comportamiento en alfabetos latinos, cirílicos o asiáticos no está verificado.
- El CER y el WER reportados proceden de un conjunto de validación no descrito; no hay garantía de que se generalicen a documentos reales con ruido, rotaciones o baja resolución.
- Riesgo de alucinación en el decoder: como modelo generativo autorregresivo, puede producir caracteres o palabras plausibles no presentes en la imagen, especialmente en regiones de bajo contraste.
- Sin información sobre sesgos: no se han publicado análisis de sesgo por tipo de fuente, idioma o calidad de imagen.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene auditar el modelo en el dominio objetivo antes de producción.
- El repositorio ocupa 7,2 GB, lo que sugiere la presencia de múltiples checkpoints o artefactos de entrenamiento además de los pesos finales; verificar qué ficheros se descargan.
- No se documenta el límite máximo de tokens de salida del decoder, lo que puede truncar transcripciones de páginas densas.
- Solo 12 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/trocr-freefonts-s42-full250k
- Modelo base: https://huggingface.co/cyttic/exp2-frozen-benyehuda-cont
- Paper de TrOCR (Li et al., 2021): https://arxiv.org/abs/2109.10282
- Documentación de TrOCR en transformers: https://huggingface.co/docs/transformers/model_doc/trocr
- Modelo de referencia TrOCR-base: https://huggingface.co/microsoft/trocr-base-printed
