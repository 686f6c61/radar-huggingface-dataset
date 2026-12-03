# kabilangr/mathi-qwen3-0.6b-GGUF

## Resumen

Mathi Qwen3-0.6B es un ajuste fino mediante LoRA de Qwen/Qwen3-0.6B, desarrollado por kabilangr en el marco de un proyecto de M.Tech en el SRM Institute. El modelo está diseñado como el asistente local siempre activo del sistema Ari OS, pensado para ejecutarse con llama.cpp en una Raspberry Pi 5. Cubre tres tareas concretas: respuestas habladas, extracción de intenciones (intent extraction) y generación de código para el componente Runner. Las peticiones más complejas se derivan a un modelo mayor mediante un enrutador híbrido.

El modelo conserva la arquitectura transformer densa de Qwen3-0.6B, con 596.049.920 parámetros totales, y se distribuye únicamente en formato GGUF en dos cuantizaciones: Q8_0 (640 MB) y Q4_K_M (397 MB). No se trata de un modelo de propósito general, sino de un especialista de borde (edge) entrenado para un dominio acotado y un hardware con recursos muy limitados, lo que lo hace relevante como ejemplo de despliegue de asistentes de voz locales sin dependencia de la nube.

La relevancia actual reside en su enfoque: un modelo de menos de 1 GB que mejora de forma medible a su base en tareas específicas de intención y generación de código, con benchmarks publicados por el autor y un conjunto de limitaciones declaradas de forma explícita. Está publicado bajo licencia Apache 2.0 y acumula 656 descargas en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-0.6B), ajuste fino LoRA |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens en evaluacion; 2048 en el servicio del dispositivo (configurable) |
| Tipos de cuantizacion | Q8_0 (640 MB) y Q4_K_M (397 MB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer denso de 28 capas, y aplica un ajuste fino LoRA sobre todas ellas, incluyendo las proyecciones q/k/v/o y las del MLP. La configuración LoRA usa rango 16, alpha 32 y dropout 0.05, con learning rate 1e-4, scheduler coseno y 50 pasos de calentamiento, batch efectivo de 8 y pérdida con enmascaramiento de prompt (prompt-masked loss). El entrenamiento se realizó con mlx-lm.

El conjunto de datos consta de 2.875 muestras (897 de voz, 432 de código y 1.546 de intención), divididas 90/5/5, lo que deja 2.587 para entrenamiento. La mejor pérdida de validación se alcanzó en el paso 600 de 700 (0.687). Los datos fueron redactados por Claude y filtrados por los validadores del proyecto, con deduplicación difusa (similitud >= 0.85) contra todos los prompts de evaluación. Tras el entrenamiento, el modelo se fusionó, se convirtió a GGUF con `convert_hf_to_gguf.py` y se cuantizó con `llama-quantize`. La versión v3 añade dos comandos de dispositivo (`delete_runner {name}`, `reboot_device`) y enseña al generador de código a invocar `sdk.confirm(question, risk)` antes de enviar datos o borrar estado, con unas 900 filas nuevas.

## Capacidades

- Generación de respuestas habladas breves (<=80 palabras, sin markdown) para un asistente de voz.
- Extracción de intenciones en JSON con coincidencia exacta frente a un esquema predefinido.
- Generación de código para el Runner del sistema Ari, validado por AST y ejecutando `sdk.speak`/`sdk.notify`.
- Soporte de comandos de dispositivo: borrado de runners y reinicio, con solicitud de confirmación mediante `sdk.confirm`.
- Funcionamiento con etiquetas think desactivadas, tal como fue entrenado (`enable_thinking: false`).
- Capacidades multilingües: no disponibles.
- Soporte de tool calling genérico, agentes o razonamiento multi-paso: no disponible; el modelo está especializado en las tres tareas descritas.

## Casos de uso

- Asistente de voz local en Raspberry Pi 5: el modelo responde a preguntas factuales breves en formato apto para síntesis de voz (Piper/espeak-ng), con un peso de 640 MB en Q8_0 que cabe en el almacenamiento y la memoria del dispositivo.
- Extracción de intenciones en domótica o dispositivos empotrados: convierte frases del usuario en JSON estructurado con un 93-100% de coincidencia exacta en las evaluaciones del autor, integrándose tras un matcher de expresiones regulares como respaldo.
- Generación de código para automatizaciones del dispositivo: produce scripts que usan el SDK del sistema (`sdk.speak`, `sdk.notify`, `sdk.confirm`) y pasan un validador AST, útil para pipelines de acciones generadas en tiempo de ejecución.
- Enrutador híbrido de bajo coste: al ser tan pequeño, puede actuar como primera etapa que clasifica peticiones y deriva las complejas a un modelo mayor, reduciendo el consumo energético en el dispositivo.
- Prototipado de asistentes de voz sin nube: sirve como referencia para equipos que quieran validar un pipeline completo (voz a intención a acción) en hardware de menos de 100 EUR.
- Evaluación de ajustes LoRA en modelos pequeños: el repositorio documenta configuración, datos y arnés de evaluación, lo que lo convierte en un caso de estudio reproducible para investigar el impacto de la deduplicación y el formato de datos en modelos de 0.6B.

## Benchmarks y rendimiento

Resultados publicados por el autor (GGUF, conjuntos held-out, temperatura 0.2, thinking off, `-c 4096`):

| Tarea | Qwen3-0.6B stock Q8_0 | Gemma-3 1B LoRA Q4_K_M | Mathi Q8_0 | Mathi Q4_K_M |
|---|---|---|---|---|
| Voz: correcto factualmente (n=25) | 92% | 84% | 84% | 92% |
| Voz: <=80 palabras sin markdown (n=46) | 98% | 100% | 100% | 100% |
| Código Runner: AST + ejecuta sdk (n=30) | 87% | 87% | 100% | 100% |
| Intención JSON exacta, eval del autor (n=60) | 37% | 80% | 93% | 88% |
| Intención JSON exacta, eval ciega (n=100) | 46% | 88% | 100% | 96% |
| Intención sin paráfrasis cercana (n=34 / n=51) | 44% / 47% | 79% / 82% | 94% / 100% | 94% / 94% |

Resultados de la versión v3 (decodificación greedy, llama.cpp, thinking off):

| Métrica | v2 Q8 | v3 Q8 | v3 Q4_K_M |
|---|---|---|---|
| Hechos de voz (46) | 84% | 96% | 92% |
| Código (30) | 100% | 100% | 90% |
| Intención (60) | 93% | 95% | 93% |
| Intención ciega (100) | 98% | 97% | 96% |
| Intenciones delete/reboot (56) | 88% | 96% | 95% |
| Código que pide aprobación correctamente (30) | 47% | 67% | 70% |

Velocidad relativa (`llama-bench -t 4 -p 512 -n 64`, Apple M4 bajo carga de escritorio, no cifras de Raspberry Pi):

| Modelo | Prompt processing (pp512) | Generación (tg64) |
|---|---|---|
| Gemma-3 1B LoRA Q4_K_M | 62 t/s | 7,7 t/s |
| Mathi Q8_0 | 96 t/s (1,5x) | 16,9 t/s (2,2x) |
| Mathi Q4_K_M | 59 t/s | 19,0 t/s |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 640 MB para Q8_0 y 397 MB para Q4_K_M, más el overhead del contexto (hasta 4096 tokens).
- GPU recomendadas: no se especifican; el modelo está pensado para CPU. Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.), aunque no es su objetivo.
- Hardware objetivo: Raspberry Pi 5, con llama.cpp y `llama-server`.
- Despliegue: llama.cpp (`llama-server`, `llama-bench`, `llama-quantize`); también compatible con entornos que acepten GGUF. No se documenta soporte de vLLM ni TGI.
- Latencia y throughput: las cifras publicadas son relativas en Apple M4 (16,9 t/s en generación con Q8_0); no hay mediciones en Raspberry Pi, y el autor recomienda verificarlas con `tests/bench/bench_device.sh`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Mathi Qwen3-0.6B (v3) | 596 M | 2048-4096 | Apache 2.0 | GGUF | Especializado en voz, intención y código para Ari OS |
| Qwen3-0.6B (base) | 596 M | no disponible | Apache 2.0 | safetensors, GGUF | Base generalista; 37-46% en intención exacta frente al 93-100% del ajuste |
| Gemma-3 1B LoRA (modelo previo del proyecto) | ~1 B | no disponible | no disponible | GGUF | Modelo anterior del mismo sistema; 80-88% en intención, 7,7 t/s en generación |

