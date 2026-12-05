# cyttic/exp42-ctc-real-aug-k3p-seed43

## Resumen

exp42-ctc-real-aug-k3p-seed43 es un modelo de reconocimiento óptico de escritura manuscrita (handwritten text recognition, HTR) basado en un Vision Transformer con cabecera CTC, entrenado por el autor cyttic para leer líneas de manuscritos del corpus Pinkas. El modelo se ha afinado desde cero (no desde un checkpoint previo) con la semilla 43 sobre 83 líneas reales del corpus Pinkas, correspondientes a 3 páginas del conjunto de adaptación, y con aumento de datos activado durante el entrenamiento.

El modelo resuelve el problema de transcripción de texto manuscrito histórico: recibe una imagen de línea de texto y emite una secuencia de caracteres mediante decodificación CTC voraz. Con 87,3 millones de parámetros y un peso de repositorio de 0,3 GB, es un modelo compacto orientado a experimentación académica más que a producción general.

Su relevancia es acotada: se trata de un artefacto de un piloto de investigación (exp42) con un conjunto de entrenamiento muy reducido (83 líneas), lo que se refleja en métricas de error altas (CER 0,3863 y WER 0,9410 sobre 108 líneas de desarrollo). Es útil como referencia reproducible de un pipeline HTR con aumento de datos sobre el corpus Pinkas, no como modelo listo para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabecera de decodificacion CTC |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision sobre imagen de linea; no aplica ventana de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (el corpus Pinkas es manuscrito historico; la model card no declara idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un Vision Transformer que procesa la imagen de una línea de texto manuscrito y produce logits por posición que se decodifican con CTC (Connectionist Temporal Classification) en modo voraz (greedy). El modelo se ha entrenado "from scratch" (sin inicialización desde un checkpoint preentrenado), con la semilla 43, sobre 83 líneas reales del corpus Pinkas extraídas de 3 páginas del conjunto de adaptación. El entrenamiento incorpora aumento de datos en tiempo de ejecución mediante el script `exp42_pinkas/pinkas_augment.py`.

No se dispone de información sobre el número total de tokens o pasos de entrenamiento, la composición exacta del dataset más allá de las 83 líneas citadas, ni sobre si se aplicaron etapas de RLHF o DPO (no procede en un modelo HTR). La innovación técnica destacable es el propio pipeline experimental: ajuste desde cero con aumento de datos sobre un corpus histórico pequeño, evaluado con decodificación CTC voraz sobre 3 páginas de desarrollo con estiramiento de contraste (contrast-stretched).

## Capacidades

- Reconocimiento de texto manuscrito (HTR) a nivel de línea sobre imágenes de manuscritos históricos del corpus Pinkas.
- Decodificación CTC voraz de secuencias de caracteres a partir de la imagen de entrada.
- Robustez parcial a variaciones de escritura gracias al aumento de datos aplicado en entrenamiento.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- Capacidades multilingües: no disponibles; el modelo está ajustado a un corpus concreto y no declara cobertura de idiomas.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá de la lectura de líneas manuscritas.

## Casos de uso

- Transcripción asistida de manuscritos históricos: el modelo puede generar transcripciones preliminares de líneas de documentos del estilo Pinkas para que un paleógrafo las corrija, reduciendo el esfuerzo manual inicial pese al CER elevado.
- Investigación reproducible en HTR: sirve como punto de partida documentado (semilla, script de aumento, predicciones de desarrollo) para comparar variantes de aumento de datos o de arquitectura en corpus históricos pequeños.
- Generación de datos de entrenamiento sintéticos-etiquetados: sus predicciones sobre líneas no vistas pueden usarse como preetiquetado para acelerar el etiquetado humano en proyectos de digitalización.
- Evaluación de pipelines de preprocesado: al incluir predicciones de desarrollo sobre páginas con estiramiento de contraste, permite medir el impacto de técnicas de preprocesado de imagen en la tasa de error.
- Docencia y prototipado de HTR: su tamaño compacto (87,3 M de parámetros, 0,3 GB) permite ejecutarlo en entornos con recursos limitados para demostrar el funcionamiento de un lector CTC.
- Búsqueda y indexación de archivos históricos: las transcripciones, aun con errores, pueden alimentar índices de texto aproximados sobre colecciones digitalizadas para facilitar la localización de documentos.

## Benchmarks y rendimiento

| Metrica | Conjunto | Resultado |
|---|---|---|
| CER (Character Error Rate) | Dev: 3 páginas, 108 líneas, contrast-stretched, greedy | 0,3863 |
| WER (Word Error Rate) | Dev: 3 páginas, 108 líneas, contrast-stretched, greedy | 0,9410 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo HTR.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (87,3 M de parámetros en fp32 ocupan aproximadamente 0,35 GB); en fp16 o bf16, alrededor de 0,2 GB, más el espacio para activaciones de imagen.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4090 o incluso una GPU integrada con suficiente memoria pueden ejecutar el modelo.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU consumer actuales y en CPU para volúmenes moderados.
- Opciones de despliegue: al no haber variantes GGUF ni integración declarada con vLLM, TGI o Ollama, el despliegue natural es mediante PyTorch/Hugging Face Transformers cargando el `model.safetensors`, o exportando a ONNX para inferencia en CPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos de modelos equivalentes en la información proporcionada. Como referencia cualitativa, los sistemas HTR basados en Transformers preentrenados sobre corpus históricos amplios suelen alcanzar CER muy inferiores en tareas comparables, pero no se han facilitado cifras ni nombres concretos para esta ficha.

| Modelo | Parametros | Contexto | CER (dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-ctc-real-aug-k3p-seed43 | 87,3 M | no aplica | 0,3863 | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Métricas de error elevadas: CER 0,3863 y WER 0,9410 sobre el conjunto de desarrollo indican que más de un tercio de los caracteres se transcriben incorrectamente; no es apto para transcripción automática sin revisión humana.
- Entrenamiento muy limitado: solo 83 líneas reales de 3 páginas, lo que provoca un ajuste estrecho al dominio y una generalización muy limitada a otros manuscritos, estilos o corpus.
- Riesgo de alucinación: como todo modelo generativo con CTC, puede producir secuencias de caracteres plausibles pero incorrectas, especialmente en zonas de la imagen con ruido o escritura ambigua.
- Sesgos conocidos: no documentados en la model card; el corpus Pinkas condiciona el vocabulario y los estilos de escritura que el modelo reconoce.
- Limitaciones de idioma y contexto: no se declaran idiomas soportados ni una ventana de contexto textual; el modelo opera sobre imágenes de línea, no sobre documentos completos.
- Restricciones de licencia: la licencia del modelo es MIT, pero el corpus de entrenamiento (Pinkas Dataset, Zenodo 2019) está bajo CC-BY-4.0, por lo que conviene verificar las obligaciones de atribución al redistribuir derivados.
- Caveat para producción: es un artefacto experimental de un piloto de investigación (exp42), sin pipeline declarado, sin variantes cuantizadas y con cero descargas; no debe considerarse un componente estable para sistemas en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-real-aug-k3p-seed43
- Corpus Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): referencia citada en la model card; no se proporciona URL directa en la información disponible.
