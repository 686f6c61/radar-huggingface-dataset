# cyttic/exp42-crnn-real-f1k12p-seed43

## Resumen

`exp42-crnn-real-f1k12p-seed43` es un modelo de reconocimiento óptico de escritura manuscrita (HWR/OCR) publicado por el usuario `cyttic` en Hugging Face. Se trata de un lector CRNN con decodificación CTC entrenado desde cero (finetune from scratch) sobre líneas reales del dataset Pinkas, un corpus de manuscritos hebreos históricos procedente de la Universidad Ben-Gurion del Negev (Rabaev, Kurar Barakat, El-Sana, 2019). El run corresponde al piloto experimental `exp42`, con semilla 43 y configuración `f1k12p`.

El modelo tiene 5.329.926 parámetros en `safetensors` y un tamaño de repositorio de 0,0 GB, lo que indica pesos muy ligeros (del orden de decenas de MB en fp32). No es un LLM ni un modelo de propósito general: es un modelo especializado en una única tarea de transcripción de líneas manuscritas del dominio Pinkas. Su relevancia es acotada al ámbito de investigación en reconocimiento de escritura histórica.

La información pública es mínima (0 descargas, 0 likes, sin pipeline declarado y sin idiomas especificados). El repositorio incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y el log de entrenamiento, pero solo la model card describe las métricas principales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal convolucional recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo OCR por líneas, no secuencial de texto libre) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles (entrenado sobre manuscritos hebreos del dataset Pinkas) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | `safetensors` |

## Arquitectura y entrenamiento

El modelo sigue el paradigma clásico de reconocimiento de texto en imagen: un extractor convolucional de características que reduce la imagen de la línea a una secuencia de vectores, seguido de capas recurrentes (posiblemente LSTM o GRU, aunque la model card no lo especifica) y una cabeza de clasificación con pérdida CTC para alinear las predicciones a nivel de carácter sin segmentación previa. El entrenamiento se ha realizado desde cero (*finetune from scratch*) con semilla 43 sobre 374 líneas reales del conjunto Pinkas de 12 páginas adaptadas, con aumento de datos desactivado (*train-time augmentation: off*).

La separación de datos sigue una validación A1 por pliegues de rotación (*rotation fold 1*), reservando como páginas de test *held-out* `pinkas:Page 130_2`, `pinkas:Page 115_1`, `pinkas:Page 121_2`, `pinkas:Page 130_1`, `pinkas:Page 107_1` y `pinkas:Page 122_1`. El conjunto de desarrollo tiene 3 páginas y 108 líneas, con preprocesado de estirado de contraste (*contrast-stretched*) y decodificación greedy. La model card no detalla arquitectura interna (número de capas convolucionales, tipo de capa recurrente, dimensiones de embedding del vocabulario hebreo) ni hiperparámetros de optimización.

## Capacidades

- Reconocimiento de texto en imágenes de líneas de manuscritos hebreos del corpus Pinkas.
- Decodificación CTC sin segmentación a nivel de palabra ni de carácter.
- Transcripción de líneas individuales en el dominio específico del dataset de entrenamiento.
- No soporta generación de texto libre, razonamiento, código, matemáticas ni visión más allá del OCR de línea.
- No hay datos de soporte de tool calling, function calling ni agentes.
- Capacidades multilingües: no disponibles (dominio mono-lengua hebrea por el corpus Pinkas).
- No dispone de modo de razonamiento (*thinking*) ni entradas de audio.

## Casos de uso

- Digitalización de archivos históricos hebreos: el modelo se usaría para transcribir líneas manuscritas escaneadas de documentos tipo Pinkas cuyo dominio coincida con el dataset de entrenamiento, reduciendo el trabajo manual de introducción de texto en catálogos archivísticos.
- Procesamiento por lotes de colecciones documentales: dada la naturaleza por líneas del modelo, se integraría en un pipeline previo de detección y recorte de líneas para transcribir cientos de páginas de un fondo documental en un mismo formato.
- Investigación en humanidades digitales: para equipos que quieran obtener transcripciones preliminares sobre corpus que compartan cultura manuscrita con Pinkas y usarlas como entrada a búsqueda o análisis léxico.
- Evaluación de arquitecturas CRNN-CTC: el checkpoint sirve como referencia reproducible de baseline con semilla fijada (43) para comparar variantes de preprocesado o de arquitectura dentro del mismo split A1.
- Prototipado de búsqueda sobre manuscritos: alimentar un índice de texto con las transcripciones parciales para tareas de recuperación de información, aceptando la tasa de error actual (CER 0,1710 en dev) como limitación.
- Detección de errores por anotación asistida: el modelo puede proponer transcripciones que un transcriber humano valide y corrija, reduciendo tiempo por línea frente a la transcripción manual desde cero.
- Formación de modelos: servir como punto de partida para *fine-tuning* en colecciones de script hebreo cercanas, siempre que la licencia NC-SA lo permita en el contexto de investigación.

