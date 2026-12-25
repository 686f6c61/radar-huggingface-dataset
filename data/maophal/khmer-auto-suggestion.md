# maophal/khmer-auto-suggestion

## Resumen
Khmer Auto-Suggestion es un modelo de autocompletado de texto en jemer (khmer, código de idioma `km`) desarrollado por el usuario maophal. No es una red neuronal profunda al uso: se trata de un modelo de lenguaje de n-gramas de orden tres (trigramas) con suavizado de Kneser-Ney (parámetro de descuento D = 0,75) sobre un vocabulario de 187.425 palabras, exportado como TorchScript para su uso en PyTorch. El modelo resuelve dos tareas concretas de escritura predictiva: sugerir la siguiente palabra cuando el texto termina en espacio, y completar una palabra parcialmente tecleada cuando no lo hace.

Su relevancia es práctica más que arquitectónica: los modelos de n-gramas entrenados específicamente para jemer permiten construir sistemas de autocompletado con muy baja latencia y sin necesidad de GPU, algo útil en aplicaciones de entrada de texto en dispositivos modestos. El repositorio ocupa aproximadamente 0,2 GB y las métricas publicadas por el autor son perplejidad 77,8, Next-word Success@5 del 45,1 % y una tasa de ahorro de pulsaciones del 66,2 % en el conjunto de prueba.

El modelo es muy reciente (publicado el 25 de diciembre de 2026), no cuenta con descargas ni valoraciones en Hugging Face y la licencia no está declarada en la información disponible.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje estadístico de n-gramas (trigramas) con suavizado de Kneser-Ney (D = 0,75), exportado como TorchScript |
| Parámetros totales | No disponible (no es un modelo de parámetros ponderados; depende del recuento de n-gramas del vocabulario de 187.425 palabras) |
| Parámetros activos | No aplica |
| Longitud de contexto | No disponible (el orden del modelo es de 3, es decir, condición sobre las dos palabras previas) |
| Tipos de cuantización | No aplica (los modelos de n-gramas se almacenan como tablas de recuentos; no hay cuantización de pesos) |
| Idiomas soportados | Jemer (`km`) |
| Licencia | No disponible |
| Formato de pesos | TorchScript (`model.pt`), cargado con PyTorch |
| Librería | PyTorch (versión recomendada: >=2.9, <2.16) |
| Tamaño del repositorio | 0,2 GB |
| Vocabulario | 187.425 palabras, separadas por espacios |

## Arquitectura y entrenamiento
El modelo es un trigrama de palabras con suavizado de Kneser-Ney, una técnica clásica que redistribuye la probabilidad hacia n-gramas no vistos mediante descuento absoluto (D = 0,75) y una estimación de continuación a partir de los n-gramas de orden inferior. La inferencia se realiza a través de un módulo TorchScript incluido en el repositorio (`inference.py`, con las funciones `load_model` y `suggest`), lo que permite cargar el modelo desde Python sin salir del ecosistema PyTorch.

Los datos de entrenamiento proceden de noticias en jemer, Wikipedia y texto web, con origen principal en los repositorios `segmentation-crf-khmer` y `khmer-text-data` del usuario phylypo en GitHub. No se documenta el número de tokens ni la composición exacta del corpus, ni si se aplicaron etapas de ajuste como RLHF o DPO (no aplicables en un modelo estadístico de este tipo). Una advertencia relevante del propio autor es que el modelo subido incorpora el conjunto de validación en el entrenamiento, mientras que las métricas publicadas se midieron con un modelo entrenado únicamente con el conjunto de entrenamiento; además, algunos artículos de noticias aparecen tanto en entrenamiento como en prueba, por lo que las puntuaciones pueden estar sobreestimadas.

## Capacidades
- Predicción de la siguiente palabra en jemer cuando la cadena de entrada termina en un espacio.
- Autocompletado de palabras parcialmente tecleadas cuando la cadena termina a mitad de una palabra.
- Generación de sugerencias con probabilidades derivadas de trigramas con retroceso a bigramas y unigramas mediante Kneser-Ney.
- Inferencia en CPU o GPU sin requisitos de memoria elevados, dado el tamaño del repositorio (0,2 GB) y la naturaleza tabular del modelo.
- Despliegue autocontenido mediante TorchScript, sin necesidad de tokenizador BPE ni de vocabulario externo.
- No soporta tool calling, razonamiento multi-paso, agentes, visión, audio ni generación de código.
- No es un modelo generativo de texto libre: solo produce sugerencias de la siguiente palabra o de continuación de palabra parcial.

