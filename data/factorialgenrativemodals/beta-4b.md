# FactorialGenrativeModals/beta-4b

## Resumen

Beta 4B es un modelo de lenguaje de 4.205.751.296 parámetros distribuido en formato GGUF ternario (Q2_0), desarrollado por FactorialGenrativeModals. No se trata de un modelo original, sino de una redistribución renombrada del modelo base prism-ml/Ternary-Bonsai-2-4B-gguf, publicado bajo licencia Apache 2.0, con un system prompt personalizado y unos valores de inferencia modificados para priorizar la velocidad. El autor lo presenta explícitamente como un derivado sin afiliación con Prism ML.

El modelo está pensado como asistente general de 4B parámetros para razonamiento cotidiano, redacción y ayuda con código. Su rasgo diferencial es la cuantización ternaria (2 bits por peso), que reduce drásticamente el tamaño de los pesos (repo de 1,6 GB) a costa de calidad. El modelo base soporta hasta 262K tokens de contexto, aunque la configuración distribuida limita la ventana a 4.096 tokens para acelerar la inferencia.

Es relevante ahora porque demuestra un patrón habitual en el ecosistema open source: redistribuciones con identidad y prompts propios sobre pesos ajenos, optimizadas para ejecución local en CPU y en hardware modesto mediante Ollama y llama.cpp. No obstante, el propio autor advierte de que los modelos pequeños con cuantización agresiva no son fiables factualmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de Ternary-Bonsai-2-4B; renderer/parser qwen3.5) |
| Parametros totales | 4.205.751.296 (4,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262K en el modelo base; 4.096 tokens en los defaults distribuidos |
| Tipos de cuantizacion | Q2_0 (ternaria, 2 bits); no se aplicó cuantización adicional |
| Idiomas soportados | no disponible (los tags mencionan "greek", sin detalle de cobertura) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (beta-4b-Q2_0.gguf + mmproj.gguf para visión) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base (si es un transformer denso, MoE u otra variante), ni sobre el volumen de tokens de entrenamiento, la composición del dataset o si hubo fases de RLHF o DPO. Lo único documentado es que el modelo base es Ternary-Bonsai-2-4B, que emplea pesos ternarios Q2_0 y que el runtime utiliza el renderer y parser de qwen3.5, lo que sugiere compatibilidad con el formato de chat y las etiquetas think de esa familia.

La innovación técnica de esta distribución no está en el entrenamiento, sino en la inferencia: el autor desactiva el modo de razonamiento extendido por defecto (think: false / --hidethinking), limita el contexto a 4.096 tokens, aplica temperatura baja y un tope de num_predict, y usa un system prompt conciso para reducir el coste de procesamiento del prompt. El objetivo es maximizar tokens por segundo en CPU, no la calidad.

## Capacidades

- Generación de texto general: razonamiento cotidiano, redacción y respuestas conversacionales.
- Ayuda con código: genera funciones sencillas (por ejemplo, una función Python que suma una lista).
- Aritmética básica: resuelve operaciones simples como 17*23, aunque con fiabilidad limitada por la cuantización ternaria.
- Visión: soportada mediante el proyector mmproj.gguf y un runtime compatible.
- Tool use / function calling: indicado en la model card como capacidad disponible.
- Modo de razonamiento extendido (etiquetas think): presente en el modelo base, desactivado por defecto en esta distribución.
- Identidad configurada: responde como Beta 4B e instruido para no atribuirse ser Qwen, ChatGPT u otro modelo.
- Capacidades multilingües: no disponible (sin detalle de idiomas cubiertos).

## Casos de uso

- Asistente local en CPU: desplegado con Ollama o llama.cpp en equipos sin GPU, gracias a sus 1,6 GB de pesos ternarios y a los defaults orientados a velocidad (4.096 tokens de contexto).
- Prototipado rápido de chatbots: permite validar flujos conversacionales multi-turno con un coste de hardware mínimo antes de migrar a un modelo mayor.
- Generación de snippets de código simples: útil para autocompletar funciones triviales o ejemplos didácticos en entornos con recursos limitados.
- Pruebas de pipelines con tool calling: sirve para verificar la integración de function calling en un runtime antes de pasar a producción con un modelo más capaz.
- Experimentación con cuantización ternaria: caso de estudio para investigadores que evalúan el equilibrio calidad/tamaño de los pesos Q2_0 en tareas factuales y aritméticas.
- Procesamiento de imágenes en local: con mmproj.gguf y un runtime compatible, permite describir o interpretar imágenes en escenarios de baja exigencia.
- Educación y demos: modelo ligero para talleres sobre inferencia local, GGUF y Ollama sin necesidad de GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí documenta mediciones locales en CPU con el razonamiento desactivado:

| Prompt | Resultado | Velocidad |
|---|---|---|
| Who are you? Answer in one sentence. | "I am Ada 4B, a general assistant designed for balanced every" | 21,7 tok/s |
| What is 17*23? Answer with the number only. | "391" | 34,2 tok/s |
| What is the capital of France? One word. | "Paris" | 47,0 tok/s |
| Write a Python function that returns the sum of a list. | "python def sum_list(lst): return sum(lst)" | 27,8 tok/s |

Nota: en la primera prueba el modelo se identifica como "Ada 4B" en lugar de Beta 4B, lo que evidencia que el system prompt no garantiza el cumplimiento de la identidad configurada.

## Requisitos de hardware

- VRAM estimada: los pesos ternarios ocupan aproximadamente 1,6 GB, por lo que la inferencia completa cabe en menos de 3 GB de memoria considerando overhead de contexto y runtime.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más (por ejemplo, GTX 1650, RTX 3050, RTX 4060); también funciona en CPU pura, como demuestran las mediciones del autor.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna de gama baja o media.
- Opciones de despliegue: Ollama (requiere versión 0.40.6+), llama.cpp (build reciente con soporte qwen3.5 / ternary Bonsai). vLLM y TGI no están documentados para este formato GGUF ternario.
- Latencia y throughput estimados: 21,7 a 47,0 tok/s en CPU según la tarea, con razonamiento desactivado y contexto de 4.096 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Beta 4B (este) | 4,2B | 4.096 (default) / 262K (base) | Q2_0 ternaria | Apache 2.0 | GGUF en HF |
| prism-ml/Ternary-Bonsai-2-4B-gguf | 4,2B | 262K | Q2_0 ternaria | Apache 2.0 | GGUF en HF |
| Modelos densos de 4B en FP16/INT4 (familia genérica) | ~4B | variable | FP16 / INT4 | variable | variable |

La comparación directa más relevante es con su propio modelo base: comparten pesos, pero Beta 4B añade un system prompt propio, reduce el contexto por defecto y desactiva el razonamiento extendido. No se dispone de datos de benchmarks que permitan comparar su calidad frente a otros modelos de 4B.

## Limitaciones y advertencias

- La cuantización ternaria de 2 bits sacrifica calidad: se esperan errores factuales y aritméticos, especialmente en modelos pequeños.
- El system prompt fija identidad y estilo, pero no hace fiable al modelo; en las pruebas se autonombra "Ada 4B".
- La ventana de contexto efectiva distribuida es de 4.096 tokens, muy inferior a los 262K del modelo base.
- La visión requiere mmproj.gguf y un runtime compatible; no funciona en todos los despliegues.
- Los datos de velocidad provienen de una única máquina en CPU y variarán según el hardware.
- Es una redistribución no afiliada a Prism ML; conviene revisar LICENSE y NOTICE antes de usarla en producción.
- Licencia Apache 2.0: permite uso comercial, pero exige mantener la atribución y el aviso de cambios.
- No hay información sobre sesgos, cobertura de idiomas ni evaluación de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FactorialGenrativeModals/beta-4b
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-4B-gguf
- Ollama: https://ollama.com
- llama.cpp: https://github.com/ggml-org/llama.cpp
