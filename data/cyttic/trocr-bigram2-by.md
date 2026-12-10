# cyttic/trocr-bigram2-BY

## Resumen

trocr-bigram2-BY es un modelo de reconocimiento óptico de caracteres (OCR) basado en la arquitectura TrOCR (vision-encoder-decoder) y publicado por el usuario cyttic en Hugging Face. Se trata de un ajuste fino del modelo cyttic/exp2-frozen-benyehuda-cont, orientado a la transcripción de texto en imágenes, presumiblemente en hebreo, a juzgar por el nombre del modelo base y la referencia a Ben Yehuda. El modelo resuelve la tarea image-to-text: recibe una imagen con texto y devuelve la secuencia de caracteres transcrita.

Con 299,5 millones de parámetros y un repositorio de 3,6 GB, es un modelo de tamaño medio que puede ejecutarse en hardware modesto. El ajuste fino se realizó durante 3 épocas con un total de 46.500 pasos, partiendo de un modelo base congelado parcialmente, y alcanza un error de carácter (CER) de 0,0300 y un error de palabra (WER) de 0,0860 en el conjunto de evaluación declarado por el autor.

La relevancia de este modelo es acotada: se trata de un experimento de investigación con muy poca tracción (14 descargas, 0 likes) y una model card generada automáticamente que no documenta el conjunto de datos de entrenamiento ni los usos previstos. Resulta útil como referencia para pipelines de OCR especializados, pero no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (TrOCR) |
| Parametros totales | 299.495.168 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion estandar de transformers) |
| Idiomas soportados | no disponible (presumiblemente hebreo, no confirmado en la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TrOCR, un esquema encoder-decoder en el que un encoder visual procesa la imagen de entrada y un decoder autorregresivo genera la secuencia de texto. El pipeline declarado es image-text-to-text y la librería es transformers. El modelo base es cyttic/exp2-frozen-benyehuda-cont, lo que sugiere que parte de los pesos del encoder o del decoder se mantuvieron congelados durante el ajuste fino, aunque la model card no detalla qué componentes se congelaron.

El entrenamiento se realizó con AdamW fused, learning rate de 2e-05, programador lineal con 4.650 pasos de calentamiento, batch total de 16 (batch 8 con 2 pasos de acumulación) y 3 épocas completas, hasta el paso 46.500. No se documenta el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO; la model card indica explícitamente "unknown dataset" y "More information needed" en las secciones de descripción, usos y datos. Las versiones de framework empleadas son Transformers 5.15.0, PyTorch 2.11.0+cu128, Datasets 5.0.1 y Tokenizers 0.22.2.

## Capacidades

- Reconocimiento óptico de caracteres: transcripción de texto presente en imágenes a secuencia de caracteres.
- Generación de texto condicionada a imagen mediante decoder autorregresivo.
- Evaluación cuantitativa de calidad de transcripción mediante CER y WER.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles según la model card; el nombre y el modelo base apuntan a hebreo.
- No se documentan modos especiales (thinking, visión general, audio).

## Casos de uso

- Digitalización de documentos históricos en hebreo: el modelo puede transcribir páginas escaneadas a texto plano, aprovechando su especialización derivada del modelo base Ben Yehuda para material con tipografía y ortografía históricas.
- Extracción de texto en archivos y bibliotecas digitales: integrado en un pipeline de preprocesado de imágenes (deskew, binarización) seguido de inferencia TrOCR, permite indexar colecciones completas para búsqueda full-text.
- Automatización de entrada de datos desde formularios escaneados: con un CER de 0,03 sobre el conjunto de evaluación, es adecuado para campos de texto libre donde se tolere una tasa de corrección manual baja.
- Procesamiento por lotes en servidores sin GPU de gama alta: con 299 M de parámetros y pesos safetensors, cabe en una GPU consumer y permite throughput razonable en batch.
- Componente de un sistema OCR en cascada: puede usarse como segunda pasada de reconocimiento sobre regiones detectadas por un modelo de detección de texto, refinando la transcripción de líneas o palabras concretas.
- Investigación en OCR de lenguas semíticas: sirve como punto de partida para experimentos de ajuste fino con datasets propios, dado que la licencia MIT permite modificaciones y redistribución.
- Evaluación comparativa de modelos TrOCR: útil como baseline reproducible para medir CER/WER frente a otros ajustes de la misma familia.

## Benchmarks y rendimiento

El model-index de la model card no contiene resultados estructurados (`results: []`). Los únicos datos disponibles son las métricas del conjunto de evaluación declaradas en el texto de la model card y la curva de entrenamiento.

| Metrica | Valor final (epoca 3, paso 46500) |
|---|---|
| Loss de evaluacion | 0,5801 |
| CER | 0,0300 |
| WER | 0,0860 |

Evolucion destacada del entrenamiento (seleccion):

| Paso | Validation loss | CER | WER |
|---|---|---|---|
| 2000 | 1,5914 | 0,1658 | 0,3630 |
| 10000 | 1,0718 | 0,0751 | 0,1970 |
| 20000 | 0,7896 | 0,0452 | 0,1306 |
| 30000 | 0,6629 | 0,0363 | 0,1068 |
| 40000 | 0,5991 | 0,0333 | 0,0946 |
| 46500 | 0,5801 | 0,0300 | 0,0860 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,2 GB solo para pesos (299,5 M de parámetros × 4 bytes), más activaciones y memoria del encoder visual; en la práctica, entre 2 y 3 GB.
- VRAM estimada en fp16/bf16: alrededor de 0,6 GB para pesos, con un total práctico de 1,5 a 2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas, siendo las de gama alta sobredimensionadas para este modelo.
- Cabe holgadamente en GPU consumer, incluidas GTX 1650 o RTX 3050 de portátil con 4 GB.
- Opciones de despliegue: transformers con pipeline image-to-text, TorchServe o FastAPI con el modelo cargado, ONNX Runtime tras exportación, y TGI si se convierte a un formato compatible. llama.cpp y Ollama no son adecuados por tratarse de un modelo visión-lenguaje con encoder visual.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER/WER publicados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| trocr-bigram2-BY | 299,5 M | no disponible | CER 0,0300 / WER 0,0860 (eval. propia) | MIT | Hugging Face |
| TrOCR base (microsoft/trocr-base-printed) | ~334 M | no disponible | no disponible en esta ficha | MIT | Hugging Face |
| TrOCR large (microsoft/trocr-large-printed) | ~558 M | no disponible | no disponible en esta ficha | MIT | Hugging Face |

La comparación directa con los TrOCR de Microsoft no es posible con rigor porque los conjuntos de evaluación difieren y este modelo está ajustado a un dominio e idioma específicos. No se dispone de datos de benchmarks comparables en la información proporcionada.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta el dataset de entrenamiento, los usos previstos ni las limitaciones; se desconoce la distribución real de los datos.
- El idioma y el dominio no están confirmados oficialmente; la especialización en hebreo es una inferencia a partir del nombre del modelo base.
- Riesgo de alucinación en la transcripción: como decoder autorregresivo, puede generar caracteres o palabras plausibles pero ausentes en la imagen, especialmente con imágenes degradadas.
- El CER y el WER declarados corresponden a un conjunto de evaluación no descrito; no deben extrapolarse a otros dominios, tipografías o calidades de escaneo.
- El modelo base es a su vez un ajuste de otro modelo, por lo que arrastra posibles sesgos y limitaciones de la cadena de entrenamiento original.
- Licencia MIT: permite uso comercial, modificación y redistribución, pero sin garantías por parte del autor.
- Tracción mínima (14 descargas, 0 likes) y ausencia de validación externa; no se recomienda para producción sin una evaluación propia sobre el dominio objetivo.
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a imágenes rotadas, ruidosas o de baja resolución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/trocr-bigram2-BY
- Modelo base: https://huggingface.co/cyttic/exp2-frozen-benyehuda-cont
- Repositorio de Transformers: https://github.com/huggingface/transformers
- Paper de TrOCR (Li et al., 2021): https://arxiv.org/abs/2109.10282
- Modelos TrOCR de referencia en Hugging Face: https://huggingface.co/microsoft/trocr-base-printed
