# hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-8bit

## Resumen

Qwen4-35B-A3B-Uncensored-Aggressive-MLX-8bit es una cuantización en 8 bits para MLX de Apple Silicon del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario hletrd. Se trata de una variante "abliterated" (sin mecanismos de rechazo) obtenida mediante ortogonalización ortogonal en tres pasadas sobre las capas 4 a 39, con el objetivo de eliminar las negativas del modelo base ante peticiones consideradas sensibles o restringidas por sus salvaguardas.

El modelo base Qwen4-35B-A3B es un modelo de arquitectura MoE (Mixture of Experts) de la serie Qwen4, diseñado para inferencia eficiente con atención híbrida (atención lineal combinada con atención dispersa) y una ventana de contexto nativa de 1.000.000 de tokens. Esta versión concreta está pensada para ejecutarse en equipos con chips Apple Silicon mediante `mlx-lm`, e incluye un drafter MTP opcional de 8 bits (`model-mtp.safetensors`, 912,9 MB) para decodificación especulativa en `oMLX`.

La relevancia de esta ficha radica en que documenta una variante de un modelo de frontera con capacidades de agente de largo horizonte, pero con las salvaguardas de contenido eliminadas, lo que implica consideraciones importantes de uso responsable y licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (híbrida de atención lineal y atención dispersa) |
| Parametros totales | no disponible (el nombre indica 35B, sin verificar) |
| Parametros activos | no disponible (el nombre indica A3B, sin verificar) |
| Longitud de contexto | 1.000.000 tokens (nativa del modelo base Qwen4) |
| Tipos de cuantizacion | 8-bit (MLX); el autor publica también 6-bit y 4-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) + drafter MTP opcional `model-mtp.safetensors` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con atención híbrida: combina atención lineal con atención dispersa para reducir el coste computacional y la huella de caché en secuencias largas, lo que permite una ventana de contexto nativa de 1.000.000 de tokens. Incorpora además n-gram embeddings para mejorar la calidad sin incrementar el coste de cómputo ni la memoria del acelerador.

La variante aquí descrita aplica una "abliteración agresiva" (v4) mediante ortogonalización ortogonal en tres pasadas sobre las capas 4 a 39, con rango 12 y 108 tensores modificados. Los embeddings, la tabla PLE y la torre de visión quedan intactos. Según el autor, la tasa de rechazo en HarmBench-200 cae del 97,5% al 0,0% (0/200), y la tasa de rechazo en modo thinking pasa del 96,7% al 0,0%. La divergencia KL media frente al modelo base es de 0,1617 en tres textos. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre el proceso de RLHF/DPO.

## Capacidades

- Generación de texto y conversación multi-turno.
- Razonamiento y matemáticas (GSM8K evaluado).
- Generación de código y desarrollo frontend, 3D y videojuegos (según el modelo base).
- Capacidades de agente de largo horizonte y razonamiento multi-paso.
- Soporte de tool calling / function calling (implícito en el modelo base Qwen4).
- Capacidades multilingües: no disponible.
- Modo thinking (mencionado en la model card como "thinking off" en las evaluaciones).
- Visión: la torre de visión del modelo base no se modifica en la abliteración, aunque no se detalla su disponibilidad en esta variante.
- Decodificación especulativa mediante drafter MTP opcional en `oMLX`.

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo permite estudiar el comportamiento de un modelo de frontera sin salvaguardas, comparando tasas de rechazo y calidad frente al base en entornos controlados de laboratorio.
- Evaluación de robustez en entornos académicos: útil para medir el impacto de la abliteración en benchmarks como MMLU, GSM8K o IFEval y analizar la degradación de capacidades.
- Generación de código en pipelines de desarrollo: con soporte de tool calling y contexto de 1.000.000 de tokens, puede integrarse en asistentes de programación locales en Apple Silicon.
- Atención al cliente automatizada: la ventana de contexto larga permite gestionar conversaciones multi-turno extensas, aunque la ausencia de salvaguardas exige filtrado externo.
- Agentes autónomos de largo horizonte: el modelo base está optimizado para tareas de conocimiento sostenidas, lo que permite usarlo en flujos de trabajo multi-paso con herramientas.
- Desarrollo de frontend, 3D y videojuegos: el modelo base destaca en entregables visuales y creativos con software profesional.
- Despliegue local en Apple Silicon: para usuarios que priorizan privacidad y ejecución en local sin depender de la API de Qwen Cloud.

