# brainworkup/medgemma-2-E4B-it-oQ8e

## Resumen
medgemma-2-E4B-it-oQ8e es una cuantización en precisión mixta del modelo multimodal médico google/medgemma-2-E4B-it, publicada por el usuario brainworkup. El modelo base pertenece a la familia MedGemma 2 de Google, orientada a tareas clínicas sobre imagen médica: radiografía de tórax, patología, dermatología y fondo de ojo, además de generación de informes radiológicos y extracción de embeddings médicos. Esta versión concreta no introduce cambios en los pesos lógicos, sino que los recomprime para reducir el espacio en disco y facilitar su ejecución en entornos Apple mediante MLX.

La cuantización se ha realizado con oQ (oMLX v0.8.6rc1), una herramienta de cuantización de precisión mixta, y da como resultado un checkpoint de 7.941B parámetros lógicos almacenados en 8.271 GiB, con un promedio efectivo de 8.946 bits por peso. El 94,047% de los pesos se guarda en affine 8-bit con grupo de 64, mientras que el 5,953% restante se mantiene en BF16. El repositorio ocupa 8,9 GB.

Es relevante porque permite desplegar un modelo médico multimodal de unos 8.000 millones de parámetros en hardware de Apple Silicon con un peso en disco inferior a 9 GB, manteniendo una parte de los tensores en BF16 para preservar precisión en las capas más sensibles. La licencia es la de Google Health AI Developer Foundations, con acceso condicionado a la aceptación de sus términos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal MedGemma 2; componentes de lenguaje, visión y audio) |
| Parametros totales | 7.941B lógicos (7.469B lenguaje, 0.167B visión, 0.305B audio) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Affine 8-bit grupo 64 (94,047% de los pesos) y BF16 (5,953%); promedio efectivo 8.946 bits/peso |
| Idiomas soportados | en |
| Licencia | health-ai-developer-foundations (other), con gated access |
| Formato de pesos | safetensors, librería mlx |

## Arquitectura y entrenamiento
El modelo base es google/medgemma-2-E4B-it, un modelo multimodal de la familia MedGemma 2 que integra componentes de lenguaje, visión y audio, según el desglose de almacenamiento de la model card. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) en la información proporcionada.

La innovación de esta publicación es exclusivamente la cuantización: oQ (oMLX v0.8.6rc1) aplica precisión mixta, manteniendo en BF16 0.473B parámetros (0.881 GiB) y comprimiendo el resto a affine 8-bit con grupo de 64 (7.390 GiB). No se documentan cambios en la arquitectura ni en el entrenamiento respecto al modelo base.

## Capacidades
- Generación de texto e informes radiológicos a partir de imágenes médicas (radiology report generation).
- Interpretación de radiografía de tórax (chest-x-ray), patología, dermatología y fondo de ojo (fundus).
- Clasificación de imágenes médicas, incluida clasificación zero-shot.
- Extracción de características de imagen (image-feature-extraction) y embeddings médicos.
- Conversación multimodal imagen-texto (pipeline image-text-to-text).
- Procesamiento de audio, dado que el checkpoint incluye un componente de audio de 0.305B parámetros.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a inglés según la model card.

## Casos de uso
- Generación de informes radiológicos: el modelo puede recibir una radiografía de tórax y producir un borrador de informe estructurado, adecuado como apoyo a radiólogos que revisan y validan el texto.
- Triaje de imágenes dermatológicas: clasificación zero-shot de lesiones cutáneas para priorizar casos en flujos de teledermatología.
- Apoyo en anatomía patológica: análisis de imágenes de histología para tareas de clasificación y extracción de características que alimenten modelos posteriores.
- Cribado de fondo de ojo: procesamiento de retinografías para clasificación de imágenes y extracción de embeddings que permitan búsqueda de casos similares.
- Búsqueda semántica de estudios: uso de los embeddings médicos del modelo para indexar imágenes y recuperar casos comparables en un archivo hospitalario.
- Prototipado en estaciones de trabajo Apple: al estar empaquetado en MLX con menos de 9 GB en disco, permite experimentar con un modelo médico multimodal en un Mac con Apple Silicon sin GPU dedicada.
- Investigación académica en visión médica: fine-tuning o evaluación de clasificadores sobre las características extraídas por el modelo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Peso del checkpoint: 8.271 GiB (8,9 GB de repositorio), según la model card.
- VRAM/unified memory estimada: al menos unos 9-10 GB solo para los pesos; el total dependerá de la longitud de contexto y de las activaciones, no disponible.
- GPU recomendadas: no disponible para CUDA; la librería es MLX, orientada a Apple Silicon.
- Cabe en GPU de consumo: no confirmado; por tamaño de pesos es compatible con GPUs de 12-16 GB, pero el formato MLX limita su uso a hardware Apple.
- Opciones de despliegue: MLX (librería declarada) y oMLX; vLLM, llama.cpp, Ollama o TGI no están indicados en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| brainworkup/medgemma-2-E4B-it-oQ8e | 7.941B lógicos | no disponible | health-ai-developer-foundations | MLX safetensors, 8.946 bits/peso | Cuantización de precisión mixta para Apple Silicon |
| google/medgemma-2-E4B-it | no disponible | no disponible | health-ai-developer-foundations | safetensors | Modelo base sin cuantizar; referencia de precisión |
| Alternativas médicas multimodales de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

## Limitaciones y advertencias
- Modelo de uso médico: no debe emplearse como dispositivo médico ni para diagnóstico autónomo sin validación clínica y supervisión profesional.
- La cuantización a 8-bit con parte en BF16 puede introducir degradación respecto al modelo base; no se aportan evaluaciones comparativas de precisión.
- Idiomas: solo inglés según la model card, lo que limita su uso en castellano.
- Licencia Health AI Developer Foundations con acceso condicionado (gated); es necesario revisar los términos de Google antes de cualquier uso comercial.
- Riesgo de alucinación en la generación de informes radiológicos; requiere revisión humana.
- Sesgos clínicos y demográficos del dataset de entrenamiento no documentados en la información disponible.
- Formato MLX: no ejecutable directamente en CUDA ni en CPUs convencionales sin conversión.
- Publicación de un usuario tercero (brainworkup) con 0 descargas y 0 likes; sin garantías de mantenimiento ni validación comunitaria.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/brainworkup/medgemma-2-E4B-it-oQ8e
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
- Términos de licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
