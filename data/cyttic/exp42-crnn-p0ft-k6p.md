# cyttic/exp42-crnn-p0ft-k6p

## Resumen

`exp42-crnn-p0ft-k6p` es un modelo de reconocimiento de texto manuscrito almacenado como CRNN CTC reader, desarrollado por el usuario `cyttic` como parte de la serie experimental «Pinkas pilot (exp42)». Se trata de un ajuste fino (finetune) del checkpoint `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k`, entrenado con semilla 42 sobre 136 líneas reales del corpus Pinkas distribuidas en 6 páginas de adaptación.

Su relevancia es acotada: no es un modelo de propósito general, sino un experimento de adaptación a un dominio documental histórico concreto (el dataset Pinkas, compuesto por registros manuscritos de comunidades judías europeas). El modelo cuenta con 5.329.926 parámetros y publica un conjunto de métricas en páginas de desarrollo (CER 0,2702 y WER 0,7456 sobre 3 páginas y 108 líneas con estiramiento de contraste y decodificación greedy).

La ficha se limita a los datos publicados en el Hub: no se documentan idiomas, cuantizaciones ni benchmarks comparativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal convolucional recurrente) con cabecera CTC |
| Parametros totales | 5.329.926 (según metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de líneas, no de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN (reconocimiento de texto manuscrito por línea) con decodificación CTC. La model card indica que se trata de un ajuste fino partiendo de `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k`, con semilla 42 y un conjunto de adaptación de 136 líneas reales procedentes de 6 páginas del corpus Pinkas. No se especifica el número de capas convolucionales, el tipo de módulo recurrente (LSTM/GRU) ni el número de épocas o pasos de entrenamiento.

Los datos de entrenamiento provienen de *The Pinkas Dataset* (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, licencia CC-BY-4.0). El repositorio incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y el registro de entrenamiento. Como innovaciones destacables, el nombre del run sugiere la aplicación de estiramiento de contraste y atributos geométricos heredados del modelo base (`hhdgeom`), aunque no se documenta formalmente su pipeline exacto.

## Capacidades

- Reconocimiento de texto manuscrito por línea con decodificación CTC greedy.
- Evaluación sobre páginas de desarrollo a las que se aplica estiramiento de contraste.
- Generación de predicciones por línea exportables en TSV (`dev_predictions.tsv`).
- No dispone de generación de texto libre, razonamiento, tool calling ni capacidades de visión modernas.
- No dispone de capacidades multilingües documentadas.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripción de líneas manuscritas históricas del corpus Pinkas: el modelo está afinado sobre 136 líneas reales de 6 páginas, por lo que resulta adecuado para experimentos de lectura de registros manuscritos de ese dominio concreto.
- Investigación en reconocimiento de escritura manuscrita (HTR): sirve como baseline de bajo coste (5,3 M de parámetros) y configuración reproducible (semilla 42) para comparar estrategias de adaptación con pocos datos.
- Evaluación de pipelines de preprocesamiento documental: la model card documenta el uso de estiramiento de contraste en dev, lo que permite estudiar su impacto en CER/WER.
- Prototipos de digitalización asistida de archivos comunitarios históricos, siempre que el formato de entrada se ajuste al corpus original.
- Validación de metodologías de finetune con conjuntos reducidos (136 líneas) para medir la transferencia desde un modelo base (`p0pre`) ya entrenado.
- Análisis académico de errores mediante `dev_predictions.tsv`, útil para cuantificar confusiones de caracteres en las 108 líneas de desarrollo.

## Benchmarks y rendimiento

Los únicos resultados publicados corresponden a las páginas de desarrollo del propio autor:

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0,2702 | 3 páginas, 108 líneas, contraste estirado, greedy |
| WER | 0,7456 | 3 páginas, 108 líneas, contraste estirado, greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K ni otros) ni comparativas con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada: muy baja, inferior a 1 GB en fp32 para 5,3 M de parámetros (el repositorio ocupa 0,0 GB según el Hub).
- GPU recomendada: cualquier GPU consumer reciente es sobrada; también resulta viable en CPU.
- GPU de datacenter (A100, H100): no son necesarias para un modelo de este tamaño.
- Opciones de despliegue: no documentadas por el autor. Al disponer de `model.safetensors`, es necesario reconstruir la arquitectura CRNN desde el código del autor o del modelo base; no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con otros modelos CRNN/HTR de dominios relacionados.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| exp42-crnn-p0ft-k6p | 5,3 M | no disponible | CC-BY-NC-SA-4.0 | Finetune de `exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k` |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia CC-BY-NC-SA-4.0 prohíbe el uso comercial y exige compartir bajo la misma licencia con atribución.
- Es un modelo experimental de dominio estrecho: no está diseñado para texto general, OCR variado ni idiomas distintos a los representados en el corpus.
- No se documentan idiomas soportados ni límites de longitud de entrada.
- El CER de 0,2702 y el WER de 0,7456 sobre 108 líneas indican un rendimiento todavía sujeto a errores importantes; debe validarse en producción con datos propios.
- La evaluación se realizó aplicando estiramiento de contraste y decodificación greedy, condiciones que pueden no reproducirse en otros pipelines.
- No se documentan sesgos, riesgos de alucinación ni restricciones adicionales por parte del autor.
- La arquitectura ha de reconstruirse desde el código del autor: el safetensors por sí solo no define el modelo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: madurez de mantenimiento desconocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0ft-k6p
- Modelo base: https://huggingface.co/cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas: Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0)
