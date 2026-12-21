# HallD/Muse-Glimmer-1.5-30B-RotQuant-11GB

## Resumen

Muse-Glimmer-1.5-30B-RotQuant-11GB es un checkpoint cuantizado de solo texto derivado de Muse Glimmer 1.5 30B (Meta), creado por el autor HallD mediante su herramienta RotQuant Studio. El modelo aplica una asignación mixta de precisión (3 y 4 bits) sobre bloques feed-forward de 256 pesos, un diseño de vocabulario basado en frecuencias y codificación entrópica de pesos, reduciendo el tamaño del GGUF de referencia de 15,686 GB a 10.999.469.171 bytes (aproximadamente un 29,9 % menos).

El resultado es un formato propietario `RQGLM3D` (`model.rqmx` + `model.json`) que requiere el decodificador de RotQuant y una ruta Metal optimizada para Apple Silicon. No es compatible con aplicaciones GGUF estándar ni con Transformers. El modelo está pensado para inferencia local en Mac con chip Apple silicon, con un contexto de 2.048 tokens y soporte de decodificación especulativa mediante un draft de 7,7 MB.

Su relevancia radica en demostrar que un modelo de 30B puede ejecutarse en un Mac de gama alta con una huella de memoria estimada de 15,2 GiB, manteniendo una degradación de perplejidad del 1,52 % respecto al Q4_K_XL de Unsloth. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Muse Glimmer 1.5 30B; detalles internos no disponibles) |
| Parametros totales | 30B (según nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 2.048 tokens (límite del servidor de chat de RotQuant) |
| Tipos de cuantizacion | Mixta 3-bit y 4-bit con asignación activation-aware, vocabulario por frecuencias y codificación entrópica; formato propietario RQGLM3D |
| Idiomas soportados | no disponible (evaluación de perplejidad en ocho idiomas, sin lista oficial) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.rqmx` (RQGLM3D) + `model.json`; no compatible con GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo es un derivado cuantizado del checkpoint de texto de Muse Glimmer 1.5 30B de Meta, obtenido a partir del GGUF `unsloth/Muse-Glimmer-1.5-30B-GGUF` en versión UD-Q4_K_XL. RotQuant aplica una asignación de precisión mixta de 3 y 4 bits sobre bloques feed-forward de 256 pesos, utiliza un layout de vocabulario basado en frecuencias y codifica los pesos con codificación entrópica. Los componentes de visión del modelo original se excluyen, por lo que el checkpoint es estrictamente de texto.

La evaluación se realizó sobre artículos de Wikipedia en ocho idiomas, con 2.000 remuestreos emparejados, puntuando los últimos 32 tokens de ventanas de 64. Se verificaron las 52 matrices de compuerta de atención frente a la referencia Q4. El modelo incluye un draft de 7,7 MB entrenado para decodificación especulativa con un verificador nativo que valida propuestas desde el estado oculto de la última capa con claves y valores rotados a 8 bits. No se dispone de datos sobre el entrenamiento original del modelo base (composición del dataset, tokens, RLHF/DPO).

## Capacidades

- Generación de texto conversacional en modo chat (pipeline `text-generation`, tag `conversational`).
- Razonamiento y respuesta en un único turno con streaming vía API compatible con `/v1/chat/completions`.
- Decodificación especulativa nativa con draft de última capa y verificación en KV8.
- Multilingüe parcial: se evaluó perplejidad en ocho idiomas (incluidos árabe y chino), aunque no hay lista oficial de idiomas soportados.
- Sin capacidades de visión: los componentes visuales del modelo original están excluidos.
- Sin soporte de tool calling, function calling ni agentes multi-paso documentado.
- Sin modo thinking documentado (la card menciona "reasoning" dentro del presupuesto de contexto, sin etiquetas think explícitas).
- Sin soporte de audio.

## Casos de uso

- Chat local en Mac Apple silicon: el modelo se ejecuta mediante RotQuant Studio o el servidor `glimmer_server` en el puerto 18943, pensado para un único usuario con generación greedy secuencial y contexto de 2.048 tokens.
- Asistente de escritorio offline: al caber en 15,2 GiB de memoria estimada, permite conversaciones privadas sin conexión en un Mac de gama alta, con streaming de respuestas.
- Prototipado de aplicaciones con API local: el endpoint compatible con OpenAI (`/v1/chat/completions`) permite integrar el modelo en scripts o clientes existentes sin modificar el código de llamada.
- Evaluación de técnicas de cuantización: el checkpoint sirve como referencia reproducible para comparar perplejidad y acuerdo top-1 frente a Q4_K_XL en tareas de lenguaje.
- Investigación en decodificación especulativa: el draft de 7,7 MB y el verificador KV8 permiten estudiar latencia y fidelidad de propuestas especulativas en hardware Metal.
- Generación de texto breve y resúmenes: con 2.048 tokens de contexto, es adecuado para descripciones, resúmenes de párrafos y respuestas cortas en un entorno local.
- Docencia y demostraciones: al ser un formato autocontenido con verificación SHA-256 y guía de despliegue, facilita reproducir experimentos de cuantización en aula o laboratorio.

## Benchmarks y rendimiento

Evaluación de perplejidad sobre Wikipedia (referencia: Unsloth UD-Q4_K_XL):

| Muestra | Artículos | Perplejidad Q4 | Perplejidad RotQuant | Cambio relativo | Cota superior 95 % | Acuerdo top-1 |
|---|---:|---:|---:|---:|---:|---:|
| A | 256 | 6,2188 | 6,2875 | +1,11 % | +1,52 % | 93,87 % |
| B | 256 | 5,6407 | 5,7502 | +1,94 % | +2,51 % | 93,36 % |
| Combinada | 512 | 5,9227 | 6,0128 | +1,52 % | +1,86 % | 93,62 % |

Otros datos publicados: KL medio frente al profesor de 0,02444 nats sobre 16.384 tokens puntuados; mayores cambios por idioma en árabe (+2,75 %) y chino (+2,35 %). El panel B no superó el requisito de confianza independiente. La calidad en contexto largo y la precisión en tareas quedaron fuera de la evaluación.

Rendimiento medido en Apple M5 Max (estudio de seis prompts): 26,57 tokens/s en decodificación y 22,10 tokens/s en chat completo. En una comprobación API de dos turnos, los 1.797 tokens generados coincidieron con la decodificación serial KV8.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 15,2 GiB según RotQuant Studio, incluyendo 2 GiB de margen para workspace; se recomienda dejar memoria adicional para macOS y otras aplicaciones.
- GPU recomendadas: Apple silicon (mediciones en Apple M5 Max); no hay soporte documentado para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: sí, en Mac Apple silicon de gama alta con al menos 16 GiB de memoria unificada; no se documenta compatibilidad con RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: RotQuant Studio (app macOS) o servidor standalone `scripts.glimmer_server`; requiere Xcode CLI, Git, Homebrew, uv y Rust, además de llama.cpp fijado a un commit concreto para leer metadatos GGUF.
- Latencia y throughput: 26,57 tokens/s de decodificación y 22,10 tokens/s de chat completo en M5 Max; una generación greedy simultánea.
- No compatible con vLLM, llama.cpp estándar, Ollama ni TGI, ya que el formato RQGLM3D requiere su propio decodificador.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-RotQuant-11GB | 30B | 2.048 tokens | RQGLM3D (propietario) | Apache 2.0 | HF, solo Apple silicon |
| unsloth/Muse-Glimmer-1.5-30B-GGUF (UD-Q4_K_XL) | 30B | no disponible | GGUF | Apache 2.0 (según base) | HF, multiplataforma |
| Meta Muse Glimmer 1.5 30B | 30B | no disponible | no disponible | no disponible | HF (meta-models) |

El RotQuant ocupa 10.999.469.171 bytes frente a los 15,686 GB del GGUF Q4_K_XL de referencia, con un aumento de perplejidad del 1,52 %. Frente al GGUF estándar, pierde portabilidad (solo Apple silicon) y contexto (2.048 tokens en el servidor). No hay datos suficientes para comparar con otros modelos de 30B de la misma categoría.

## Limitaciones y advertencias

- Formato propietario `RQGLM3D`: no se puede abrir con aplicaciones GGUF estándar ni con Transformers; requiere el decodificador de RotQuant.
- Solo Apple silicon con Metal; no hay ruta documentada para CUDA, ROCm ni CPU.
- Contexto limitado a 2.048 tokens en el servidor de chat, que cubre plantilla, historial, razonamiento y respuesta.
- Solo texto: los componentes de visión del modelo original están excluidos.
- Una sola generación greedy simultánea en el servidor; sin batching documentado.
- Degradación de calidad medida: +1,52 % de perplejidad combinada y hasta +2,75 % en árabe; el panel B no superó el requisito de confianza independiente.
- La evaluación no cubre contexto largo ni precisión en tareas; no se han publicado benchmarks estándar.
- Riesgo de alucinación no cuantificado en la información disponible; aplican los sesgos del modelo base, no documentados aquí.
- La licencia Apache 2.0 se aplica al derivado, pero la procedencia del modelo base (Meta Muse Glimmer 1.5 30B) debe verificarse para uso comercial.
- Dependencias de compilación fijadas a commits concretos de RotQuant y llama.cpp; cambios de versión pueden romper el despliegue.
- Verificar integridad con `shasum -a 256 model.rqmx model.json` antes de usar.

## Enlaces

- Hugging Face: https://huggingface.co/HallD/Muse-Glimmer-1.5-30B-RotQuant-11GB
- Repositorio RotQuant: https://github.com/CodeHalwell/rotquant
- Guía de serving: https://github.com/CodeHalwell/rotquant/blob/f73c27cf921cabfbe4136c754d157085909c8b83/docs/glimmer_serving.md
- Informe de evaluación: https://github.com/CodeHalwell/rotquant/blob/f73c27cf921cabfbe4136c754d157085909c8b83/docs/glimmer_budget_2026_12_20.md
- Estudio de velocidad: https://github.com/CodeHalwell/rotquant/blob/f73c27cf921cabfbe4136c754d157085909c8b83/docs/glimmer_hidden_2026_12_20.md
- Comprobación API: https://github.com/CodeHalwell/rotquant/blob/f73c27cf921cabfbe4136c754d157085909c8b83/research/results/glimmer_serve_2026_12_20/chat.json
- Modelo base GGUF: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Dataset de evaluación: https://huggingface.co/datasets/wikimedia/wikipedia/tree/b04c8d1ceb2f5cd4588862100d08de323dccfbaa
