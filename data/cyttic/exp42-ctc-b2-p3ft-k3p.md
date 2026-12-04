# cyttic/exp42-ctc-b2-p3ft-k3p

## Resumen

exp42-ctc-b2-p3ft-k3p es un modelo de reconocimiento óptico de caracteres (OCR) especializado en escritura manuscrita histórica hebrea, concretamente en las anotaciones del *Pinkas* (registros comunitarios judíos de la Edad Moderna). Lo desarrolla el usuario cyttic dentro de una serie experimental denominada exp42, y se distribuye con licencia MIT. El modelo parte de un checkpoint previo de la misma familia (`cyttic/exp42-ctc-p3-pinkasglyph-k3p-llmgen-50k`) y se ha afinado sobre 83 líneas reales del corpus Pinkas.

Técnicamente es un lector CTC basado en un transformer de visión (ViT) con 87,3 millones de parámetros, diseñado para transcribir líneas de texto manuscrito a secuencia de caracteres sin necesidad de un decodificador autorregresivo. Su relevancia es acotada pero clara: cubre un nicho poco atendido, el de la transcripción de manuscritos hebreos históricos, y lo hace con un modelo ligero (repo de 0,3 GB) que puede ejecutarse en hardware modesto.

El rendimiento publicado en la model card es modesto: CER de 0,3571 y WER de 0,8800 sobre 3 páginas de desarrollo (108 líneas) con decodificación greedy. Se trata, por tanto, de un artefacto de investigación y experimentación más que de un sistema listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de visión (ViT) con cabecera CTC para reconocimiento de texto en línea |
| Parámetros totales | 87.279.756 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors, presumiblemente fp32/fp16) |
| Idiomas soportados | no disponible (por el corpus, hebreo histórico manuscrito) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema de reconocimiento de texto basado en un codificador ViT seguido de una capa de clasificación por conexión temporal (CTC), lo que permite alinear secuencias de imagen con secuencias de caracteres sin decodificador autorregresivo. Según la model card, se trata de un "vit CTC reader" afinado a partir del checkpoint `exp42-ctc-p3-pinkasglyph-k3p-llmgen-50k`, con semilla 42 y sobre 83 líneas reales del corpus Pinkas correspondientes a 3 páginas adaptadas.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset más allá de las líneas Pinkas, ni si hubo etapas de RLHF o DPO (poco probables en un modelo CTC de OCR). El corpus de origen es el *Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, CC-BY-4.0). La model card menciona que las páginas de desarrollo se procesaron con estiramiento de contraste y decodificación greedy.

## Capacidades

- Reconocimiento de texto manuscrito en líneas de documentos históricos hebreos (Pinkas).
- Transcripción a nivel de carácter mediante decodificación CTC greedy.
- Procesamiento de imágenes de línea con preprocesado de contraste.
- No se documenta soporte de tool calling ni function calling.
- No se documenta capacidad de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del dominio del corpus.
- No se documentan modos especiales (thinking, visión general, audio).

## Casos de uso

- Digitalización de archivos comunitarios judíos: el modelo puede transcribir líneas de manuscritos Pinkas para alimentar bases de datos de investigación genealógica e histórica, aprovechando su entrenamiento específico en ese tipo de escritura.
- Investigación en HTR (handwritten text recognition) histórica: sirve como punto de partida para experimentos de fine-tuning sobre otros corpus manuscritos hebreos, dado su tamaño reducido y licencia permisiva.
- Prototipado académico de pipelines OCR: al ser un ViT-CTC de 87 M de parámetros, permite iterar rápidamente en laboratorios con GPU de gama media.
- Generación de transcripciones auxiliares para revisión humana: con un CER de 0,3571, puede usarse como primera pasada que un paleógrafo corrige, reduciendo el esfuerzo de tecleado manual.
- Evaluación comparativa de arquitecturas CTC frente a modelos seq2seq en escritura histórica: su naturaleza ligera lo hace útil como baseline en estudios de HTR.
- Docencia y demostraciones de OCR histórico: el repo de 0,3 GB y la licencia MIT facilitan su uso en cursos y talleres sin restricciones de redistribución.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son métricas de desarrollo sobre 3 páginas (108 líneas) del corpus Pinkas:

| Conjunto | Métrica | Valor |
|---|---|---|
| Dev (3 páginas, 108 líneas, greedy) | CER | 0,3571 |
| Dev (3 páginas, 108 líneas, greedy) | WER | 0,8800 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 87 M de parámetros; en la práctica, unos 0,35 GB solo de pesos, más memoria para activaciones de imagen.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; una RTX 3060, RTX 4090 o T4 son más que suficientes.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para volúmenes pequeños.
- Opciones de despliegue: al ser un ViT-CTC, requiere un wrapper de inferencia específico (PyTorch + transformers o código propio); no se documenta soporte directo en vLLM, llama.cpp u Ollama, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa, los sistemas HTR comerciales o de investigación para hebreo histórico (por ejemplo, los basados en TrOCR o en modelos específicos del Pinkas Dataset) suelen ser de mayor tamaño y no siempre de licencia abierta, pero no se aportan cifras verificables en esta ficha.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| exp42-ctc-b2-p3ft-k3p | 87,3 M | no disponible | MIT | Hugging Face |
| Alternativas HTR hebreo | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento limitado: CER de 0,3571 y WER de 0,8800 implican que aproximadamente un tercio de los caracteres y casi nueve de cada diez palabras se transcriben incorrectamente; no es apto para producción sin revisión humana.
- Entrenamiento sobre un conjunto muy pequeño (83 líneas reales), lo que favorece el sobreajuste y limita la generalización a otras manos, épocas o estilos.
- Sesgos conocidos: no documentados, pero el corpus Pinkas refleja una tradición escrituraria concreta y el modelo probablemente fallará en otros alfabetos o registros.
- Riesgo de alucinación en OCR: el decodificador CTC puede producir secuencias plausibles pero incorrectas en zonas degradadas de la imagen.
- Limitaciones de contexto e idioma: no se documenta ventana de contexto ni cobertura multilingüe; el dominio es el hebreo manuscrito histórico.
- Licencia MIT: permite uso comercial y redistribución, pero el corpus de origen (Pinkas Dataset) está bajo CC-BY-4.0, por lo que conviene citar la fuente de los datos.
- Caveat para producción: requiere preprocesado de imagen (estiramiento de contraste) y un pipeline propio; no hay integración estándar con servidores de inferencia de modelos de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b2-p3ft-k3p
- Checkpoint base: https://huggingface.co/cyttic/exp42-ctc-p3-pinkasglyph-k3p-llmgen-50k
- Pinkas Dataset (Zenodo, 2019): referencia citada en la model card; URL exacta no disponible en la información proporcionada.
