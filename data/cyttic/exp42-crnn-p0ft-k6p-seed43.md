# cyttic/exp42-crnn-p0ft-k6p-seed43

## Resumen

`exp42-crnn-p0ft-k6p-seed43` es un modelo de reconocimiento óptico de escritura manuscrita (HTR, *handwritten text recognition*) desarrollado por el usuario cyttic dentro de su proyecto experimental "exp42" (piloto Pinkas). Se trata de una red neuronal convolucional recurrente (CRNN) con salida CTC entrenada para transcribir líneas manuscritas del corpus histórico *Pinkas Dataset* (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019).

El modelo parte de un ajuste fino (*finetune*) sobre el checkpoint `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k`, con semilla 43 y entrenado sobre 136 líneas reales de 6 páginas del corpus Pinkas. Su interés radica en que documenta un flujo de entrenamiento incremental sobre datos históricos reales, con métricas de evaluación explícitas (CER 0,2760 y WER 0,7494 en 108 líneas de 3 páginas de desarrollo). Es un modelo de nicho, de investigación, no un modelo generativo de lenguaje.

El repositorio contiene únicamente los pesos en `safetensors`, junto con `results.json`, predicciones de desarrollo (`dev_predictions.tsv`) y el log de entrenamiento. Los metadatos del Hub declaran 5.329.926 parámetros totales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de lineas de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (transcripcion de manuscritos; corpus Pinkas presumiblemente hebreo, dato no confirmado en la model card) |
| Licencia | CC-BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card identifica el modelo como un *crnn CTC reader*, es decir, una red convolucional recurrente con decodificación CTC (Connectionist Temporal Classification) para transcripción de líneas de imagen a secuencia de caracteres. El entrenamiento parte del checkpoint previo `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k` y aplica *finetune* con la semilla 43 sobre 136 líneas reales de 6 páginas del corpus Pinkas. No se especifican en la tarjeta el número de épocas, la tasa de aprendizaje, la composición exacta del dataset ni si hubo fases adicionales de ajuste.

La evaluación reportada se hace sobre 3 páginas de desarrollo (108 líneas) con contraste estirado y decodificación greedy, obteniendo CER 0,2760 y WER 0,7494. No se menciona ninguna innovación técnica particular más allá del propio esquema CRNN-CTC y el ajuste fino desde un checkpoint intermedio.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea (HTR) en documentos históricos del corpus Pinkas.
- Decodificación CTC greedy sobre imágenes de línea con preprocesado de contraste estirado.
- Producción de predicciones por línea (archivo `dev_predictions.tsv` incluido en el repo).
- No soporta generación de texto libre, razonamiento, código, matemáticas, visión general, tool calling ni agentes.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo de razonamiento, audio, etc.): no disponibles.

## Casos de uso

- Digitalización de manuscritos históricos del corpus Pinkas: el modelo transcribe líneas sueltas de páginas del corpus, útil para pipelines de catalogación académica donde se procesa un fondo documental concreto y se acepta revisión humana posterior.
- Construcción de datos de entrenamiento para modelos mayores: las transcripciones (CER 0,2760) pueden servir como preetiquetado de bajo coste para un posterior re-etiquetado humano.
- Investigación en HTR: punto de partida reproducible (semilla fija, checkpoint base público) para comparar estrategias de ajuste fino con los mismos 136 líneas.
- Evaluación de preprocesado de imagen: el modelo permite medir el efecto de técnicas como el contraste estirado en la calidad de la transcripción sobre las mismas páginas de desarrollo.
- Prototipado de visores de manuscritos: integrar el modelo en una interfaz de lectura que muestre la línea original junto a la transcripción sugerida para validación manual.
- Estudio comparativo de métricas CER/WER: análisis de la brecha entre CER y WER como indicador de errores a nivel de palabra, útil para priorizar el esfuerzo de revisión humana.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,2760 | 3 páginas de desarrollo, 108 líneas, contraste estirado, greedy |
| WER | 0,7494 | 3 páginas de desarrollo, 108 líneas, contraste estirado, greedy |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- Al tratarse de un modelo de 5,3 millones de parámetros, la inferencia cabe holgadamente en GPU de consumo (RTX 3090, RTX 4090, incluso GPU integradas o CPU para lotes pequeños).
- VRAM estimada: no disponible; por tamaño de pesos, del orden de decenas de MB en `safetensors`, aunque no se aporta medición real.
- GPU recomendadas: no disponible; no se especifica ningún hardware de referencia.
- Opciones de despliegue: no se documentan (no hay confirmación de conversión a GGUF, ONNX ni soporte en vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| exp42-crnn-p0ft-k6p-seed43 | 5.329.926 | HTR de lineas (corpus Pinkas) | CC-BY-NC-SA 4.0 | Hugging Face, repo de cyttic |
| Modelos HTR comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA 4.0: impide el uso comercial y obliga a compartir bajo la misma licencia los derivados.
- Métricas de evaluación elevadas: CER 0,2760 y WER 0,7494 indican que la transcripción necesita revisión humana sustancial antes de considerarse un resultado definitivo.
- Evaluación sobre solo 3 páginas (108 líneas): la varianza de las métricas es alta y no permite generalizar a otras colecciones.
- Entrenado con 136 líneas reales de 6 páginas del corpus Pinkas: probable sobreajuste al estilo de escritura y a la geometría de esas páginas.
- Dependencia del preprocesado (contraste estirado) y de la decodificación greedy: el rendimiento puede degradarse con otras configuraciones.
- Corresponde a un experimento de investigación ("pinkas pilot"), sin documentación de idioma, tokens de entrenamiento ni límites de contexto declarados.
- No hay datos sobre sesgos, pero al ser un modelo de OCR hereda los sesgos presentes en el corpus y en las anotaciones.
- Riesgo de alucinación en sentido estricto no aplicable (no genera texto libre), pero sí errores de sustitución/omisión/inserción en la secuencia decodificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0ft-k6p-seed43
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k
- Corpus Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0), DOI no disponible en la información proporcionada.
