# DreamStarPaint/AetherTranslate-Qwen2-Audio-7B-int4

## Resumen

AetherTranslate-Qwen2-Audio-7B-int4 es una reescritura en pesos "físicos" (PMNN, Physical Modal Neural Network) del modelo Qwen2-Audio-7B-Instruct, publicada por el usuario DreamStarPaint. El autor descompone de forma matemáticamente equivalente las matrices de atención (QK) en modos acoplados de Kuramoto y las capas SwiGLU en espectros de frecuencia propia con direcciones de emisión, y después cuantiza el resultado a int4 nibble. El objetivo es reducir el peso del modelo de unos 13 GB en bf16 a 3,85 GB, de modo que pueda ejecutarse en una GPU con solo 4 GB de VRAM.

El modelo conserva la arquitectura del backbone original: 32 capas de transformer con hidden 4096, 32 cabezas de atención (head_dim 128), intermediate 11008 y vocabulario de 156032 tokens, más un encoder de audio Whisper-large-v3 (32 capas, d=1280) con un proyector multimodal. Según el autor, el modelo no ha sido sometido a un fine-tuning completo de traducción: la transcripción funciona de forma fiable, pero la traducción depende críticamente de la inyección de prompts few-shot en inglés.

Es relevante ahora porque propone una vía poco habitual para llevar modelos de audio de 7B a hardware muy limitado (RTX 3050 Laptop de 4 GB), a costa de una velocidad muy baja (aproximadamente 8 segundos por token) y de una ergonomía de prompting exigente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen2-Audio-7B-Instruct) reescrito en pesos PMNN: QK como modos acoplados de Kuramoto, SwiGLU como espectro de frecuencias propias; encoder de audio Whisper-large-v3 |
| Parametros totales | 6,478 B (202,45 M por capa en 10 tensores) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int4 nibble, per-row + group=64 simétrica, escala fp16 |
| Idiomas soportados | No disponibles (el autor muestra ejemplos chino-inglés, pero no se declara lista oficial) |
| Licencia | No disponible en el repositorio (el modelo base Qwen2-Audio-7B-Instruct es Apache-2.0) |
| Formato de pesos | No disponible explícitamente; el repo ocupa 3,85 GB (3,3 GB de tronco físico + 545 MB de pesos de borde) |

## Arquitectura y entrenamiento

El modelo no es un fine-tuning, sino una reescritura equivalente de los pesos del backbone de Qwen2-Audio-7B-Instruct. En la atención, la puntuación q·k/√d se expande con RoPE en componentes simétricas (cos) y antisimétricas (sin), y cada núcleo se descompone en rango 2 (σ, u, v), de modo que el forward usa proyecciones modales ⟨u, x⟩ con multiplicadores de fase cos/sin en lugar de W_q y W_k, apoyándose en la identidad de que la sincronización de Kuramoto es el gradiente de fase de la energía XY. En las capas SwiGLU, cada unidad oculta se factoriza mediante QR en dos modos receptores ortogonales y un núcleo de compuerta 2×2, con la norma de down como intensidad de emisión y su dirección normalizada. Los bias de q/k/v (presentes en la primera generación de Qwen) se incorporan como columna extra de dimensión 4097 con una constante 1 en la entrada, lo que explica que todos los tensores modales tengan última dimensión 4097.

El entrenamiento no se documenta: no hay datos sobre tokens, composición del dataset ni si hubo RLHF o DPO (el modelo hereda el entrenamiento del base). La innovación técnica destacada es la cuantización int4 con escala fp16 y grupo de 64, junto con la ejecución parcial: en una GPU de 4 GB el autor indica que 18-19 capas quedan residentes en GPU y el resto se comprime a CPU, lo que produce una velocidad aproximada de 8 segundos por token. El repositorio incluye código de inferencia independiente y un módulo de inyección de prompts (`pmnn_qwen.prompting`).

## Capacidades

- Transcripción de voz (ASR) fiable: el autor reporta transcripción "逐位" (literal) con el encoder de audio Whisper-large-v3.
- Traducción de voz (chino a inglés en los ejemplos) condicionada a prompts few-shot en inglés; sin few-shot el modelo tiende a comportarse como asistente conversacional.
- Conversación multimodal audio+texto heredada del modelo base.
- Generación de texto y razonamiento básico, limitados por la cuantización int4 y la velocidad.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no declaradas; los ejemplos disponibles son chino-inglés.
- No se mencionan modo de razonamiento ni etiquetas think, ni visión, ni audio de salida.

## Casos de uso

