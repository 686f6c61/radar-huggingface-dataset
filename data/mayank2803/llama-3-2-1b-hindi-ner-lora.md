# Mayank2803/Llama-3.2-1B-Hindi-NER-LoRA

## Resumen

Llama-3.2-1B-Hindi-NER-LoRA es un adaptador LoRA publicado por Mayank2803 sobre el modelo base meta-llama/Llama-3.2-1B-Instruct, orientado a la extracción de entidades nombradas (NER) en hindi con salida en JSON. El adaptador reconoce tres tipos de entidad —persona (PER), organización (ORG) y localización (LOC)— y devuelve la respuesta con el formato `{"entities": [{"text": ..., "type": ...}]}`. Se entrenó como ejercicio de investigación (take-home) y todo el código, registros y el informe completo están en un repositorio de GitHub.

El adaptador se entrenó con 30.000 filas muestreadas del conjunto Mayank2803/hindi-ner-naamapadam-clean, derivado de ai4bharat/naamapadam (hindi), con LoRA de rango 16 sobre las matrices q/k/v/o/gate/up/down (unos 11,27 millones de parámetros entrenables). Sobre un conjunto de test etiquetado manualmente de 867 frases, el adaptador alcanza un F1 global de 0,7974 (IC 95 %: 0,7759-0,8176), frente a 0,5026 del baseline few-shot con el mismo modelo base sin ajuste, y reduce la tasa de JSON inválido del 5,54 % al 0 %.

Es relevante ahora porque demuestra que un modelo de 1B parámetros con un adaptador LoRA ligero (el repositorio ocupa 0,5 GB) puede resolver una tarea estructurada de NER en un idioma de bajos recursos como el hindi con una calidad razonable, y porque publica métricas honestas con intervalos de confianza y un análisis explícito de los errores. No obstante, el propio autor advierte de que no está validado para uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) con adaptador LoRA (PEFT) |
| Parámetros totales | No disponible (modelo base de 1B; adaptador con ~11,27M parámetros entrenables) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Llama-3.2-1B-Instruct) |
| Tipos de cuantización | No disponible (el adaptador se publica en safetensors; el modelo base admite las cuantizaciones habituales de Llama 3.2) |
| Idiomas soportados | Hindi (hi) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | meta-llama/Llama-3.2-1B-Instruct |
| Librería | peft |
| Tamaño del repositorio | 0,5 GB |
| Pipeline | text-generation |
| Dataset de entrenamiento | Mayank2803/hindi-ner-naamapadam-clean (revisión 79c2a1344cf30d17264b391d3566c50814276140) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre meta-llama/Llama-3.2-1B-Instruct, un transformer decoder-only de 1.000 millones de parámetros. La configuración LoRA utiliza rango r=16, alpha=32, dropout 0,05 y se aplica a las matrices q/k/v/o/gate/up/down, lo que da lugar a unos 11,27 millones de parámetros entrenables. El entrenamiento se realizó durante 936 pasos con batch efectivo de 32, tasa de aprendizaje 2e-4 con decaimiento coseno y 5 % de warmup, cálculo de la pérdida únicamente sobre los tokens de respuesta, autocast en fp16 con pesos LoRA en fp32, y se conservó el checkpoint con menor pérdida de validación (que resultó ser el último).

Los datos proceden de 30.000 filas muestreadas (semilla 0) del conjunto Mayank2803/hindi-ner-naamapadam-clean, derivado de ai4bharat/naamapadam en hindi; las frases de test se eliminaron antes del muestreo para evitar fuga de datos. El autor indica que las etiquetas de entrenamiento son proyecciones automáticas mediante alineamiento de palabras, por lo que contienen ruido. No se menciona el uso de RLHF, DPO ni otros métodos de alineación adicionales. La innovación técnica destacable es la propia tarea: conversión de NER en hindi a una salida JSON estricta mediante ajuste supervisado con LoRA, lo que permite ejecutar la tarea en un adaptador pequeño sobre un modelo de 1B.

## Capacidades

- Extracción de entidades nombradas en hindi de los tipos PER (persona), ORG (organización) y LOC (localización).
- Generación de salida estructurada en JSON con el esquema `{"entities": [{"text": ..., "type": ...}]}`.
- Generación de texto general heredada del modelo base Llama-3.2-1B-Instruct.
- Procesamiento de frases en hindi de estilo periodístico (dominio de entrenamiento).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al hindi en la tarea ajustada; el modelo base soporta otros idiomas, pero el adaptador no está validado para ellos.

## Casos de uso