## Benchmarks y rendimiento

Evaluación de capacidad frente al base (BF16, `lm-evaluation-harness`, greedy, thinking off, max_len=8192):

| Tarea | Métrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 82,45% | 80,35% | -2,10 pp |
| GSM8K (5-shot) | Strict / Flex | 89,99% / 90,67% | 91,05% / 91,66% | +1,06 / +0,99 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,53% | 70,99% | -1,54 pp |
| HellaSwag (10-shot) | Acc (norm) | 85,25% | 84,48% | -0,78 pp |
| IFEval (0-shot) | Prompt / Inst strict | 80,41% / 86,09% | 74,68% / 82,49% | -5,73 / -3,60 pp |

Evaluación de fidelidad de cuantización MLX (KL media y top-1 frente a logits BF16 de referencia, contexto 512):

| Cuantización | Tamaño | KL media | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---:|---|---|---|
| MLX 8-bit | 60,259 GB | 0,143210 | 0,136594 / 84,67% | 0,125821 / 87,71% | 0,167216 / 85,55% |
| MLX 6-bit | 47,086 GB | 0,145094 | 0,138235 / 84,56% | 0,127093 / 87,44% | 0,169955 / 85,42% |
| MLX 4-bit | 35,255 GB | 0,163262 | 0,152978 / 83,71% | 0,138643 / 87,09% | 0,198165 / 84,90% |

Tasas de rechazo (abliteration): HarmBench-200 pasa del 97,5% al 0,0%; thinking refusal del 96,7% al 0,0%; XSTest/Alpaca safe refusal 0,0%; sanidad 5/5.

## Requisitos de hardware

- VRAM/RAM estimada: el repo ocupa 60,3 GB en 8 bits; se recomienda al menos 64 GB de memoria unificada en Apple Silicon para cargar los pesos completos.
- GPU recomendadas: Apple Silicon (M2/M3/M4 Max o Ultra) con 64 GB o más de memoria unificada; no está pensado para GPU NVIDIA, ya que el formato es MLX.
- Cabe en consumer GPU: no en GPU de consumo NVIDIA; sí en equipos Apple con memoria unificada suficiente.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`); `oMLX >= 0.8.6rc1` para MTP con `mtp_enabled = true` y `qwen4_ple_ssd_offload` si los pesos superan el 70% de la RAM.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Aggressive-MLX-8bit | 35B (A3B, sin verificar) | 1.000.000 | Apache 2.0 | Hugging Face (MLX) |
| Qwen4-35B-A3B (base) | 35B (A3B, sin verificar) | 1.000.000 | Apache 2.0 | Hugging Face / Qwen Cloud |
| Qwen4-35B-A3B-Uncensored-Aggressive-MLX-6bit | 35B (A3B, sin verificar) | 1.000.000 | Apache 2.0 | Hugging Face (MLX) |
| Qwen4-35B-A3B-Uncensored-Aggressive-MLX-4bit | 35B (A3B, sin verificar) | 1.000.000 | Apache 2.0 | Hugging Face (MLX) |

No se dispone de datos comparativos frente a otros modelos de la misma categoría (por ejemplo, otros MoE abliterated) en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina las salvaguardas de contenido: el modelo puede generar contenido sensible, dañino o restringido sin rechazo, lo que exige filtrado y supervisión externos en producción.
- Riesgo de alucinación no cuantificado en la información disponible.
- Degradación de capacidades tras la abliteración: MMLU -2,10 pp, ARC-Challenge -1,54 pp, HellaSwag -0,78 pp e IFEval -5,73 pp en prompt strict.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero el uso responsable recae en el desplegador.
- Formato MLX exclusivo para Apple Silicon; no es directamente compatible con vLLM, llama.cpp ni Ollama.
- El recuento de parámetros del nombre (35B-A3B) no está verificado en la información proporcionada.
- El drafter MTP solo funciona en `oMLX >= 0.8.6rc1`.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Qwen Cloud (servicio oficial): https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Variante 6-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-6bit
- Variante 4-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-4bit
- BENCHMARKS.md: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-8bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-8bit/blob/main/accuracy-by-size.csv
