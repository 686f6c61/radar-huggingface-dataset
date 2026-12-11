# Mast-LLM/Gargantua-2-Lite

## Resumen

Gargantua 2 Lite es un modelo de lenguaje de 0,75 mil millones de parámetros derivado de Qwen/Qwen3.5-0.8B mediante fine-tuning por parte de MastLLM, una empresa brasileña de ingeniería e inteligencia artificial. Forma parte del asistente openTARS y está diseñado específicamente para ejecutarse en CPU, en máquinas sin tarjeta gráfica, con el objetivo de controlar el escritorio: abrir programas, escribir texto, buscar en la web, ejecutar comandos y analizar capturas de pantalla.

El modelo se distribuye exclusivamente en formato GGUF cuantizado Q4_0 (0,5 GB) junto con un proyector de visión separado en Q8_0 (0,12 GB), y es compatible con llama.cpp y Ollama. Su entrenamiento se centró en datos propios de tool-use, acciones de texto y pantalla, incluyendo ejemplos de código, lo que lo orienta a tareas de agente local más que a generación de texto generalista.

Es relevante ahora porque ocupa un nicho poco cubierto: asistentes de agente con capacidades de visión y tool calling que funcionan íntegramente en CPU con requisitos de memoria mínimos, bajo licencia Apache-2.0 y con soporte para portugués e inglés. El contexto operativo recomendado en la documentación es de 8192 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B); no se detalla la variante exacta |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (valor usado en el ejemplo de despliegue de la model card) |
| Tipos de cuantizacion | Q4_0 (modelo principal), Q8_0 (proyector de visión) |
| Idiomas soportados | Portugués (pt), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal GGUF separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer de 752 millones de parámetros, y ha sido ajustado por MastLLM sobre datos propios de tool-use, acciones de texto y pantalla, incluyendo ejemplos de código. La model card no especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco detalla innovaciones arquitectónicas propias: las capacidades multimodales provienen de un proyector de visión separado (`mmproj`) que se carga junto al modelo en llama.cpp, un patrón habitual en el ecosistema GGUF para habilitar entrada de imágenes.

La integración con llama.cpp y Ollama es el rasgo técnico diferencial: el modelo está empaquetado para inferencia en CPU con cuantización Q4_0, lo que reduce el peso del modelo principal a 0,5 GB. No se documentan detalles sobre decodificación especulativa, atención lineal ni otras optimizaciones internas.

## Capacidades

- Generación de texto y acciones de texto: reescritura, resumen, traducción y respuesta a preguntas sobre un texto dado.
- Tool calling / function calling: selección de herramienta entre un conjunto de opciones (21/21 en las pruebas internas del autor).
- Control de escritorio: apertura de programas, escritura, ejecución de comandos y búsqueda web.
- Visión: análisis de capturas de pantalla mediante el proyector multimodal, aunque el propio autor lo señala como punto débil.
- Capacidades multilingües limitadas a portugués e inglés.
- Ejecución local en CPU sin GPU.
- Integración con endpoints compatibles (tag `endpoints_compatible`).

## Casos de uso

- Asistente de escritorio local en CPU: el modelo puede abrir programas, escribir texto y ejecutar comandos en máquinas sin GPU, lo que lo hace adecuado para entornos corporativos con hardware modesto o restringido.
- Automatización de tareas de texto: reescritura, resumen y traducción pt-en dentro de flujos de trabajo ligeros, aprovechando su entrenamiento específico en acciones de texto.
- Agente de búsqueda web: selección y ejecución de herramientas de búsqueda en pipelines de agentes locales, apoyándose en su buen resultado en elección de tool calls.
- Asistencia con capturas de pantalla: interpretación básica de pantallazos para guiar acciones del usuario, con la advertencia de que el autor lo considera un punto débil y recomienda el modelo de 2B cuando hay GPU.
- Prototipado de agentes en CPU: desarrollo y prueba de flujos multi-paso en portátiles o servidores sin acelerador, con un coste de memoria inferior a 1 GB en total.
- Despliegue embebido o de borde: integración vía Ollama o llama-server en dispositivos con recursos limitados, gracias a la licencia Apache-2.0 y al tamaño reducido del GGUF.
- Generación de código asistida en local: el entrenamiento incluyó ejemplos de código, lo que permite usos básicos de autocompletado o explicación en entornos sin GPU.

## Benchmarks y rendimiento

Los datos disponibles son pruebas internas del autor con la aplicación openTARS, no benchmarks públicos. Se presentan tal cual:

| Prueba | Resultado |
|---|---|
| Elección de tool-call (21 casos) | 21/21 |
| Acciones de texto (reescritura, resumen, traducción, preguntas sobre texto) | 67/76 |
| Hechos inventados, modo app (48 preguntas, menos es mejor) | 9 errores |
| Suite portable (`opentars --prova`, 48 tareas) | 45/48 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el modelo principal Q4_0 ocupa 0,5 GB y el proyector de visión Q8_0 0,12 GB; el total en memoria ronda los 0,7 GB más el overhead del contexto (8192 tokens).
- Diseñado explícitamente para CPU; no requiere GPU.
- Cabe en cualquier equipo consumer con al menos 2 GB de RAM libre; también en GPUs de gama baja si se desea acelerar.
- Opciones de despliegue: `llama-server` de llama.cpp con `--mmproj` para visión, y Ollama mediante `ProjectOpenTARS/Gargantua-2:lite`.
- Parámetros de muestreo recomendados: temperature 0.4, top_p 0.8, top_k 20, repeat_penalty 1.05.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gargantua 2 Lite | 752 M | 8192 | Apache-2.0 | GGUF | Fine-tuning para agente de escritorio en CPU, visión vía mmproj |
| Qwen/Qwen3.5-0.8B (base) | 0,8 B | no disponible | Apache-2.0 | safetensors | Modelo base; capacidades generalistas sin el ajuste de tool-use de MastLLM |
| Modelos de agente ligeros comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de alternativas equivalentes en la información proporcionada |

## Limitaciones y advertencias

- El propio autor advierte que el modelo puede equivocarse en hechos: 9 errores en 48 preguntas del modo app.
- Rendimiento débil en lectura de capturas de pantalla; se recomienda el modelo de 2B cuando hay GPU disponible.
- Idiomas limitados a portugués e inglés; no hay soporte declarado de castellano.
- Solo se distribuye en GGUF cuantizado Q4_0; no hay pesos en safetensors ni otras cuantizaciones publicadas.
- Los resultados reportados son pruebas internas del autor, no benchmarks independientes, y no son directamente comparables con métricas estándar.
- Riesgo de alucinación inherente a un modelo de 0,75 B, agravado en tareas de conocimiento factual.
- Aunque la licencia es Apache-2.0, conviene verificar las obligaciones derivadas del modelo base Qwen3.5-0.8B en producción.
- El contexto de 8192 tokens es limitado para conversaciones multi-turno largas o documentos extensos.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/Mast-LLM/Gargantua-2-Lite
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Proyecto openTARS: https://mastllm.github.io/OpenTARS/
- Sitio de MastLLM: https://mastllm.com
- Perfil del autor: https://huggingface.co/Mast-LLM
- Ollama: `ProjectOpenTARS/Gargantua-2:lite`
