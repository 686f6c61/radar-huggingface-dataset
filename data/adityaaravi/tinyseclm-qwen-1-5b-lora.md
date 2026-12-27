# adityaaravi/TinySecLM-Qwen-1.5B-LoRA

## Resumen
TinySecLM-Qwen-1.5B-LoRA es un adaptador PEFT (LoRA) desarrollado por adityaaravi para clasificar correos electrónicos en phishing frente a legítimos, construido sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. El proyecto TinySecLM estudia cuánto tamaño puede reducirse un detector de phishing sin perder el contexto que hace sospechoso a un mensaje, evaluando correo, SMS y conversaciones cortas, y midiendo los compromisos en un iPhone.

El adaptador se entrenó con actualizaciones de baja posición en las capas de atención sobre la base congelada cuantizada en NF4. Según la model card, el afinamiento elevó la precisión del 65,30 % al 96,08 % sobre 5.000 correos de validación y redujo la tasa de falsos positivos del 60,04 % al 3,96 %. El paquete contiene únicamente el adaptador y requiere cargar por separado la base original y el tokenizador en la revisión fijada 989aa7980e4cf806f80c7fef2b1adb7bc71aa306.

Su relevancia radica en el enfoque de detección de phishing en el extremo (on-device) con un modelo de 1,5B parámetros y cuantización de 4 bits, lo que permite ejecutar la inferencia en hardware móvil o Apple Silicon, aunque el resultado debe tratarse como una clasificación meramente consultiva.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de Qwen2.5 (modelo base) con adaptador LoRA en capas de atención |
| Parametros totales | 1.500 millones (modelo base Qwen2.5-1.5B-Instruct); el adaptador LoRA es un subconjunto de rango bajo, tamaño exacto no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (estándar del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | Base en NF4 con doble cuantización (bitsandbytes); también evaluado con base densa FP16/BF16 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento
El modelo usa el backbone Qwen2.5-1.5B-Instruct congelado y solo entrena actualizaciones de baja posición (LoRA) sobre las capas de atención, lo que mantiene el número de parámetros entrenables reducido. La base se carga en 4 bits con cuantización NF4 y doble cuantización (bitsandbytes). El entrenamiento está orientado a una tarea de clasificación binaria de phishing que devuelve un JSON con las claves `label` (benign o phishing) y `risk_score` (entre 0 y 1), usando plantillas de prompt incluidas en el repositorio (por ejemplo, `phishing_binary_v1.txt`).

La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se usó RLHF o DPO. Indica que el adaptador seleccionado se entrenó sobre la base NF4 y que se comparó con una alternativa de base densa fusionada, que solo alcanzó 94,26 % de precisión con 9,60 % de falsos positivos, por lo que los resultados presentados exigen la base NF4 original. La decodificación empleada en la evaluación fue greedy con hasta 128 tokens generados.

## Capacidades
- Clasificación binaria de phishing frente a correo legítimo, con salida JSON estructurada (`label` y `risk_score`).
- Generación de texto y seguimiento de instrucciones heredados del modelo base Qwen2.5-1.5B-Instruct.
- Evaluación de mensajes de correo, SMS y conversaciones cortas (según la descripción del proyecto TinySecLM).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible de forma específica; el adaptador está enfocado a clasificación.
- Capacidades multilingües: limitadas al inglés según la etiqueta `language`.
- Capacidad especial: modo de inferencia one-shot por mensaje para respuestas JSON fiables en Apple Silicon; los lotes de longitud mixta produjeron respuestas malformadas en las pruebas del autor.

## Casos de uso
- Filtrado de correo empresarial en local: el modelo clasifica cada mensaje como benigno o phishing con un `risk_score`, usando la base NF4 para caber en GPUs modestas o Apple Silicon y evitar enviar correos a servicios externos.
- Detección de SMS fraudulentos en dispositivos móviles: el proyecto incluye una demo en iPhone y el tamaño de 1,5B en 4 bits permite ejecución en el extremo sin depender de la nube.
- Análisis de correo archivado tras un incidente: procesar buzones históricos por lotes en una GPU NVIDIA L4 para priorizar mensajes de alto riesgo antes de la revisión humana.
- Asistente de triaje para mesas de ayuda: integrar el modelo en la bandeja de entrada para mostrar una etiqueta y un `risk_score` al agente, manteniendo la decisión final en manos humanas.
- Investigación en seguridad y evaluación de modelos pequeños: el repositorio TinySecLM y las tablas de validación sirven como referencia para estudiar el compromiso entre tamaño del modelo y capacidad de detección.
- Generación de alertas en pipelines de correo: consumir la salida JSON en sistemas de monitorización y enviar a revisión manual cualquier respuesta malformada o con `risk_score` elevado.
- Detección en flujos de mensajería corta: el modelo base puede aplicarse a conversaciones breves, útil en chats o SMS, siempre que se valide el comportamiento fuera del dominio de correo.

## Benchmarks y rendimiento
El autor publica resultados de validación sobre 5.000 correos equilibrados del conjunto MeAJOR, usando greedy decoding con hasta 128 tokens generados y base NF4 en NVIDIA L4:

| Conjunto | Muestras | Accuracy | Precision | Recall | F1 | FPR | FNR | Válidos |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MeAJOR email | 5000 | 96,08 % | 96,04 % | 96,12 % | 0,9608 | 3,96 % | 3,88 % | 5000/5000 |

Evaluación externa sobre 64 correos de phishing del archivo de José Nazario (2023) y 64 correos legítimos de Apache SpamAssassin `easy_ham_2`, usando base densa FP16 en Metal y hasta 64 tokens generados:

| Conjunto | Muestras | Accuracy | Precision | Recall | F1 | FPR | FNR | Válidos |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Archivo Nazario + SpamAssassin | 128 | 85,16 % | 86,89 % | 82,81 % | 0,8480 | 12,50 % | 17,19 % | 128/128 |

Comparativa interna del adaptador: la base densa fusionada alcanzó 94,26 % de precisión con 9,60 % de FPR, por debajo del 96,08 % y 3,96 % del adaptador sobre NF4.

## Requisitos de hardware
- VRAM estimada para inferencia: el modelo base tiene 1,5B parámetros; en NF4 con doble cuantización el peso ronda los 1-2 GB, y en FP16/BF16 denso, alrededor de 3 GB, más la caché KV.
- GPU recomendadas: NVIDIA L4 (usada por el autor para la evaluación de 5.000 correos); cualquier GPU CUDA con soporte BF16 es válida para la base NF4.
- Cabe en GPU de consumo: sí, en tarjetas con 4-8 GB de VRAM (por ejemplo, RTX 3050/4060 o superiores) para cuantización NF4; también en Apple Silicon con Metal en FP16/BF16.
- Opciones de despliegue: peft + transformers con bitsandbytes (NF4) en CUDA; en Apple Silicon, inferencia densa FP16/BF16 en Metal. No se documentan vLLM, llama.cpp ni Ollama para este adaptador.
- Latencia y throughput: no disponibles de forma numérica; la model card advierte que en Apple Silicon la inferencia densa exige un prompt cada vez y que los lotes de longitud mixta producen JSON malformado.

## Comparativa con modelos similares
| Modelo | Parámetros | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| TinySecLM-Qwen-1.5B-LoRA | 1,5B (base) | LoRA para phishing, JSON con etiqueta y riesgo | apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | Modelo base instructivo general | no disponible en la información | Hugging Face (base requerida) |
| Alternativas específicas de detección de phishing con LLM | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información proporcionada modelos comparables directamente de la misma categoría (detección de phishing con LLM pequeño y adaptador LoRA).

## Limitaciones y advertencias
- Los resultados de validación no garantizan el rendimiento en una bandeja de entrada real: campañas actuales, contexto del remitente, ausencia de historial, redacción adversarial y cambios de idioma pueden alterar la clasificación.
- El resultado es una clasificación consultiva; nunca debe usarse una predicción aislada para bloquear un mensaje, autorizar un pago o confiar en un enlace.
- Una clasificación como benigno no descarta un fraude; la revisión humana es obligatoria.
- Riesgo de alucinación y de respuestas JSON malformadas: el autor recomienda rechazar o tratar como inconclusos los casos con excepciones o salidas inválidas, y en Apple Silicon procesar un único prompt cada vez.
- El `risk_score` descrito en la model card está truncado en la información disponible; no se conoce su interpretación completa más allá del rango 0-1.
- Privacidad: el modelo puede retener información de entrenamiento; se recomienda inferencia local con consentimiento y evitar registrar mensajes o salidas.
- La evaluación externa mezcla clases de fuentes y periodos distintos, por lo que las cifras pueden reflejar diferencias de estilo de escritura más que capacidad real de detección.
- Licencia Apache 2.0: permite uso comercial, pero no se documenta si el autor impone restricciones adicionales en el repositorio GitHub ni mecanismos de uso responsable.
- Soporte lingüístico limitado al inglés según las etiquetas del modelo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/adityaaravi/TinySecLM-Qwen-1.5B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct/tree/989aa7980e4cf806f80c7fef2b1adb7bc71aa306
- Repositorio GitHub: https://github.com/AdityaaRavi/TinySecLM
- Sitio del proyecto: https://adityaaravi.com/TinySecLM/
- Resultados de investigación: https://adityaaravi.com/TinySecLM/#training
- Demo en iPhone: https://adityaaravi.com/TinySecLM/#phone
- Comparación de cuantización: https://github.com/AdityaaRavi/TinySecLM/blob/main/docs/quantization.md
- Archivo de phishing de José Nazario: https://monkey.org/~jose/phishing/
- Corpus Apache SpamAssassin: https://spamassassin.apache.org/old/publiccorpus/