- Traducción de voz en tiempo casi real en hardware muy limitado: con 4 GB de VRAM y el perfil de prompt `guided` (system fuerte + ejemplos few-shot), el modelo puede traducir intervenciones cortas de chino a inglés en una RTX 3050 Laptop; la latencia de ~8 s/token lo hace apto para clips breves, no para streaming.
- Transcripción de notas de voz en entornos sin GPU dedicada: el perfil `asr` con la instrucción de no escribir frases introductorias reduce el gasto de tokens (el autor estima ~100 s ahorrados por cada frase de relleno evitada).
- Prototipado de pipelines de traducción voz-a-texto en investigación: sirve para validar arquitecturas PMNN y comparar el comportamiento de pesos físicos frente a transformers clásicos con el mismo backbone.
- Evaluación académica de cuantización int4 agresiva: el repositorio permite reproducir el efecto de int4 nibble con grupo 64 sobre un modelo de audio de 7B y medir la degradación frente a bf16 (13 GB).
- Demostraciones educativas de la equivalencia Kuramoto/atención: los tensores `rope.sym_u/v`, `rope.anti_u/v`, `swiglu.q_mode` y `swiglu.emit_dir` documentan paso a paso la descomposición física y pueden usarse en material docente.
- Despliegue en entornos con restricciones de memoria (edge computing, portátiles de gama baja) donde un modelo de 7B en bf16 no cabe, aceptando el coste de latencia.
- Integración en herramientas de accesibilidad para transcripción de audio en inglés/chino en equipos modestos, siempre que se inyecte el prompt correcto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta mediciones cualitativas de prompting (comparativa de salidas con distintos perfiles de system/few-shot) y datos de rendimiento: ~8 s/token en una RTX 3050 Laptop de 4 GB con 18-19 capas en GPU y el resto en CPU.

## Requisitos de hardware

- VRAM estimada: 3,85 GB de pesos (3,3 GB de tronco físico + 545 MB de pesos de borde) en int4; el autor indica un mínimo de 4 GB de VRAM más 16 GB de RAM.
- GPU recomendadas: RTX 3050 Laptop 4 GB (verificado por el autor); cualquier GPU con ≥4 GB de VRAM; en GPUs mayores puede residir el modelo completo y reducir la latencia.
- ¿Cabe en consumer GPU? Sí, en tarjetas de 4 GB o más; el autor destaca explícitamente la RTX 3050 Laptop.
- Opciones de despliegue: código de inferencia propio del repositorio (`pmnn_qwen`, con `examples/translate.py`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~8 segundos por token en 4 GB de VRAM; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AetherTranslate-Qwen2-Audio-7B-int4 | 6,478 B | No disponible | ~8 s/token en 4 GB; sin benchmarks | No disponible (base Apache-2.0) | Hugging Face (0 descargas, 0 likes) |
| Qwen2-Audio-7B-Instruct | ~7 B | No disponible | Modelo base de referencia; sin cuantizar ~13 GB en bf16 | Apache-2.0 | Hugging Face (oficial) |
| Whisper-large-v3 | ~1,55 B | No disponible | ASR de referencia; no traduce voz a voz | MIT (según release de OpenAI) | Hugging Face (oficial) |
| SeamlessM4T v2 | ~2,3 B | No disponible | Traducción voz-a-texto y voz-a-voz multilingüe | CC-BY-NC 4.0 (uso no comercial) | Hugging Face (Meta) |

La comparativa es aproximada: no hay benchmarks publicados para AetherTranslate que permitan comparar calidad frente a estos modelos; la ventaja diferencial es el tamaño en disco (3,85 GB) y el requisito de VRAM (4 GB), no el rendimiento.

## Limitaciones y advertencias

- No es un modelo de traducción entrenado: sin prompts few-shot en inglés el modelo actúa como asistente conversacional y genera aperturas, etiquetas o respuestas inventadas; el propio autor documenta que un system fuerte por sí solo no corrige el comportamiento.
- Las instrucciones en chino degradan gravemente la salida (el top-1 se convierte en la continuación del propio prompt); el autor recomienda instrucciones en inglés.
- Riesgo alto de alucinación en tareas de traducción cuando falta el contexto few-shot; la transcripción es más fiable que la traducción.
- Velocidad muy baja: ~8 s/token en 4 GB de VRAM implica minutos por frase, no apto para tiempo real.
- Licencia no declarada en el repositorio: aunque el base es Apache-2.0, la reescritura PMNN y los pesos int4 no especifican términos de uso comercial; conviene verificar con el autor antes de producción.
- Sesgos conocidos: no disponibles; al heredar el base Qwen2-Audio, arrastra los sesgos de su corpus de entrenamiento.
- Idiomas soportados no declarados formalmente; los únicos ejemplos documentados son chino-inglés.
- El repositorio no tiene descargas ni likes y fue creado y actualizado el mismo día (18/12/2026), lo que sugiere un proyecto experimental sin validación comunitaria.
- La cuantización int4 nibble con grupo 64 puede degradar la calidad respecto a bf16; no se publican métricas de esa degradación.
- No se documenta compatibilidad con servidores de inferencia estándar (vLLM, TGI, llama.cpp), lo que complica su integración en producción.

## Enlaces

- Hugging Face: https://huggingface.co/DreamStarPaint/AetherTranslate-Qwen2-Audio-7B-int4
- Modelo base: https://huggingface.co/Qwen/Qwen2-Audio-7B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.
