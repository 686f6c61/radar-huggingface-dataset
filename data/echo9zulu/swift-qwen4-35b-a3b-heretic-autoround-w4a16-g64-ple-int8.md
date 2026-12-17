# Echo9Zulu/Swift-Qwen4-35B-A3B-Heretic-Autoround-W4A16-g64-PLE-INT8

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Autoround-W4A16-g64-PLE-INT8 es una cuantización de 4 bits (W4A16, grupo 64, PLE en INT8) del modelo Swift Qwen4-35B-A3B, un derivado de Qwen/Qwen4-35B-A3B publicado por el usuario Echo9Zulu en Hugging Face. El modelo original es obra de UkisAI y aplica post-entrenamiento orientado a la eficiencia de razonamiento sobre la arquitectura Qwen4, un MoE híbrido con atención híbrida y capacidad multimodal image-text-to-text.

Su propuesta central es reducir el número de tokens de "thinking" sin sacrificar precisión: según la model card, consigue un 54,2 % menos de tokens de pensamiento en mediana (48,2 % menos en media) en Terminal-Bench 2.1, mientras mejora al modelo base en código, matemáticas, seguimiento de instrucciones y tareas agénticas. Esta variante concreta añade cuantización AutoRound W4A16 con grupo 64, lo que reduce el peso del repositorio a 43,2 GB, y está pensada para su uso con `intel-arc-inference-server`.

