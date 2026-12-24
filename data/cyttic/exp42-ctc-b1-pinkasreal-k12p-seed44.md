# cyttic/exp42-ctc-b1-pinkasreal-k12p-seed44

## Resumen

exp42-ctc-b1-pinkasreal-k12p-seed44 es un modelo de reconocimiento de texto manuscrito (HTR) basado en Vision Transformer con cabeza CTC, desarrollado por el usuario cyttic. Se trata de una ejecución experimental ("run b1_k12_s44") del piloto Pinkas (exp42) para un lector CTC de transcripciones, entrenado desde cero con la semilla 44 sobre 326 líneas reales del dataset Pinkas. El modelo ocupa 87,3 millones de parámetros y el repositorio pesa 0,3 GB, lo que lo sitúa en el rango de los modelos de HTR pequeños que caben en GPU de consumo.

Su relevancia es acotada: se publica como artefacto de investigación reproducible (incluye results.json, dev_predictions.tsv y registro de entrenamiento) y no como un modelo listo para producción. La model card reporta un CER de 0,4293 y un WER de 0,9246 sobre tres páginas de validación (108 líneas, con contraste estirado y decodificación greedy), cifras que indican un reconocimiento todavía muy preliminar. La licencia CC-BY-NC-SA 4.0 restringe los usos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (vit) con cabeza CTC |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesamiento por línea de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (transcripcion de manuscrito historico) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema de reconocimiento de texto sin segmentación explícita: un Vision Transformer procesa cada línea manuscrita y una cabeza de Connectionist Temporal Classification (CTC) produce la secuencia de caracteres sin necesidad de alinear la etiqueta carácter a carácter. El identificador "k12p" sugiere una configuración de 12 adaptaciones o parches de página, aunque la model card no detalla los hiperparámetros del ViT.

El entrenamiento se realizó desde cero ("finetune from scratch" según la model card) con semilla 44 sobre 326 líneas reales del conjunto Pinkas, restringidas a las 12 páginas de adaptación seleccionadas. La evaluación de desarrollo emplea 3 páginas (108 líneas) con estiramiento de contraste y decodificación greedy, obteniendo CER 0,4293 y WER 0,9246. No se mencionan datos adicionales de entrenamiento, técnicas de regularización ni fases de post-entrenamiento como RLHF o DPO, además de que en este dominio no aplican.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) a nivel de línea sobre documentos históricos del corpus Pinkas.
- Decodificación CTC sin necesidad de segmentación previa de palabras o glifos.
- Entrada basada en imágenes de líneas con preprocesamiento de contraste; no se documenta soporte de entrada de texto.
- Especificidad para el dominio Pinkas (manuscritos históricos con estructura de libro de registro); no está documentado para croquis o manuscritos no vistos.
- No consta soporte de tool calling, function calling, agentes, multilingüismo, visión general ni razonamiento de múltiples pasos.
- Se publica con resultados de evaluación (results.json, dev_predictions.tsv) y log de entrenamiento.

## Casos de uso

- Investigación en transcripción histórica: usar el modelo como punto de partida reproducible en trabajos sobre HTR de manuscritos históricos del corpus Pinkas, comparando la línea base CTC con modelos posteriores o preentrenados en escritura a mano.
- Validación de herramientas de pipeline: integrarlo como objeto de prueba en un pipeline de evaluación de métricas CER/WER con el script que generó dev_predictions.tsv, ya que el repositorio incluye predicciones y resultados en formato estructurado.
- Análisis de errores en decodificación CTC: emplear las predicciones de validación para estudiar confusiones entre glifos y decidir si conviene cambiarse a un decodificador con modelo de lenguaje o a un enfoque de secuencia a secuencia.
- Reproducibilidad de experimentos: el identificador incluye la semilla y configuración (b1_k12_s44), útil para reproducir y extender estudios de sensibilidad a la semilla en HTR.
- Demostración limitada de transcripción de líneas sueltas: para pruebas internas ilustrativas sobre recortes de páginas reales del corpus, sin expectativas de calidad de producción.
- Baseline en proyectos de bajo presupuesto: el modelo de 87 M de parámetros cabe en una GPU de consumo y sirve como referencia rápida para iteraciones sobre datos y preprocesamiento antes de invertir en modelos grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta el conjunto de desarrollo: CER 0,4293 y WER 0,9246 sobre 3 páginas (108 líneas) con contraste estirado y decodificación greedy.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo pesa 87,3 M de parámetros en safetensors; en fp32 son unos 0,35 GB y en fp16 unos 0,17 GB de pesos, más el coste de activaciones por línea procesada. No hay cuantizaciones publicadas; puede hacerse cuantización dinámica al cargar, aunque no está validada.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 4 GB de VRAM; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 serían sobradas para 87 M de parámetros.
- Cabe en GPU de consumo (por ejemplo GTX 1650, RTX 2060 o superiores) y probablemente también en CPU, aunque no consta ningún benchmark de latencia.
- Opciones de despliegue: carga directa con PyTorch/Lightning (el repositorio no incluye código de inferencia documentado); para despliegue estándar habría que exportar a ONNX o TorchScript, no se proporcionan runtimes listos como vLLM, llama.cpp u Ollama (no son aplicables a un ViT+CTC).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en HTR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-ctc-b1-pinkasreal-k12p-seed44 | 87,3 M | No disponible | CER 0,4293 / WER 0,9246 (dev, Pinkas) | CC-BY-NC-SA 4.0 | Hugging Face |
| Kraken (modelos HTR) | No disponible | No disponible | No disponible | Varía por modelo (MIT en el toolkit) | GitHub / Zenodo |
| TrOCR (microsoft/trocr-base-handwritten) | ~334 M | No disponible | No disponible | MIT | Hugging Face |
| HTR-VT / modelos ViT+CTC académicos | No disponible | No disponible | No disponible | Varía | Varios |

La comparativa es orientativa: no se dispone de resultados de KrAken o TrOCR sobre el mismo protocolo de evaluación (3 páginas, contraste estirado, greedy) para igualar condiciones.

## Limitaciones y advertencias

- CER 0,4293 y WER 0,9246 son métricas muy altas incluso para HTR experimental; no debe usarse para transcripción automática en producción sin validación adicional.
- Entrenado con solo 326 líneas y 12 páginas: riesgo de sobreajuste y de falta de generalización a manuscritos fuera del dominio Pinkas.
- No hay datos de sesgos publicados, pero al derivarse de un corpus histórico concreto (Pinkas), el modelo hereda cualquier sesgo de escritura y vocabulario del corpus.
- Al ser un modelo de reconocimiento de imagen, no se le aplica el concepto habitual de alucinación textual, pero puede producir secuencias de caracteres plausibles en regiones mal legibles; las predicciones de salida deben tratarse como hipótesis.
- Licencia CC-BY-NC-SA 4.0: prohíbe el uso comercial, exige atribución y obliga a compartir las obras derivadas bajo la misma licencia; es incompatible con despliegues de producto sin permiso expreso.
- No se documenta el preprocesamiento exacto aplicado en entrenamiento (más allá del estiramiento de contraste en desarrollo), lo que dificulta reproducir el rendimiento fuera del repo.
- El repositorio no incluye código de inferencia ni pipeline de carga; requiere implementar la arquitectura a partir de los pesos o del resto de ejecuciones del autor.
- Repositorio con 0 descargas y 0 likes; sin revisión comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b1-pinkasreal-k12p-seed44
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): https://zenodo.org (referencia citada en la model card; el identificador de registro concreto no se proporciona en la información disponible)
