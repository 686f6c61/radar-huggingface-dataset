# abdurrafaykhann123/roman-urdu-bakery-classifier

## Resumen

Roman Urdu bakery classifier es un modelo de clasificación de texto basado en XLM-RoBERTa-base, desarrollado por el usuario abdurrafaykhann123. Su tarea es predecir simultáneamente la intención (9 clases) y el estado de ánimo (4 clases) de mensajes de clientes enviados por WhatsApp a una panadería. El modelo está pensado para texto en inglés, urdu en escritura árabe-persa, roman urdu (urdu transcrito en alfabeto latino) y mezcla de código entre estos idiomas.

El modelo resuelve un problema concreto de negocio: el triaje automático de mensajes entrantes en pequeños comercios de alimentación, donde el personal necesita distinguir entre pedidos, consultas de precio, quejas o saludos, y detectar clientes enfadados para que un humano intervenga. La relevancia actual reside en su enfoque en roman urdu y code-mixing, variedades lingüísticas poco cubiertas por los modelos de clasificación estándar y muy presentes en el uso real de WhatsApp en Pakistán y la diáspora.

El repositorio ocupa 2,5 GB e incluye pesos en safetensors y ONNX, además de una comparativa interna frente a alternativas como TF-IDF, LoRA sobre un modelo mayor y llamadas zero-shot a modelos generativos vía API. La licencia es Apache 2.0 y el modelo base es FacebookAI/xlm-roberta-base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa-base) con cabecera de clasificación multi-tarea (intención y estado de ánimo) |
| Parametros totales | no disponible (modelo base XLM-RoBERTa-base, aproximadamente 278M, dato no confirmado en la información) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (XLM-RoBERTa-base admite hasta 512 tokens, dato no explicitado en la model card) |
| Tipos de cuantizacion | FP32 (PyTorch y ONNX), INT8 (ONNX), INT8 per-channel (ONNX), Q8 (variante LoRA evaluada en Ollama) |
| Idiomas soportados | inglés (en), urdu (ur), roman urdu y texto code-mixed |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de XLM-RoBERTa-base, un encoder transformer multilingüe, y añade una cabeza de clasificación que predice dos etiquetas por mensaje: 9 clases de intención (order, price_or_menu, delivery_or_area, order_status, complaint, custom_cake, payment, greeting_or_thanks, other) y 4 clases de estado de ánimo (happy, neutral, unhappy, angry). Se distribuyen variantes en PyTorch (FP32) y en ONNX (FP32, INT8 e INT8 per-channel), lo que permite despliegue en CPU con distinta relación precisión/latencia.

Los datos de entrenamiento combinan mensajes de dominio panadería generados con modelos de lenguaje a partir de hechos ficticios de "Sweet Crumbs Bakery" (las etiquetas son las solicitadas y verificadas por muestreo, no oro humano), texto público de sentimiento en roman urdu del UCI Roman Urdu Data Set (CC BY 4.0) usado solo como señal débil de estado de ánimo, y copias aumentadas con variantes ortográficas, vocales omitidas, erratas, cambio de código y emojis. El conjunto de test es de etiquetado humano y nunca se usó en entrenamiento ni en ejemplos de prompt; la mayor parte es texto escrito por IA (223 mensajes) y una parte menor escrita por humanos (52 mensajes), con resultados reportados por separado.

## Capacidades

- Clasificación de intención en 9 clases para mensajes de clientes de panadería.
- Clasificación de estado de ánimo en 4 clases (happy, neutral, unhappy, angry).
- Procesamiento de inglés, urdu en escritura árabe-persa, roman urdu y texto code-mixed.
- Robustez ante variantes ortográficas, omisión de vocales, erratas y emojis gracias al aumento de datos.
- Salida estructurada tipo JSON válido en el 100 % de los casos según la evaluación reportada.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un clasificador discriminativo, no un modelo generativo.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Triaje de bandeja de entrada en WhatsApp para panaderías: el modelo etiqueta cada mensaje entrante con intención y estado de ánimo, permitiendo enrutar pedidos, consultas de precio o quejas al canal adecuado sin lectura manual.
- Detección de clientes enfadados para escalado humano: la clase angry se usa como señal para que un operario revise la conversación, tal y como indica el uso previsto en la model card.
- Panel de administración con métricas de intención: agregación de etiquetas para visualizar qué proporción de mensajes son pedidos, consultas de menú o reclamaciones a lo largo del día.
- Filtrado previo de mensajes irrelevantes: la clase other y greeting_or_thanks permite descartar saludos y ruido antes de pasar el mensaje a un sistema de gestión de pedidos.
- Análisis de sentimiento en atención al cliente multilingüe: la combinación de inglés, urdu y roman urdu cubre conversaciones reales de clientes de la diáspora sin necesidad de traducción previa.
- Clasificación en CPU de bajo coste: la variante ONNX INT8 procesa un mensaje en torno a 11 ms por mensaje en CPU según la evaluación, adecuada para desplegar en un servidor modesto o en el edge de un pequeño negocio.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test de 275 mensajes (223 escritos por IA, 52 escritos por humanos), con media ± desviación estándar entre semillas cuando se indica.

