# eduardoworrel/alias3-micro-1026-MLC-q4f32_1

## Resumen

alias3-micro-1026-MLC-q4f32_1 es una compilación cuantizada del modelo alias3-micro-1026 de Alias Robotics, empaquetada con MLC-LLM y WebLLM para su ejecución íntegra en el navegador mediante WebGPU. El modelo base es un transformer híbrido de la familia Qwen3.5 (4B parámetros) que incorpora capas GatedDeltaNet junto con atención estándar, y añade una interfaz de decisión tipada basada en un cabezal bilineal tipo pointer network, inspirada en la arquitectura dual System 1 / System 2 de Kahneman. Está orientado a ciberseguridad y a la toma de decisiones rápidas de un solo paso (System 1) además de la generación de texto convencional (System 2).

La relevancia de esta variante concreta reside en que demuestra la viabilidad de ejecutar un modelo con cabezales de decisión especializados completamente en el cliente, sin servidor, con un peso total de 2,37 GB distribuido en 76 shards. La cuantización q4f32_1 mantiene las activaciones en fp32 mientras cuantiza los pesos a 4 bits, lo que preserva la fidelidad de las lecturas del estado oculto necesarias para el cabezal de decisión, con una precisión estadísticamente indistinguible del original en bf16 según las pruebas publicadas por el autor de la compilación.

