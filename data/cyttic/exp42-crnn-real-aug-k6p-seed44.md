# cyttic/exp42-crnn-real-aug-k6p-seed44

## Resumen

`exp42-crnn-real-aug-k6p-seed44` es un modelo de reconocimiento óptico de caracteres manuscritos (HCR/HTR) desarrollado por el usuario `cyttic` en el marco del proyecto experimental exp42 sobre el dataset Pinkas. Se trata de una red neuronal convolucional recurrente (CRNN) con cabeza CTC, entrenada desde cero (finetune from scratch) con semilla 44 sobre 136 líneas reales del conjunto Pinkas, correspondientes a 6 páginas adapt.

El modelo resuelve la transcripción de líneas de escritura manuscrita histórica (Pinkas, registros comunitarios judíos) a texto, empleando aumento de datos en tiempo de entrenamiento mediante el módulo `exp42_pinkas/pinkas_augment.py`. Su relevancia es acotada: es un experimento de investigación reproducible más que un modelo de propósito general, y su utilidad práctica depende del pipeline CTC y del preprocesado (páginas con contraste estirado) empleados.

La evaluación publicada reporta, sobre 3 páginas de desarrollo (108 líneas) con decodificación greedy, un CER de 0,2302 y un WER de 0,6552. No hay información sobre arquitectura detallada, contexto ni datos multilingües, por lo que varias filas de especificaciones figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con cabeza CTC; capas internas no detalladas |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo CRNN, no basado en atención sobre secuencias textos) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (salida CTC orientada a transcripción manuscrita del dataset Pinkas) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN clásica para reconocimiento de texto en imagen: etapas convolucionales que extraen rasgos de la línea manuscrita, seguidas de una componente recurrente y una capa CTC que permite alinear secuencias de caracteres sin segmentación previa. El autor indica "crnn CTC reader, finetune from scratch, seed 44", lo que sugiere un entrenamiento supervisado de punta a punta con salida CTC, sin datos detallados sobre número de capas, canales, dimensiones recurrentes ni tasa de aprendizaje.

El entrenamiento empleó 136 líneas reales del dataset Pinkas extraídas de 6 páginas adapt, con aumento de datos activado mediante `exp42_pinkas/pinkas_augment.py`. No se reportan volumen total de tokens, composición del dataset, ni uso de RLHF/DPO (no aplicable a un modelo CTC). El conjunto Pinkas procede de Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset* (Zenodo, 2019, CC-BY-4.0). La semilla y el identificador de ejecución (`crnn_real_aug_k6_s44`) apuntan a una campaña de barrido experimental reproducible.

## Capacidades

- Transcripción de líneas manuscritas (reconocimiento óptico de escritura, HTR) a texto mediante CRNN + CTC.
- Decodificación greedy sobre la salida CTC, según la metodología declarada en la model card.
- Evaluación con métricas CER (character error rate) y WER (word error rate) publicadas en `results.json`.
- Generación de predicciones de desarrollo en `dev_predictions.tsv`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No soporta capacidades multilingües documentadas ni modalidades de audio.
- No dispone de modo de pensamiento ni etiquetas think.
- No dispone de vision-LLM ni generación de texto libre: la salida es una transcripción de la línea de imagen de entrada.

## Casos de uso

- Transcripción a escala de archivos históricos: el modelo puede procesar líneas recortadas de páginas Pinkas (con contraste estirado) para acelerar la indexación de registros comunitarios, partiendo del CER de 0,2302 reportado en dev.
- Investigación en HTR de datasets pequeños: sirve como punto de partida para estudiar el impacto del aumento de datos (`pinkas_augment.py`) y de la semilla en modelos CRNN CTC con solo 136 líneas de entrenamiento.
- Reproducción experimental: los arcos `model.safetensors`, `results.json`, `dev_predictions.tsv` y el log de entrenamiento permiten replicar la ejecución `crnn_real_aug_k6_s44` y comparar contra otros seeds.
- Generación de líneas candidatas para un revisor humano: dado el WER de 0,6552, el modelo es útil como asistente de transcripción en una interfaz de corrección asistida, no como sustitución automática.
- Investigación en preprocesado de imagen documental: los resultados dependencies del estirado de contraste permiten estudiar cómo el preprocesado afecta al CER/WER de un lector CTC.
- Extracción de texto para búsqueda aproximada: indexar transcripciones ruidosas con técnicas de matching difuso para localizar apellidos, fechas o importes en archivos no indexados previamente.
- Docencia y demostración de pipelines HTR: la combinación CRNN + CTC con un dataset público de tamaño reducido lo hace adecuado para laboratorios de introducción a reconocimiento manuscrito.