| Modelo | Semillas | Intent acc | Intent macro-F1 | Mood acc | Mood macro-F1 | JSON válido | CPU ms/msg | Tamaño MB | $ / 1k |
|---|---|---|---|---|---|---|---|---|---|
| encoder | 3 | 0.767 ± 0.022 | 0.771 ± 0.021 | 0.721 ± 0.023 | 0.671 ± 0.019 | 1.000 | n/a | 1112.2 | 0.0001 |
| groq_few-gemini-flashlite | 1 | 0.920 | 0.923 | 0.938 | 0.929 | 1.000 | n/a | n/a | 1.0580 |
| groq_zero-gemini-flashlite | 1 | 0.891 | 0.895 | 0.945 | 0.937 | 0.985 | n/a | n/a | 0.3198 |
| groq_zero-qwen27b | 1 | 0.902 | 0.903 | 0.927 | 0.877 | 1.000 | n/a | n/a | 0.3199 |
| lora | 3 | 0.736 ± 0.018 | 0.745 ± 0.015 | 0.693 ± 0.018 | 0.665 ± 0.019 | 1.000 | n/a | n/a | 0.0187 |
| lora-ollama-q8-cpu | 1 | 0.775 | 0.781 | 0.767 | 0.714 | 1.000 | 3866.2 | 1646.6 | 0.0430 |
| tfidf | 3 | 0.680 ± 0.000 | 0.693 ± 0.000 | 0.687 ± 0.000 | 0.645 ± 0.000 | 1.000 | 1.5 | 10.3 | 0.0000 |
| xlmr-onnx-fp32-cpu | 1 | 0.778 | 0.782 | 0.731 | 0.681 | 1.000 | 34.9 | 1110.1 | 0.0004 |
| xlmr-onnx-int8-cpu | 1 | 0.691 | 0.694 | 0.604 | 0.567 | 1.000 | 11.0 | 278.3 | 0.0001 |
| xlmr-onnx-int8-perchannel-cpu | 1 | 0.698 | 0.705 | 0.618 | 0.577 | 1.000 | 12.5 | 855.9 | 0.0001 |
| xlmr-torch-fp32-cpu | 1 | 0.778 | 0.782 | 0.731 | 0.681 | 1.000 | 53.0 | 1129.3 | 0.0006 |

Intent macro-F1 por idioma (n = mensajes):

| Modelo | english (81) | roman_urdu (91) | urdu_script (53) | mixed (50) |
|---|---|---|---|---|
| encoder | 0.846 ± 0.034 | 0.684 ± 0.024 | 0.549 ± 0.060 | 0.938 ± 0.021 |
| groq_few-gemini-flashlite | 0.925 | 0.850 | 0.959 | 0.990 |
| groq_zero-gemini-flashlite | 0.904 | 0.819 | 0.918 | 0.977 |
| groq_zero-qwen27b | 0.890 | 0.823 | 0.936 | 0.985 |
| lora | 0.850 ± 0.012 | 0.659 ± 0.009 | 0.468 ± 0.045 | 0.878 ± 0.013 |
| lora-ollama-q8-cpu | 0.850 | 0.724 | 0.547 | 0.949 |
| tfidf | 0.760 ± 0.000 | 0.665 ± 0.000 | 0.294 ± 0.000 | 0.787 ± 0.000 |
| xlmr-onnx-fp32-cpu | 0.823 | 0.706 | 0.593 | 0.961 |
| xlmr-onnx-int8-cpu | 0.756 | 0.603 | 0.514 | 0.805 |
| xlmr-onnx-int8-perchannel-cpu | 0.752 | 0.651 | 0.524 | 0.775 |
| xlmr-torch-fp32-cpu | 0.823 | 0.706 | 0.593 | 0.961 |

Mood macro-F1 por idioma:

| Modelo | english (81) | roman_urdu (91) | urdu_script (53) | mixed (50) |
|---|---|---|---|---|
| encoder | 0.676 ± 0.030 | 0.650 ± 0.023 | 0.593 ± 0.108 | 0.652 ± 0.042 |
| groq_few-gemini-flashlite | 0.912 | 0.930 | 0.933 | 0.922 |
| groq_zero-gemini-flashlite | 0.952 | 0.934 | 0.899 | 0.922 |
| groq_zero-qwen27b | 0.877 | 0.851 | 0.877 | 0.922 |
| lora | 0.701 ± 0.010 | 0.655 ± 0.029 | 0.598 ± 0.032 | 0.586 ± 0.053 |
| lora-ollama-q8-cpu | 0.776 | 0.654 | 0.684 | 0.624 |
| tfidf | 0.642 ± 0.000 | 0.719 ± 0.000 | 0.535 ± 0.000 | 0.603 ± 0.000 |
| xlmr-onnx-fp32-cpu | 0.676 | 0.625 | 0.696 | 0.698 |
| xlmr-onnx-int8-cpu | 0.587 | 0.514 | 0.559 | 0.560 |
| xlmr-onnx-int8-perchannel-cpu | 0.591 | 0.527 | 0.567 | 0.588 |
| xlmr-torch-fp32-cpu | 0.676 | 0.625 | 0.696 | 0.698 |