## Limitaciones y advertencias

- Un modelo de 0.6B sigue cometiendo errores factuales ("19 continentes", "el Himalaya es la montaña más alta"); el autor recomienda derivar preguntas factuales abiertas a un modelo mayor cuando haya conectividad.
- La intención no es segura para actuar a ciegas: persisten errores como "be quiet for a while" -> `cancel`, "how do I link my phone" -> `none` o "ping me after two hours" -> 2 minutos en Q4. El sistema valida el JSON y solo usa el modelo cuando el matcher de expresiones regulares falla.
- La petición de aprobación en código generado funciona cuando la tarea lo indica explícitamente, pero falla a menudo en casos implícitos (enviar datos a una URL, borrar estado). No es un control de seguridad: el sandbox, el validador AST y la política de confirmación del dispositivo se aplican independientemente.
- Los conjuntos de evaluación son pequeños (25-100 ítems) y sintéticos; no se evaluó habla de usuarios reales. Los datos de entrenamiento fueron redactados por Claude y filtrados por validadores del proyecto.
- Los números de 10 en adelante en respuestas habladas se escriben como dígitos y los pequeños como palabras; el autor no verificó en el dispositivo que Piper/espeak-ng los lea correctamente.
- Licencia Apache 2.0: permite uso comercial, pero el modelo está entrenado para un sistema concreto (Ari OS) y su rendimiento fuera de ese dominio no está validado.
- Los prompts deben coincidir con `training/formats.py` del proyecto; el modelo debe ejecutarse con thinking desactivado.

## Enlaces

- Hugging Face: https://huggingface.co/kabilangr/mathi-qwen3-0.6b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio del proyecto Ari (pipeline y arnés de evaluación, referenciado en la model card): no disponible como URL directa en la información proporcionada
