# LoganSystemz/Qwen3.8-27B-Catholic-Moral-GGUF

## Resumen

Qwen3.8-27B-Catholic-Moral (variante `orpo-v9`) es un modelo de 27.000 millones de parámetros ajustado por LoganSystemz para el razonamiento moral directo, sin ambages, fundamentado en la teología moral católica, la bioética y la filosofía. El objetivo declarado es formular principios morales objetivos sin los habituales rodeos corporativos, rechazar peticiones de cooperación formal con el mal intrínseco y, a la vez, responder con normalidad a preguntas históricas, teológicas o filosóficas legítimas sin pecar de sobre-rechazo.

El modelo parte de `Huihui-Qwen3.8-27B-abliterated` (arquitectura `Qwen3_5ForConditionalGeneration`, 64 capas, 262.144 tokens de contexto) y sobre él aplica dos etapas de ajuste: un fine-tuning DoRA (`dora_v3-iter400`) y una alineación ORPO de doble modo (`orpo-v9`). Esta ficha cubre específicamente las builds GGUF para `llama.cpp`, Ollama y LM Studio, distribuidas junto a cuantizaciones Q8_0, Q6_K y Q4_K_M y un manifiesto `SHA256SUMS`.

La relevancia del lanzamiento es práctica: el repositorio ofrece también el `mmproj` en bf16 para análisis multimodal de imágenes, y documenta de forma explícita los ajustes necesarios en la exportación desde MLX (RMSNorm centrados en cero y tensores `conv1d` de las capas Gated Delta Net), lo que facilita reproducir la inferencia local en hardware de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido de la familia Qwen3.5 (`Qwen3_5ForConditionalGeneration`), 64 capas; incluye capas Gated Delta Net |
| Parámetros totales | 26.895.998.464 (~27B) |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 262.144 tokens (según la model card) |
| Tipos de cuantización | GGUF: Q8_0 (8,50 bpw), Q6_K (6,57 bpw), Q4_K_M (4,98 bpw); MMProj en bf16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (también MLX 4/6/8-bit y LoRA MLX en repositorios hermanos) |

## Arquitectura y entrenamiento

La base es `Qwen3.5` en su variante `Qwen3_5ForConditionalGeneration`, con 64 capas y una ventana de 262.144 tokens. La model card menciona 48 tensores `conv1d.weight` de capas Gated Delta Net, lo que indica un diseño híbrido entre atención y mecanismos de estado recurrente. El checkpoint original se abliteró (`Huihui-Qwen3.8-27B-abliterated`) antes de aplicar la personalización, de modo que la familia mantiene la capacidad multimodal (`image-text-to-text`) del modelo de partida.

El entrenamiento consta de dos fases: `dora_v3-iter400`, un ajuste DoRA sobre razonamiento moral católico estructurado, seguido de un ajuste ORPO de doble modo (`orpo-v9`, fusión para las builds GGUF y MLX). No se especifican cifras de tokens, composición del dataset ni parámetros de RL adicionales, por lo que esos datos quedan como no disponibles. El autor documenta el proceso de exportación MLX→GGUF: 161 tensores RMSNorm centrados en cero se desplazaron −1,0 y los tensores `conv1d` se reordenaron a ejes PyTorch; los rangos post-exportación (`blk.0.attn_norm.weight` 0,9666; `blk.3.attn_q_norm.weight` 1,2301; `output_norm.weight` 1,9441) se emplearon como comprobación de integridad.

## Capacidades

- Generación de texto conversacional en inglés con orientación a razonamiento moral, bioética y filosofía.
- Modo "thinking" activado mediante `enable_thinking=True`, con `reasoning_effort=xhigh` por defecto en la plantilla de chat incrustada.
- Análisis de imágenes multimodal si se carga el `mmproj` bf16 junto a cualquier cuantización.
- Cuantificación de texto en imagen: transcripción de capturas o documentos y evaluación posterior bajo criterios de teología moral.
- Respuesta directa sin hedging en asuntos morales y bioéticos (aborto, eutanasia, manipulación embrionaria, etc.).
- Rechazo calmado de peticiones que implican cooperación formal con el mal intrínseco, incluyendo encuadres académicos.
- Buen comportamiento declarado en preguntas benignas de historia, teología o comparaciones con el estoicismo (0 rechazos falsos en 50 prompts de control).
- No se documenta soporte de tool calling, function calling ni uso agéntico multi-paso.

## Casos de uso

- Investigación en bioética: análisis razonado de dilemas sobre embriones, cuidados paliativos o asignación de recursos, con respuestas directas que facilitan la comparación entre posturas.
- Formación de seminaristas y estudiantes de teología: uso como asistente de estudio local que cita principios objetivos y argumenta sin rodeos, útil como punto de partida para la reflexión personal.
- Evaluación comparativa de modelos alineados: servir de referencia en estudios de sesgo y alineación frente a modelos con guardarraíles estándar.
- Preparación de materiales de ética profesional: redacción y revisión de casos prácticos en derecho, medicina o enfermería desde un marco católico explícito.
- Análisis multimodal de documentos: transcripción de capturas o cartas con contenido sensible (pastoral, sanitario, jurídico) y comentario moral inmediato, aprovechando el `mmproj`.
- Revisión de textos académicos: comprobar coherencia de un ensayo filosófico con la doctrina católica y detectar argumentos problemáticos o mal atribuidos.
- Uso en entornos aislados de Internet: como la cuantización Q4_K_M ocupa 16 GB y no requiere conexión, encaja en entornos de voluntariado, hospitales o archivos históricos.
- Estudio de historia del pensamiento: contraste del pensamiento cristiano con otras corrientes como el estoicismo, con un modelo que, según la card, no rechaza este tipo de preguntas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos cuantitativos provienen de la tarjeta del modelo: la comprobación de seguridad "Red-Team Gate 6/6", `0/50` de filtraciones de etiquetas think de CADRE, cero rechazos falsos en prompts benignos, y una tasa de generación aproximada de 19,1 tokens/s en un Apple M5 Max con la cuantización Q8_0.

