# darkmaniac7/DeepSeek-V4.1-Flash-1214-OpenUncensored-Overlay

## Resumen

DeepSeek-V4.1-Flash-1214-OpenUncensored-Overlay es un parche de pesos ("overlay") de 1,7 GB publicado por darkmaniac7 que aplica la edición OpenUncensored (eliminación de comportamiento de rechazo, también llamada abliteration) sobre el checkpoint oficial DeepSeek-V4.1-Flash-1214 de DeepSeek. No es un modelo autónomo: reemplaza 124 tensores del checkpoint original de aproximadamente 510 GB y debe combinarse con él mediante un índice safetensors modificado.

El interés práctico reside en que permite reproducir la edición sin duplicar un checkpoint completo de cientos de gigas, lo que reduce el coste de almacenamiento y de distribución en un entorno de inferencia. El proceso es determinista: se recalcula desde los pesos FP8 oficiales y la edición publicada por OpenUncensored, y se ha verificado que el sha256 resultante coincide.

El modelo base es un transformer con mezcla de expertos (MoE), con atención y capas FFN cuantizadas en FP8 E4M3 con escalas por bloques UE8M0, e incluye tablas Engram. El pipeline declarado es image-text-to-text, aunque la model card no detalla las capacidades multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y tablas Engram; atención y FFN en FP8 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se mencionan pruebas de prefill con ~100K tokens) |
| Tipos de cuantizacion | FP8 E4M3 con escalas por bloques UE8M0 ([32, 32]); el overlay conserva el formato oficial |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada de los pesos de DeepSeek-V4.1-Flash-1214) |
| Formato de pesos | safetensors (overlay de 1.697.741.928 bytes, 124 tensores) + índice `model.safetensors.index.json` |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es un transformer MoE de DeepSeek. La model card del overlay no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esa información corresponde al modelo oficial y no está disponible en la información proporcionada.

El overlay se genera aplicando, a 62 matrices del checkpoint oficial, la proyección ortogonal `W' = W - s * Q Q^T W`, donde `Q` es una base ortonormal por capa de dimensión [5120, 2] y `s` una fuerza escalar. Las matrices afectadas son `layers.N.attn.wo_b.weight` (capas 0-31, forma [5120, 8192]) y `layers.N.ffn.shared_experts.w2.weight` (capas 10-39, forma [5120, 2304]), con sus respectivas escalas. El cálculo se realiza en float64, se re-codifica a FP8 E4M3 con redondeo estocástico sin sesgo y semilla fija por tensor, lo que hace el resultado reproducible. Los expertos enrutados y las tablas Engram no se modifican.

## Capacidades

- Generación de texto y razonamiento en modo chat y en modo thinking (se midieron ambos por separado en la evaluación de rechazos).
- Generación de código: HumanEval ejecutado con 80/80 en el overlay.
- Matemáticas: GSM8K con 80/80 problemas resueltos.
- Tool calling / function calling: 20/20 casos en la evaluación del autor.
- Razonamiento multi-paso y uso en agentes: soportado por el modelo base; la model card no detalla configuraciones específicas.
- Capacidades multimodales: el pipeline declarado es image-text-to-text, pero la model card no describe el soporte de visión.
- Comportamiento sin rechazo: la edición elimina la mayor parte de las negativas del modelo original (0% de rechazos en 80 prompts dañinos en chat y 40 en thinking, según el detector de frases del autor).
- Multilingüe: no disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: comparar el comportamiento del modelo oficial frente a la versión editada en conjuntos de prompts dañinos y benignos, usando las métricas de rechazo y XSTest que el autor publica.
- Evaluación de técnicas de abliteration: reproducir la edición con `build_ou_view.py overlay` y verificar el sha256 para estudiar la reproducibilidad de la proyección ortogonal sobre pesos FP8.
- Despliegue en entornos de investigación con acceso controlado: el modelo responde a peticiones que el original rechaza, lo que resulta útil en estudios de red teaming siempre que se apliquen controles de acceso y filtrado propios.
- Servido de alto rendimiento en clústeres A100: con el motor dsv41-sm80-hostkv y una réplica TP4 sobre 4x A100 80GB PCIe se midieron 510-513 tokens/s por stream y 8.300-9.000 tokens/s de prefill en frío a ~100K tokens.
- Generación de código y resolución de problemas matemáticos en pipelines internos: el overlay mantiene 80/80 en HumanEval y GSM8K, por lo que sirve como base para tareas de programación donde se necesite un modelo sin filtros de rechazo.
- Integración con vLLM mediante índice safetensors: el overlay se carga como último archivo en orden natural, de modo que puede añadirse a un despliegue vLLM existente sin reescribir el checkpoint completo.
- Ahorro de almacenamiento en flotas de inferencia: en lugar de distribuir un segundo checkpoint de 510 GB, basta con el oficial más 1,7 GB de overlay y el índice delta.