## Benchmarks y rendimiento

Datos publicados en la model card (evaluación en desarrollo):

| Conjunto | Páginas | Líneas | Decodificación | CER | WER |
|---|---|---|---|---|---|
| Dev | 3 | 108 | Greedy | 0,2302 | 0,6552 |

No se han publicado resultados de benchmarks adicionales (ni comparativas con MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente. Con 5,33 M parámetros, el modelo en pesos safetensors ocupa del orden de decenas de MB (el tamaño del repo figura como 0,0 GB), por lo que cabría en cualquier GPU consumer reciente.
- GPU recomendadas: no disponibles en la documentación; por tamaño, sería ejecutable en GPU de gama media/baja o incluso en CPU de forma razonable.
- Compatibilidad en GPU consumer: sí, dado el tamaño del modelo (5,33 M de parámetros) y la ausencia de dependencias de atención de longitud larga.
- Opciones de despliegue: no disponibles en la documentación; el pipeline sería un script Python con PyTorch/Hugging Face y un decodificador CTC, pero no se publican configuraciones de vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-aug-k6p-seed44 (este) | CRNN + CTC (HTR) | 5.329.926 | no disponible | cc-by-nc-sa-4.0 | Hugging Face (cyttic) |
| Modelos HTR basados en CRNN publicados previamente en HTR | CRNN + CTC | no disponible | no disponible | no disponible | no disponibles en la información proporcionada |
| Modelos HTR basados en transformer (p. ej. TrOCR) | Transformer | no disponible | no disponible | no disponible | no disponibles en la información proporcionada |

No se dispone en la información proporcionada de comparativas cuantitativas con alternativas de la misma categoría.

## Limitaciones y advertencias

- Rendimiento limitado: WER de 0,6552 y CER de 0,2302 sobre dev implican transcripciones con errores frecuentes y no aptas para uso sin revisión humana.
- Datos de entrenamiento mínimos: 136 líneas reales de 6 páginas; probable sobreajuste al subconjunto y baja generalización a otras páginas o estilos.
- Dependencia del preprocesado: los resultados publicados se obtuvieron con páginas con contraste estirado y decodificación greedy; cambios en el preprocesado o en la decodificación pueden degradar las métricas.
- Licencia restrictiva: `cc-by-nc-sa-4.0` prohíbe uso comercial y obliga a compartir bajo la misma licencia cualquier obra derivada, incluidos los pesos reentrenados o ajustes.
- Atribución requerida: el dataset Pinkas debe citarse como Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0, independientemente de la licencia del modelo.
- Idiomas no documentados: la model card no declara conjunto de idiomas soportados, por lo que no es posible garantizar cobertura ni calidad fuera del corpus Pinkas.
- Sin metadatos de pipeline: la ficha de Hugging Face no indica `pipeline`, lo que dificulta su uso directo con pipelines estándar del Hub.
- Sin cuantizaciones oficiales: al no publicarse pesos GGUF ni cuantizados, la inferencia en entornos con restricciones de memoria requiere convertir pesos manualmente.
- Riesgo de sesgo y alucinación: al ser un modelo CTC de transcripción a nivel de línea, no hay generación libre ni alucinación de texto, pero puede cometer errores sistemáticos (repeticiones, omisiones) con entradas de baja calidad visual.
- Reproducibilidad: el resultado depende de la semilla 44 y de un módulo de aumento concreto (`pinkas_augment.py`), por lo que no se garantiza igualdad de métricas en otros entornos.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-k6p-seed44
- Dataset Pinkas (Zenodo, 2019): https://zenodo.org/ (referencia: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*; no se incluye URL directa en la información disponible)
- Archivos publicados en el repo: `model.safetensors`, `results.json`, `dev_predictions.tsv`, train log
- No se han encontrado en la información proporcionada otros enlaces (papers, blogs, repos, demos).
