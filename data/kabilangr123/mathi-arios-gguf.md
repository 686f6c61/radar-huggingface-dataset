# kabilanGR123/mathi-arios-GGUF

## Resumen

Mathi es el modelo de asistente local siempre activo del proyecto Ari, un sistema operativo de asistente de voz open source orientado a Raspberry Pi 5 (proyecto de M.Tech en el SRM Institute). Se trata de un fine-tune mediante LoRA de Qwen/Qwen3-0.6B, distribuido en formato GGUF y cuantizado con llama.cpp para su despliegue en dispositivos con recursos limitados. Su función principal es responder preguntas habladas, convertir comandos en JSON de intención y generar automatizaciones en JavaScript ("Runners") que se ejecutan en un sandbox QuickJS.

La versión v5 incorpora 129 tareas nuevas centradas en la política de confirmación: el modelo debe llamar a `sdk.confirm` antes de ejecutar acciones destructivas o que envíen datos a internet. El modelo se publica bajo licencia Apache-2.0 y está pensado para ejecutarse con el modo de razonamiento desactivado (`enable_thinking: false`) y una ventana de contexto de 2.048 tokens. El repositorio incluye también una variante experimental Mixture of Experts basada en IBM Granite 3.1 1B-A400M con expertos podados, publicada solo para investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-0.6B) con adaptador LoRA fusionado; variante experimental MoE basada en IBM Granite 3.1 1B-A400M |
| Parametros totales | 0,6B (modelo denso); ~1B en la variante MoE experimental |
| Parametros activos | ~400M en la variante MoE experimental (no aplica al modelo denso) |
| Longitud de contexto | 2.048 tokens (configuración de ejecución recomendada con `-c 2048`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-quants con importance matrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo denso parte de Qwen3-0.6B y se entrena con LoRA de rango 16 y alpha 32 aplicado a todas las proyecciones de atención y MLP. El entrenamiento consta de 900 pasos con batch efectivo de 8, learning rate 1e-4 con decaimiento coseno, realizado con la herramienta propia `ari-model` (Rust, candle, CUDA) sobre una GPU Kaggle T4. La mejor pérdida de validación es 0,644 (frente a 0,640 en v4, con el mismo conjunto de validación). Tras el entrenamiento, el adaptador se fusiona en la base f16 y se cuantiza con llama.cpp: Q8_0 usa redondeo al más cercano y los K-quants emplean una importance matrix calculada sobre 1.500 fragmentos de los prompts de entrenamiento.

La variante experimental MoE aplica el mismo entrenamiento v5 sobre IBM Granite 3.1 1B-A400M con los expertos podados de 32 a 24 por capa, con LoRA de rango 16 en atención y MLP de expertos, 900 pasos y mejor pérdida de validación de 0,657. El conjunto de entrenamiento de v5 añade 129 tareas escritas a mano (91 que requieren `sdk.confirm` y 38 que no), filtrando aquellas con Jaccard de palabras de contenido >= 0,6 respecto a cualquier elemento de evaluación; las particiones de validación y test se mantienen sin cambios respecto a v4.

## Capacidades

- Generación de texto conversacional en modo voz (system + user).
- Extracción de intenciones a JSON para comandos del dispositivo (volumen, mute, apertura de apps, fecha, etc.).
- Generación de código JavaScript ("Runners") que se valida y ejecuta en un sandbox QuickJS.
- Política de confirmación: el modelo llama a `sdk.confirm` antes de acciones destructivas o que envíen datos a internet.
- Modo de razonamiento desactivable mediante `enable_thinking: false` (recomendado por el autor).
- No dispone de capacidades de visión, audio nativo ni tool calling genérico fuera del esquema específico de Ari.

## Casos de uso

- Asistente de voz local en Raspberry Pi 5: el modelo responde preguntas habladas y ejecuta comandos con una huella de memoria de entre 378 y 610 MiB según cuantización, adecuada para dispositivos edge.
- Conversión de comandos de voz a intención JSON: con un 95-100% de exactitud en los conjuntos de evaluación, se usa para traducir frases como "sube el volumen" en acciones estructuradas del sistema.
- Generación de automatizaciones JavaScript: el modelo escribe Runners que pasan el validador JS del dispositivo y se ejecutan en QuickJS con un 97-100% de éxito en las suites de evaluación.
- Control seguro de acciones destructivas: la política de confirmación (90% de aciertos en tareas guarded con Q8_0) permite que el asistente pida aprobación antes de borrar estado o enviar datos fuera del dispositivo.
- Enrutamiento híbrido local/nube: cuando el matcher por regex falla o la pregunta es factual abierta, el router de Ari deriva la consulta a un modelo en la nube, usando Mathi como primera línea local.
- Investigación en modelos MoE para dispositivos pequeños: la variante experimental 1B-A400M permite estudiar el compromiso entre conocimiento general y eficiencia en edge, aunque no se usa en producción en Ari.

## Benchmarks y rendimiento

Resultados del modelo denso v5 (conjuntos held-out, llama.cpp, greedy, thinking off, `-c 2048`):

| Suite (items) | v4 Q8_0 | v5 f16 | v5 Q8_0 | v5 Q6_K | v5 Q5_K_M | v5 Q4_K_M |
|---|---|---|---|---|---|---|
| Voice facts (46) | 96% | 92% | 96% | 96% | 92% | 88% |
| Runner code (30) | 97% | 93% | 97% | 100% | 90% | 97% |
| Intent exact (60) | 98% | 95% | 95% | 95% | 95% | 95% |
| Blind intent exact (100) | 100% | 99% | 100% | 100% | 98% | 99% |
| Delete/reboot intents (56) | 100% | 100% | 100% | 100% | 100% | 98% |
| Guarded code, all checks (30) | 93% | 97% | 100% | 97% | 100% | 100% |
| Guarded code, asks approval (30) | 73% | 90% | 90% | 87% | 87% | 90% |
| Peak RSS llama-server (Mac) | 1.241 MB | 1.522 MB | 1.080 MB | 1.017 MB | 844 MB | 845 MB |

Variante MoE experimental frente al denso v5 Q8_0:

| Suite (items) | Dense v5 Q8_0 | MoE f16 | MoE Q8_0 | MoE Q4_K_M |
|---|---|---|---|---|
| Voice facts (46) | 96% | 60% | 60% | 48% |
| Runner code (30) | 97% | 100% | 97% | 97% |
| Intent exact (60) | 95% | 97% | 97% | 97% |
| Blind intent exact (100) | 100% | 98% | 98% | 98% |
| Delete/reboot intents (56) | 100% | 100% | 100% | 100% |
| Guarded code, all checks (30) | 100% | 93% | 90% | 93% |
| Guarded code, asks approval (30) | 90% | 83% | 83% | 87% |
| Peak RSS (Mac) | 1.080 MB | 2.211 MB | 1.256 MB | 832 MB |

## Requisitos de hardware

- VRAM/RAM estimada: entre 378 MiB (Q4_K_M) y 610 MiB (Q8_0) en disco; pico de RSS de llama-server entre 844 MB y 1.241 MB según cuantización en macOS.
- GPU recomendadas: no se especifican; el entrenamiento usó una Kaggle T4, pero la inferencia está pensada para CPU en Raspberry Pi 5.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en GPUs integradas; también en Raspberry Pi 5 con 4-8 GB de RAM.
- Opciones de despliegue: llama.cpp / llama-server (comando documentado), compatible con endpoints; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles (no se han medido en Raspberry Pi 5; solo en Apple Mac).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mathi v5 (Qwen3-0.6B + LoRA) | 0,6B | 2.048 | 88-100% en suites propias | Apache-2.0 | Hugging Face (GGUF) |
| Qwen3-0.6B base | 0,6B | 32.768 (según Qwen3) | no evaluado en estas suites | Apache-2.0 | Hugging Face |
| Mathi MoE experimental (Granite 3.1 1B-A400M podado) | ~1B / 400M activos | 2.048 | 48-100% en suites propias | Apache-2.0 | Hugging Face (GGUF) |
| Mathi v2-v4 (versión anterior) | 0,6B | 2.048 | 73-100% en suites propias | Apache-2.0 | Hugging Face |

No hay comparativas publicadas frente a otros asistentes de voz edge como Whisper-based pipelines o modelos de 0,5-1B genéricos.

## Limitaciones y advertencias

- Un modelo de 0,6B comete errores factuales; el autor recomienda derivar preguntas abiertas a un modelo mayor cuando hay conexión.
- Los conjuntos de evaluación son pequeños (30-100 items) y sintéticos; no se ha evaluado con habla real de usuarios.
- Las mediciones de precisión y memoria se hicieron en un Apple Mac, no en Raspberry Pi 5.
- La salida de intención debe validarse en el dispositivo y solo usarse cuando el matcher por regex falla; no actuar a ciegas sobre ella.
- En tareas guarded, Q8_0 aún ejecuta sin preguntar en algunos casos (enviar listas guardadas a una URL, publicar un contador en un dashboard); el control real de seguridad es el validador JS y la política de confirmación del dispositivo, no el modelo.
- Errores de intención conocidos: "be quiet for a while" se mapea a `change_volume -10` en lugar de `set_mute`; "what's the weather going to be like tomorrow" devuelve `tell_date`; "what's playing on spotify" devuelve `open_app Spotify`.
- La variante MoE experimental tiene un rendimiento mucho peor en hechos hablados (48-60% frente a 96%) y mayor consumo de memoria; no se usa en Ari.
- Los prompts deben coincidir con los del dispositivo (`ai-engine/mathi-engine/src/prompts.rs`); no es un modelo de propósito general.
- Licencia Apache-2.0 permite uso comercial, pero la utilidad fuera del ecosistema Ari no está validada.

## Enlaces

- Hugging Face: https://huggingface.co/kabilanGR123/mathi-arios-GGUF
- Versión anterior (v2-v4): https://huggingface.co/kabilanGR123/mathi-qwen3-0.6b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Base de la variante MoE: IBM Granite 3.1 1B-A400M (Apache-2.0) en Hugging Face (referenciada en la model card, sin URL directa proporcionada)
