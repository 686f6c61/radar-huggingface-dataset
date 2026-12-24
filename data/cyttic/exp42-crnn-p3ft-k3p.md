# cyttic/exp42-crnn-p3ft-k3p

## Resumen

exp42-crnn-p3ft-k3p es un modelo de reconocimiento óptico de caracteres manuscritos (HCR/OCR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, publicado por el usuario cyttic en Hugging Face. Se trata de un ajuste fino del modelo `cyttic/exp42-crnn-p3pre-pinkasglyph-k3p-llmgen-50k`, entrenado con semilla 42 sobre 83 líneas reales del corpus Pinkas correspondientes a 3 páginas de adaptación.

El modelo está especializado en la lectura de líneas manuscritas del dataset Pinkas (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019), un corpus de registros históricos manuscritos. Con 5.329.926 parámetros, es un modelo compacto orientado a transcripción línea a línea, no a generación de texto general.

Su relevancia es acotada: se trata de un experimento de ajuste fino (run `crnn_p3ft_k3_s42`) con métricas de desarrollo publicadas (CER 0.2662, WER 0.7274 sobre 108 líneas y 3 páginas con contraste estirado y decodificación greedy). No hay descargas ni likes registrados, y la licencia CC-BY-NC-SA-4.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de transcripcion linea a linea, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (el corpus Pinkas es manuscrito historico; el idioma no se declara en los metadatos) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors (model.safetensors) |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con decodificación CTC, el esquema clásico para reconocimiento de texto en imagen: capas convolucionales que extraen características de la imagen de la línea manuscrita, seguidas de capas recurrentes que modelan la secuencia y una cabeza CTC que produce la transcripción sin necesidad de segmentación por carácter. El modelo tiene 5.329.926 parámetros, un tamaño propio de un lector de líneas ligero.

El entrenamiento parte del checkpoint `cyttic/exp42-crnn-p3pre-pinkasglyph-k3p-llmgen-50k` (finetune) y se ejecuta con semilla 42 sobre 83 líneas reales de Pinkas de 3 páginas de adaptación. El autor publica el log de entrenamiento, `results.json` y las predicciones de desarrollo (`dev_predictions.tsv`). No se documentan el número total de tokens, la composición completa del dataset ni el uso de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Reconocimiento de texto manuscrito línea a línea mediante decodificación CTC.
- Transcripción de líneas del corpus Pinkas (registros históricos manuscritos).
- Evaluación con métricas CER (tasa de error de caracteres) y WER (tasa de error de palabras).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües ni modo de razonamiento (thinking).
- No dispone de capacidades de visión general, audio o generación de texto libre: es un lector OCR especializado.

## Casos de uso

- Digitalización de registros históricos manuscritos: el modelo transcribe líneas del corpus Pinkas, útil para proyectos de preservación documental que trabajen con este tipo de fuentes.
- Pipeline de OCR para archivos comunitarios: puede integrarse como etapa de reconocimiento de línea en un sistema mayor de segmentación de páginas y transcripción.
- Investigación en reconocimiento de escritura histórica: sirve como punto de partida (checkpoint de ajuste fino) para experimentos con el dataset Pinkas.
- Evaluación comparativa de lectores CRNN-CTC: sus métricas de desarrollo (CER 0.2662, WER 0.7274) permiten comparar variantes de arquitectura o de preprocesado.
- Prototipado de bajo coste: con ~5,3 millones de parámetros, puede ejecutarse en hardware modesto para pruebas de concepto de transcripción.
- Reproducción de experimentos: el autor publica semilla, log de entrenamiento y predicciones, lo que facilita replicar el run `crnn_p3ft_k3_s42`.
- Filtrado y control de calidad: las predicciones de desarrollo publicadas permiten analizar patrones de error antes de desplegar el modelo en un flujo mayor.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0.2662 | 3 paginas de desarrollo, 108 lineas, contraste estirado, decodificacion greedy |
| WER | 0.7274 | 3 paginas de desarrollo, 108 lineas, contraste estirado, decodificacion greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5.329.926 parámetros en safetensors, el peso del modelo es de decenas de megabytes, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM es suficiente; no se documentan requisitos específicos.
- Cabe en GPU consumer: sí, por el tamaño del modelo.
- Opciones de despliegue: no se documentan (no hay confirmación de soporte en vLLM, llama.cpp, Ollama ni TGI; al ser un CRNN-CTC, el despliegue habitual sería mediante el framework de entrenamiento del autor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El autor referencia únicamente su propio checkpoint base `cyttic/exp42-crnn-p3pre-pinkasglyph-k3p-llmgen-50k`, del que este modelo es un ajuste fino.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3ft-k3p | 5.329.926 | no disponible | CER 0.2662 / WER 0.7274 (dev) | cc-by-nc-sa-4.0 | Hugging Face |
| exp42-crnn-p3pre-pinkasglyph-k3p-llmgen-50k | no disponible | no disponible | no disponible | no disponible | Hugging Face (checkpoint base) |

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas; no es apta para productos comerciales.
- Métricas de desarrollo modestas: CER 0.2662 y WER 0.7274 indican una tasa de error elevada, insuficiente para transcripción automática de calidad en producción sin revisión humana.
- Evaluación limitada: solo 3 páginas y 108 líneas de desarrollo, con contraste estirado y decodificación greedy; no hay evaluación en otros dominios ni con otros preprocesados.
- Especialización estrecha: entrenado sobre líneas reales de Pinkas; no hay evidencia de generalización a otras escrituras, idiomas o layouts.
- Idiomas no declarados: los metadatos no especifican idiomas soportados.
- Riesgo de alucinación en el sentido de transcripciones incorrectas: la decodificación CTC puede producir caracteres espurios en líneas degradadas o con contraste deficiente.
- Sin datos de despliegue: no se documentan cuantizaciones, formatos alternativos ni soporte en servidores de inferencia estándar.
- Repositorio con 0 descargas y 0 likes: el modelo no cuenta con validación de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3ft-k3p
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-k3p-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): referencia citada en la model card; no se proporciona URL directa en la información disponible.
- Ficheros del repositorio: model.safetensors, results.json, dev_predictions.tsv, train log.
