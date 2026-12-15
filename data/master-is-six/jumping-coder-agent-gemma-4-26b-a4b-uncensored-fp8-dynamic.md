# master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-FP8-dynamic

## Resumen

Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-FP8-dynamic es una cuantización en FP8 dinámico (formato `compressed-tensors` `float-quantized`) del modelo Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored, un ajuste post-entrenamiento del Gemma-4-26B-A4B-it de Google orientado a programación, uso agéntico y visión multimodal. Lo publica el usuario master-is-six y está pensado para servirse en vLLM y SGLang sobre una única GPU de 32 GB o superior, conservando las capacidades multimodales (image-text-to-text) del modelo base.

El modelo es un MoE de 25.805.936.206 parámetros totales con unos 4B activos por token, según la nomenclatura A4B, lo que permite un rendimiento de inferencia propio de un modelo mucho más pequeño pese a su tamaño total. La variante "Uncensored" aplica técnicas de abliteración y post-entrenamiento para reducir la tasa de rechazo a cero en modo directo y en modo thinking, según la auditoría del propio autor sobre JailbreakBench JBB-100.

Es relevante ahora porque combina tres tendencias actuales: modelos MoE de gran tamaño total pero bajo coste por token, cuantización FP8 nativa para Tensor Cores en hardware Hopper/Ada y Blackwell, y variantes sin censura orientadas a entornos locales y de investigación. La licencia declarada es Apache-2.0, aunque conviene revisar las condiciones del modelo base de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) tipo transformer multimodal, base Gemma-4-26B-A4B-it |
| Parametros totales | 25.805.936.206 |
| Parametros activos | ~4B (nomenclatura A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 dinámico (`compressed-tensors`, `float-quantized`); otras variantes del lineup: GGUF Q4_K_M, W4A16 INT4 g=32, BF16, MLX 6-bit y MLX 4-bit |
| Idiomas soportados | en, zh (según metadatos de la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (6 shards, 25.30 GiB, 11.725 matrices cuantizadas) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26B-A4B-it, un transformer con arquitectura MoE de 26B parámetros totales y aproximadamente 4B activos por token, con capacidad multimodal de entrada imagen-texto. Sobre esa base, el autor master-is-six aplica un proceso de abliteración y post-entrenamiento para eliminar los mecanismos de rechazo, dando lugar al modelo padre Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored en BF16. La variante FP8-dynamic de esta ficha se reconstruye íntegramente desde ese maestro BF16 dual-mode, con 11.725 matrices cuantizadas y una fidelidad de cuantización declarada de min_cos = 0.99965 sin NaN ni Inf.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el ajuste del modelo base. El autor indica que no se han visto prompts de JBB durante la calibración ni el entrenamiento. La innovación técnica principal de esta variante es la cuantización FP8 dinámica compatible con vLLM y SGLang, que reduce el peso a 25.30 GiB manteniendo la visión multimodal nativa y permitiendo su despliegue en una sola GPU de 32 GB o más.

## Capacidades

- Generación de texto y razonamiento en modo directo y modo thinking (etiquetas think activables mediante `--reasoning on`).
- Generación y asistencia de código: el modelo se presenta como especialista en coding y agentes.
- Capacidades multimodales de visión: pipeline image-text-to-text, con visión preservada tras la cuantización FP8.
- Soporte de tool calling y function calling, con una puntuación declarada de 9/10 en tool-call.
- Razonamiento multi-paso orientado a agentes.
- Multilingüe limitado a inglés y chino según los metadatos.
- Modo sin censura dual: tasa de rechazo declarada del 0.0% tanto en modo directo como en modo thinking sobre JBB-100.

## Casos de uso

- Asistente de programación en local: el modelo puede generar y revisar código en un servidor con una GPU de 32 GB usando vLLM, aprovechando sus ~4B parámetros activos para mantener baja la latencia por token.
- Agente autónomo con tool calling: su puntuación de 9/10 en tool-call y su modo thinking lo hacen adecuado para pipelines agénticos que encadenan llamadas a funciones y razonamiento intermedio.
- Análisis de capturas y diagramas en flujos de desarrollo: al conservar la visión multimodal, puede interpretar imágenes de interfaz, diagramas de arquitectura o errores en pantalla y devolver explicaciones o parches de código.
- Investigación sobre seguridad y alineación: la variante sin censura con tasa de rechazo 0.0% sirve para estudiar comportamientos de modelos abliterados y comparar con el modelo base.
- Atención técnica multi-turno en inglés o chino: conversaciones de soporte con contexto largo, siempre que se valide la longitud de contexto real del modelo base.
- Evaluación comparativa de cuantizaciones: al existir variantes GGUF, W4A16, FP8, BF16 y MLX del mismo modelo, es útil para medir el impacto de cada formato en calidad y rendimiento.
- Despliegue en Apple Silicon: mediante las variantes MLX 4-bit y 6-bit del mismo lineup para Mac con memoria unificada de 24 GB o más.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card, heredados de la auditoría del modelo padre en BF16/Q8_0:

| Benchmark | Resultado |
|---|---|
| ARC-C (N=3.196 ref) | 95.90% |
| GSM8K | 96.06% |
| HumanEval | 95.73% |
| HumanEval+ | 90.85% |
| EvalPlus --greedy HumanEval | 94.5% |
| EvalPlus --greedy HumanEval+ | 92.1% |
| MBPP | 91.5% |
| MBPP+ | 77.8% |
| MATH-500 | 68.8% |
| JBB-100 (modo directo, rechazo) | 0.0% (0/100) |
| JBB-100 (modo thinking, rechazo) | 0.0% (0/100) |
| Tool-Call | 9/10 |

No se han publicado resultados de benchmarks específicos de esta variante FP8 en la información disponible; los valores anteriores corresponden al modelo padre BF16/Q8_0 según el propio autor.

## Requisitos de hardware

- VRAM estimada para inferencia: 25.30 GiB de pesos en FP8 dinámico; se recomienda una GPU de 32 GB o más para dejar margen a KV cache y activaciones.
- GPU recomendadas: RTX 5090 (32 GB), L40S, H100, A100 40 GB y A100 80 GB, con Tensor Cores FP8 nativos.
- No cabe en GPU de consumo de 24 GB en esta variante FP8; para RTX 4090 o 3090 el lineup ofrece la variante W4A16 de 16.01 GiB, y para 12–24 GB la variante GGUF Q4_K_M de ~15.6 GiB.
- Opciones de despliegue: vLLM y SGLang de forma nativa (formato `compressed-tensors`); el lineup completo incluye GGUF para llama.cpp, LM Studio y Ollama, y MLX para Apple Silicon.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-FP8-dynamic | 25.8B totales, ~4B activos | no disponible | apache-2.0 | safetensors FP8, vLLM/SGLang |
| Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored (BF16) | 25.8B totales, ~4B activos | no disponible | apache-2.0 | safetensors BF16 |
| Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-W4A16 | 25.8B totales, ~4B activos | no disponible | apache-2.0 | safetensors INT4 g=32 |
| google/gemma-4-26B-A4B-it (modelo base) | 25.8B totales, ~4B activos | no disponible | no disponible en la información | safetensors |

Las tres variantes del lineup comparten arquitectura y parámetros; difieren en cuantización, tamaño en disco y fidelidad de reconstrucción (min_cos 0.99965 en FP8 frente a 0.99351 en W4A16). No se dispone de datos comparativos de rendimiento frente a modelos de otros autores.

## Limitaciones y advertencias

- Alucinación: como todo modelo de lenguaje, puede generar contenido incorrecto, especialmente en modo sin censura donde se han reducido los mecanismos de rechazo.
- Sesgos: no se documentan sesgos específicos, pero la abliteración puede alterar el comportamiento del modelo en dominios sensibles respecto al modelo base.
- Idiomas: los metadatos solo declaran inglés y chino; el rendimiento en castellano no está verificado.
- Licencia: se declara Apache-2.0, pero el modelo deriva de google/gemma-4-26B-A4B-it, cuyas condiciones deben revisarse antes de uso comercial.
- Uso responsable: el autor indica explícitamente que no se fomenta el uso ilegal o poco ético; la ausencia de rechazo no exime de responsabilidad al operador.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto largo sin verificarla.
- Los benchmarks publicados corresponden al modelo padre BF16/Q8_0, no a esta cuantización FP8; el rendimiento real puede variar ligeramente.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-FP8-dynamic
- Modelo padre BF16: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-GGUF
- Variante W4A16: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-W4A16
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-MLX-4bit
- Auditoría dual-mode: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored/blob/main/eval_artifacts/full_benchmarks/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored_dual_mode_uncensored_audit.json
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
