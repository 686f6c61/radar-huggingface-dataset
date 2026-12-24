# cyttic/exp42-crnn-p0ft-k3p

## Resumen

`exp42-crnn-p0ft-k3p` es un modelo de reconocimiento de texto en imagen (lector CTC) desarrollado por el usuario `cyttic` dentro de una serie experimental denominada exp42, orientada al reconocimiento de manuscritos hebreos históricos del corpus Pinkas. Se trata de una red neuronal convolucional recurrente (CRNN) con salida CTC, afinada sobre el checkpoint previo `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k` con semilla 42 y un conjunto de 83 líneas reales procedentes de 3 páginas adaptadas.

El modelo tiene 5.329.926 parámetros y se distribuye en formato safetensors bajo licencia CC-BY-NC-SA-4.0. Es un modelo muy especializado, de nicho académico: no es un modelo generativo de propósito general, sino un reconocedor de líneas de manuscrito que devuelve transcripciones mediante decodificación greedy sobre la salida CTC. Su relevancia radica en que documenta un experimento reproducible de ajuste fino con pocos datos etiquetados (83 líneas) sobre el dataset Pinkas, con métricas publicadas de CER y WER en el conjunto de desarrollo.

El resultado en desarrollo es CER 0.3257 y WER 0.8229 sobre 108 líneas de 3 páginas, lo que sitúa al modelo en un régimen de precisión limitada, propio de un experimento de ajuste con datos escasos y de un dominio de escritura manuscrita difícil.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN) con cabecera CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (dominio: manuscrito hebreo del corpus Pinkas) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica para reconocimiento óptico de texto a nivel de línea: un extractor convolucional procesa la imagen de la línea y una capa recurrente modela la secuencia antes de una proyección a logits por paso temporal, entrenada con pérdida CTC. El modelo parte de un ajuste fino del checkpoint `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k`, cuyo nombre sugiere una fase previa con datos humanos y sintéticos generados por LLM, aunque los detalles exactos de esa fase previa no están documentados en la model card.

El ajuste fino de este run (`crnn_p0ft_k3_s42`) emplea 83 líneas reales de Pinkas extraídas de 3 páginas adaptadas, con semilla 42. La decodificación usada en evaluación es greedy. No se documentan hiperparámetros de entrenamiento, número de épocas, aumentos de datos ni composición detallada del dataset más allá de la referencia al corpus Pinkas.

## Capacidades

- Reconocimiento de texto en imagen (OCR) a nivel de línea sobre manuscrito hebreo del corpus Pinkas.
- Transcripción mediante decodificación greedy de la salida CTC.
- Procesamiento de imágenes contrastadas (el conjunto de desarrollo se evaluó con contrast stretching).
- No es un modelo de lenguaje: no genera texto libre, no razona y no soporta tool calling ni agentes.
- No dispone de capacidades multilingües documentadas.
- No dispone de modo thinking, visión general ni audio.

## Casos de uso

- Digitalización de registros manuscritos históricos: el modelo puede procesar líneas segmentadas de páginas del corpus Pinkas para obtener transcripciones preliminares que después se revisan manualmente, dada la tasa de error actual.
- Etiquetado asistido para entrenamiento: las predicciones greedy pueden servir como propuestas iniciales en un flujo de anotación humana, reduciendo el coste de transcribir líneas nuevas.
- Investigación en HTR (handwritten text recognition): reproduce y compara el efecto de un ajuste fino con 83 líneas sobre un checkpoint previo, sirviendo de línea base experimental.
- Evaluación de preprocesado de imagen: al haberse entrenado y evaluado con imágenes contrastadas, permite estudiar la sensibilidad del lector CTC a transformaciones de contraste en documentos históricos.
- Benchmark académico de bajo número de parámetros: con 5,3 millones de parámetros, es adecuado como referencia de modelos ligeros en pipelines de OCR con recursos limitados.
- Integración en prototipos de archivo digital: un pipeline de segmentación de líneas más este lector permite montar una demo de transcripción de documentos, siempre con revisión humana.

## Benchmarks y rendimiento

| Conjunto | Líneas | CER | WER | Decodificación |
|---|---|---|---|---|
| Dev (3 páginas, 108 líneas, contrast-stretched) | 108 | 0.3257 | 0.8229 | Greedy |

No se han publicado resultados de benchmarks adicionales (por ejemplo MMLU, HumanEval o GSM8K) en la información disponible, dado que el modelo no es de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en precisión float32 (5,3 millones de parámetros), dado el tamaño del checkpoint.
- GPU recomendadas: no se requieren GPU de datacenter; cualquier GPU consumer, incluida una RTX 3060 o inferior, es suficiente. También puede ejecutarse en CPU.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: carga directa con PyTorch o `safetensors`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp42-crnn-p0ft-k3p` | 5.329.926 | no aplica | OCR de líneas manuscritas (Pinkas) | CC-BY-NC-SA-4.0 | Hugging Face |
| `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k` | no disponible | no aplica | OCR de líneas manuscritas (checkpoint previo) | no disponible | Hugging Face |
| Otros modelos HTR comparables | no disponible | no aplica | OCR de manuscritos | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no se puede realizar una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Precisión limitada: CER 0.3257 y WER 0.8229 en desarrollo, con decodificación greedy; no es apto para transcripción automática sin revisión humana.
- Entrenado con solo 83 líneas reales de 3 páginas adaptadas, lo que implica un riesgo alto de sobreajuste y baja generalización a otras páginas, manos o estilos.
- Dependencia del preprocesado: la evaluación se realizó con contrast stretching; el rendimiento puede degradarse con imágenes sin ese tratamiento.
- Sesgos de dominio: el modelo está especializado en el corpus Pinkas y probablemente no funcione fuera de ese tipo de documento.
- Riesgo de alucinación de caracteres: como todo lector CTC greedy, puede producir secuencias plausibles pero incorrectas en zonas ambiguas o degradadas.
- Restricción de licencia: CC-BY-NC-SA-4.0 impide el uso comercial y exige compartir bajo la misma licencia y atribución.
- No hay información sobre idiomas, cuantizaciones ni soporte de despliegue en servidores de inferencia estándar.
- El repositorio figura con 0 descargas y 0 likes, y sin pipeline declarado: es un artefacto experimental sin validación de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0ft-k3p
- Checkpoint previo: https://huggingface.co/cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); DOI no disponible en la información proporcionada.
- No se proporcionan enlaces adicionales a papers, blogs, repositorios o demos.
