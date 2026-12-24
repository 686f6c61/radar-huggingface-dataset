# cyttic/hmt-trocrscratchreg-photo4-s42

## Resumen
`cyttic/hmt-trocrscratchreg-photo4-s42` es un modelo de reconocimiento de texto manuscrito (HTR, Handwritten Text Recognition) publicado por el usuario `cyttic` en Hugging Face. Forma parte de un estudio de aumento de datos denominado `htr-metrics-transfer`, en el que se entrenan variantes de un modelo TrOCR desde cero con distintas configuraciones de aumento de imagen (`photo4`) y semillas (`s42`) para medir su efecto sobre métricas de reconocimiento. El objetivo es caracterizar cómo la augmentación afecta a la transferencia de métricas en reconocimiento de escritura manuscrita en hebreo.

El modelo tiene 22.421.004 parámetros, ocupa 0,1 GB en el repositorio y se distribuye en formato safetensors. Detecta secuencias con decodificación CTC y está entrenado sobre el conjunto `cyttic/hhd-optionb-split` (partición train excluyendo los escritores de dev). Sobre la partición de test HHD Option-B, con decodificación greedy y sin modelo de lenguaje, reporta CER 0,5298 y WER 1,1081.

Es relevante como artefacto de investigación reproductible para quien estudie HTR con arquitecturas transformer y quiera comparar el impacto de pipelines de aumento (augmentation) en condiciones controladas de semilla y partición de datos. Su alcance es limitado: un solo idioma (hebreo), licencia no comercial y sin pipeline declarado en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR (encoder de imagen + decoder transformer) con cabeza de decodificacion CTC, segun la nomenclatura `trocr`/`ctc` del repositorio y las etiquetas del Hub |
| Parametros totales | 22.421.004 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | Hebreo (`he`) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo sigue la familia TrOCR (Transformer-based Optical Character Recognition): un encoder de visión procesa la imagen de la línea o región manuscrita y un decoder transformer genera la secuencia de caracteres. La tarea se formula como reconocimiento de secuencia con decodificación CTC (etiqueta `ctc` en el Hub), lo que permite alinear directamente la salida con la transcripción sin necesidad de tokenizador de texto adicional en inferencia. El identificador `trocrscratchreg` indica un TrOCR entrenado desde cero ("scratch") con regularización, y `photo4` corresponde a una configuración concreta de augmentación fotográfica.

El entrenamiento se realizó sobre `cyttic/hhd-optionb-split`, tomando la partición de train y excluyendo los escritores de la partición de dev (separación por escritor, práctica habitual para evitar fuga de identidad). La evaluación se hizo sobre la partición de test HHD Option-B con decodificación greedy y sin modelo de lenguaje, obteniendo CER 0,5298 y WER 1,1081. La semilla 42 identifica la réplica. No consta información en la ficha sobre número de tokens de entrenamiento, composición completa del dataset, ni uso de RLHF/DPO.

## Capacidades
- Reconocimiento óptico de escritura manuscrita (HTR) en hebreo, a nivel de línea o región de imagen.
- Decodificación de secuencias mediante CTC, con salida directa de texto sin LM externo en la evaluación reportada.
- Entrenamiento e inferencia reproducibles para estudios de augmentación (variante `photo4`, semilla 42).
- Capacidad de servir como baseline o punto de comparación dentro del estudio `htr-metrics-transfer`.
- No se reporta soporte de tool calling, function calling, modo agente, razonamiento multi-paso, visión general (fuera del reconocimiento de texto) ni audio.

