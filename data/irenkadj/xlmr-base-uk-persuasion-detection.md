# irenkadj/xlmr-base-uk-persuasion-detection

## Resumen

`xlmr-base-uk-persuasion-detection` es un modelo de clasificación de texto binaria desarrollado por el usuario irenkadj como proyecto de curso ("Detecting Persuasion in Ukrainian Parliamentary Texts", NLP 2026). Se construye mediante fine-tuning de `xlm-roberta-base` para detectar la presencia de técnicas de persuasión en frases procedentes de textos parlamentarios ucranianos. El modelo devuelve una de dos etiquetas: `no_persuasion` o `persuasion`, seleccionando la clase con mayor probabilidad (argmax, sin umbral configurable).

Con 278 millones de parámetros y un tamaño de repositorio de 0,6 GB, es un modelo compacto orientado a una tarea muy específica de análisis político-discursivo en ucraniano. Su relevancia es limitada fuera de ese nicho: se entrenó sobre un conjunto privado de solo 1427 frases y reporta un F1 de 0,566 en validación cruzada de 5 pliegues, lo que indica un rendimiento moderado. No obstante, resulta útil como punto de partida reproducible para tareas de detección de persuasión en lenguas eslavas orientales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) |
| Parametros totales | 278.045.186 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (max_length de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ucraniano (uk) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `xlm-roberta-base`, un transformer encoder multilingüe preentrenado con enmascarado de tokens sobre 100 idiomas. Sobre esa base se realizó un fine-tuning de clasificación de secuencia con una cabeza binaria (`no_persuasion` / `persuasion`). La configuración de entrenamiento reportada es: learning rate 2e-5, batch size 16, 10 épocas, longitud máxima de 256 tokens y entrenamiento en fp16.

Los datos de entrenamiento consisten en 1427 frases parlamentarias ucranianas, con 345 frases reservadas para validación seleccionadas mediante partición por documento. Se realizó una validación cruzada de 5 pliegues también separada por documento, obteniendo F1 de 0,566 y macro F1 de 0,669. El conjunto de datos es privado y no se ha publicado. No se menciona el uso de RLHF, DPO ni técnicas de aumento de datos.

## Capacidades

- Clasificación binaria de texto: determina si una frase contiene o no técnicas de persuasión.
- Inferencia sobre frases en ucraniano con hasta 256 tokens.
- Salida mediante argmax sobre la distribución de probabilidad de dos clases.
- No soporta generación de texto, razonamiento multi-paso, tool calling ni function calling.
- No dispone de modo de pensamiento (thinking mode), visión ni audio.
- Capacidad multilingüe limitada al ucraniano según la model card, aunque la base XLM-RoBERTa es multilingüe.

## Casos de uso

- Análisis de discurso parlamentario: clasificar automáticamente intervenciones de diputados ucranianos para identificar fragmentos con carga persuasiva, útil en estudios de comunicación política y ciencia política computacional.
- Monitorización de medios y redes: filtrar grandes volúmenes de texto en ucraniano para señalar pasajes potencialmente persuasivos en cobertura informativa o publicaciones políticas.
- Investigación académica en NLP: servir como baseline reproducible para experimentos de detección de persuasión en lenguas eslavas orientales, dado que el autor documenta la configuración de entrenamiento.
- Etiquetado asistido en anotación manual: preclasificar frases antes de una revisión humana, reduciendo el tiempo de anotación en proyectos de corpus políticos.
- Detección de propaganda en contextos legislativos: complementar sistemas de verificación de discursos públicos identificando fragmentos que emplean recursos persuasivos.
- Análisis de debates y transcripciones: procesar actas parlamentarias en ucraniano para cuantificar la proporción de frases persuasivas por sesión, partido o ponente.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| F1 (5-fold CV, split por documento) | 0,566 |
| Macro F1 (5-fold CV, split por documento) | 0,669 |
| Datos de entrenamiento | 1427 frases |
| Datos de validación | 345 frases |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la información disponible. Los únicos datos de rendimiento son las métricas de validación cruzada reportadas por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en fp32 (278 M parámetros) y 0,55 GB en fp16; con cuantización a int8 podría reducirse a unos 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; funciona en tarjetas consumer como GTX 1650, RTX 3060 o superiores.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna y también en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: Hugging Face `transformers` (pipeline `text-classification`), ONNX Runtime, y exportación a otros formatos mediante `optimum`. No se menciona soporte de vLLM, llama.cpp ni Ollama (no son adecuados para un encoder de clasificación).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xlmr-base-uk-persuasion-detection | 278 M | 256 tokens | Clasificación binaria de persuasión (uk) | no disponible | Hugging Face |
| xlm-roberta-base | 278 M | 512 tokens | Modelo base multilingüe | MIT | Hugging Face |
| xlm-roberta-large | 560 M | 512 tokens | Modelo base multilingüe | MIT | Hugging Face |

No se dispone de información sobre otros modelos específicos de detección de persuasión en ucraniano en la búsqueda proporcionada. La comparación con `xlm-roberta-base` y `xlm-roberta-large` se ofrece únicamente como referencia de la familia base, no como alternativas directas a la tarea.

## Limitaciones y advertencias

- Rendimiento moderado: F1 de 0,566 y macro F1 de 0,669 en validación cruzada indican una capacidad discriminativa limitada, con riesgo notable de falsos positivos y negativos.
- Conjunto de entrenamiento muy pequeño (1427 frases) y privado, lo que dificulta la reproducibilidad y aumenta el riesgo de sobreajuste.
- Dominio restringido: entrenado exclusivamente con frases parlamentarias ucranianas; su generalización a otros registros (redes sociales, prensa, conversación) es incierta.
- Longitud máxima de 256 tokens: frases más largas se truncan, lo que puede perder información relevante.
- Licencia no disponible: no se especifican términos de uso comercial; debe contactarse con el autor antes de cualquier despliegue en producción.
- Sin umbral configurable: la decisión se toma por argmax, lo que impide ajustar el punto de operación según el coste de falsos positivos o negativos.
- Sesgos potenciales derivados del corpus parlamentario (posible sobrerrepresentación de ciertos partidos, ponentes o temas) no documentados por el autor.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de clasificaciones erróneas sin explicabilidad asociada.

## Enlaces

- Hugging Face: https://huggingface.co/irenkadj/xlmr-base-uk-persuasion-detection
- Modelo base: https://huggingface.co/xlm-roberta-base
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
