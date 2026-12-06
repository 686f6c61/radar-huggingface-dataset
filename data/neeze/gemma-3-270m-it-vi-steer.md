# Neeze/gemma-3-270m-it-vi-steer

## Resumen

Neeze/gemma-3-270m-it-vi-steer es una modificación por edición de pesos del modelo google/gemma-3-270m-it, publicada por el usuario Neeze. No se trata de un fine-tuning ni de un entrenamiento: el autor ha modificado manualmente 640 valores numéricos de los pesos para alterar un comportamiento concreto, la obediencia a la instrucción de responder en vietnamita. El problema que aborda es que el modelo base ignora con frecuencia la petición de responder en vietnamita y contesta en inglés.

La modificación toma el "hábito" de seguir instrucciones en vietnamita de un modelo mayor, LiquidAI/LFM3-1.7B, unas seis veces más grande, y lo transfiere a los pesos de Gemma 270M mediante una técnica de edición de pesos que el autor describe como "programación de pesos". Según la model card, la tasa de respuesta en vietnamita cuando se pide explícitamente sube de aproximadamente el 63 % al 70 % sobre una muestra de 300 preguntas.

Es relevante como experimento de investigación sobre edición de pesos y transferencia de comportamiento entre modelos de distinto tamaño, no como modelo de producción. El modelo conserva la arquitectura, el conocimiento y las capacidades del Gemma 3 270M original; solo cambia una tendencia de comportamiento. Requiere `trust_remote_code=True` porque los valores editados se aplican mediante un fichero de código corto incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (gemma3_text) |
| Parametros totales | 268.098.816 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors, con codigo personalizado (`modeling_gemma3_vi.py`) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-270m-it, un transformer decoder-only de la familia Gemma 3 con 268 millones de parámetros, en su variante instruction-tuned. Sobre esa base no se ha realizado ningún entrenamiento ni fine-tuning: la modificación consiste en la edición directa de 640 valores numéricos de los pesos, aplicados mediante un fichero de código corto (`modeling_gemma3_vi.py`) que se carga con `trust_remote_code=True`.

El procedimiento, según describe el autor, consiste en extraer el comportamiento de seguimiento de instrucciones en vietnamita de LiquidAI/LFM3-1.7B (un modelo aproximadamente seis veces mayor), "traducirlo" al espacio de pesos de Gemma 270M y sumarlo directamente a los pesos. No se especifican en la información disponible los detalles del dataset de evaluación ni la metodología exacta de la transferencia más allá de la referencia al artículo del autor. Los pesos base se cargaron desde el espejo unsloth/gemma-3-270m-it de google/gemma-3-270m-it.

## Capacidades

- Generación de texto conversacional en inglés y vietnamita, heredada del Gemma 3 270M instruction-tuned.
- Mayor tasa de seguimiento de la instrucción explícita de responder en vietnamita: del orden del 63 % al 70 % según la medición del autor sobre 300 preguntas en inglés con la instrucción adjunta.
- No fuerza el cambio de idioma: si se pregunta en inglés sin pedir vietnamita, el modelo responde en inglés como el original.
- El autor recomienda colocar la instrucción "Hãy trả lời bằng tiếng Việt" (responde en vietnamita) al final de la pregunta para mayor efectividad.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido para esta variante concreta.

## Casos de uso

- Experimentación en edición de pesos: sirve como caso práctico para estudiar cómo un cambio de 640 valores numéricos altera un comportamiento medible sin reentrenar, útil en investigación sobre interpretabilidad y control de modelos.
- Transferencia de comportamiento entre escalas: permite reproducir y analizar la técnica de trasladar un hábito de un modelo de 1.700 millones de parámetros a uno de 268 millones, como base para experimentos similares con otros idiomas o instrucciones.
- Evaluación de robustez multilingüe: útil para medir la sensibilidad de modelos pequeños a instrucciones de idioma y comparar curvas de obediencia antes y después de la edición.
- Docencia y divulgación: ejemplo didáctico de que el comportamiento de un modelo puede modificarse sin pipeline de entrenamiento, adecuado para talleres sobre mecánica interna de transformers.
- Pruebas de protocolo de carga con código remoto: permite validar flujos de despliegue que requieren `trust_remote_code=True` y verificar la integración con transformers y text-generation-inference en entornos controlados.
- Prototipado de asistentes en vietnamita de bajo coste: para demos internas donde el requisito es que el modelo respete la instrucción de idioma con más frecuencia que el base, aceptando las limitaciones de conocimiento de un modelo de 270M.