## Casos de uso
- Digitalización de archivos manuscritos en hebreo: el modelo puede transcribir líneas de documentos históricos o administrativos escaneados, integrándose en un pipeline de OCR previo al postprocesado con un modelo de lenguaje para corregir errores.
- Evaluación de pipelines de aumento de datos: al ser una réplica controlada (`photo4`, semilla 42) sobre una partición fija, permite medir el efecto aislado de una configuración de augmentación sobre CER y WER.
- Baseline para experimentos de HTR: su tamaño (22,4 M de parámetros) y formato safetensors lo hacen ligero de cargar para comparar arquitecturas o esquemas de decodificación (greedy frente a beam, con o sin LM).
- Investigación en separación por escritor: el particionado que excluye los escritores de dev sirve de referencia para estudiar generalización a escritores no vistos.
- Prototipado de lectura de formularios manuscritos en hebreo: en entornos de investigación y con verificación humana, puede usarse para extraer texto de campos manuscritos y alimentar una etapa de validación.
- Docencia y reproducción académica: sirve como ejemplo completo de un TrOCR entrenado desde cero con CTC, con hiperparámetros y semilla explícitos, para prácticas de reconocimiento de secuencias sobre imágenes.

## Benchmarks y rendimiento

| Metrica | Valor | Condicion |
|---|---|---|
| CER | 0,5298 | Test HHD Option-B, decodificacion greedy, sin LM |
| WER | 1,1081 | Test HHD Option-B, decodificacion greedy, sin LM |

No se han publicado en la informacion disponible otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) ni comparativas numéricas frente a modelos similares.

## Requisitos de hardware
- VRAM estimada para inferencia: del orden de 0,1-0,5 GB en fp32/fp16 considerando 22,4 M de parámetros (0,09 GB en fp32), más el coste de activaciones del encoder de imagen; no se han publicado mediciones.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; no requiere A100 ni H100. Cabe en GPUs de consumo (GTX 16xx, RTX 20xx/30xx/40xx) e incluso en CPU para lotes pequeños.
- Cabe en consumer GPU: sí, en cualquier GPU moderna de consumo; el cuello de botella será el preprocesado de imágenes, no la memoria.
- Opciones de despliegue: pesos en safetensors cargables con PyTorch/Transformers; vLLM, TGI o llama.cpp no son aplicables directamente por el formato y la naturaleza de visión+secuencia CTC. No hay pipeline declarado en el Hub.
- Latencia y throughput: no disponibles (no se han publicado mediciones). El despliegue con batch por GPU debería ser rápido dado el reducido número de parámetros, pero no hay datos verificados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER (test referenciado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrscratchreg-photo4-s42 | 22.421.004 | No disponible | 0,5298 (HHD Option-B, con WER 1,1081) | CC BY-NC-SA 4.0 | Hugging Face, 0 descargas, 0 likes |
| Otras variantes del estudio `htr-metrics-transfer` (mismo autor) | No disponible | No disponible | No disponible en esta ficha | No disponible | No disponible |
| Modelos TrOCR de Microsoft (English printed/handwritten) | No disponible en esta ficha | No disponible | No comparable (otro idioma y dataset) | No disponible en esta ficha | Hugging Face |
| Modelos HTR para hebreo de terceros | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos verificados de modelos comparables en la informacion proporcionada; la comparación numérica queda pendiente de fuentes adicionales.

## Limitaciones y advertencias
- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas; además obliga a mantener atribución.
- Ámbito lingüístico restringido al hebreo; no se ha validado en otros idiomas.
- Métricas de referencia modestas (CER 0,5298, WER 1,1081 sin LM): el modelo no está pensado como sistema productivo de transcripción sin postprocesado.
- Entrenado sobre una partición concreta (`cyttic/hhd-optionb-split`) y con exclusión de escritores de dev; el rendimiento puede degradarse en dominios, fuentes o estilos caligráficos distintos.
- Riesgo de alucinación de caracteres propio de modelos generativos con CTC; conviene validar transcripciones en producción.
- Repositorio con 0 descargas y 0 likes: artefacto de investigación, sin pipeline declarado ni garantías de mantenimiento.
- No hay información sobre cuantizaciones ni sobre despliegue en motores de inferencia estándar (vLLM, Ollama, llama.cpp).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratchreg-photo4-s42
- Conjunto de datos referenciado: `cyttic/hhd-optionb-split` (referenciado en la model card; no se ha verificado un enlace directo en la búsqueda web)
- Fichero de resultados citado en la model card: `results.json` (dentro del repositorio del modelo; no se ha verificado enlace directo)
- No se han proporcionado en la informacion disponible enlaces a papers, blogs, repositorios de código ni demos adicionales.