El modelo se publica bajo licencia Apache 2.0 y se etiqueta como "research preview" en la model card del modelo base. La compilación la firma el usuario eduardoworrel, no el equipo de Alias Robotics, y está pensada para experimentación con WebLLM 0.2.86 en Chrome WebGPU, con un tiempo de carga medido de 26,3 segundos en un Apple M2 Pro y 1,2 segundos por decisión de un solo prefill.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5 con capas GatedDeltaNet y cabezal de decisión bilineal (pointer head) |
| Parametros totales | 4B (según el model lib oficial Qwen3.5-4B referenciado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (configurada por el compilador en mlc-chat-config.json, sin valor publicado) |
| Tipos de cuantizacion | q4f32_1 (pesos 4 bits, activaciones fp32); existe variante q4f16_1 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLC (params_shard_0.bin a params_shard_75.bin), ndarray-cache.json, tensor-cache.json; librería WebAssembly precompilada externa |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura transformer híbrida de la familia Qwen3.5 que combina capas de atención con capas GatedDeltaNet, un mecanismo de estado lineal recurrente que reduce el coste computacional en secuencias largas. Sobre esa columna vertebral, el modelo incorpora un cabezal de decisión tipada ("decision head") de naturaleza bilineal, adaptado de la línea Jev / System One de TypeSafe AI y de las pointer networks de Vinyals et al. (2015). Este cabezal permite resolver decisiones de un solo forward pass (System 1) seleccionando directamente entre opciones tipadas (sí/no, elección múltiple, nivel de severidad) mediante un puntero sobre representaciones internas, en lugar de generar tokens autoregresivamente.

La compilación q4f32_1 se produjo con mlc-llm con soporte nativo de qwen3_5, más una edición del loader (prefijo de claves) realizada por el compilador, y utiliza la librería de modelo precompilada oficial de mlc-ai (Qwen3.5-4B-q4f32_1_cs1k-webgpu.wasm, v0_2_86). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La model card menciona únicamente que el modelo base se etiqueta como "research preview" y remite al paper arXiv:2610.16550 para los detalles de entrenamiento y del interfaz System 1 / System 2.

## Capacidades

- Generación de texto autoregresiva (System 2) mediante el bucle de decodificación estándar sobre los mismos pesos.
- Decisiones tipadas de un solo paso (System 1): preguntas de sí/no, elección múltiple y estimación de severidad, resueltas mediante el cabezal bilineal o mediante lectura directa de logits.
- Lectura de estado oculto recuperado por mínimos cuadrados a partir de los logits completos (32.768 filas de vocabulario), con error de recuperación ≤ 8e-5 usando la matriz P de 8.192 filas en f32.
- Ejecución íntegra en navegador mediante WebLLM 0.2.86 y WebGPU, sin runtime de servidor.
- Soporte de cuantización q4f32_1 con activaciones fp32 para preservar la fidelidad de las lecturas del cabezal.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; la arquitectura dual sugiere un uso por pasos separados (decisión + generación), pero no se documenta un orquestador de agentes.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Triaje de alertas de seguridad en el cliente: el modelo puede clasificar eventos (sí/no, elección múltiple, severidad) con una sola pasada de inferencia de 1,2 s en WebGPU, lo que permite desplegar un clasificador de triaje directamente en el navegador del analista sin enviar datos a un servidor.
- Asistente de ciberseguridad embebido en una web app: al ejecutarse íntegramente en el navegador con 2,37 GB de pesos, permite ofrecer chat de análisis de incidentes sin infraestructura backend ni exposición de datos sensibles fuera del dispositivo.
- Evaluación de severidad de hallazgos: el cabezal head_score.bin ofrece una lectura de severidad exacta en 22/50 casos y ±1 en 50/50 (frente a 26/50 y 47/50 del original), útil como proof of concept para priorizar vulnerabilidades en paneles de seguridad.
- Filtrado y enrutamiento de consultas: las decisiones de elección múltiple (38/57 con logits, 45/57 con cabezal) permiten clasificar consultas entrantes en categorías tipadas antes de derivarlas a un modelo mayor o a un humano.
- Demostraciones y formación en ciberseguridad: al no requerir servidor, el modelo puede distribuirse como parte de un curso o taller interactivo que funcione offline en el navegador del alumno.
- Prototipado de interfaces de decisión tipada: investigadores que quieran experimentar con el paradigma System 1 / System 2 y pointer heads pueden usar esta compilación como referencia ejecutable en WebGPU sin montar un stack de PyTorch.
- Validación cruzada de compilaciones cuantizadas: el repo incluye comparativas frente a las variantes ONNX (decode-only fp32, q4f16) y LiteRT, lo que lo convierte en un banco de pruebas para estudiar la degradación de fidelidad entre backends.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden al conjunto de prueba de decisión System 1 (50-65 preguntas por modo), comparando la compilación MLC q4f32_1 con el original en PyTorch bf16.

| Metrica | Original (PyTorch bf16) | MLC q4f32_1 |
|---|---|---|
| Si/no (65) · logits | 54/65 | 54/65 |
| Si/no (65) · head.bin | 54/65 | 54/65 |
| Eleccion multiple (57) · logits | 39/57 | 38/57 |
| Eleccion multiple (57) · head.bin | 46/57 | 45/57 |
| Severidad (50) exacta · logits | 20/50 | 20/50 |
| Severidad (50) exacta · head_score.bin | 26/50 | 22/50 |
| Severidad (50) ±1 · head_score.bin | 47/50 | 50/50 |
| Respuestas cambiadas vs original | — | 19,8% |

Pruebas pareadas de McNemar: 0 de 10 tests con diferencia significativa antes o después de corrección de Holm. El conjunto de prueba solo detecta pérdidas grandes. En cuanto a rendimiento de ejecución en navegador (Chrome WebGPU, Apple M2 Pro): carga de 26,3 s, 1,2 s por decisión con un solo prefill (mediana 1,19 s, p90 3,9 s), 5,8 s de media por sonda cuando se leen todas las salidas. Coincidencia de decisiones con el original: 138/172 (lectura por defecto por modo). Correlación de Pearson del cabezal frente a ONNX decode-only fp32: 0,979 (sí/no) y 0,970 (severidad); frente a ONNX decode-only q4f16: 0,9994 y 0,9990.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo se ejecuta en el navegador sobre WebGPU y reside en memoria del dispositivo. El repo ocupa 2,37 GB en disco (76 shards) y debe caber en la memoria accesible por el navegador.
- GPU recomendadas: cualquier GPU con soporte WebGPU estable; las mediciones publicadas se hicieron en un Apple M2 Pro con Chrome. No se publican mediciones en A100, H100 ni RTX 4090 para esta compilación concreta.
- Compatibilidad con GPU de consumo: sí, siempre que el navegador exponga WebGPU; el límite práctico es la memoria del dispositivo y la implementación de WebGPU del navegador.
- Opciones de despliegue: WebLLM 0.2.86 sobre WebGPU (ruta medida); alternativas del mismo autor en ONNX (transformers.js, GenAI, decode-only) y LiteRT.js.
- Latencia y throughput: 26,3 s de carga inicial, 1,2 s por decisión con un solo prefill, 5,8 s de media por sonda con todas las lecturas, en Chrome WebGPU sobre Apple M2 Pro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| alias3-micro-1026-MLC-q4f32_1 (este) | 4B | no disponible | MLC / WebLLM WebGPU | Apache 2.0 | Activa fp32, cabezal de decisión |
| alias3-micro-1026-MLC-q4f16_1 | 4B | no disponible | MLC / WebLLM WebGPU | Apache 2.0 | Activa fp16, menor fidelidad de cabezal |
| alias3-micro-1026-ONNX-decode-only | 4B | no disponible | ONNX Runtime (fp32 y q4f16) | Apache 2.0 | Referencia de fidelidad; requiere servidor o runtime nativo |
| alias3-micro-1026-LiteRT | 4B | no disponible | LiteRT.js | Apache 2.0 | Alternativa de despliegue en navegador |
| alias3-micro-1026 (base) | 4B | no disponible | PyTorch bf16 | Apache 2.0 | Referencia original; no ejecutable en navegador |

No se dispone de comparativas con modelos de otras familias (por ejemplo, Qwen3.5-4B sin cabezal o modelos de ciberseguridad equivalentes) en la información proporcionada.

## Limitaciones y advertencias

- El modelo base se etiqueta como "research preview"; no está validado para producción crítica.
- El cabezal de severidad (head_score.bin) es una prueba de concepto ajustada sobre 30 casos sintéticos; usarlo como scorer de severidad requiere un conjunto etiquetado más amplio e independiente.
- El conjunto de prueba System 1 (50-65 preguntas por modo) solo detecta pérdidas grandes de precisión; la equivalencia estadística con el original no garantiza ausencia de degradación fina.
- El 19,8% de las decisiones individuales cambian respecto al original, aunque la precisión agregada no difiera de forma significativa.
- La recuperación del estado oculto por mínimos cuadrados depende de la matriz P en f32; con otras configuraciones el error puede aumentar.
- Riesgo de alucinación en generación (System 2): no se documentan evaluaciones de factualidad ni de sesgo.
- Idiomas soportados no declarados; no se garantiza un comportamiento multilingüe uniforme.
- Licencia Apache 2.0 permite uso comercial, pero la condición de "research preview" del modelo base aconseja revisar la model card original antes de desplegar.
- La compilación la firma un tercero (eduardoworrel), no Alias Robotics; la procedencia del model lib es un binario precompilado oficial de mlc-ai.
- Dependencia de WebGPU: la disponibilidad y estabilidad de WebGPU varía entre navegadores y sistemas operativos; las mediciones se limitan a Chrome sobre Apple M2 Pro.
- Longitud de contexto no publicada; el compilador la fijó en mlc-chat-config.json sin documentar el valor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/eduardoworrel/alias3-micro-1026-MLC-q4f32_1
- Modelo base: https://huggingface.co/aliasrobotics/alias3-micro-1026
- Paper: https://arxiv.org/abs/2610.16550
- Pointer networks (Vinyals et al., 2015): https://arxiv.org/abs/1506.03134
- Variante ONNX transformers.js: https://huggingface.co/eduardoworrel/alias3-micro-1026-ONNX
- Variante ONNX GenAI: https://huggingface.co/eduardoworrel/alias3-micro-1026-ONNX-genai
- Variante ONNX decode-only: https://huggingface.co/eduardoworrel/alias3-micro-1026-ONNX-decode-only
- Variante MLC q4f16_1: https://huggingface.co/eduardoworrel/alias3-micro-1026-MLC-q4f16_1
- Variante LiteRT.js: https://huggingface.co/eduardoworrel/alias3-micro-1026-LiteRT
- Documentación de TypeSafe AI: https://docs.typesafe.ai
