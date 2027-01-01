# cAlle12/Melker-1.0

## Resumen

Melker 1.0 es un ajuste fino (fine-tune) de un modelo de lenguaje de 12 mil millones de parámetros centrado en el sueco, derivado de NAISS Hemma v0.7, que a su vez parte de Google Gemma 4 12B. Lo desarrolla un particular (cAlle12) mediante QLoRA sobre GPU gratuitas de Kaggle, sin vinculación con NAISS ni con Google. Su objetivo es mejorar el rendimiento en tareas lingüísticas en sueco como reconocimiento de entidades, gramática, comprensión lectora e instrucciones, además de enseñarle un nombre propio de identidad.

El modelo es relevante como ejemplo de ajuste fino accesible y de bajo coste sobre un modelo base abierto, que mejora de forma significativa varios benchmarks de EuroEval (por ejemplo, ScaLA-sv de 43,5 a 59,1 o Winogrande-sv de 12,5 a 43,9) a costa de empeorar en conocimiento factual sobre Suecia y en el uso de herramientas. La ficha se apoya únicamente en la información publicada por el autor, que advierte de que las métricas no son oficiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivada de Gemma 4 (`gemma4_unified`); detalles internos no disponibles |
| Parametros totales | 12 mil millones (12B), segun la model card |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Safetensors en el repositorio principal; versiones GGUF Q6_K y Q4_K_M en `Melker-1.0-GGUF` (Q6_K recomendada) |
| Idiomas soportados | Sueco (sv) |
| Licencia | Gemma (terminos de Google); el modelo base Gemma 4 12B se distribuye en Hugging Face bajo Apache 2.0 |
| Formato de pesos | safetensors (transformers) y GGUF |

## Arquitectura y entrenamiento

Melker 1.0 hereda la arquitectura `gemma4_unified` de Gemma 4 12B a través de NAISS Hemma v0.7, con un pipeline de `image-text-to-text` aunque el modelo se distribuye para generación de texto. El ajuste se realizó con QLoRA de rango 16 en tres rondas sobre Kaggle (2 x T4): unas 20 000 muestras en la primera, 7 360 en la segunda y una tercera ronda corta con 196 preguntas de nombre y 610 muestras de repetición para enseñarle a identificarse.

Los datos de entrenamiento provienen de corpus públicos y generadores propios: `swedish-ner-corpus` y UNER Swedish-PUD para nombres, errores insertados en frases del parlamento sueco (Riksdagen) y UD Swedish-PUD para gramática, SweQUAD-MC y SQuAD v2 en sueco para comprensión lectora, y programas propios para lógica, pronombres, uso de herramientas y preguntas sobre Suecia. El autor afirma que ningún material de entrenamiento procede de las pruebas de EuroEval y que el solapamiento de n-gramas es nulo o mínimo. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Generación de texto conversacional en sueco.
- Reconocimiento de nombres y entidades en texto (mejora notable en SUC 3).
- Corrección y evaluación gramatical en sueco (ScaLA-sv).
- Comprensión lectora y respuesta a preguntas de opción múltiple (MultiWikiQA-sv).
- Clasificación de sentimiento en reseñas (SweReC).
- Resolución de acertijos lógicos y de pronombres (Zebra, Winogrande-sv).
- Seguimiento de instrucciones y llamadas a herramientas (MultiIFEval-sv, MultiBFCL-sv), aunque con peor rendimiento que el modelo base.
- Identificación de su propio nombre ("Melker") tras la tercera ronda de entrenamiento.
- Capacidad de generación de código, con errores documentados por el autor.
- Modalidades de imagen y audio presentes en la arquitectura base pero no evaluadas.

## Casos de uso

- Anotación de entidades nombradas en corpus legales o administrativos en sueco, aprovechando la mejora en el reconocimiento de nombres y el uso de fuentes como el corpus parlamentario.
- Herramienta de revisión gramatical de borradores en sueco en entornos de edición, usando la mejora en ScaLA-sv como indicador de calidad.
- Sistemas de preguntas y respuestas sobre documentación oficial en sueco, con comprensión lectora sobre pasajes largos y múltiples opciones.
- Análisis de opiniones y reseñas de usuarios en sueco mediante clasificación de sentimiento con contexto conversacional.
- Asistente de chat en sueco para dominios acotados (recursos humanos, soporte interno), aprovechando el formato conversacional del modelo y la licencia Gemma.
- Generación de código y scripts en contextos educativos, con revisión humana obligatoria dado que presenta errores de lógica documentados.
- Resolución de problemas de lógica y rompecabezas en sueco para evaluación de agentes, con la advertencia de que las cifras de lógica están infladas por el entrenamiento.
- Experimentación de ajuste fino de bajo presupuesto: sirve como ejemplo reproducible de QLoRA sobre GPU consumer.