## Benchmarks y rendimiento

Los únicos datos publicados por el autor en la model card son los siguientes:

| Metrica | Gemma 3 270M-it original | Esta variante |
|---|---|---|
| Respuesta en vietnamita con instruccion explicita (300 preguntas en ingles) | ~63 % | ~70 % |
| Conocimiento general (aprox. 250 preguntas) | referencia | ~4 errores adicionales sobre 250 |
| Seguimiento de instrucciones (45 preguntas) | referencia | ~1 error adicional sobre 45 |
| Otras dos pruebas de capacidad | referencia | sin cambios apreciables |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,6 GB en precisión completa (fp32) para los 268 millones de parámetros; aproximadamente 0,3 GB en fp16/bf16 y menos de 0,2 GB en cuantización de 4 bits, aunque no se documentan ficheros GGUF ni cuantizaciones oficiales en el repositorio.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en GTX 1660, RTX 3060, RTX 4060, RTX 4090 y en GPUs de datacenter como A100 o H100 sin aprovechar su capacidad.
- Cabe en GPU consumer y también en CPU para inferencia de baja concurrencia.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requisito del autor); la model card menciona compatibilidad con text-generation-inference y endpoints, pero la carga con código remoto debe validarse en cada entorno. No se documentan instrucciones para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Neeze/gemma-3-270m-it-vi-steer | 268 M | no disponible | vi, en | Gemma Terms of Use | Edicion de 640 pesos, requiere `trust_remote_code` |
| google/gemma-3-270m-it | 268 M | no disponible | multilingue | Gemma Terms of Use | Modelo base sin editar; ~63 % de obediencia al vietnamita |
| LiquidAI/LFM3-1.7B | ~1.700 M | no disponible | multilingue | no disponible en la informacion proporcionada | Fuente del comportamiento transferido; ~6 veces mayor |

## Limitaciones y advertencias

- La edición solo cambia un hábito de comportamiento; no mejora el conocimiento ni la calidad de redacción respecto a Gemma 3 270M, que sigue siendo un modelo muy pequeño y propenso a mezclar palabras en inglés.
- El propio autor reporta un posible coste en otras capacidades: aproximadamente 4 errores adicionales sobre 250 preguntas de conocimiento general y 1 sobre 45 de seguimiento de instrucciones, aunque señala que las diferencias son pequeñas y no concluyentes.
- Riesgo de alucinación inherente al modelo base de 270 millones de parámetros, agravado por su escaso conocimiento factual.
- La ganancia de obediencia al vietnamita es modesta (del orden de 7 puntos porcentuales) y medida sobre una muestra limitada de 300 preguntas; no hay validación independiente.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor del repositorio; debe auditarse `modeling_gemma3_vi.py` antes de usarlo en entornos sensibles.
- Licencia Gemma Terms of Use y Gemma Prohibited Use Policy: el uso comercial está sujeto a dichos términos y a las restricciones de uso prohibido de Google.
- El autor califica el modelo como experimento personal y desaconseja su uso para tareas importantes.
- No se documentan sesgos específicos más allá de los heredados del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Neeze/gemma-3-270m-it-vi-steer
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Espejo de pesos base: https://huggingface.co/unsloth/gemma-3-270m-it
- Modelo fuente del comportamiento transferido: https://huggingface.co/LiquidAI/LFM3-1.7B
- Articulo del autor sobre la tecnica: https://neeze.github.io/docs/practical-ai/weight-programming-lfm3-to-gemma/
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
