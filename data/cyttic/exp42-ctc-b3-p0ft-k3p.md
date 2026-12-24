# cyttic/exp42-ctc-b3-p0ft-k3p

## Resumen

`cyttic/exp42-ctc-b3-p0ft-k3p` es un modelo de reconocimiento óptico de manuscrito histórico (HWR/OCR) desarrollado por el usuario `cyttic`, especializado en la lectura de anotaciones de manuscritos conocidos como Pinkas (registros comunitarios judíos históricos). Se trata de un ajuste fino (*finetune*) del checkpoint `cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k`, entrenado con 83 líneas reales del corpus Pinkas sobre 3 páginas de adaptación y semilla 42.

El modelo emplea una arquitectura de red neuronal convolucional recurrente con cabeza CTC (*Connectionist Temporal Classification*), orientada a la transcripción de líneas de texto manuscrito sin necesidad de segmentación previa a nivel de carácter. Los pesos ocupan aproximadamente 0,3 GB y suman 87.279.756 parámetros, lo que lo sitúa en el rango de modelos de tamaño medio aptos para inferencia en GPU de consumo.

Este lanzamiento forma parte de la serie experimental `exp42` del autor y se publica como *pilot run*, con métricas de desarrollo modestas (CER 0,4516 y WER 0,9479 sobre 108 líneas de 3 páginas con contraste estirado y decodificación voraz). Su relevancia radica en documentar un experimento reproducible de adaptación a un dominio manuscrito muy específico, con datos y predicciones de desarrollo publicados junto con los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN + CTC (lector de líneas manuscritas, familia vit CTC según la model card) |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de transcripción línea a línea, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un lector CTC de líneas manuscritas. La model card lo describe como «vit CTC reader», lo que sugiere un codificador basado en Vision Transformer (ViT) seguido de una cabeza CTC para la decodificación de secuencias de caracteres. Los pesos suman 87.279.756 parámetros y el repositorio ocupa 0,3 GB, coherente con un modelo de tamaño medio en precisión estándar.

El entrenamiento parte de un checkpoint previo, `cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k`, y aplica un ajuste fino sobre 83 líneas reales del corpus Pinkas correspondientes a 3 páginas de adaptación, con semilla 42 y la configuración de ejecución `b3_k3_s42`. El corpus Pinkas procede de Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset* (Zenodo, 2019, licencia CC-BY-4.0). El repositorio incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y el registro de entrenamiento. No se documentan en la información disponible detalles sobre el número total de tokens o muestras de entrenamiento, composición del dataset, ni uso de RLHF o DPO.

## Capacidades

- Transcripción de líneas de texto manuscrito mediante decodificación CTC (voraz en la evaluación reportada).
- Reconocimiento de escritura manuscrita histórica del dominio Pinkas (registros comunitarios).
- Adaptación por ajuste fino a un estilo y soporte documental concreto (3 páginas de adaptación en esta ejecución).
- Salida de secuencia a nivel de carácter alineada mediante CTC, sin segmentación previa obligatoria.
- No se documentan capacidades de generación de texto libre, razonamiento, código, matemáticas, visión general, tool calling, agentes ni modo de razonamiento extendido.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Digitalización de archivos Pinkas: transcripción automática de líneas de registros comunitarios históricos para indexación y búsqueda, aprovechando el ajuste específico sobre 83 líneas reales de este corpus.
- Proyectos de humanidades digitales: extracción de texto de manuscritos escaneados con contraste estirado, condición documentada en la evaluación de desarrollo del modelo.
- Línea base reproducible para investigación en HWR: el repositorio publica `results.json`, `dev_predictions.tsv` y el registro de entrenamiento, lo que permite comparar configuraciones experimentales (`b3_k3_s42`) frente a otros runs de la serie `exp42`.
- Evaluación de estrategias de adaptación con pocos datos: el modelo ilustra un ajuste fino con solo 3 páginas de adaptación, útil como referencia para estudiar el equilibrio entre datos por dominio y métricas CER/WER.
- Pipeline de preprocesado OCR: integrable como módulo de reconocimiento de líneas en una cadena que incluya detección de líneas y postprocesado léxico, dado su formato safetensors y tamaño de 0,3 GB.
- Investigación sobre transcripción de manuscritos con vocabulario histórico: adecuado para experimentos académicos no comerciales que requieran un modelo pequeño y reproducible sobre el dominio Pinkas.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0,4516 | 3 páginas de desarrollo, 108 líneas, contraste estirado, decodificación voraz |
| WER | 0,9479 | 3 páginas de desarrollo, 108 líneas, contraste estirado, decodificación voraz |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 87.279.756 parámetros en safetensors y un repositorio de 0,3 GB, la inferencia en fp32 rondaría aproximadamente 0,7 GB de pesos, y en fp16/bf16 alrededor de 0,35 GB, a lo que habría que sumar activaciones y buffers CTC.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: por el tamaño de los pesos, es previsible que quepa en GPU de consumo con al menos 4-8 GB de VRAM, aunque el autor no lo documenta.
- Opciones de despliegue: no se documentan (vLLM, llama.cpp, Ollama o TGI no son aplicables directamente a una arquitectura CTC de visión; requeriría un runtime de inferencia propio del framework de entrenamiento).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (lectores CTC de manuscritos históricos) con datos verificables de parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Métricas de desarrollo bajas: CER 0,4516 y WER 0,9479 sobre 108 líneas indican una precisión limitada, insuficiente para transcripción de producción sin revisión humana.
- Evaluación reducida: solo 3 páginas de desarrollo (108 líneas), con contraste estirado y decodificación voraz; no hay evaluación en otros conjuntos ni con otros decodificadores.
- Riesgo de sobreajuste al dominio: el ajuste fino se realizó con 83 líneas reales de 3 páginas de adaptación, lo que limita la generalización a otros estilos, soportes o épocas.
- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial, exige atribución y comparte la misma licencia para obras derivadas; no apta para productos comerciales.
- El corpus base Pinkas tiene licencia CC-BY-4.0, distinta de la licencia del modelo; conviene verificar las obligaciones de atribución al distribuir resultados.
- No se documentan sesgos, idiomas soportados ni límites de contexto textual; al ser un modelo de transcripción línea a línea, no mantiene contexto entre líneas ni entre páginas.
- Modelo experimental (*pilot run*) con 0 descargas y 0 likes en el momento de la consulta; no debe asumirse soporte ni mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b3-p0ft-k3p
- Checkpoint base: https://huggingface.co/cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): no se proporciona URL directa en la información disponible.
