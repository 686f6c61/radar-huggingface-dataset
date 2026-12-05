# Chaman1234/Fine-Tuned-Blender

## Resumen

Fine-Tuned-Blender es un adaptador LoRA sobre el modelo base Qwen2.5-Coder-1.5B-Instruct, publicado por el usuario Chaman1234 en Hugging Face. Su propósito es generar scripts de Python para la API `bpy` de Blender 5.1 que se ejecuten correctamente en modo headless, es decir, sin interfaz gráfica. El modelo combina un adaptador LoRA de rango bajo (`r=4`, `lora_alpha=8`) aplicado a las proyecciones `q_proj` y `v_proj` con una poda estructural de cuatro capas de atención mediante el método Least-Path.

La relevancia de esta ficha reside en su enfoque metodológico: no se trata de un modelo generalista, sino de un ajuste fino muy especializado que incorpora técnicas de poda por curvatura (Optimal Brain Surgeon) y regularización por desplazamiento de pesos (Least-Change). El autor reporta una tasa de éxito del 89,29% (25/28) en su suite local de tareas de Blender 5.1, frente al 75,00% de la versión anterior (V10), tras eliminar el 50% de las columnas de entrada en las proyecciones `q_proj` podadas.

El modelo tiene 1.500 millones de parámetros en su base, una ventana de contexto heredada de Qwen2.5-Coder (no especificada en la información disponible) y se distribuye bajo licencia Apache 2.0. Su ámbito de aplicación es estrecho: generación de código Blender, no uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-1.5B-Instruct) con adaptador LoRA y poda estructural en `q_proj` |
| Parametros totales | 1.500 millones (modelo base); el adaptador LoRA añade un número no especificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit NF4 (usada en la evaluación del autor); FP16 para las proyecciones podadas |
| Idiomas soportados | Inglés (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT y `pruned_q_proj.safetensors`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parámetros. Sobre él se aplica un adaptador LoRA con rango 4 y alpha 8 en las proyecciones `q_proj` y `v_proj`. La innovación principal es la poda Least-Path: se aplica poda por columnas con reparación por mínimos cuadrados basada en la Hessiana de activaciones (Optimal Brain Surgeon) en cuatro proyecciones de consulta equiespaciadas (`model.layers.{0,9,18,27}.self_attn.q_proj`), alcanzando una esparsidad estructural exacta del 50,0% (768 de 1536 columnas de entrada supervivientes por proyección podada).

El entrenamiento consta de 228 pasos (3 épocas sobre 76 ejemplos) con un esquema de recuperación LoRA enmascarada y regularización Least-Change con fuerza 50000,0, que mantiene el desplazamiento cuadrático final del adaptador en 5,120e-08. El modelo se calienta desde el adaptador V10. Los datos de entrenamiento son ejemplos locales de scripting `bpy` para Blender 5.1; no se especifica el número de tokens ni la composición detallada del dataset. Las proyecciones podadas se almacenan en FP16 denso (matrices `[1536, 1536]` con sesgos y máscaras `uint8`), sin que el autor reclame ganancias de velocidad por esparsidad.

## Capacidades

- Generación de scripts Python para la API `bpy` de Blender 5.1, incluyendo tareas multi-paso y uso de APIs nuevas.
- Ejecución headless: los scripts generados están pensados para ejecutarse con `--factory-startup` en Blender 5.1.0 sin interfaz gráfica.
- Generación de código con decodificación greedy (`do_sample=False`, `max_new_tokens=220`) y `enable_thinking=False`.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo está orientado a generación de scripts de un solo turno.
- Capacidades multilingües: solo inglés según la model card.
- Modo thinking: no disponible; la model card indica `enable_thinking=False` en la evaluación.
- Visión y audio: no soportados.

## Casos de uso

- Generación automatizada de scripts de escena en Blender: el modelo produce código `bpy` que crea y configura objetos, materiales e iluminación en un solo script, adecuado para pipelines de renderizado por lotes en modo headless.
- Automatización de tareas repetitivas de modelado: dado un conjunto de instrucciones en inglés, el modelo genera el script que construye geometría paramétrica y la exporta, reduciendo el trabajo manual en estudios pequeños.
- Pruebas de regresión de API de Blender: el modelo puede generar scripts para validar que las APIs de Blender 5.1 funcionan como se espera en entornos CI, gracias a su entrenamiento específico en la versión 5.1.
- Prototipado rápido de herramientas internas: un desarrollador puede pedir al modelo un script que genere un addon básico o un operador personalizado, y ejecutarlo directamente en Blender 5.1.
- Educación y documentación técnica: el modelo sirve para generar ejemplos de código `bpy` verificables que ilustren el uso de la API en tutoriales o documentación interna.
- Evaluación de técnicas de poda: el repositorio incluye suites de benchmark y scripts de verificación, por lo que el modelo es útil como caso de estudio reproducible de poda Least-Path y regularización Least-Change en modelos de código.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor y son resultados declarados, no verificados de forma independiente. Todas las evaluaciones se ejecutaron en una NVIDIA GeForce GTX 1650 con decodificación greedy y se calificaron en Blender 5.1.0 headless.

| Suite | V10 (base) | V11 (poda 50%) | Tokens medios V10 | Tokens medios V11 |
|---|---|---|---|---|
| Local Blender 5.1 Workflow Suite (28 tareas) | 21/28 (75,00%) | 25/28 (89,29%) | 79,54 | 81,46 |
| ↳ Workflows previos (casos 1–20) | 20/20 (100,00%) | 19/20 (95,00%) | — | — |
| ↳ Workflows nuevos V11 (casos 21–28) | 1/8 (12,50%) | 6/8 (75,00%) | — | — |
| Legacy Single-Object Suite v3 (12 tareas) | 9/12 (75,00%) | 8/12 (66,67%) | 49,83 | 50,50 |
| Tareas combinadas (40) | 30/40 (75,00%) | 33/40 (82,50%) | — | — |

El autor declara explícitamente que no se ejecutaron benchmarks externos como BlenderGym, BlenderWorld, 3DCodeBench, 3DHarnessBench, 3DCodeEdit ni BlenderBench. Las puntuaciones de pass@1 no están verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.500 millones en 4-bit NF4 ocupa aproximadamente 1 GB; en FP16, unos 3 GB. Las proyecciones podadas en FP16 añaden memoria adicional.
- GPU recomendadas: el autor evaluó en una NVIDIA GeForce GTX 1650 (4 GB de VRAM), lo que indica que cabe en GPU de consumo. Para mayor throughput, se recomiendan RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 4 GB de VRAM en cuantización 4-bit.
- Opciones de despliegue: PEFT con Transformers para cargar el adaptador; llama.cpp u Ollama si se convierte a GGUF (no se proporciona conversión oficial); vLLM y TGI no están documentados para este adaptador.
- Latencia y throughput: no disponibles. El autor no reporta métricas de latencia ni de throughput, y señala que no reclama ganancias de velocidad por la esparsidad estructural.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Especialización | Disponibilidad |
|---|---|---|---|---|---|
| Fine-Tuned-Blender (V11) | 1,5B (base) | No disponible | Apache 2.0 | Scripting Blender 5.1 `bpy` | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | No disponible en esta ficha | Apache 2.0 | Código general | Hugging Face |
| Qwen2.5-Coder-7B-Instruct | 7B | No disponible en esta ficha | Apache 2.0 | Código general | Hugging Face |

La comparación con alternativas especializadas en Blender no está disponible: no se han publicado resultados de benchmarks externos para este modelo ni se conocen adaptadores comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al derivar de Qwen2.5-Coder, puede heredar sesgos del corpus de código de entrenamiento.
- Riesgo de alucinación: presente en la generación de código; el autor mitiga parcialmente con evaluación por ejecución en Blender 5.1.0 headless, pero no se reportan tasas de error en APIs no vistas.
- Limitaciones de contexto e idioma: solo inglés según la model card; la longitud de contexto no está especificada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-Coder también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- Caveat de producción: las proyecciones podadas se almacenan en FP16 denso y el autor no reclama ganancias de velocidad ni de latencia por la esparsidad; el rendimiento en producción puede no reflejar la reducción de columnas.
- Evaluación limitada: los resultados provienen exclusivamente de suites locales del autor (28 + 12 tareas), sin benchmarks externos ni verificación independiente; la suite Legacy muestra un descenso del 75,00% al 66,67% con la poda.
- Dependencia de versión: el modelo está entrenado para Blender 5.1 y puede fallar en versiones anteriores o posteriores de la API `bpy`.
- Tamaño del repositorio: 0,0 GB según Hugging Face, lo que puede indicar que los pesos no están completamente subidos o que el tamaño se redondea; conviene verificar la integridad de los archivos antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Chaman1234/Fine-Tuned-Blender
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Paper Least-Path (Zenodo): https://doi.org/10.5281/zenodo.24115016
- Paper Least-Change (Zenodo): https://doi.org/10.5281/zenodo.24074524
- Archivo de proyecciones podadas: https://huggingface.co/Chaman1234/Fine-Tuned-Blender/blob/main/pruned_q_proj.safetensors
- Verificación de esparsidad: https://huggingface.co/Chaman1234/Fine-Tuned-Blender/blob/main/benchmark/v11/effective_sparsity_check.json
- Verificación de base sin podar: https://huggingface.co/Chaman1234/Fine-Tuned-Blender/blob/main/benchmark/v11/unpruned_base_check.json
- Suite de workflows: https://huggingface.co/Chaman1234/Fine-Tuned-Blender/blob/main/benchmark/v11/cases.jsonl
- Suite legacy: https://huggingface.co/Chaman1234/Fine-Tuned-Blender/blob/main/benchmark/v11/v3_cases.jsonl
- Script de verificación de workflows: https://huggingface.co/Chaman1234/Fine-Tuned-Blender/blob/main/benchmark/v11/check_workflows.py
- Script de verificación de escenas: https://huggingface.co/Chaman1234/Fine-Tuned-Blender/blob/main/benchmark/v11/check_scenes.py
