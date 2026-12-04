# dfordebarati/email-sentiment-roberta

## Resumen

Email sentiment (RoBERTa) es un modelo de clasificación de texto desarrollado por el usuario dfordebarati como parte de su proyecto de fin de carrera. Su función es leer un correo electrónico de trabajo y etiquetar su tono como negativo, neutro o positivo. Se trata de un fine-tuning del modelo cardiffnlp/twitter-roberta-base-sentiment-latest, un RoBERTa entrenado originalmente con tuits en inglés, adaptado ahora al dominio del correo laboral.

El modelo parte de una arquitectura RoBERTa base con 124,6 millones de parámetros totales, de los cuales solo se entrenaron 28,9 millones (las cuatro capas superiores del transformer y la cabeza de clasificación), manteniendo congeladas las capas inferiores. Esta decisión de diseño permite entrenar en CPU de portátil en menos de un minuto y conserva el conocimiento del inglés que el modelo base ya poseía.

Es relevante por su enfoque práctico y ligero: demuestra cómo un ajuste fino mínimo sobre un modelo preentrenado puede mejorar sustancialmente una tarea concreta (de 78,8% a 88,8% de accuracy) con un conjunto de datos muy reducido (169 correos). Su utilidad principal es la integración en sistemas de análisis de correo que necesiten detectar el tono de los mensajes de forma rápida y local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa base (transformer encoder), fine-tuning parcial |
| Parametros totales | 124.647.939 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (truncado) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un RoBERTa base adaptado mediante fine-tuning parcial. Se congelaron las capas inferiores del encoder y solo se entrenaron las cuatro capas superiores junto con la cabeza de clasificación, lo que supone 28,9 millones de parámetros entrenables de los 124,6 millones totales. El entrenamiento se realizó sobre 169 correos electrónicos de trabajo etiquetados (143 para entrenamiento y 26 para validación), con 6 épocas, tamaño de lote 8, tasa de aprendizaje 3e-5, longitud máxima de 128 tokens y semilla 42. Se seleccionó la época con mejor macro-F1 de validación (época 3).

No se menciona el uso de RLHF, DPO ni técnicas de alineación adicionales. La innovación destacable es la eficiencia del proceso: al congelar las capas inferiores, el entrenamiento se completa en menos de un minuto en CPU de portátil, lo que lo hace accesible para proyectos con recursos limitados.

## Capacidades

- Clasificación de sentimiento en tres clases: negativo, neutro y positivo.
- Especializado en correos electrónicos de trabajo en inglés.
- Detección mejorada de sarcasmo (según la model card, pasa de acertar 1 de 6 a acertar 6 de 6 en el conjunto de prueba).
- Mejora en correos sutiles (de 16 a 18 aciertos de 25).
- Integración sencilla mediante el pipeline de transformers.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.
- No dispone de modo de razonamiento (thinking mode), visión ni audio.

## Casos de uso

- Triaje automático de bandeja de entrada: clasificar el tono de los correos entrantes para priorizar mensajes negativos o urgentes, usando la etiqueta de sentimiento como señal en un sistema de gestión de correo.
- Análisis de satisfacción de clientes: procesar correos de soporte o reclamaciones para detectar tono negativo y enrutarlos a equipos especializados, aprovechando la mejora en detección de sarcasmo.
- Monitorización de clima laboral: analizar comunicaciones internas (con las debidas garantías de privacidad) para identificar tendencias de tono en equipos o departamentos.
- Enriquecimiento de CRM: etiquetar automáticamente el sentimiento de los correos asociados a contactos o cuentas, alimentando informes de relación con clientes.
- Filtrado de correo no deseado o malicioso: combinar la señal de sentimiento con otras para detectar mensajes agresivos o amenazantes en entornos corporativos.
- Prototipado rápido y educación: servir como ejemplo de fine-tuning eficiente sobre un modelo preentrenado para proyectos académicos o pruebas de concepto en CPU, gracias a su bajo coste de entrenamiento e inferencia.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 80 correos de prueba no vistos durante el entrenamiento (26 positivos, 27 neutros, 27 negativos):

| Modelo | Accuracy | Macro-F1 |
|---|---|---|
| Modelo base (cardiffnlp/twitter-roberta-base-sentiment-latest) | 78,8% | 0,787 |
| Este modelo | 88,8% | 0,888 |

Desglose adicional según la model card: en sarcasmo, el modelo base acertó 1 de 6 y este modelo 6 de 6; en correos sutiles, pasó de 16 a 18 aciertos de 25.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (124,6 M de parámetros), aproximadamente 0,5 GB en el repositorio; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; funciona también en CPU sin problema.
- Cabe en GPU consumer: sí, en cualquier modelo (GTX 1050, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: transformers (pipeline), text-embeddings-inference (según tags), endpoints compatibles; también es viable exportar a ONNX o cuantizar para llama.cpp/Ollama si se convierte el formato.
- Latencia y throughput: no se han publicado datos concretos; por el tamaño del modelo, la inferencia es de milisegundos en GPU y de decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy (test propio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dfordebarati/email-sentiment-roberta | 124,6 M | 128 tokens | 88,8% | cc-by-4.0 | Hugging Face |
| cardiffnlp/twitter-roberta-base-sentiment-latest (base) | ~125 M | 128 tokens | 78,8% | no disponible en la informacion | Hugging Face |
| Modelos de sentimiento genéricos (p. ej. bert-base-multilingual-uncased-sentiment) | ~178 M | 512 tokens | no disponible | no disponible | Hugging Face |

La comparación directa con el modelo base es la más relevante: el fine-tuning aporta una mejora de 10 puntos porcentuales en accuracy y de 0,101 en macro-F1 sobre el conjunto de prueba del autor, a costa de especializarse en correo laboral y perder generalidad fuera de ese dominio.

## Limitaciones y advertencias

- El conjunto de entrenamiento es muy reducido (169 correos), lo que limita la robustez y generalización.
- Los correos de entrenamiento y prueba fueron escritos por la misma persona, por lo que el conjunto de prueba comparte su estilo; se espera una precisión menor en una bandeja de entrada real.
- Solo inglés; cualquier texto en otro idioma no está soportado.
- Longitud máxima de 128 tokens: los correos más largos se truncan y pierden información.
- Riesgo de alucinación no aplica de forma directa (es clasificación, no generación), pero sí de clasificaciones erróneas en tonos ambiguos o contextos no vistos.
- Sesgos potenciales heredados del modelo base entrenado con tuits (registro informal, jerga de redes sociales) que pueden no alinearse con el registro del correo laboral.
- Licencia cc-by-4.0: permite uso comercial con atribución; conviene revisar los términos de la licencia del modelo base, no detallada en la información disponible.
- Para producción, se recomienda validar con un conjunto de prueba propio y representativo antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dfordebarati/email-sentiment-roberta
- Modelo base: https://huggingface.co/cardiffnlp/twitter-roberta-base-sentiment-latest