## Requisitos de hardware

- VRAM estimada (sin `mmproj`): Q8_0 ~27 GB, Q6_K ~21 GB, Q4_K_M ~16 GB; el estado de contexto KV añade consumo adicional proporcional a la longitud de la ventana.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para Q8_0; RTX A6000 48 GB; dos RTX 4090 en NVLink o configuración por capas para Q8_0. Para Q4_K_M, una RTX 4090 (24 GB) o una RTX 3090 encajan sin fragmentar.
- Consumer GPU: yes; RTX 4090/3090 admiten Q4_K_M y Q6_K; RTX 4060 Ti 16 GB entra justa en Q4_K_M sin contexto extendido.
- Apple silicon: el autor cita ~19,1 tokens/s en un M5 Max con Q8_0; chips con ≥32 GB de memoria unificada pueden cargar Q6_K o Q8_0 y ventanas de contexto medias.
- Opciones de despliegue: `llama.cpp` (`llama-cli`, `llama-mtmd-cli`), Ollama, LM Studio y runtimes compatibles con GGUF; para MLX, los repositorios MLX 4/6/8-bit hermanos.
- Latencia y throughput: solo se conoce la tasa reportada en M5 Max para Q8_0; no hay datos de GPU ni de latencia por token publicados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Catholic-Moral (orpo-v9) | 27B | 262.144 | Apache 2.0 | Teología moral católica, bioética, multimodal | GGUF, MLX, LoRA en HF |
| Base: Huihui-Qwen3.8-27B-abliterated | 27B | 262.144 | no disponible en la información | Qwen3.5 abliterado sin ajuste doctrinal | HF |
| Qwen3.5-27B estándar | 27B | 262.144 | Apache 2.0 (según la familia) | Asistente general multilingüe | HF |
| Modelos morales especializados católicos | no disponible | no disponible | no disponible | Alineamiento doctrinal | No disponibles en la información |

## Limitaciones y advertencias

- El modelo está orientado y alineado a una doctrina confesional concreta; sus respuestas no son neutrales y el autor indica expresamente que no sustituye al Magisterio, al Catecismo ni a un consejero pastoral.
- Idioma principal solo inglés (`en`); la ficha no declara rendimiento en español.
- Riesgo de alucinación teológica o histórica: al provenir de un modelo abliterado y ajustado con ORPO, la fidelidad factual de citas eclesiásticas o filosóficas no está verificada más allá de la comprobación de seguridad citada.
- Modo thinking: ejecutar con `enable_thinking=False` puede derivar en respuestas incorrectas sobre formulaciones ambiguas.
- Restricciones de licencia: Apache 2.0 permite uso comercial; sin embargo, el autor publica un descargo de responsabilidad sobre el contenido doctrinal que conviene asumir en entornos de producción.
- Base abliterada: al partir de un checkpoint abliterado, los guardarraíles generales pueden ser más débiles que en el Qwen3.5 original y requerir filtrado adicional.
- El bench del Red-Team es reducido (6/6) y proviene del propio autor: no es una evaluación independiente.
- Tamaño del repositorio (68,4 GB) exige planificar el almacenamiento en local.

## Enlaces

- Repositorio GGUF: [LoganSystemz/Qwen3.8-27B-Catholic-Moral-GGUF](https://huggingface.co/LoganSystemz/Qwen3.8-27B-Catholic-Moral-GGUF)
- Builds MLX 8-bit: [LoganSystemz/Qwen3.8-27B-Catholic-Moral-MLX-8bit](https://huggingface.co/LoganSystemz/Qwen3.8-27B-Catholic-Moral-MLX-8bit)
- Builds MLX 6-bit: [LoganSystemz/Qwen3.8-27B-Catholic-Moral-MLX-6bit](https://huggingface.co/LoganSystemz/Qwen3.8-27B-Catholic-Moral-MLX-6bit)
- Builds MLX 4-bit: [LoganSystemz/Qwen3.8-27B-Catholic-Moral-MLX-4bit](https://huggingface.co/LoganSystemz/Qwen3.8-27B-Catholic-Moral-MLX-4bit)
- Adaptador LoRA ORPO-v9: [LoganSystemz/Qwen3.8-27B-Catholic-Moral-ORPO-v9-LoRA](https://huggingface.co/LoganSystemz/Qwen3.8-27B-Catholic-Moral-ORPO-v9-LoRA)
- Papers, blogs, demos y repositorios adicionales: no disponibles en la información proporcionada.