Es relevante ahora porque combina tres tendencias activas: modelos MoE con parámetros activos reducidos, razonamiento eficiente en tokens (clave para coste y latencia en producción) y cuantización de 4 bits con activaciones en 16 bits para despliegue en hardware modesto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrido con atención híbrida (arquitectura Qwen4, tag `qwen4_moe`) |
| Parámetros totales | 35B (según el nombre del modelo; recuento no verificado) |
| Parámetros activos | 3B (según el nombre del modelo; recuento no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | W4A16, grupo 64, PLE en INT8 (AutoRound) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con atención híbrida y capacidad multimodal (pipeline `image-text-to-text`). Sobre él, UkisAI aplica un pipeline de post-entrenamiento que combina destilación on-policy contextual (arXiv:2608.07935) con "adaptive entropy-sparing" (arXiv:2611.11901) para razonamiento eficiente. La innovación declarada consiste en identificar tokens de alta entropía asociados a sobrepensamiento patológico y penalizarlos sin recompensar directamente la brevedad del razonamiento.

Además, introduce destilación on-policy con módulos desacoplados adaptada a la arquitectura MoE de atención híbrida de Qwen4: en los bloques MoE/MLP enrutados se fuerza una reducción agresiva de tokens y ganancias en matemáticas y código, mientras que las capas de atención se anclan con KL respecto al base para preservar la precisión en tareas agénticas de horizonte largo. Esta variante concreta de Echo9Zulu aplica cuantización AutoRound W4A16 con grupo 64 y PLE en INT8 sobre esos pesos.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento eficiente en tokens (etiquetas think).
- Razonamiento matemático y resolución de problemas (evaluado en AIME 2026).
- Generación y edición de código (evaluado en LiveCodeBench y DeepSWE v1.1).
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`).
- Tareas agénticas y de terminal (evaluado en Terminal-Bench 2.1).
- Seguimiento de instrucciones y conversación multi-turno.
- Compatible con endpoints estándar (`endpoints_compatible`).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Agentes de terminal automatizados: el modelo está optimizado para Terminal-Bench 2.1 con un 54,2 % menos de tokens de pensamiento en mediana, lo que reduce coste y latencia en bucles agénticos de múltiples pasos sobre entornos de línea de comandos.
- Asistentes de programación en producción: sus ganancias en LiveCodeBench (+7,1 pp) y DeepSWE v1.1 (+1,2 pp) lo hacen adecuado para generación y revisión de código integrada en pipelines de CI/CD.
- Resolución de problemas matemáticos: la mejora de +1,3 pp en AIME 2026 y el modo de razonamiento eficiente permiten usarlo en tutores o evaluadores matemáticos con menor consumo de tokens.
- Despliegue en hardware Intel Arc: la variante está preparada para `intel-arc-inference-server`, orientada a inferencia local en GPUs Intel Arc con pesos de 4 bits.
- Procesamiento de documentos con imagen y texto: el pipeline image-text-to-text permite extracción y razonamiento sobre capturas, diagramas o documentos escaneados.
- Automatización de flujos conversacionales: su naturaleza conversacional y el seguimiento de instrucciones mejorado respecto al base lo hacen apto para asistentes multi-turno.
- Evaluación comparativa de eficiencia de razonamiento: útil como referencia para investigar reducción de tokens de pensamiento sin pérdida de precisión.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa entre el modelo base Qwen4-35B-A3B y Swift Qwen4-35B-A3B, pero los valores numéricos de la tabla no están completos en la información proporcionada. Los datos explícitos disponibles son:

| Benchmark | Diferencia Swift vs. base |
|---|---|
| Terminal-Bench 2.1 | ~+7,0 pp; 54,2 % menos tokens de pensamiento (mediana), 48,2 % menos (media) |
| LiveCodeBench | +7,1 pp |
| AIME 2026 | +1,3 pp |
| DeepSWE v1.1 | +1,2 pp |

No se han publicado en la información disponible los valores absolutos de cada benchmark ni resultados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el repositorio ocupa 43,2 GB en pesos safetensors W4A16, por lo que se requiere al menos esa cifra de memoria más overhead de activaciones y contexto.
- GPU recomendadas: no disponible en la información proporcionada; el modelo está orientado a `intel-arc-inference-server`, lo que sugiere GPUs Intel Arc.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `intel-arc-inference-server` (destino declarado), transformers; existen variantes GGUF y GSQ-RCO GGUF del modelo Swift Qwen4-35B-A3B publicadas por UkisAI, aunque no de esta cuantización concreta.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Heretic-Autoround-W4A16-g64-PLE-INT8 (este) | 35B totales / 3B activos (no verificado) | No disponible | Apache 2.0 | Cuantización W4A16 AutoRound de Swift Qwen4-35B-A3B, orientada a Intel Arc |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos (según nombre) | No disponible | No disponible | Modelo base; Swift lo supera en Terminal-Bench 2.1, LiveCodeBench, AIME 2026 y DeepSWE v1.1 con menos tokens de pensamiento |
| ukisai/Swift-Qwen4-35B-A3B (GGUF) | 35B totales / 3B activos (según nombre) | No disponible | Apache 2.0 | Mismo modelo Swift en formato GGUF, para llama.cpp y similares |
| ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos (según nombre) | No disponible | Apache 2.0 | Variante GGUF con cuantización GSQ-RCO |

## Limitaciones y advertencias

- El recuento de parámetros no está verificado; no deben inferirse tamaños de pesos ni VRAM a partir de él.
- La model card original está marcada como `gated: true` y el enlace de licencia apunta a un repositorio de UkisAI, no al de esta variante de Echo9Zulu; conviene verificar las condiciones reales de uso.
- El modelo está diseñado específicamente para `intel-arc-inference-server`; su funcionamiento en otros runtimes no está garantizado.
- No hay información sobre idiomas soportados, sesgos conocidos ni tasas de alucinación.
- La cuantización W4A16 con grupo 64 y PLE en INT8 puede introducir degradación adicional respecto al modelo Swift sin cuantizar; no se han publicado evaluaciones de esta variante cuantizada concreta.
- El modelo tiene un número muy bajo de descargas (52) y 0 likes, lo que indica una validación comunitaria limitada.
- No se dispone de la longitud de contexto, dato crítico para planificar despliegues agénticos de horizonte largo.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/Echo9Zulu/Swift-Qwen4-35B-A3B-Heretic-Autoround-W4A16-g64-PLE-INT8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo Swift Qwen4-35B-A3B (UkisAI): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Variante GGUF: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- Variante GSQ-RCO GGUF: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Repositorio de inferencia Intel Arc: https://github.com/urakozz/intel-arc-inference-server
- Configuraciones de benchmark: https://github.com/UkisAI/Benchmark_configs
- Paper de destilación on-policy contextual: https://arxiv.org/pdf/2608.07935
- Paper de adaptive entropy-sparing: https://arxiv.org/pdf/2611.11901v1
- Web de UkisAI: https://ukisai.com
- Producto Swift: https://ukisai.com/products/swift
