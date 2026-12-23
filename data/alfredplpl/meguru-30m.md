# alfredplpl/Meguru-30M

## Resumen

Meguru-30M es un modelo de lenguaje causal experimental de 29,1 millones de parámetros, desarrollado por alfredplpl y publicado en Hugging Face con licencia MIT. Está especializado en diálogo conversacional en japonés y se construye sobre una arquitectura Looped Transformer con pesos compartidos: 6 capas físicas que se aplican en 10 bucles, lo que equivale a 42 capas efectivas con una dimensión oculta de 512.

El modelo combina un preentrenamiento sobre el corpus japonés ClimbMix-Ja con un ajuste supervisado (SFT) sobre el dataset RealPersonaChat, reformateado y con enmascarado de roles, sin metadatos de persona. Su relevancia radica en explorar el paradigma de los transformers con bucles y pesos compartidos en el régimen de modelos muy pequeños (menos de 30M de parámetros), un área de investigación activa para reducir el coste de inferencia manteniendo capacidad efectiva.

Se trata de un prototipo de investigación, no de un modelo listo para producción: no es compatible con `AutoModel` de Transformers, requiere código PyTorch personalizado y tiene una ventana de contexto de solo 512 tokens. Su tamaño de repositorio es de 0,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer con pesos compartidos (6 capas fisicas, 10 bucles, 42 capas efectivas) |
| Parametros totales | 29.126.144 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | Japones (ja) |
| Licencia | MIT |
| Formato de pesos | Safetensors (PyTorch) |

## Arquitectura y entrenamiento

Meguru-30M emplea un Looped Transformer en el que un bloque de 6 capas fisicas se reutiliza en 10 iteraciones, logrando 42 capas efectivas con solo 29,1M de parametros unicos. La dimension oculta es de 512 y el vocabulario de 20.000 tokens. Esta compartición de pesos reduce el numero de parametros almacenados mientras aumenta la profundidad computacional efectiva, una tecnica inspirada en los trabajos sobre transformers recurrentes y de profundidad adaptativa.

El entrenamiento consta de dos fases: un preentrenamiento sobre ClimbMix-Ja (licencia ODC-BY) y un ajuste supervisado sobre nu-dialogue/real-persona-chat (CC BY-SA 4.0, revision 28d0b6b3865b29cabc26c230a2db37cdf315e937), con los turnos de dialogo reformateados y enmascarados por rol y sin usar metadatos de persona. La fase de SFT se ejecuto durante 6.115 pasos de optimizador. No se documenta el número de tokens de preentrenamiento ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en japones, orientada a diálogo multi-turno.
- Modelo causal de lenguaje (pipeline `text-generation`).
- Ajuste específico para diálogo con estilo de persona real (RealPersonaChat).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento (etiquetas think), visión ni audio.
- Capacidad multilingüe limitada al japones según los metadatos.

## Casos de uso

- Prototipado de chatbots conversacionales en japones: el modelo puede generar respuestas de diálogo en contextos de hasta 512 tokens, adecuado para experimentos académicos sobre modelos pequeños antes de escalar a modelos mayores.
- Investigación en arquitecturas looped: sirve como banco de pruebas reproducible (29M de parámetros, código PyTorch incluido) para estudiar el efecto del número de bucles y la compartición de pesos en la calidad del diálogo.
- Generación de respuestas en entornos con recursos muy limitados: al caber en CPU y ocupar 0,1 GB, puede ejecutarse en dispositivos sin GPU para demos locales y pruebas de concepto.
- Evaluación de datasets de diálogo: permite medir de forma rápida cómo afecta el reformateo y el enmascarado de roles de RealPersonaChat al rendimiento en un modelo pequeño.
- Educación y divulgación: ejemplo didáctico de implementación de un transformer con bucles y de un pipeline SFT completo en japonés.
- Generación de diálogos sintéticos para aumento de datos en tareas de conversación en japones, siempre con revisión humana dada la calidad limitada del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (29,1M de parámetros en FP32 ≈ 116 MB de pesos); en la practica cabe en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; el autor documenta ejecución en CPU (`device="cpu"`). Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es mas que suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier modelo, e incluso en CPU.
- Opciones de despliegue: el modelo no es un `AutoModel` estandar de Transformers; se carga con el codigo personalizado `modeling_meguru.py` incluido en el repositorio (`Meguru.from_directory`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas para este modelo. Como referencia estructural, se compara con otros modelos pequenos de diálogo en japones, aunque no hay metricas verificables en la informacion proporcionada:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Meguru-30M | 29,1M | 512 | MIT | Hugging Face, codigo PyTorch personalizado |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Prototipo de investigación: el propio autor advierte de que no es una fuente fiable de información factual ni de consejo médico.
- Riesgo de alucinación: puede inventar experiencias personales, repetir texto y malinterpretar el contexto.
- Contexto muy limitado: 512 tokens restringen conversaciones largas y el seguimiento de instrucciones complejas.
- Solo japones: no se documenta capacidad en otros idiomas.
- Sesgos y seguridad: no se ha realizado una evaluación exhaustiva de seguridad ni de calidad; puede producir salidas inapropiadas.
- Uso indebido: no debe emplearse para identificar o suplantar a hablantes reales.
- Licencia: MIT para el modelo, pero el dataset de SFT (RealPersonaChat) es CC BY-SA 4.0 y el corpus de preentrenamiento (ClimbMix-Ja) es ODC-BY; conviene revisar las obligaciones de atribución y compartición derivadas de los datos.
- Integración: al no ser compatible con `AutoModel`, requiere cargar codigo personalizado, lo que complica su integración en pipelines estándar de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alfredplpl/Meguru-30M
- Dataset de preentrenamiento ClimbMix-Ja: https://huggingface.co/datasets/KantaHayashiAI/ClimbMix-Ja
- Dataset de SFT RealPersonaChat (repositorio): https://github.com/nu-dialogue/real-persona-chat
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