## Benchmarks y rendimiento

| Conjunto | Métrica | Valor |
|---|---|---|
| Dev (3 páginas, 108 líneas, contrast-stretched, greedy) | CER | 0,1710 |
| Dev (3 páginas, 108 líneas, contrast-stretched, greedy) | WER | 0,5389 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las métricas reportadas son únicamente sobre OCR de líneas manuscritas en el conjunto de desarrollo definido por el autor.

## Requisitos de hardware

- Con 5,33 M de parámetros, el modelo es extremadamente ligero: en fp32 ocupa del orden de 21 MB y en fp16 unos 11 MB (estimaciones a partir del conteo de parámetros; no publicadas en la model card).
- Cabe holgadamente en cualquier GPU consumidora (GTX 1060, RTX 3050, RTX 4090) e incluso en CPU para inferencia de línea a línea, aunque la latencia real depende de la longitud de la imagen de entrada y del pipeline OCR circundante.
- No se especifican GPU recomendadas por el autor.
- Opciones de despliegue: al ser `safetensors` sin instrucciones, no hay una receta oficial para vLLM, llama.cpp, Ollama ni TGI; lo razonable es cargar el estado con `safetensors` / PyTorch y ejecutar la arquitectura CRNN del autor (código no publicado en la información disponible).
- No se publican cifras de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `exp42-crnn-real-f1k12p-seed43` | 5,33 M | No aplica (OCR por líneas) | CER 0,1710 / WER 0,5389 en dev interno | CC BY-NC-SA 4.0 | Hugging Face (0 descargas) |
| CRNN-CTC genéricos (p. ej., entrenados sobre IAM o Cinnamon) | No disponible | No aplica | No disponible | Variable | Repositorios públicos |
| Modelos HTR tipo Kraken / Calamari | No disponible | No aplica | No disponible | Variable | Repositorios públicos |

No disponible una comparativa sistemática con modelos HTR comparables, dado que la model card no referencia líneas base ni sus resultados sobre el mismo split A1 del dataset Pinkas.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: uso comercial prohibido; además impone compartir-bajo-la-misma-licencia en obras derivadas, lo que restringe su incorporación a pipelines de producto.
- El entrenamiento usa 374 líneas reales de 12 páginas adaptadas, un volumen muy pequeño, por lo que la generalización a otras colecciones hebreas manuscritas o a escritura con distinta caligrafía, soporte o iluminación es altamente incierta.
- El WER de 0,5389 en dev indica que la salida a nivel de palabra es poco fiable; el CER de 0,1710 solo es aceptable en escenarios asistidos por revisión humana.
- La model card no especifica el vocabulario, ni el idioma explícito, ni limitaciones de longitud de línea; no hay garantías sobre el rango de longitudes de imagen soportadas.
- No se documenta la calibración de confianzas ni estrategias de *beam search*; el autor reporta ausencia de aumento de datos en entrenamiento, lo que puede empeorar el robustness a escaneos reales con ruido.
- Riesgo de alucinación textual en CTC (predicciones plausibles pero incorrectas característicamente en cursiva y ligaduras) — conviene validar siempre con métricas sobre datos propios antes de producción.
- Sesgos potenciales derivados de las páginas concretas del Pinkas utilizadas y de la selección de *held-out* en fold 1; no hay evaluación en otros pliegues ni en otros fondos documentales.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario, revisión externa ni soporte del autor.
- El pipeline en el Hub no está declarado y el código de arquitectura/inferencia no figure en el repositorio; la integración requiere reconstruir la definición CRNN y el preprocesado de la línea.
- Licencia y condiciones de atribución del dataset original: Pinkas se distribuye como CC-BY-4.0; al reutilizar el modelo conviene revisar la obligación de atribución correspondiente a los datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-f1k12p-seed43
- Dataset Pinkas (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): referencia citada en la model card sin URL directa en la información proporcionada.
- No hay disponibles enlaces a papers, blogs, demo ni repositorio de código en la información proporcionada.