## Benchmarks y rendimiento

Métricas propias con el código de EuroEval sobre la parte de práctica de las pruebas suecas, sin ejemplos en la pregunta. El autor indica que no son cifras oficiales y que se midieron con Hemma en Q6_K antes de fusionar la última ronda de nombres.

| Prueba | Mide | Hemma v0.7 | Melker 1.0 |
|---|---|---|---|
| SweReC | sentimiento en reseñas | 70,5 | 73,8 |
| SUC 3 | nombres en texto | 64,9 | 81,8 |
| ScaLA-sv | gramática | 43,5 | 59,1 |
| MultiWikiQA-sv | comprensión lectora | 79,9 | 84,9 |
| Skolprov | conocimiento escolar | 45,7 | 55,4 |
| Swedish Facts | hechos sobre Suecia | 38,5 | 19,0 |
| Winogrande-sv | sentido común | 12,5 | 43,9 |
| Zebra easy sv | acertijos lógicos | 54,8 | 97,4 |
| MultiIFEval-sv | seguimiento de instrucciones | 90,0 | 87,4 |
| MultiBFCL-sv | llamadas a herramientas | 79,3 | 75,0 |

No se han publicado resultados de benchmarks oficiales en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 24,0 GB en safetensors; inferencia en precisión completa requiere al menos 24 GB de VRAM.
- Con GGUF Q6_K la memoria estimada ronda los 10-13 GB; con Q4_K_M ronda los 7-9 GB.
- GPU recomendadas: A100, H100 o RTX 4090 para el modelo sin cuantizar; RTX 3090/4090 para Q6_K; RTX 4070 o superiores para Q4_K_M.
- Cabe en GPU consumer en cuantizaciones GGUF Q4_K_M y Q6_K.
- El entrenamiento se hizo en 2 x T4 de Kaggle, lo que da una referencia del piso mínimo para ajuste QLoRA.
- Opciones de despliegue: transformers para safetensors, llama.cpp u Ollama para GGUF, y vLLM o TGI si se convierte el formato compatible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia |
|---|---|---|---|---|
| Melker 1.0 | 12B | no disponible | SUC 3 81,8; ScaLA-sv 59,1; Swedish Facts 19,0 | Gemma |
| NAISS Hemma v0.7 | 12B | no disponible | SUC 3 64,9; ScaLA-sv 43,5; Swedish Facts 38,5 | Gemma |
| Gemma 4 12B | 12B | no disponible | no disponible | Apache 2.0 |

Melker mejora sobre Hemma v0.7 en 8 de las 10 pruebas reportadas, pero retrocede en conocimiento factual sobre Suecia y en habilidades de instrucción y uso de herramientas. Frente a Gemma 4 12B no hay métricas disponibles en la información proporcionada.

## Limitaciones y advertencias

- Menor precisión que el modelo base en hechos sobre Suecia (Swedish Facts cae de 38,5 a 19,0); hay que verificar cualquier dato factual.
- Ligeramente inferior en seguimiento de instrucciones (90,0 a 87,4) y llamadas a herramientas (79,3 a 75,0).
- La puntuación alta en Zebra easy sv está inflada: se entrenó con acertijos generados del mismo tipo que la prueba.
- El código generado puede contener errores; el autor documenta un caso de un contador de vocales en Python que omitía letras.
- Las modalidades de imagen y audio de la arquitectura base no se han probado.
- Las métricas son propias, no oficiales, y medidas antes de la última ronda de entrenamiento.
- Licencia Gemma: hay que revisar las condiciones de Google para uso comercial.
- Soporte exclusivo de sueco; el rendimiento en otros idiomas no está garantizado.
- Longitud de contexto no publicada, lo que limita planificar despliegues con entradas largas.

## Enlaces

- Modelo: https://huggingface.co/cAlle12/Melker-1.0
- Modelo base: https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.7
- EuroEval: https://euroeval.com
- Corups NER sueco: https://github.com/klintan/swedish-ner-corpus
- UNER Swedish-PUD: https://github.com/UniversalNER/UNER_Swedish-PUD
- Riksdagen records: https://github.com/swerik-project/riksdagen-records
- UD Swedish-PUD: https://github.com/UniversalDependencies/UD_Swedish-PUD
- SweQUAD-MC: https://github.com/dkalpakchi/SweQUAD-MC
- SQuAD v2 sueco: https://github.com/susumu2357/SQuAD_v2_sv
- Licencia Gemma: https://ai.google.dev/gemma/terms
- Repositorio GGUF: `Melker-1.0-GGUF` (referenciado en la model card, sin URL directa)
