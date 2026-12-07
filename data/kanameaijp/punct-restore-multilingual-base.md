# kanameaijp/punct-restore-multilingual-base

## Resumen

punct-restore-multilingual-base es un modelo de clasificación de tokens especializado en la restauración de puntuación y de mayúsculas iniciales en texto que carece de ambas, típicamente la salida en bruto de sistemas de reconocimiento automático del habla (ASR). Lo desarrolla kanameaijp (kanameai) como fine-tuning de jhu-clsp/mmBERT-base, un encoder multilingüe de tipo ModernBERT, y cubre once idiomas: japonés, chino, coreano, inglés, alemán, francés, español, italiano, portugués, neerlandés y ruso.

El modelo resuelve un problema muy concreto de los pipelines de voz: los transcriptores ASR entregan secuencias sin puntuar y en minúsculas, lo que dificulta la lectura, la segmentación en frases y el procesamiento posterior (traducción, resumen, análisis). En lugar de recurrir a un modelo generativo grande, esta propuesta usa un clasificador de tokens de 308 millones de parámetros que etiqueta cada token con la puntuación que le sigue y la capitalización que le corresponde, lo que permite ejecución en CPU y un coste de inferencia muy bajo.

Su relevancia actual radica en la combinación de cobertura multilingüe real (incluye familias de escritura CJK, habitualmente ausentes en los modelos de puntuación occidentales), licencia MIT limpia y un rendimiento declarado competitivo frente a alternativas de mayor tamaño. El autor advierte, no obstante, que la evaluación se ha hecho sobre corpus de Wikipedia, Aozora Bunko y Tatoeba, y que aún no se ha medido sobre transcripciones ASR reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo ModernBERT (base: jhu-clsp/mmBERT-base), cabeza de clasificación de tokens |
| Parametros totales | 307.539.468 (308M; 1173 MiB en precisión original) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base mmBERT admite ventanas de 8192 tokens; el valor efectivo de este fine-tuning no se declara) |
| Tipos de cuantizacion | no disponible (pesos safetensors; cuantización vía herramientas externas como llama.cpp u ONNX no documentada) |
| Idiomas soportados | ja, zh, ko, en, de, fr, es, it, pt, nl, ru (11 idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 1,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-base, un encoder multilingüe de la familia ModernBERT con atención de ventana deslizante y RoPE, y se fine-tunea como clasificador de tokens (`AutoModelForTokenClassification`). La tarea consiste en predecir, para cada token de entrada, una etiqueta que combina el signo de puntuación que debe insertarse tras él y si el token siguiente debe ir en mayúscula inicial (truecasing). Esto incluye signos específicos de CJK como `、。？！` y `，。？！` además de la puntuación latina.

El autor declara que el entrenamiento empleó únicamente Aozora Bunko (dominio público, vía `globis-university/aozorabunko-clean`) y Tatoeba (CC BY 2.0 FR), sin usar Wikipedia ni salidas de modelos cerrados en el entrenamiento. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de ajuste adicionales. La innovación principal es el enfoque discriminativo ligero (308M de parámetros frente a los 559M del popular modelo de oliverguhr) con cobertura CJK integrada en el mismo checkpoint.

## Capacidades

- Restauración de puntuación en texto sin puntuar: inserta comas, puntos, signos de interrogación y exclamación, y puntuación CJK específica.
- Truecasing: recupera mayúsculas iniciales de palabra y de frase en idiomas con distinción de caja.
- Procesamiento multilingüe en un único modelo para 11 idiomas, incluidos japonés, chino y coreano.
- Clasificación de tokens por token, lo que preserva la alineación con el texto original (útil para subtítulos y transcripciones con timestamps).
- Integración con `transformers` mediante `AutoModelForTokenClassification` y `AutoTokenizer`.
- Paquete de conveniencia `punct-restore` con API de una línea y CLI.
- Ejecución en CPU, sin requisito de GPU.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión ni audio de forma nativa; es un modelo puramente discriminativo de post-procesado.

## Casos de uso

- Post-procesado de transcripciones ASR: insertar puntuación y mayúsculas en la salida de Whisper u otros transcriptores antes de mostrarla al usuario, mejorando la legibilidad sin coste adicional de un modelo generativo.
- Generación de subtítulos para vídeo: al ser un clasificador por token, mantiene la alineación temporal de cada palabra y permite reconstruir subtítulos puntuados con los timestamps intactos.
- Preparación de corpus para NLP: normalizar texto sin puntuar procedente de foros, chats o OCR antes de pasarlo a pipelines de traducción, resumen o análisis sintáctico.
- Sistemas de subtitulado en directo y accesibilidad: puntuar en tiempo real transcripciones de reuniones o clases en varios idiomas, ejecutándose en CPU en el mismo servidor que el ASR.
- Transcripción de audio jurídico o médico: restaurar puntuación en dictados para que las notas sean legibles y segmentables en frases antes de su revisión humana.
- Indexación y búsqueda sobre transcripciones: la segmentación en frases que aporta el modelo permite dividir documentos de voz en chunks coherentes para motores de búsqueda o RAG.
- Localización multilingüe de contenido hablado: un único checkpoint cubre los 11 idiomas del pipeline, simplificando el despliegue frente a soluciones por idioma.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente). Métrica: micro-F1 de puntuación sobre párrafos de Wikipedia retenidos, con la puntuación eliminada y sin formar parte del entrenamiento.

