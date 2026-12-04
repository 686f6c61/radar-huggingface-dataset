# cyttic/exp42-crnn-p3ft-k3p-seed44

## Resumen

exp42-crnn-p3ft-k3p-seed44 es un modelo de reconocimiento óptico de escritura manuscrita (HTR, por sus siglas en inglés) desarrollado por el autor cyttic dentro de la serie experimental "exp42" y del piloto "Pinkas". Se trata de una red neuronal convolucional recurrente (CRNN) con función de pérdida CTC, especializada en la lectura de líneas de texto manuscrito del corpus Pinkas, un conjunto de documentos históricos hebreos. El modelo parte de un ajuste fino sobre el checkpoint previo `cyttic/exp42-crnn-p3pre-pinkasglyph-k3p-llmgen-50k` y se entrena con la semilla 44 sobre 83 líneas reales del corpus.

Con 5.329.926 parámetros totales, es un modelo muy compacto orientado a una tarea concreta: la transcripción automática de líneas manuscritas. No es un modelo de lenguaje generativo ni un modelo multimodal general, sino un sistema de reconocimiento de texto en imagen. Su relevancia radica en el interés de la digitalización de patrimonio documental y en la reproducibilidad de experimentos de HTR sobre corpus históricos de acceso abierto.

La model card reporta un rendimiento en el conjunto de desarrollo de 3 páginas (108 líneas) con CER de 0,2612 y WER de 0,7274 en decodificación greedy sobre imágenes con contraste estirado. El repositorio incluye los pesos en formato safetensors, así como `results.json`, `dev_predictions.tsv` y el log de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de líneas, no de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (orientado a escritura manuscrita hebrea del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN con pérdida CTC, un esquema clásico en reconocimiento de texto en imagen: una pila de capas convolucionales extrae características visuales de la imagen de la línea, una capa recurrente modela la secuencia temporal de características y una cabeza de clasificación con CTC produce la transcripción sin necesidad de alineación explícita carácter a carácter. El checkpoint es un ajuste fino del modelo `cyttic/exp42-crnn-p3pre-pinkasglyph-k3p-llmgen-50k`, entrenado con la semilla 44 sobre 83 líneas reales del corpus Pinkas correspondientes a 3 páginas de adaptación.

Los datos de entrenamiento provienen del Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, licencia CC-BY-4.0). No se especifica en la información disponible el número total de tokens ni la composición completa del dataset más allá de las líneas indicadas. No se menciona el uso de RLHF ni DPO, algo esperable en un modelo de reconocimiento y no de generación. La evaluación se realiza en decodificación greedy sobre imágenes con contraste estirado en 3 páginas de desarrollo (108 líneas).

## Capacidades

- Reconocimiento de líneas de texto manuscrito: transcribe imágenes de líneas manuscritas a secuencia de caracteres mediante decodificación CTC.
- Especialización en escritura hebrea histórica: entrenado sobre el corpus Pinkas, orientado a documentos manuscritos de ese dominio.
- Decodificación greedy: el pipeline de evaluación reportado usa decodificación greedy sobre imágenes preprocesadas con contraste estirado.
- Salida a nivel de línea: procesa una imagen de línea y devuelve la transcripción correspondiente.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües generales declaradas.
- No dispone de modo de razonamiento, visión general, audio ni otras capacidades especiales más allá del HTR.

## Casos de uso

- Digitalización de archivos históricos hebreos: el modelo puede transcribir líneas manuscritas del corpus Pinkas y de documentos similares, reduciendo el trabajo manual de transcripción en proyectos de patrimonio documental.
- Investigación en HTR: sirve como punto de partida reproducible (semilla fija, pesos publicados, log de entrenamiento) para experimentos de comparación de arquitecturas CRNN y ajustes finos sobre corpus históricos.
- Generación de transcripciones preliminares para revisión humana: dado su CER de 0,2612 en desarrollo, es adecuado como primera pasada que un revisor humano corrige, no como transcripción final automática.
- Anotación asistida de corpus: las predicciones sobre líneas nuevas pueden usarse para preanotar y acelerar el etiquetado de más páginas del mismo dominio.
- Ajuste fino sobre colecciones específicas: al ser un modelo pequeño (5,3 M de parámetros) con licencia MIT, puede ajustarse con pocos recursos sobre otras colecciones de manuscritos con características visuales similares.
- Evaluación de pipelines de preprocesado: el modelo permite medir el impacto de técnicas como el estiramiento de contraste en la calidad de transcripción, comparando CER y WER entre configuraciones.
- Despliegue en entornos con recursos limitados: su tamaño reducido permite ejecutarlo en CPU o en GPU de gama baja para procesamiento por lotes de imágenes de líneas.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los del conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (dev) | 0,2612 |
| WER (dev) | 0,7274 |
| Lineas de entrenamiento | 83 lineas reales de 3 paginas de adaptacion |
| Semilla | 44 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 M de parámetros, el modelo ocupa del orden de decenas de MB en precisión completa, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada puede ejecutar la inferencia.
- Cabe en GPU consumer: sí, en todas las gamas actuales, y también en CPU para procesamiento por lotes.
- Opciones de despliegue: al ser un CRNN con pesos safetensors y no un transformer de lenguaje, no es directamente compatible con vLLM, TGI ni Ollama; el despliegue requiere cargar los pesos con PyTorch y ejecutar el pipeline de inferencia del autor.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se puede indicar que el checkpoint previo `cyttic/exp42-crnn-p3pre-pinkasglyph-k3p-llmgen-50k` es el punto de partida del ajuste fino, pero no se dispone de sus métricas para establecer una comparación cuantitativa.

| Modelo | Parametros | Contexto | CER dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3ft-k3p-seed44 | 5.329.926 | no aplica | 0,2612 | MIT | Hugging Face |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento limitado: un CER de 0,2612 y un WER de 0,7274 en desarrollo indican que aproximadamente una de cada cuatro referencias de carácter es errónea; no es apto para transcripción automática sin revisión humana.
- Dominio muy restringido: entrenado sobre 83 líneas de 3 páginas del corpus Pinkas; la generalización a otros manuscritos, autores o estilos es incierta y probablemente pobre.
- Dependencia del preprocesado: las métricas reportadas corresponden a imágenes con contraste estirado; sin ese preprocesado el rendimiento puede degradarse.
- Sesgos: no se documentan análisis de sesgo; al tratarse de un corpus histórico concreto, el modelo refleja las características de esa colección.
- Riesgo de alucinación: en HTR el equivalente es la producción de caracteres o palabras plausibles pero incorrectos, especialmente en zonas degradadas de la imagen.
- Idiomas: no se declaran idiomas soportados; el modelo está orientado a escritura hebrea manuscrita del corpus Pinkas y no debe asumirse capacidad multilingüe.
- Licencia: MIT para los pesos del modelo; el corpus de entrenamiento (Pinkas Dataset) es CC-BY-4.0, por lo que conviene citar la fuente de datos en usos derivados.
- Repositorio sin descargas ni likes y con pipeline no declarado: la integración con herramientas estándar de Hugging Face no está garantizada y puede requerir código propio.
- Fecha de creación futura en los metadatos (2026-12-02): conviene verificar la integridad y procedencia del repositorio antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3ft-k3p-seed44
- Checkpoint base del ajuste fino: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-k3p-llmgen-50k
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): https://zenodo.org/records/3235750 (referencia citada en la model card; verificar la URL exacta en Zenodo)
