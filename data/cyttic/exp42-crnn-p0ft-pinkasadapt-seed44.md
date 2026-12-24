# cyttic/exp42-crnn-p0ft-pinkasadapt-seed44

## Resumen

`cyttic/exp42-crnn-p0ft-pinkasadapt-seed44` es un modelo de reconocimiento óptico de escritura manuscrita (lectura CTC) con arquitectura CRNN, desarrollado por `cyttic` y publicado en el Hub dentro de la serie de experimentos «exp42». Se trata de un ajuste fino (finetune) del checkpoint `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k`, entrenado con semilla 44 sobre 564 líneas reales del corpus Pinkas (documentos históricos hebreos de registro comunitario), repartidas en 18 páginas de adaptación.

El modelo resuelve un problema concreto: adaptar un lector CRNN genérico de líneas de escritura manuscrita al dominio de los Pinkas, un corpus con tipografía manuscrita compleja, con el fin de mejorar las métricas de reconocimiento en este subdominio. Los resultados publicados por el autor en tres páginas de validación (108 líneas, con estirado de contraste y decodificación greedy) son CER 0,1614 y WER 0,5207.

Es relevante ahora porque documenta un flujo reproducible de adaptación de dominio con semillas fijas (seed 44) y artefactos completos (pesos safetensors, `results.json`, predicciones y log de entrenamiento), orientado a investigación en lectura de manuscritos históricos y a la evaluación comparativa de estrategias de pseudo-etiquetado y adaptación sobre el dataset Pinkas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN con salida CTC (lector de líneas de texto manuscrito) |
| Parámetros totales | 5.329.926 (según metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión y secuencia para lectura de líneas, no generativo con ventana de contexto) |
| Tipos de cuantización | no disponible (no se publican variantes cuantizadas) |
| Idiomas soportados | no disponibles (los metadatos del Hub no declaran idiomas) |
| Licencia | cc-by-nc-sa-4.0 (Creative Commons Atribución-NoComercial-CompartirIgual 4.0) |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

El modelo es una red neuronal recurrente convolucional (CRNN) con entrenamiento mediante pérdida CTC para el reconocimiento de líneas de texto manuscrito. La arquitectura combina etapas convolucionales de extracción de características visuales con capas recurrentes que modelan la secuencia temporal, y una cabeza de clasificación decodificada con CTC, lo cual permite leer líneas completas sin segmentación explícita de caracteres.

El procedimiento de entrenamiento parte del checkpoint `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k` (que, por su nombre, sugiere un entrenamiento previo con datos sintéticos generados por LLM y datos humanos) y realiza un ajuste fino con semilla 44 sobre 564 líneas reales del corpus Pinkas, procedentes de 18 páginas de adaptación. El autor no detalla número de tokens, composición exacta del conjunto, épocas, hiperparámetros ni si hubo etapas de refuerzo posteriores. La inferencia en validación se realiza con estirado de contraste y decodificación greedy.

## Capacidades

- Reconocimiento de líneas de escritura manuscrita mediante decodificación CTC (transcripción de imagen de línea a secuencia de caracteres).
- Adaptación específica al dominio de documentos históricos Pinkas (registros comunitarios manuscritos).
- Generación de predicciones por línea, exportadas por el autor en `dev_predictions.tsv`.
- Evaluación cuantitativa reproducible con CER y WER sobre páginas de desarrollo.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües declaradas: no disponibles.
- Capacidades especiales (modo de razonamiento, visión, audio): no disponibles más allá de la propia lectura de imagen de texto manuscrito.

## Casos de uso

