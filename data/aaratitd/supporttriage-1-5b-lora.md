# Aaratitd/supporttriage-1.5b-lora

## Resumen

SupportTriage-1.5B es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base Qwen2.5-1.5B-Instruct, desarrollado por el usuario Aaratitd. Su propósito es concreto: clasificar tickets de atención al cliente devolviendo un objeto JSON con una categoría (billing, technical, account, shipping u other) y un nivel de urgencia (low, medium o high). Acepta tickets en inglés, hindi e hinglish, lo que lo hace relevante para entornos de soporte con tráfico multilingüe del sur de Asia.

El modelo no es un modelo de propósito general, sino un adaptador de tarea muy especializado. El repositorio pesa unos 0,1 GB, lo que corresponde únicamente a los pesos del adaptador, no al modelo base. La arquitectura subyacente es la de Qwen2.5-1.5B-Instruct: un transformer decoder-only de 1.500 millones de parámetros con una ventana de contexto de 32.768 tokens (según la documentación de Qwen2.5).

Su relevancia actual reside en la economía de recursos: se puede entrenar y ejecutar en una GPU gratuita de Colab (T4) y ofrece una mejora medible frente al modelo base con un prompt corto, lo que demuestra que un ajuste fino pequeño y bien dirigido puede superar a un prompt engineering extenso en tareas de clasificación estructurada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (Qwen2.5-1.5B-Instruct) |
| Parámetros totales | 1.500 millones (modelo base); adaptador LoRA de rango 16 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5) |
| Tipos de cuantización | Base en 4-bit NF4 (QLoRA); el adaptador se puede fusionar y cuantizar a GGUF/AWQ según herramientas externas |
| Idiomas soportados | Inglés, hindi e hinglish (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only con atención causal estándar, sin innovaciones de atención lineal ni SSM. El entrenamiento utilizó QLoRA con cuantización 4-bit NF4 del modelo base, rango LoRA 16, alpha 32, aplicado a todas las proyecciones de atención y MLP. Se entrenó durante 3 épocas con tasa de aprendizaje 2e-4 y semilla 42 en una GPU T4 gratuita de Colab.

Los datos de entrenamiento son 473 tickets sintéticos generados con Gemini y filtrados mediante una segunda pasada ciega de otro LLM, más 84 tickets de validación. No se menciona el uso de RLHF ni DPO; el ajuste es supervisado sobre pares entrada-salida en formato JSON. La innovación principal no es arquitectónica sino metodológica: un adaptador mínimo (0,1 GB) que fuerza al modelo a emitir JSON válido con dos campos y supera al prompt engineering extenso en la tarea concreta.

## Capacidades

- Clasificación de tickets de soporte en cinco categorías: billing, technical, account, shipping y other.
- Asignación de urgencia en tres niveles: low, medium y high.
- Salida estructurada en JSON, lo que facilita su integración en pipelines automatizados.
- Procesamiento multilingüe limitado a inglés, hindi e hinglish.
- Generación de texto libre heredada del modelo base, aunque el adaptador está orientado a la tarea de triaje.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso específico del adaptador.
- No se documentan capacidades de visión, audio ni modo thinking.

## Casos de uso

- Triaje automático de bandeja de entrada: el adaptador recibe el texto del ticket y devuelve categoría y urgencia en JSON, permitiendo enrutar cada ticket al equipo correspondiente (facturación, técnico, cuenta o envíos) sin intervención humana.
- Priorización de colas de soporte: al clasificar la urgencia, los tickets marcados como high pueden escalarse automáticamente, reduciendo el tiempo de primera respuesta en incidencias críticas.
- Soporte multilingüe en mercados del sur de Asia: acepta tickets en hindi e hinglish, lo que evita tener que traducir previamente el contenido antes de clasificarlo.
- Etiquetado previo en herramientas de ticketing: integrado como webhook en Zendesk, Freshdesk o sistemas propios, el adaptador asigna etiquetas automáticas que alimentan informes y dashboards.
- Filtrado y enrutamiento en chatbots de primera línea: antes de invocar un agente conversacional completo, el adaptador decide si el ticket es técnico o de facturación, seleccionando el flujo de diálogo adecuado.
- Clasificación por lotes en procesos ETL: al ser un modelo de 1,5B parámetros, puede ejecutarse en CPU o GPU modesta para procesar grandes volúmenes de tickets históricos y generar datasets etiquetados.
- Prototipado rápido en entornos con recursos limitados: al caber en una T4 gratuita y pesar 0,1 GB, sirve para validar la viabilidad de un sistema de triaje antes de invertir en modelos mayores.

## Benchmarks y rendimiento

Datos de la model card sobre 60 tickets escritos a mano, una ejecución greedy por ticket:

| Modelo | Categoría | Urgencia | Ambos correctos |
|---|---|---|---|
| Qwen2.5-1.5B base (prompt con reglas completo) | 81,7% | 66,7% | 51,7% |
| Este adaptador (prompt corto) | 96,7% | 73,3% | 73,3% |
| Gemini (prompt con reglas completo) | 98,3% | 83,3% | 81,7% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB en 4-bit NF4 con el adaptador cargado; unos 3-4 GB en fp16.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el entrenamiento se realizó en una T4 de 16 GB.
- Cabe en GPU de consumo: sí, en GTX 1650, RTX 3050, RTX 4060 y superiores; también en CPU con llama.cpp si se fusiona el adaptador y se convierte a GGUF.
- Opciones de despliegue: transformers + PEFT (como en la model card), vLLM tras fusionar el adaptador, llama.cpp/Ollama tras conversión a GGUF, o TGI con soporte de adaptadores.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser un modelo de 1,5B, la latencia por ticket en GPU moderna debería ser de decenas de milisegundos, pero no hay medición publicada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SupportTriage-1.5B (este) | 1,5B + LoRA | 32.768 | Triaje JSON de tickets | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct (base) | 1,5B | 32.768 | Propósito general | Apache 2.0 | Hugging Face |
| Gemini (referencia en la eval) | no disponible | no disponible | Propósito general | propietaria | API de Google |

La comparación con Gemini solo está documentada en la evaluación de la model card (60 tickets) y no constituye una comparativa de capacidades generales. No se dispone de otros adaptadores de triaje comparables en la información proporcionada.

## Limitaciones y advertencias

- La urgencia es más débil que la categoría: el modelo tiende a predecir medium en tickets que son high cuando no hay palabras explícitas de presión temporal como urgent o today.
- Los datos de entrenamiento no incluyen ejemplos de prompt injection ni spam, por lo que ese tipo de tickets puede recibir una urgencia incorrecta.
- El conjunto de test es pequeño (60 tickets escritos a mano) y los datos de entrenamiento son sintéticos, generados con Gemini; las etiquetas reflejan el estilo de etiquetado de ese modelo.
- No se ha probado con tráfico real de soporte; no debe usarse para decisiones reales sin una evaluación propia.
- Solo se documentan inglés, hindi e hinglish; no hay evidencia de rendimiento en castellano.
- Licencia Apache 2.0 permite uso comercial, pero el autor advierte explícitamente contra el despliegue sin validación propia.
- Riesgo de alucinación en la salida JSON si el prompt no restringe el formato; la model card recomienda usar el system prompt exacto proporcionado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aaratitd/supporttriage-1.5b-lora
- Repositorio con código, datos y evaluación completa: https://github.com/aarati5/supporttriage-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
