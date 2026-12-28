# cyttic/exp42-crnn-p3augft-aug-unlabself-f0k3p-seed44

## Resumen

El modelo `exp42-crnn-p3augft-aug-unlabself-f0k3p-seed44`, publicado por el usuario `cyttic`, es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal convolucional recurrente (CRNN) con cabecera de pérdida CTC, entrenado específicamente para la lectura de líneas manuscritas del corpus Pinkas. El modelo se obtiene mediante un ajuste fino (finetune) a partir del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlabself-f0k3p-llmgen-50k-seed44` con semilla 44, usando 108 líneas reales de 3 páginas adaptadas y 160 líneas de otras páginas etiquetadas por el modelo de 3 páginas, sin transcripciones humanas.

Su relevancia es acotada: se trata de un experimento de investigación sobre adaptación de dominios y autoetiquetado, no de un modelo de propósito general. El objetivo es medir hasta qué punto un lector CRNN puede adaptarse a páginas concretas con una cantidad mínima de datos reales, y las métricas de validación reportadas son CER de 0,1297 y WER de 0,4271 sobre 108 líneas de 3 páginas de desarrollo.

El repositorio ocupa 0,0 GB y tiene 0 descargas y 0 likes en el momento de la consulta. La model card no documenta arquitectura interna ni longitud de contexto; solo indica que se trata de un lector CRNN con CTC.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con cabecera CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio manuscrito del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors (metadatos del Hub) |

## Arquitectura y entrenamiento

La model card describe un lector CRNN CTC. No detalla el número de capas convolucionales, las dimensiones del estado recurrente ni el esquema de decodificación más allá de mencionar una decodificación voraz (greedy) en la evaluación. El entrenamiento parte de un checkpoint previo (`exp42-crnn-p3pre-aug-pinkasglyph-unlabself-f0k3p-llmgen-50k-seed44`) y aplica un finetune con semilla 44 sobre 108 líneas reales de 3 páginas adaptadas más 160 líneas de otras páginas cuyas etiquetas provienen del modelo de 3 páginas, es decir, sin transcripciones humanas (autoetiquetado).

Se aplica aumentación de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`, con un pliegue de rotación A1 (fold 0). Las páginas reservadas para evaluación (held-out) son Pinkas Page 127_1, Page 122_2, Page 113_2, Page 121_1, Page 114_2 y Page 116_1. Las páginas de desarrollo son 3 páginas, 108 líneas, con contraste estirado y decodificación greedy, que arrojan CER 0,1297 y WER 0,4271. No se documenta RLHF, DPO ni otra técnica de alineación.

## Capacidades

- Reconocimiento de texto manuscrito en líneas de documentos históricos del corpus Pinkas.
- Transcripción de líneas con decodificación CTC greedy.
- Adaptación a páginas concretas mediante finetune supervisado con pocas líneas reales.
- Autoetiquetado de líneas adicionales a partir de las predicciones de un modelo previo.
- Aumentación de datos con rotaciones (pliegue A1) durante el entrenamiento.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Reconocimiento de líneas manuscritas en corpus históricos: el modelo está entrenado específicamente sobre líneas del corpus Pinkas y puede emplearse para transcribir líneas de páginas con el mismo formato de manuscrito.
- Adaptación rápida a un nuevo lote de páginas: el flujo descrito (finetune con 108 líneas reales de 3 páginas adaptadas) sirve como plantilla para adaptar el lector a páginas concretas con muy pocos datos etiquetados.
- Autoetiquetado a escala en pipelines de OCR histórico: las etiquetas generadas por el modelo de 3 páginas pueden usarse para ampliar el conjunto de entrenamiento sin transcripciones humanas, como se hizo con las 160 líneas adicionales.
- Investigación sobre degradación y robustez del OCR: las métricas CER/WER por página (held-out) permiten comparar estrategias de aumentación y pliegues de rotación en un mismo punto de referencia.
- Evaluación de pipelines de preprocesado: el modelo se evaluó con contraste estirado, por lo que es adecuado para medir el efecto de distintas normalizaciones de imagen sobre la tasa de error de caracteres.
- Integración en herramientas de búsqueda sobre archivos históricos: una vez transcrito el texto, puede indexarse para búsqueda por palabra clave en documentos escaneados del dominio Pinkas.

## Benchmarks y rendimiento

| Metrica | Conjunto | Valor |
|---|---|---|
| CER | Dev, 3 páginas, 108 líneas, contraste estirado, greedy | 0,1297 |
| WER | Dev, 3 páginas, 108 líneas, contraste estirado, greedy | 0,4271 |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5.329.926 parámetros en safetensors, el peso en coma flotante de 32 bits ronda los 21 MB y en 16 bits unos 11 MB, sin incluir memoria de activaciones ni estado recurrente.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del modelo, cualquier GPU moderna de consumo debería ser suficiente.
- Cabe en GPU de consumo: sí, previsiblemente en cualquiera con al menos unos pocos cientos de MB libres, incluido hardware integrado; no se ha verificado con datos del autor.
- Opciones de despliegue: no disponibles en la model card. Al ser un CRNN con pesos safetensors, requeriría cargar la arquitectura en PyTorch y no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible.

## Limitaciones y advertencias

- El modelo es específico del dominio del corpus Pinkas; no hay evidencia de generalización fuera de ese tipo de manuscrito.
- Las métricas reportadas corresponden a un conjunto de desarrollo muy pequeño (3 páginas, 108 líneas), por lo que la varianza es alta.
- Las 160 líneas adicionales usadas en el entrenamiento no tienen transcripciones humanas, lo que puede propagar errores del modelo previo que las etiquetó.
- El WER de 0,4271 indica una tasa de error por palabra elevada, que puede ser problemática para transcripción íntegra sin revisión.
- No se documentan sesgos demográficos ni lingüísticos concretos, pero el corpus de origen (Rabaev, Kurar Barakat, El-Sana, 2019, CC-BY-4.0) debe consultarse para los términos de uso de los datos de entrenamiento.
- Restricciones de licencia: el modelo se publica bajo MIT, lo que permitiría uso comercial del modelo; el dataset Pinkas se distribuye bajo CC-BY-4.0 y exige atribución.
- No se documenta soporte multilingüe ni capacidades fuera del reconocimiento de líneas manuscritas; no debe usarse como modelo de texto general.
- El repositorio presenta 0 descargas y 0 likes y tamaño de 0,0 GB según los metadatos del Hub, lo que sugiere un experimento de investigación sin validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-unlabself-f0k3p-seed44
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0)
- Checkpoint base citado: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlabself-f0k3p-llmgen-50k-seed44
- Fichero de pesos: `model.safetensors` (dentro del repositorio)
- Resultados: `results.json` y `dev_predictions.tsv` (dentro del repositorio)
- Script de aumentación citado: `exp42_pinkas/pinkas_augment.py` (no se proporciona URL)
