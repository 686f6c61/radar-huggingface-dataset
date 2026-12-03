# cyttic/exp42-crnn-real-aug-k3p-seed44

## Resumen

exp42-crnn-real-aug-k3p-seed44 es un modelo de reconocimiento óptico de caracteres manuscritos (HTR, *handwritten text recognition*) desarrollado por el usuario cyttic en el marco de un proyecto experimental denominado "Pinkas pilot (exp42)". Se trata de una red neuronal convolucional recurrente (CRNN) con cabecera CTC, entrenada desde cero (*from scratch*) con semilla 44 sobre 83 líneas reales del conjunto de datos Pinkas, un corpus de manuscritos históricos hebreos publicado en Zenodo en 2019.

El modelo no es un modelo de lenguaje generativo ni un transformer: es un lector CTC especializado en transcribir líneas de texto manuscrito a secuencia de caracteres. Su tamaño es muy reducido (5.329.926 parámetros, aproximadamente 5,3 millones), lo que lo sitúa en la categoría de modelos ligeros desplegables en CPU o en GPU de consumo. El repositorio ocupa 0,0 GB según Hugging Face, lo que confirma un peso en disco muy pequeño.

La relevancia de esta ficha es acotada: se trata de un experimento de investigación con 0 descargas y 0 likes, sin pipeline declarado y con un rendimiento en desarrollo modesto (CER 0,4307, WER 0,9504 sobre 3 páginas de dev). No debe confundirse con un modelo de propósito general; es una pieza concreta dentro de una línea de experimentos de HTR sobre el corpus Pinkas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con cabecera CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors sin cuantización publicada) |
| Idiomas soportados | no disponible (el corpus Pinkas es de manuscritos hebreos históricos) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con decodificación CTC, un esquema clásico en HTR: capas convolucionales para extraer rasgos visuales de la imagen de línea, seguidas de capas recurrentes que modelan la secuencia temporal y una capa de salida CTC que alinea caracteres sin necesidad de segmentación explícita. El entrenamiento se realizó *from scratch* (sin inicialización desde un modelo preentrenado), con semilla 44 y con aumento de datos activado en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`.

El conjunto de entrenamiento son 83 líneas reales del corpus Pinkas, extraídas de 3 páginas de adaptación. El conjunto de desarrollo son 3 páginas (108 líneas) con contraste estirado (*contrast-stretched*) y decodificación greedy. No se documenta el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas de RLHF o DPO (no aplicables en un modelo CTC de este tipo). La innovación técnica destacable es el uso de aumento de datos específico para manuscritos sobre un corpus histórico de dominio muy concreto.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea mediante decodificación CTC greedy.
- Transcripción de líneas de manuscritos históricos del corpus Pinkas (hebreo histórico).
- Funciona sobre imágenes de línea con contraste estirado, según la configuración de evaluación reportada.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No es un modelo generativo de texto: no produce lenguaje libre, solo secuencias de caracteres alineadas con la imagen.
- Capacidades multilingües: no documentadas; el entrenamiento se limita a manuscritos del corpus Pinkas.
- No dispone de modo *thinking*, visión general, audio ni otras capacidades especiales más allá del HTR.

## Casos de uso

- Digitalización de manuscritos históricos hebreos: el modelo transcribe líneas del corpus Pinkas y puede integrarse en un pipeline de preservación documental para generar transcripciones preliminares que después revise un paleógrafo.
- Investigación en HTR sobre dominios de bajos recursos: sirve como línea base reproducible (semilla 44, aumento de datos documentado) para comparar variantes de arquitectura CRNN en corpus históricos pequeños.
- Preetiquetado asistido para anotación: dado su bajo coste computacional, puede generar transcripciones iniciales sobre las que un humano corrige, reduciendo el esfuerzo de anotación en nuevos lotes de páginas.
- Experimentación académica con aumento de datos: el script `pinkas_augment.py` y los resultados en dev permiten estudiar el impacto del *augmentation* en un CRNN CTC con solo 83 líneas de entrenamiento.
- Despliegue en entornos con recursos limitados: con 5,3 millones de parámetros, es viable ejecutarlo en CPU o en GPU de gama baja para procesar lotes pequeños de líneas sin infraestructura dedicada.
- Evaluación comparativa de decodificación CTC: el repositorio incluye `dev_predictions.tsv` y `results.json`, útiles para reproducir y comparar estrategias de decodificación (greedy frente a beam search) sobre el mismo conjunto de dev.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son las métricas de desarrollo sobre 3 páginas (108 líneas, contraste estirado, decodificación greedy):

| Conjunto | Métrica | Valor |
|---|---|---|
| Dev (3 páginas, 108 líneas) | CER | 0,4307 |
| Dev (3 páginas, 108 líneas) | WER | 0,9504 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 5,3 millones de parámetros (aproximadamente 21 MB de pesos); en la práctica, el cuello de botella es la imagen de entrada, no el modelo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona también en CPU sin problemas.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 3050, RTX 4090) e incluso en dispositivos de borde.
- Opciones de despliegue: carga directa con `safetensors` y PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un CRNN CTC).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-aug-k3p-seed44 | 5,3 M | no aplica | CER 0,4307 / WER 0,9504 en dev | MIT | Hugging Face (0 descargas) |
| Alternativas CRNN-CTC para HTR | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada; la comparativa con alternativas concretas queda como no disponible.

## Limitaciones y advertencias

- Rendimiento en dev modesto: CER de 0,4307 y WER de 0,9504 indican que aproximadamente el 43 % de los caracteres y el 95 % de las palabras se transcriben incorrectamente en el conjunto de evaluación; no es apto para producción sin revisión humana.
- Conjunto de entrenamiento muy pequeño: solo 83 líneas de 3 páginas, lo que limita severamente la generalización a otras páginas, estilos de escritura o corpus distintos.
- Dominio restringido: entrenado sobre manuscritos del corpus Pinkas (hebreo histórico); no se documenta su comportamiento en otros idiomas o tipos de documento.
- Sesgos conocidos: no documentados, pero un corpus de 83 líneas implica un sesgo fuerte hacia el estilo y la caligrafía de esas páginas concretas.
- Riesgo de alucinación: en un modelo CTC no aplica el concepto de alucinación generativa, pero sí puede producir secuencias de caracteres plausibles pero incorrectas, especialmente en zonas de la imagen con baja legibilidad.
- Limitaciones de contexto o idioma: no hay ventana de contexto en el sentido de los LLM; la longitud de la secuencia de salida está limitada por la arquitectura y por la longitud de la línea de entrada.
- Licencia MIT: permite uso comercial y modificación, pero el corpus Pinkas subyacente se distribuye bajo CC-BY-4.0, por lo que conviene verificar la atribución correspondiente al usar datos derivados.
- Caveat para producción: al no haber pipeline declarado ni documentación de inferencia más allá de los archivos del repositorio, la integración requiere trabajo adicional de ingeniería.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-k3p-seed44
- Corpus Pinkas (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): https://zenodo.org/records/3235751 (referencia citada en la model card; URL canónica no verificada en la información proporcionada)
- Script de aumento de datos: `exp42_pinkas/pinkas_augment.py` (referenciado en la model card, sin URL pública disponible)
- Archivos del repositorio: `model.safetensors`, `results.json`, `dev_predictions.tsv`, registro de entrenamiento (*train log*)