Comparativa texto escrito por IA frente a texto escrito por humanos:

| Modelo | AI-written intent F1 / mood F1 (223) | Human intent F1 / mood F1 (52) |
|---|---|---|
| encoder | 0.805 ± 0.021 / 0.640 ± 0.025 | 0.607 ± 0.020 / 0.759 ± 0.011 |
| groq_few-gemini-flashlite | 0.937 / 0.946 | 0.850 / 0.863 |

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: alrededor de 1,1 GB de pesos, más overhead de activaciones; cabe holgadamente en cualquier GPU consumer.
- VRAM estimada en ONNX INT8: aproximadamente 278 MB de pesos, apto para CPU y dispositivos de baja memoria.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) acelera la inferencia, pero el modelo está claramente orientado a CPU.
- Cabe en cualquier GPU consumer e incluso en CPU de portátil; la variante ONNX INT8 reporta 11 ms por mensaje en CPU con batch size 1.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, y una variante LoRA evaluada en Ollama (Q8, 3.866 ms por mensaje en CPU). No se mencionan vLLM ni TGI, que no son adecuados para un encoder de clasificación de este tamaño.
- Throughput estimado: no disponible más allá de la latencia por mensaje reportada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Intent macro-F1 | Mood macro-F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| roman-urdu-bakery-classifier (encoder) | no disponible (base XLM-RoBERTa-base) | no disponible | 0.771 ± 0.021 | 0.671 ± 0.019 | Apache 2.0 | Hugging Face |
| TF-IDF | n/a | n/a | 0.693 ± 0.000 | 0.645 ± 0.000 | n/a | interno, no publicado |
| LoRA sobre modelo mayor | no disponible | no disponible | 0.745 ± 0.015 | 0.665 ± 0.019 | n/a | interno, no publicado |
| gemini-flashlite (few-shot vía Groq) | no disponible | no disponible | 0.923 | 0.929 | propietaria | API |
| qwen27b (zero-shot vía Groq) | no disponible | no disponible | 0.903 | 0.877 | propietaria | API |

Los modelos generativos vía API superan al encoder en precisión, pero a un coste por 1.000 mensajes entre 0,32 y 1,06 dólares frente a 0,0001 dólares del encoder, y con dependencia de un servicio externo.

## Limitaciones y advertencias

- Las etiquetas de entrenamiento son generadas por modelos de lenguaje y verificadas por muestreo, no oro humano; el rendimiento en texto real puede ser inferior al reportado.
- El conjunto de test es mayoritariamente texto escrito por IA (223 de 275 mensajes); en la parte escrita por humanos el F1 de intención cae a 0,607 ± 0,020 frente a 0,805 ± 0,021 en la parte de IA.
- El rendimiento en urdu en escritura árabe-persa es el más bajo (macro-F1 de intención 0,549 ± 0,060), por debajo de inglés, roman urdu y texto mezclado.
- La cuantización INT8 reduce notablemente la precisión (macro-F1 de intención 0,694 frente a 0,782 en FP32), por lo que conviene validar la variante elegida con datos propios.
- El modelo está entrenado para el dominio de una panadería ficticia concreta; usarlo en otros negocios sin reevaluación está explícitamente fuera de alcance según la model card.
- No debe usarse para mensajes médicos o legales, ni para moderación o decisiones que afecten al acceso de una persona a un servicio.
- No debe aplicarse a chats privados sin consentimiento de las personas implicadas.
- Riesgo de sesgo y alucinación: al ser un clasificador discriminativo no genera texto libre, pero puede asignar etiquetas erróneas de estado de ánimo con consecuencias en la atención al cliente; la model card insiste en mantener a una persona en el bucle.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base XLM-RoBERTa-base tiene su propia licencia que conviene revisar.
- No se han publicado métricas de calibración ni análisis de sesgos demográficos o dialectales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdurrafaykhann123/roman-urdu-bakery-classifier
- Repositorio de código, pipeline de datos y evaluación: https://github.com/abdurrafaykhann/roman-urdu-classifier
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Dataset UCI Roman Urdu Data Set (CC BY 4.0): no disponible enlace directo en la información proporcionada.