- Transcripción de archivos históricos hebreos (Pinkas): el modelo está ajustado específicamente sobre líneas del dataset Pinkas, por lo que puede usarse como primer paso de transcripción automática de libros de registro comunitario en proyectos de digitalización patrimonial.
- Evaluación de estrategias de adaptación de dominio: el modelo sirve como punto de comparación (semilla 44, 564 líneas reales) frente a otros experimentos de la serie exp42 para medir el efecto de datos reales frente a sintéticos.
- Laboratorio de métricas de reconocimiento manuscrito: con CER 0,1614 y WER 0,5207 sobre 108 líneas de desarrollo, permite calibrar protocolos de evaluación (estirado de contraste, decodificación greedy) antes de escalar a corpus mayores.
- Generación y depuración de datos de entrenamiento: sus predicciones por línea en `dev_predictions.tsv` y su `results.json` permiten auditar los errores más frecuentes y priorizar muestras difíciles para la siguiente iteración de entrenamiento.
- Experimentos académicos reproducibles: al publicar log de entrenamiento, pesos en safetensors y semilla fija, es adecuado para replicar resultados en trabajos de visión por computador aplicada a manuscritos.
- Componente de un pipeline de OCR documental con revisión humana: por su bajo coste computacional (5,3 millones de parámetros), puede ejecutarse en CPU o en GPU de gama baja y servir como etapa de pre-anotación en un sistema con verificación humana posterior.

## Benchmarks y rendimiento

| Conjunto | Líneas | Configuración | CER | WER |
|---|---|---|---|---|
| Dev pages (3 páginas) | 108 | Estirado de contraste, decodificación greedy | 0,1614 | 0,5207 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 5.329.926 parámetros (aproximadamente 21 MB en FP32 y unos 11 MB en FP16). Incluso con activaciones y búferes de imagen de línea, la huella de memoria es muy reducida; no se publican cifras exactas.
- GPU recomendadas: no disponibles de forma específica; por tamaño, cualquier GPU moderna sirve, incluidas GPUs de gama baja y GPUs integradas.
- Cabe en GPU consumer: sí, con amplio margen en cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090 o incluso modelos de gama de entrada), y previsiblemente también en CPU.
- Opciones de despliegue: el repositorio solo incluye `model.safetensors` y artefactos de evaluación (`results.json`, `dev_predictions.tsv`, log de entrenamiento). No se publican integraciones oficiales con vLLM, llama.cpp, Ollama o TGI; el uso requerirá cargar el checkpoint en el código de entrenamiento o inferencia del autor (no disponible en la información proporcionada).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-crnn-p0ft-pinkasadapt-seed44 | CRNN + CTC para líneas manuscritas | 5,3 M | no aplica | cc-by-nc-sa-4.0 | Hugging Face (0 descargas, 0 likes en la información disponible) |
| cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k | CRNN + CTC (checkpoint base del finetune) | no disponible | no aplica | no disponible | no disponible (referenciado en la model card) |
| Otros lectores de líneas manuscritas (p. ej., CRNN/Transformer-OCR para datasets de manuscritos) | no disponible | no disponible | no aplica | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Datos de validación muy reducidos: las métricas publicadas se calculan sobre 3 páginas (108 líneas), por lo que la fiabilidad estadística es baja y puede no generalizar a otras páginas o a otros documentos.
- WER alto: un 0,5207 de WER implica que la transcripción completa de líneas contiene aproximadamente un 52 % de errores a nivel de palabra en el conjunto de desarrollo, lo que limita su uso directo en producción sin revisión humana.
- Dependencia de preprocesado: las métricas reportadas corresponden a protocolo específico (estirado de contraste y decodificación greedy); otros preprocesados pueden dar resultados distintos.
- Sesgos y composición del dataset: entrenado sobre el dataset Pinkas (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019), por lo que puede estar sesgado hacia el estilo caligráfico y la estructura de esos documentos y no adaptarse a otras manos o épocas.
- Restricción de licencia: la licencia cc-by-nc-sa-4.0 prohíbe el uso comercial y exige compartir igual y atribución; cualquier uso en producto comercial requiere autorización expresa del autor.
- Reproducibilidad parcial: la semilla (44) y el checkpoint base están declarados, pero no se detallan hiperparámetros completos ni el código de inferencia.
- Ámbito del modelo: es un lector de líneas OCR; no es un modelo generativo conversacional ni soporta tool calling, agentes o razonamiento multi-paso.
- Idiomas no declarados: los metadatos del Hub no especifican idiomas soportados, aunque el contexto del dataset Pinkas sugiere hebreo histórico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0ft-pinkasadapt-seed44
- Checkpoint base referenciado en la model card: https://huggingface.co/cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): https://zenodo.org/ (referencia citada en la model card; no se proporciona URL directa en la información disponible)
- Otros enlaces (paper, blog, repositorio, demo): no disponible