## Casos de uso
- Teclados y métodos de entrada en jemer: integrado en un teclado móvil o de escritorio, el modelo sugiere la siguiente palabra o completa la palabra en curso y ahorra hasta un 66,2 % de pulsaciones según la métrica publicada, lo que se traduce directamente en menos esfuerzo de escritura.
- Autocompletado en formularios web en jemer: los campos de búsqueda, direcciones o nombres de organismos pueden ofrecer sugerencias instantáneas con latencia muy baja al ejecutarse en CPU y cargar un artefacto de 0,2 GB.
- Sistemas de corrección y asistencia de escritura en aplicaciones de mensajería: al tratarse de un trigrama, el modelo puede señalar continuación poco probable o priorizar alternativas frecuentes en el contexto de las dos palabras anteriores.
- Preprocesado y normalización de corpus en jemer: los lingüistas y equipos de NLP pueden usar el modelo para validar segmentaciones de palabras al separar cadenas por espacios, comprobando qué combinaciones son frecuentes.
- Aplicaciones sin GPU y de bajo coste: los modelos de n-gramas no requieren aceleración por hardware, por lo que encajan en despliegues en dispositivos con recursos limitados o en entornos de servidor sin GPU.
- Generación de conjuntos de datos sintéticos de texto jemer: muestreando secuencias según las probabilidades del trigrama se pueden generar frases sintéticas para aumentar corpus de entrenamiento o evaluar otros modelos.
- Investigación comparativa en modelado de lenguaje de bajo recurso: sirve como línea base estadística frente a transformers entrenados desde cero para jemer, especialmente por su bajo coste de entrenamiento y despliegue.

## Benchmarks y rendimiento
| Medida (conjunto de prueba) | Resultado |
|---|---|
| Perplejidad | 77,8 |
| Next-word Success@5 | 45,1 % |
| Tasa de ahorro de pulsaciones | 66,2 % |

El autor indica que las métricas se midieron con un modelo entrenado solo con el conjunto de entrenamiento, mientras que el modelo subido al repositorio también incluye el conjunto de validación. Asimismo, advierte de que algunos artículos de noticias aparecen en entrenamiento y prueba simultáneamente, por lo que las puntuaciones pueden estar infladas. No se han publicado resultados de benchmarks comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa 0,2 GB y la inferencia es sobre tablas de n-gramas, por lo que cabe holgadamente en memoria RAM estándar (menos de 1 GB en la práctica).
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente.
- Compatibilidad con GPU de consumo: sí, aunque usar una GPU no aporta ventajas apreciables dado el tipo de modelo.
- Opciones de despliegue: carga directa en Python con `huggingface_hub.snapshot_download` y la librería PyTorch (`torch>=2.9,<2.16`, ya que PyTorch 2.16 eliminó TorchScript). No hay despliegue documentado en vLLM, llama.cpp, Ollama ni TGI, dado que no son backends adecuados para un modelo de n-gramas TorchScript.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por la naturaleza tabular del modelo y su tamaño, se espera latencia de milisegundos en CPU.

## Comparativa con modelos similares
| Modelo | Tipo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|---|
| Khmer Auto-Suggestion (maophal) | Trigrama Kneser-Ney + TorchScript | No aplica (vocabulario 187.425 palabras) | Orden 3 | Jemer | No disponible | 0,2 GB; métricas: perplejidad 77,8, Success@5 45,1 %, ahorro de pulsaciones 66,2 % |
| Modelos de n-gramas tipo KenLM | Modelos estadísticos de n-gramas | No aplica | Según orden | Multilingüe | Varía | Requieren entrenamiento propio; no disponibles específicamente para jemer en la información consultada |
| Transformers multilingües para jemer (p. ej. modelos basados en mBERT/XLM-R) | Transformer | Cientos de millones | 512 o más | Multilingüe | Varía según modelo | No se dispone de comparativa directa publicada con este modelo |

No se dispone de datos de comparación directa con alternativas específicas para jemer en la información proporcionada.

## Limitaciones y advertencias
- Las palabras fuera del vocabulario de 187.425 términos nunca se sugieren: cualquier término nuevo, nombre propio o extranjerismo no presente en el corpus será ignorado por el autocompletado.
- Las métricas publicadas pueden estar sobreestimadas porque algunos artículos de noticias figuran tanto en entrenamiento como en prueba, y porque el modelo subido incorpora el conjunto de validación en el entrenamiento.
- El modelo asume separación de palabras por espacios; el jemer estándar no usa espacios entre palabras, por lo que es necesario segmentar previamente el texto.
- No es un modelo de propósito general: no genera texto libre, no razona, no soporta tool calling ni diálogo.
- La licencia no está declarada en la información disponible, lo que impide confirmar si el uso comercial está permitido; conviene contactar con el autor antes de integrarlo en productos.
- Compatibilidad de PyTorch: TorchScript se eliminó en PyTorch 2.16, por lo que el modelo solo funcionará con versiones anteriores (>=2.9, <2.16).
- Al ser un modelo estadístico de trigramas, no captura dependencias de largo alcance ni coherencia discursiva, y su calidad depende íntegramente de la cobertura del corpus de entrenamiento.
- No se dispone de documentación sobre sesgos ni evaluación de comportamiento en dominios distintos de noticias, Wikipedia y texto web.

## Enlaces
- [Modelo en Hugging Face: maophal/khmer-auto-suggestion](https://huggingface.co/maophal/khmer-auto-suggestion)
- [Repositorio segmentation-crf-khmer](https://github.com/phylypo/segmentation-crf-khmer)
- [Repositorio khmer-text-data](https://github.com/phylypo/khmer-text-data)