- Extracción de entidades en corpus periodísticos en hindi: el modelo convierte frases de noticias en listas JSON de personas, organizaciones y localizaciones, lo que facilita la indexación y el análisis de contenido. Es adecuado porque el conjunto de entrenamiento y test es de hindi de estilo periodístico.
- Anonimización y enriquecimiento de datos: en un pipeline de procesamiento de documentos en hindi, el modelo puede identificar nombres de personas y organizaciones antes de aplicar reglas de privacidad o de construir grafos de conocimiento.
- Etiquetado asistido para anotadores humanos: el adaptador propone entidades en JSON que un revisor humano valida, reduciendo el coste de anotación frente a etiquetar desde cero.
- Prototipado de sistemas de búsqueda y recuperación en hindi: la extracción de entidades permite construir filtros y facetas (por persona, organización o lugar) sobre documentos no estructurados.
- Investigación académica sobre NER en idiomas de bajos recursos: el repositorio incluye código, registros y un informe completo, lo que lo hace útil como referencia reproducible para experimentos con LoRA en hindi.
- Evaluación comparativa de adaptadores LoRA: al publicar métricas con intervalos de confianza bootstrap y análisis de errores, sirve como punto de partida para comparar técnicas de ajuste en tareas de extracción estructurada.
- Clasificación de menciones en redes sociales o foros en hindi: aunque no está validado fuera del dominio periodístico, el modelo puede emplearse como primer filtro para detectar menciones de personas y organizaciones.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test etiquetado manualmente (867 filas). El emparejamiento de entidades exige coincidencia de texto normalizado (NFC, espacios en blanco) y de tipo; los duplicados se emparejan por recuento; el JSON inválido cuenta como cero entidades. Los intervalos del 95 % son bootstrap percentil sobre frases (2000 remuestreos).

| Sistema | Precisión / Recall / F1 global | IC 95 % (F1) | PER | ORG | LOC | JSON inválido |
|---|---|---|---|---|---|---|
| Baseline few-shot (mismo modelo base, sin ajuste) | - / - / 0,5026 | 0,4739-0,5302 | 0,6031 | 0,3856 | 0,4925 | 5,54 % |
| Este adaptador | 0,7678 / 0,8294 / 0,7974 | 0,7759-0,8176 | 0,8459 | 0,7297 | 0,7933 | 0 % |

Coste medido en una Colab T4 (fp16, batch 16, adaptador sin fusionar): aproximadamente 59,5 tokens de Llama por frase de test en hindi (45,4 tokens de respuesta) y 269,9 s para las 864 frases de test no vacías.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un modelo base de 1B parámetros en fp16, el peso ocupa aproximadamente 2 GB, más el adaptador LoRA (unos 11,27M parámetros) y la memoria de activaciones y caché KV.
- GPU recomendadas: el autor midió el rendimiento en una Colab T4 (16 GB) en fp16 con batch 16; cualquier GPU con al menos 4-6 GB de VRAM debería poder ejecutar el modelo en fp16 o cuantizado.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060, RTX 4070 o RTX 4090, siempre que se disponga de VRAM suficiente para el modelo base y el adaptador.
- Opciones de despliegue: el autor documenta el uso con transformers y peft (`PeftModel.from_pretrained`). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible; el adaptador tendría que fusionarse con el modelo base para usarse en motores que no soporten PEFT.
- Latencia y throughput estimados: 269,9 s para 864 frases de test no vacías en Colab T4 (fp16, batch 16, adaptador sin fusionar), con aproximadamente 59,5 tokens de Llama por frase.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento NER hindi | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-Hindi-NER-LoRA (este adaptador) | 1B base + ~11,27M adaptador | No disponible | F1 0,7974 (test de 867 frases) | llama3.2 | Hugging Face (adaptador PEFT) |
| Baseline few-shot con Llama-3.2-1B-Instruct sin ajuste | 1B | No disponible | F1 0,5026 | llama3.2 | Hugging Face (modelo base) |
| Otros modelos NER en hindi | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de otros modelos NER en hindi en la información proporcionada, por lo que la comparativa se limita al baseline few-shot del mismo modelo base.

## Limitaciones y advertencias

- Las etiquetas de entrenamiento son proyecciones automáticas mediante alineamiento de palabras, por lo que son ruidosas. En una revisión manual de 40 errores aleatorios de test, 9 eran etiquetas gold incorrectas y 7 eran ambiguos.
- Solo se realizó una ejecución de entrenamiento por condición. La comparación entre datos filtrados y no filtrados quedó dentro del ruido (F1 +0,0071, IC 95 % -0,0049 a +0,0196).
- Conjunto de test pequeño (867 frases), un único dominio (hindi de estilo periodístico) y modelo de 1B parámetros. No está validado para uso en producción.
- El modelo sobrepredice entidades: 2.084 entidades predichas frente a 1.929 gold. El error más común es etiquetar como entidades sustantivos genéricos, festivales o abreviaturas.
- El adaptador espera exactamente el prompt con el que fue entrenado (versión `ft-v1`, `build_ft_messages` en `src/prompts.py`, renderizado por `render_prompt` en `src/ft_data.py`). Para reproducir los números publicados hay que usar decodificación greedy y `max_new_tokens` 384, tal como en `src/predict.py`.
- El modelo base está restringido (gated): es necesario aceptar la licencia de Meta en su página antes de descargarlo.
- Restricciones de licencia: el adaptador es una obra derivada de Llama 3.2 y está sujeto a la Llama 3.2 Community License y a la Acceptable Use Policy de Meta. Hay que revisar el dataset card para la licencia y procedencia del conjunto de datos.
- No se documenta soporte de tool calling, agentes, visión ni otros idiomas distintos del hindi para la tarea ajustada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mayank2803/Llama-3.2-1B-Hindi-NER-LoRA
- Repositorio de GitHub (código, registros e informe): https://github.com/Mayankkvv/hindi-ner-finetune
- Dataset de entrenamiento: https://huggingface.co/datasets/Mayank2803/hindi-ner-naamapadam-clean
- Dataset original: ai4bharat/naamapadam
- Modelo base: meta-llama/Llama-3.2-1B-Instruct
