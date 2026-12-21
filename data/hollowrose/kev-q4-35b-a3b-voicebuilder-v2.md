# HollowRose/kev-q4-35b-a3b-voicebuilder-v2

## Resumen

Kev-Q4 Voice Builder v2 es un adaptador LoRA (con una cabeza de decisión adicional) que convierte el modelo base Qwen/Qwen4-35B-A3B en un clasificador de texto especializado para el proyecto Pick Your AI Voice Builder. El modelo base es un transformer MoE de 35B parámetros totales con 3B activos y enrutamiento top-8 sobre 256 expertos. El adaptador se publica bajo licencia Apache-2.0 y está orientado únicamente a inglés.

El modelo resuelve un problema muy concreto: puntuar respuestas de un cuestionario de voz (stance, literacy, compare, etc.) mediante una cabeza de clasificación sobre representaciones del modelo base. Es la variante grande de una familia que también incluye un modelo de 0,8B con resultados muy similares (98,8% frente a 99,2%), por lo que su utilidad práctica es limitada fuera de investigación o comparación de recetas.

Es relevante ahora como ejemplo de adaptación PEFT de un MoE grande con tablas PLE (n-gram) mantenidas en RAM de host, y porque documenta de forma explícita fenómenos de sensibilidad al batch inherentes al enrutamiento MoE. El repositorio ocupa 0,1 GB y no tiene descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con adaptador LoRA (rango 16) y cabeza de decisión |
| Parametros totales | 35B (modelo base); el adaptador LoRA es de rango 16 |
| Parametros activos | 3B (top-8 de 256 expertos) |
| Longitud de contexto | 4096 (max_state usado en entrenamiento) |
| Tipos de cuantizacion | bf16 (no se documentan otras cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: 35B parámetros totales, 3B activos, enrutamiento top-8 sobre 256 expertos. Incluye capas de atención lineal y tablas PLE (n-gram) de 20,5B parámetros (41 GB en bf16) que se mantienen en RAM de host. El adaptador LoRA tiene rango 16 y se aplica sobre atención, atención lineal y el experto compartido, dejando congelados los expertos enrutados. Se añade además una cabeza de puntero (pointer head) con temperatura de calibración 0,965 en `head.pt`.

El entrenamiento usó 3.250 registros con etiquetas generadas por Kimi K3.1 Pro y GLM-5.4 (etiquetas duras donde ambos coinciden, splits suaves donde no). Configuración: bf16, gradient checkpointing, learning rate 2e-4, acumulación 4, 1 época, max_state 4096, forma de fila (`--shared_prefix 0`). Se ejecutaron 813 pasos a 1,87 s por registro en una RTX PRO 6000 de 96 GB (pico 74,3 GB), con pérdida final 0,411. El repositorio requiere tres parches sobre jaredpalmer/kev (commit 3293aa8) para copiar el estado QSA en réplicas de caché en forma de fila y mantener las tablas PLE en RAM de host.

## Capacidades

- Clasificación de texto (pipeline `text-classification`) sobre preguntas de un cuestionario de voz.
- Puntuación por tipo de pregunta: stance, literacy, compare, entre otros.
- Calibración por tipo de pregunta mediante temperatura y sesgo (mediana de ECE por tipo reducida de 0,089 a 0,005 con 10 etiquetas por tipo).
- Razonamiento implícito del modelo base MoE, aunque el adaptador está especializado en la tarea de decisión.
- No se documenta soporte de tool calling, agentes, visión ni audio.
- Capacidades multilingües no disponibles: solo inglés.

## Casos de uso

- Evaluación de cuestionarios de voz en el proyecto Pick Your AI Voice Builder: el modelo puntúa respuestas de los usuarios contra un esquema fijo (`app/schema.json`), usando la cabeza de clasificación para emitir decisiones calibradas por tipo de pregunta.
- Investigación sobre adaptación PEFT de modelos MoE grandes: sirve como referencia reproducible de LoRA rango 16 sobre atención, atención lineal y experto compartido con expertos enrutados congelados.
- Estudio de sensibilidad al batch en MoE: el modelo documenta que las respuestas en batch o cacheadas difieren de las calculadas en solitario en un 1-1,6% de las preguntas, lo que lo hace útil para analizar este fenómeno.
- Comparación de recetas de destilación de etiquetas: permite contrastar etiquetas de Kimi K3.1 Pro y GLM-5.4 frente a recetas anteriores (d3-nano: 68,5%; receta actual sobre etiquetas antiguas: 71,7%).
- Calibración de clasificadores: el ajuste de temperatura y sesgo por tipo de pregunta es un caso práctico de post-procesado de probabilidades en producción.
- Benchmark interno de infraestructura: con 70 GB de VRAM y 41 GB de RAM de host, sirve para validar despliegues de modelos MoE grandes con tablas PLE fuera de GPU.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Exactitud global (dev, texto con plantilla) | 99,2% |
| Preguntas con respuesta conocida | 62/62 |
| Tipo stance | 88,1% |
| Tipo literacy | 96,9% |
| Tipo compare | 97,0% |
| Receta anterior (d3-nano) | 68,5% |
| Receta actual sobre etiquetas d3-nano | 71,7% |
| Velocidad | ~0,57 s por registro (~60 preguntas) en RTX PRO 6000 (96 GB), bf16 |
| Calibración (ECE mediana por tipo) | 0,089 → 0,005 con 10 etiquetas por tipo |
| Sensibilidad al batch | 1-1,6% de preguntas difieren en batch o caché (medido en adaptador v1) |

El conjunto de evaluación son 4.099 preguntas de dev en las que Kimi K3.1 Pro y GLM-5.4 coinciden (98,3% de acuerdo entre ambos).

## Requisitos de hardware

- VRAM estimada: ~70 GB en bf16 para el modelo base más el adaptador.
- RAM de host: ~41 GB libres para las tablas PLE (20,5B parámetros en bf16).
- Descarga del checkpoint base: ~106 GB.
- GPU recomendadas: RTX PRO 6000 (96 GB) validada en entrenamiento e inferencia; no cabe en GPU de consumo (RTX 4090 de 24 GB, RTX 3090 de 24 GB).
- Despliegue: servidor de Kev (`uv run --extra serve python -m kev.serve --run HollowRose/kev-q4-35b-a3b-voicebuilder-v2 --port 8009`) tras aplicar los parches en `kev-patches/` sobre el commit 3293aa8.
- No se documentan opciones con vLLM, llama.cpp, Ollama ni TGI; el modelo requiere Kev parcheado.
- Latencia: ~0,57 s por registro (~60 preguntas) en RTX PRO 6000; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kev-Q4 Voice Builder v2 (este) | 35B totales / 3B activos + LoRA r16 | 4096 | 99,2% en dev | Apache-2.0 | Hugging Face, requiere Kev parcheado |
| kev-0.8b-voicebuilder-v2 | 0,8B | no disponible | 98,8% en dev | no disponible en la informacion | Hugging Face, cabe en GPU de 10 GB |
| Receta d3-nano (anterior) | no disponible | no disponible | 68,5% en dev | no disponible | no disponible |

El autor recomienda el modelo de 0,8B para la mayoría de usos: diferencia de 0,4 puntos porcentuales con un requisito de 10 GB de GPU frente a ~70 GB de VRAM más 41 GB de RAM.

## Limitaciones y advertencias

- La clave de respuestas y las etiquetas de entrenamiento provienen de los mismos dos modelos (Kimi K3.1 Pro y GLM-5.4) y del mismo prompt, lo que introduce riesgo de sesgo circular en la evaluación.
- Entrenado sobre texto con plantilla, no sobre voz real; está atado al conjunto de preguntas del voice builder (`app/schema.json`).
- Solo inglés; no se documenta soporte multilingüe.
- Sensibilidad al batch inherente al enrutamiento MoE: las respuestas en batch o cacheadas difieren en un 1-1,6% de las preguntas.
- Stock Kev no carga el modelo: son necesarios tres parches sobre el commit 3293aa8.
- Requisitos de infraestructura muy altos (~70 GB VRAM + 41 GB RAM de host + 106 GB de descarga), lo que limita su uso en producción frente a la variante de 0,8B.
- Licencia Apache-2.0 permite uso comercial, pero las etiquetas generadas por Kimi K3.1 Pro (MIT modificada) y GLM-5.4 (estilo MIT) deben revisarse si se redistribuyen datos derivados.
- Riesgo de alucinación no evaluado en la información disponible; al ser un clasificador con cabeza de decisión, el riesgo se concentra en errores de clasificación en tipos débiles (stance 88,1%).

## Enlaces

- Hugging Face: https://huggingface.co/HollowRose/kev-q4-35b-a3b-voicebuilder-v2
- Modelo hermano 0,8B: https://huggingface.co/HollowRose/kev-0.8b-voicebuilder-v2
- Proyecto Pick Your AI Voice Builder: https://github.com/Pick-Your-AI/pick-your-ai-voice-builder
- Framework Kev: https://github.com/jaredpalmer/kev
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