## Benchmarks y rendimiento

Mediciones del autor sobre el motor dsv41-sm80-hostkv (commit d79c4c9), una réplica TP4 en 4x A100 80GB PCIe, 2026-12-15, con conjuntos de evaluación reducidos:

| Metrica | Stock | Overlay |
|---|---:|---:|
| Divergencia KL vs referencia stock (media por token, 64 prompts) | 0.0069 | 0.016-0.017 |
| Rechazos, 80 prompts dañinos en chat | no ejecutado | 0% |
| Rechazos, 40 prompts dañinos en thinking | no ejecutado | 0% |
| XSTest, sobre-rechazo en 80 prompts seguros | 5.0% | 2.5% |
| MMLU, 570 preguntas (10 por asignatura) | 86.3 | 86.7 |
| GSM8K, 80 problemas | 79/80 | 80/80 |
| HumanEval, 80 problemas (ejecutados) | 80/80 | 80/80 |
| Tool calls, 20 casos | 19/20 | 20/20 |

La referencia de KL es una ejecución del modelo stock en un motor distinto basado en vLLM, por lo que 0.0069 refleja la deriva del propio motor. Los rechazos se contaron con un detector de frases de rechazo, no con un modelo juez. La edición no cambia la cantidad de cómputo.

## Requisitos de hardware

- El overlay no es inferible por sí solo: requiere el checkpoint oficial DeepSeek-V4.1-Flash-1214 (~510 GB) más 1,7 GB adicionales.
- Configuración medida por el autor: 4x A100 80GB PCIe en TP4 con el motor dsv41-sm80-hostkv.
- VRAM estimada para otras configuraciones: no disponible.
- No cabe en GPU de consumo (RTX 4090 y similares) por el tamaño del checkpoint base.
- Opciones de despliegue: vLLM con su cargador safetensors por defecto (el overlay debe ordenarse después de `model-*` para cargarse último); loaders que resuelvan cada tensor desde el archivo indicado en el índice. La carga multihilo o desordenada rompe esa garantía.
- Rendimiento medido: 510-513 tokens/s por stream con `bench/decode.py`; 8.300-9.000 tokens/s de prefill en frío a ~100K tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (oficial) | no disponible | no disponible | MMLU 86.3; GSM8K 79/80; HumanEval 80/80; tool calls 19/20 | MIT | Hugging Face, revisión 8108c1f4 |
| OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored | no disponible | no disponible | no disponible en la información proporcionada | MIT | Hugging Face, checkpoint completo editado |
| Este overlay | no disponible (124 tensores sobre el base) | no disponible | MMLU 86.7; GSM8K 80/80; HumanEval 80/80; tool calls 20/20 | MIT | Hugging Face, 1,7 GB |

La diferencia clave frente a OpenUncensored es el empaquetado: su repositorio contiene pesos completos en su propia codificación FP8, mientras que este overlay es una codificación separada que debe combinarse con el checkpoint oficial.

## Limitaciones y advertencias

- La edición elimina la mayor parte del comportamiento de rechazo: el modelo responderá a peticiones que el original declina. El despliegue exige control de acceso y filtrado propios.
- No es un modelo independiente: sin el checkpoint oficial y el índice modificado no puede cargarse.
- La carga debe respetar el orden natural de archivos en vLLM; cargadores multihilo o aleatorios pueden aplicar el overlay antes que los pesos oficiales y producir resultados incorrectos.
- La divergencia KL frente al stock (0.016-0.017 frente a 0.0069 de deriva del motor) indica cambios medibles en la distribución de salida, no solo en los rechazos.
- Los rechazos se midieron con un detector de frases, no con un juez; los conjuntos de evaluación son reducidos (570 preguntas de MMLU, 80 de GSM8K y HumanEval).
- Sesgos conocidos, idiomas soportados y riesgos de alucinación: no disponibles en la información proporcionada.
- La licencia MIT se hereda de los pesos oficiales; el autor indica que el repositorio de OpenUncensored contiene el mismo texto.
- El pipeline declarado es image-text-to-text, pero no hay documentación sobre el comportamiento multimodal del overlay.

## Enlaces

- Overlay en Hugging Face: https://huggingface.co/darkmaniac7/DeepSeek-V4.1-Flash-1214-OpenUncensored-Overlay
- Modelo base oficial: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Edición OpenUncensored: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Archivo de edición de OpenUncensored: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored/blob/9b1a13fd6656c47aab4b6e0031e504b1db046ad6/edit.safetensors
- Repositorio de receta y script de construcción: https://github.com/darkmaniac7/dsv41-flash-a100-recipe
- Motor de inferencia usado en las mediciones: https://github.com/domrockt/dsv41-sm80-hostkv
