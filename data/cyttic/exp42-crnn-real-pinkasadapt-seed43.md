# cyttic/exp42-crnn-real-pinkasadapt-seed43

## Resumen

`exp42-crnn-real-pinkasadapt-seed43` es un modelo de reconocimiento de texto manuscrito histórico (HTR, *handwritten text recognition*) desarrollado por el usuario cyttic dentro de su "Pinkas pilot" (experimento exp42, ejecución `crnn_real_s43`). Se trata de una red neuronal convolucional recurrente (CRNN) con decodificación CTC que actúa como lector de líneas de texto, ajustada desde cero sobre 564 líneas reales extraídas de 18 páginas del Pinkas Dataset.

El modelo está orientado a una tarea muy concreta: transcribir líneas manuscritas del corpus Pinkas, un conjunto de manuscritos históricos en escritura hebrea. No es un modelo de propósito general ni un modelo de lenguaje: los parámetros (5.329.926) y el formato de salida (líneas de texto por CTC) lo sitúan como un componente especializado para pipelines de transcripción documental.

Su relevancia es limitada fuera de ese nicho: cuenta con 0 descargas y 0 likes en el Hub, no tiene pipeline declarado ni idiomas documentados, y su licencia CC-BY-NC-SA-4.0 restringe el uso comercial. El valor principal para investigadores es la reproducibilidad de un experimento concreto con métricas de desarrollo publicadas (CER 0,1546 y WER 0,4887).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de lineas, no de secuencias de prompt) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors) |
| Idiomas soportados | no disponible en metadatos; el corpus Pinkas contiene manuscritos en escritura hebrea |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN, el patrón habitual para HTR de líneas: capas convolucionales que extraen características espaciales de la imagen de la línea, seguidas de capas recurrentes que modelan la secuencia temporal y una cabeza de salida entrenada con pérdida CTC para alinear caracteres sin segmentación previa. La decodificación utilizada en la evaluación de desarrollo es greedy (argmax por paso de tiempo, sin búsqueda de haz).

El entrenamiento es un ajuste fino desde cero (*finetune from scratch*) con semilla 43, sobre 564 líneas reales procedentes de 18 páginas del Pinkas Dataset con adaptación de página. La evaluación se realizó sobre 3 páginas de desarrollo (108 líneas) con contraste estirado y decodificación greedy, obteniendo CER 0,1546 y WER 0,4887. No se documentan el número de tokens, la composición detallada del conjunto ni si hubo etapas de ajuste con feedback humano; en HTR estos modelos no emplean RLHF/DPO, sino supervisión directa con CTC.

## Capacidades

- Reconocimiento de líneas de texto manuscrito: transcripción de imágenes de líneas a cadenas de caracteres mediante CTC.
- Salida a nivel de carácter sin necesidad de segmentación previa, gracias a la decodificación CTC.
- Adaptación a páginas concretas del corpus Pinkas (18 páginas en entrenamiento).
- Evaluación reproducible con métricas CER y WER incluidas en el repositorio.
- Decodificación greedy documentada; no se reporta soporte de beam search ni de modelo de lenguaje externo para rescoring.
- No soporta generación de texto libre, razonamiento, código, matemáticas, visión general, tool calling ni agentes.
- Capacidades multilingües: no disponibles como dato formal, aunque el corpus de entrenamiento corresponde a manuscritos en escritura hebrea.

## Casos de uso

- Digitalización de archivos históricos: el modelo puede integrarse en un pipeline de OCR/HTR que recorte líneas de manuscritos del tipo Pinkas y las transcriba automáticamente, reduciendo el trabajo manual de catalogación.
- Investigación en HTR: sirve como punto de partida reproducible (semilla 43, métricas publicadas) para comparar variantes de arquitectura CRNN o estrategias de adaptación de página.
- Transparencia documental y acceso abierto: transcribir libros de registro comunitarios para su publicación en plataformas de humanidades digitales.
- Etiquetado asistido para entrenamiento futuro: usar las predicciones del modelo como preanotaciones que revisores humanos corrigen, ampliando el corpus de entrenamiento.
- Análisis de corpus para historiadores: extraer texto de un conjunto acotado de páginas para búsqueda de nombres, fechas y eventos en estudios genealógicos o históricos.
- Evaluación de preprocesado: el modelo permite medir el impacto de técnicas como el contraste estirado, ya que las métricas de desarrollo se calcularon con esa transformación aplicada.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Condiciones |
|---|---|---|---|
| CER | 0,1546 | Desarrollo (3 paginas, 108 lineas) | Contraste estirado, decodificacion greedy |
| WER | 0,4887 | Desarrollo (3 paginas, 108 lineas) | Contraste estirado, decodificacion greedy |

No se han publicado resultados de benchmarks en la información disponible más allá de las métricas de desarrollo anteriores. No hay comparación con MMLU, HumanEval, GSM8K ni con otros modelos HTR en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 5,3 millones de parámetros, la huella de pesos en fp32 ronda los 21 MB y en fp16 unos 11 MB, aunque este cálculo es una estimación derivada del número de parámetros y no un dato publicado.
- GPU recomendadas: no disponibles; por el tamaño del modelo, cualquier GPU consumer moderna sería suficiente en términos de memoria.
- Cabe en GPU consumer: sí, cualquier GPU con unos pocos cientos de MB de VRAM libre, incluida una RTX 3060 o inferior, según el cálculo anterior de pesos.
- Opciones de despliegue: no se documentan. El repositorio solo incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y el log de entrenamiento; no hay conversión a GGUF ni integración con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-pinkasadapt-seed43 | 5.329.926 | no aplica (lineas) | CER 0,1546 / WER 0,4887 en dev | CC-BY-NC-SA-4.0 | Hugging Face |
| Otros modelos CRNN para HTR | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada; el único material adicional de la búsqueda es una utilidad de conversión de tamaños de fichero sin relación con HTR.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el modelo se entrena sobre 18 páginas concretas del Pinkas, por lo que su generalización a otros manuscritos, escribas o formatos de página es desconocida y probablemente limitada.
- Riesgo de alucinación: en CTC la principal fuente de error es la sustitución, inserción y borrado de caracteres (CER 0,1546 implica que aproximadamente 1 de cada 6,5 caracteres es incorrecto en desarrollo), lo que se traduce en un WER alto (0,4887).
- Limitaciones de contexto o idioma: no es un modelo de contexto ni de prompting; solo consume imágenes de líneas. Los idiomas no están documentados en los metadatos, aunque el corpus es de escritura hebrea.
- Restricciones de licencia: CC-BY-NC-SA-4.0 prohíbe el uso comercial y exige atribución, compartir igual y no copyleft adicional; cualquier producto comercial requeriría una licencia distinta.
- Caveat de producción: el conjunto de desarrollo es pequeño (3 páginas, 108 líneas) y las métricas se obtuvieron con contraste estirado y decodificación greedy; sin ese preprocesado el rendimiento no está caracterizado.
- Estado del repositorio: tamaño de 0.0 GB reportado, 0 descargas y 0 likes, sin pipeline declarado; es un artefacto de investigación sin soporte ni mantenimiento documentados.
- El modelo proviene de un experimento piloto con una única semilla (43); no se reporta varianza entre semillas.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-pinkasadapt-seed43
- Paper del dataset: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0)
- Búsqueda web: https://filesizeconverter.com/ (utilidad de conversión de tamaños, sin relación con el modelo)