| Idioma | Micro-F1 |
|---|---|
| Alemán (de) | 0,846 |
| Neerlandés (nl) | 0,844 |
| Coreano (ko) | 0,814 |
| Inglés (en) | 0,799 |
| Japonés (ja) | 0,788 |
| Ruso (ru) | 0,788 |
| Portugués (pt) | 0,774 |
| Francés (fr) | 0,770 |
| Español (es) | 0,758 |
| Italiano (it) | 0,724 |
| Chino (zh) | 0,710 |
| Media (11 idiomas) | 0,778 |

Comparaciones declaradas por el autor: media de 0,778 frente a 0,556 del modelo `pcs_47lang` (47 idiomas); en los 5 idiomas del modelo de oliverguhr, 0,793 frente a 0,774, con aproximadamente la mitad de parámetros (308M frente a 559M); en japonés, 0,78 frente a 0,51. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada: unos 1,2 GB en fp32 para los pesos (1173 MiB declarados); aproximadamente 0,6 GB en fp16 y 0,3 GB en int8, más el overhead de activaciones, que es reducido por tratarse de un encoder.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU y CPU.
- GPU recomendadas para alto throughput: A100, H100 o L4 para procesamiento por lotes a gran escala; para uso individual no es necesaria GPU.
- Despliegue: `transformers` (probado con transformers 5.24 y torch 2.14 según el autor), paquete `punct-restore`, y potencialmente vLLM/TGI mediante tareas de token classification, aunque no se documenta soporte explícito; llama.cpp/Ollama no están confirmados para este checkpoint.
- Latencia y throughput: no disponibles de forma numérica; el autor indica que funciona en CPU y que es apto para uso interactivo, pero no publica cifras de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | F1 medio (Wikipedia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| punct-restore-multilingual-base | 308M | 11 (incl. ja, zh, ko) | 0,778 | MIT | Hugging Face |
| oliverguhr/fullstop-punctuation-multilang-large | 559M | 5 (en, de, fr, it, nl) | 0,774 (en sus 5 idiomas) | no disponible en la información | Hugging Face |
| pcs_47lang | no disponible | 47 | 0,556 | no disponible en la información | no disponible |
| punct-restore-multilingual-small | no disponible (versión small del mismo autor) | 11 | no disponible | MIT | Hugging Face |

Los datos de comparación proceden de la propia model card del autor y no han sido verificados de forma independiente.

## Limitaciones y advertencias

- El autor reconoce explícitamente que el modelo no se ha evaluado sobre transcripciones ASR reales; el rendimiento en ese escenario, que es el objetivo principal, está por confirmar.
- La evaluación se limita a corpus de Wikipedia, Aozora Bunko y Tatoeba, lo que puede no representar el registro oral, coloquial o con ruido de una transcripción real.
- El chino es el idioma con menor F1 declarado (0,710), seguido del italiano (0,724) y el español (0,758); conviene validar por idioma antes de producción.
- Al ser un clasificador de tokens, puede insertar puntuación errónea en textos ambiguos o muy cortos, y no corrige errores de reconocimiento ni de gramática.
- No es un modelo generativo: no razona, no responde preguntas ni mantiene conversaciones; su uso está acotado al post-procesado.
- Riesgo de sesgo hacia los dominios de entrenamiento (literatura japonesa de Aozora Bunko y frases de Tatoeba), con posible menor cobertura de jerga, nombres propios y dominios técnicos.
- La licencia MIT permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantías sobre el rendimiento en dominios no evaluados.
- El paquete `punct-restore` aún no está en PyPI en el momento de la publicación de la model card (instalación vía GitHub).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kanameaijp/punct-restore-multilingual-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Modelo hermano (small): https://huggingface.co/kanameaijp/punct-restore-multilingual-small
- Repositorio del paquete: https://github.com/kanameai/punct-restore
- Imagen de ejemplo before/after: https://raw.githubusercontent.com/kanameai/punct-restore/main/docs/assets/hero.png
- Dataset de entrenamiento (Aozora Bunko): https://huggingface.co/datasets/globis-university/aozorabunko-clean
- Dataset de evaluación (Wikipedia): https://huggingface.co/datasets/wikimedia/wikipedia
