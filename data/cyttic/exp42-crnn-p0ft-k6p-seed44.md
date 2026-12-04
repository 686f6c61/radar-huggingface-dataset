# cyttic/exp42-crnn-p0ft-k6p-seed44

## Resumen

exp42-crnn-p0ft-k6p-seed44 es un modelo de reconocimiento óptico de caracteres manuscritos (OCR/HWR) desarrollado por el usuario cyttic dentro de una serie de experimentos denominada "Pinkas pilot (exp42)". Se trata de un modelo de tipo CRNN (red convolucional recurrente) con decodificación CTC, afinado a partir de un checkpoint previo del mismo autor (`cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k`). Su propósito concreto es la lectura automática de líneas manuscritas del corpus Pinkas, un conjunto documental histórico en hebreo.

El modelo es de escala muy reducida (5.329.926 parámetros, aproximadamente 5,3 millones), lo que lo sitúa lejos de los grandes modelos de lenguaje y lo acerca a los sistemas especializados de transcripción de manuscritos. No es un modelo generativo de texto libre, sino un transcriptor de secuencias de imagen a texto entrenado sobre un dominio muy restringido.

Su relevancia es por tanto acotada y experimental: sirve como artefacto de investigación para evaluar el rendimiento de un pipeline CRNN+CTC sobre líneas manuscritas reales del Pinkas, con métricas publicadas (CER 0,2714 y WER 0,7513 en el conjunto de desarrollo). No dispone de pipeline declarado en Hugging Face ni de descargas o interacciones registradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (orientado a manuscrito hebreo del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con salida CTC, un esquema clásico para reconocimiento de texto en imágenes: una pila convolucional extrae características visuales de la línea de texto y una capa recurrente modela la secuencia antes de la decodificación CTC, que permite alinear imagen y transcripción sin segmentación explícita a nivel de carácter. El modelo se obtiene por fine-tuning del checkpoint `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k`, con semilla 44.

El ajuste se realizó sobre 136 líneas reales del corpus Pinkas distribuidas en 6 páginas de adaptación, según indica la model card. El corpus de origen es el Pinkas Dataset de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0). La evaluación se hizo sobre 3 páginas de desarrollo (108 líneas) con contraste estirado y decodificación greedy, obteniendo CER 0,2714 y WER 0,7513. No se detalla el número de tokens de entrenamiento (no aplica en sentido estricto a un modelo de visión), la composición completa del dataset ni si hubo etapas de RLHF o DPO, que en este tipo de modelo no proceden.

## Capacidades

- Transcripción de líneas manuscritas de imagen a texto mediante decodificación CTC greedy.
- Reconocimiento sobre páginas con contraste estirado, condición usada en la evaluación de desarrollo.
- Especialización en el dominio del corpus Pinkas (manuscrito histórico en hebreo).
- No dispone de generación de texto libre, razonamiento, matemáticas ni código.
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni uso como agente.
- Capacidades multilingües no documentadas; el entrenamiento se limita al dominio Pinkas.
- No incluye modo thinking, visión general, audio ni otras modalidades.

## Casos de uso

- Investigación en HTR histórica: el modelo sirve como punto de partida o línea base para experimentos de transcripción de manuscritos hebreos, comparando variantes de la serie exp42 con la misma métrica CER/WER.
- Digitalización asistida de archivos Pinkas: puede emplearse para pretranscribir líneas de páginas escaneadas y que un revisor humano corrija después, aprovechando que el CER de 0,2714 implica que aproximadamente una cuarta parte de los caracteres requiere corrección.
- Evaluación de pipelines de preprocesado: al estar entrenado y evaluado con contraste estirado, permite medir el impacto de técnicas de mejora de imagen en la tasa de error de transcripción.
- Reproducción de experimentos: la inclusión de `results.json`, `dev_predictions.tsv` y el log de entrenamiento en el repositorio facilita replicar la evaluación y auditar las predicciones.
- Fine-tuning sobre nuevos lotes de páginas: dado su tamaño reducido (5,3 M de parámetros), puede reajustarse con pocos recursos sobre pequeñas colecciones anotadas de líneas, como se hizo con las 136 líneas de este run.
- Docencia y prototipado de OCR/HTR: su escala permite ejecutarlo y modificarlo en entornos con recursos limitados para ilustrar el funcionamiento de CRNN+CTC en reconocimiento de escritura.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER (greedy, contraste estirado) | 0,2714 | Dev: 3 paginas, 108 lineas |
| WER (greedy, contraste estirado) | 0,7513 | Dev: 3 paginas, 108 lineas |

No se han publicado en la informacion disponible resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) ni métricas adicionales sobre test.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 M de parámetros el modelo cabe holgadamente en cualquier GPU consumer (incluso < 1 GB en FP32 para los pesos, más el coste de activaciones de la CRNN).
- GPU recomendadas: cualquier GPU moderna sirve; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada puede ejecutarlo.
- Cabe en GPU consumer: sí, en todas las gamas actuales; también es viable en CPU para volúmenes moderados.
- Opciones de despliegue: al ser un modelo de visión con pesos safetensors, requiere un runner específico del autor o un script propio de PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLM).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p0ft-k6p-seed44 | 5,3 M | no aplica | CER 0,2714 / WER 0,7513 (dev) | MIT | Hugging Face |
| Checkpoint base exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k | no disponible | no aplica | no disponible | no disponible | Hugging Face (cyttic) |
| Otros sistemas HTR para Pinkas | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de alternativas en la información proporcionada; la comparativa queda limitada al checkpoint base del que deriva este fine-tuning.

## Limitaciones y advertencias

- Rendimiento moderado: un CER de 0,2714 y un WER de 0,7513 implican una tasa de error elevada para uso productivo sin revisión humana.
- Dominio muy restringido: entrenado sobre 136 líneas de 6 páginas del corpus Pinkas; la generalización a otras manos, épocas o idiomas no está documentada.
- Dependencia del preprocesado: la evaluación se realizó con contraste estirado; sin ese tratamiento la precisión puede degradarse.
- Riesgo de alucinación de caracteres: como todo decodificador CTC, puede producir secuencias plausibles pero incorrectas en zonas de imagen degradadas.
- Sesgos: no documentados, pero el corpus Pinkas refleja una muestra histórica concreta y limitada.
- Licencia MIT en los pesos, aunque el corpus de entrenamiento (Pinkas Dataset) es CC-BY-4.0; conviene verificar las obligaciones de atribución al redistribuir derivados.
- No apto para tareas de lenguaje general: no es un LLM y no debe evaluarse ni desplegarse como tal.
- Sin pipeline declarado ni descargas registradas: el soporte de la comunidad y la documentación de uso son mínimos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0ft-k6p-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k
- Corpus Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): https://zenodo.org (referencia citada en la model card; URL exacta no disponible)
