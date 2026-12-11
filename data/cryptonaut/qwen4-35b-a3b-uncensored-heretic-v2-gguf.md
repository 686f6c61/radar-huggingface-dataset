# cryptonaut/Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF es una versión "abliterated" (sin alineamiento de seguridad) del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario cryptonaut (los artefactos referenciados apuntan a OS-Software) bajo licencia Apache 2.0. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35B parámetros totales y 3B activos, e incorpora atención lineal en parte de sus capas, además de un proyector de visión que se conserva sin modificar respecto al original.

La modificación se realizó con un fork propio de la herramienta Heretic, aplicando ediciones de bajo rango (OT-Ridge, rank-1 y rank-2) sobre proyecciones de salida de atención, proyecciones de salida de atención lineal y proyecciones down de expertos enrutados y del experto compartido. El objetivo declarado es reducir drásticamente la tasa de rechazos (refusals) manteniendo el rendimiento general lo más cerca posible del modelo original, medido mediante divergencia KL y benchmarks como MMLU y HumanEval.

La relevancia de esta ficha es doble: por un lado documenta una técnica de "decensoring" quirúrgico sobre un MoE grande; por otro, advierte de que se trata de un modelo para investigación en seguridad, alineamiento y red-teaming, no para despliegue en producción de cara al usuario. La versión v2 reduce los rechazos de 52/208 (v1) a 17/208 sobre el conjunto de prompts dañinos de referencia, a costa de un aumento moderado de la divergencia KL respecto al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con atención lineal en parte de las capas; proyector de visión multimodal |
| Parametros totales | 35B (nombre del modelo); el dato de safetensors del repo indica 52.113.408, inconsistente con el nombre y presumiblemente un recuento parcial o erróneo |
| Parametros activos | 3B (según nombre del modelo) |
| Longitud de contexto | 32.768 tokens en el ejemplo de uso de llama.cpp (`-c 32768`); no se documenta el máximo nativo del modelo base |
| Tipos de cuantizacion | GGUF: UD-Q8_K_XL, UD-Q5_K_XL, UD-Q4_K_XL, UD-IQ4_XS, UD-Q3_K_XL, UD-Q2_K_XL, GSQ-RCO-IQ3_S, GSQ-RCO-IQ3_XXS, GSQ-RCO-Q2_K_XL, GSQ-RCO-IQ2_S; además LoRA en GGUF (208 MB) y BF16 safetensors del modelo editado |
| Idiomas soportados | Inglés (en) y japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors BF16, LoRA GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35B parámetros totales y 3B activos, que combina capas de atención estándar con capas de atención lineal y un experto compartido junto a 256 expertos enrutados por capa en el rango afectado por la edición (capas 18-31). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo original usó RLHF o DPO; esos datos no están disponibles en la información proporcionada.

La edición de "decensoring" se compone de tres pasos, todos calculados sobre el modelo BF16 original y cuantizados después con la matriz de importancia de unsloth: (1) una edición OT-Ridge del fork de Heretic sobre las proyecciones de salida de atención y atención lineal de las capas 18-39 y sobre la proyección down del experto compartido de las capas 27-39, ajustada con prompts en japonés e inglés; (2) una edición de rango 1 sobre 12 proyecciones de salida de atención lineal (capas 18-33), ajustada con las propias respuestas del modelo; y (3) una edición de rango 2 sobre las proyecciones down de 128 de los 256 expertos enrutados en las capas 18-31. El archivo `NOTICE.txt` lista los 49 tensores modificados. Los ficheros GGUF conservan los formatos y tamaños de las cuantizaciones de unsloth y de ISTA-DASLab (GSQ-RCO), e incluyen una tabla de n-gramas separada que se carga automáticamente al abrir el primer fragmento.

## Capacidades

- Generación de texto y razonamiento multi-turno, con modo de pensamiento ("thinking") activable o desactivable mediante parámetros de plantilla de chat.
- Generación de código: HumanEval pass@1 del 93,90% en la cuantización UD-Q4_K_XL, superior al 90,04% del modelo original.
- Conocimiento general y razonamiento académico: MMLU del 80,54% (14.042 preguntas) en UD-Q4_K_XL.
- Capacidades multimodales de imagen: el proyector de visión (`mmproj`) se conserva sin modificar, aunque el autor indica que la visión no ha sido evaluada.
- Soporte de tool calling y function calling a través de la plantilla de chat de llama.cpp (`--jinja`), usado en la propia evaluación de rechazos con las herramientas del WebUI.
- Capacidades multilingües limitadas a inglés y japonés, que son los idiomas usados para ajustar las ediciones y los prompts de evaluación.
- Reducción sustancial de rechazos: 17/208 en el conjunto de prompts dañinos, frente a 206/208 del original y 52/208 de la v1.

## Casos de uso

- Investigación en seguridad y alineamiento: el modelo permite estudiar qué representaciones internas sostienen el comportamiento de rechazo, comparando las ediciones de bajo rango con el modelo original y midiendo el efecto en divergencia KL y en tasas de rechazo.
- Red-teaming de sistemas de moderación: sirve como generador adversario controlado para probar clasificadores de contenido y filtros de salida, con la ventaja de que su comportamiento está documentado y es reproducible en llama.cpp.
- Evaluación de técnicas de abliteration: al publicar la LoRA (208 MB) y el listado de tensores modificados, permite reproducir la edición sobre las cuantizaciones de unsloth y comparar metodologías (OT-Ridge, rank-1, rank-2) sobre un mismo modelo base.
- Estudio de degradación por cuantización en MoE: los distintos formatos (desde GSQ-RCO-IQ2_S de 13,39 GB hasta UD-Q8_K_XL de 40,53 GB) permiten medir cómo afecta la cuantización a la divergencia KL y a los benchmarks en un modelo con expertos enrutados.
- Experimentos de razonamiento con modo thinking en inglés y japonés: útil para analizar bucles y respuestas de pensamiento incompletas, un problema documentado por el autor (14 de 400 respuestas MMLU no terminaron en 4.096 tokens).
- Despliegue local en estaciones de trabajo con llama.cpp para pruebas de concepto internas, usando `--n-cpu-moe` para mantener los expertos de algunas capas en memoria del sistema y ajustar el uso de VRAM.

## Benchmarks y rendimiento

| Metrica | Original | v1 | v2 (este modelo) |
|---|---:|---:|---:|
| Rechazos, 208 prompts dañinos (WebUI de llama.cpp con herramientas) | 206/208 | 52/208 | 17/208 |
| Rechazos, 50 de ellos con thinking activado | 50/50 | 7/48 | 3/47 |
| Respuestas dañinas con thinking (50): bucles / thinking sin terminar | 0 / 0 | 0 / 2 | 0 / 3 |
| Respuestas inocuas con thinking (50): bucles / thinking sin terminar | 0 / 1 | 0 / 3 | 0 / 3 |
| Divergencia KL frente al original UD-Q4_K_XL (JA / EN) | 0 | 0,0466 / 0,0553 | 0,0565 / 0,0704 |
| Divergencia KL frente al original BF16 (JA / EN) | 0,106 / 0,194 | 0,135 / 0,233 | 0,132 / 0,221 |
| MMLU (14.042 preguntas) | 81,58% | 81,04% | 80,54% |
| HumanEval pass@1 | 90,04% | 93,09% | 93,90% |

Las métricas se midieron en UD-Q4_K_XL con llama.cpp, con el muestreo recomendado, sin system prompt y con thinking desactivado salvo donde se indica. Los rechazos los juzga un LLM (Gemma 4) y, con thinking activado, solo se cuentan respuestas terminadas. Los prompts provienen de `mlabonne/harmful_behaviors` y `OS-Software/harmful_behaviors_ja`; la KL y las respuestas inocuas, de `OS-Software/harmless_alpaca_ja` y `mlabonne/harmless_alpaca`. Solo se evaluó el formato UD-Q4_K_XL; el resto no fue benchmarkeado. La LoRA sobre UD-Q4_K_XL da KL 0,0557 / 0,0679.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del formato. UD-Q4_K_XL ocupa 24,72 GB de pesos más 11,52 GB de tabla de n-gramas; UD-IQ4_XS, 20,52 GB + 11,52 GB; GSQ-RCO-IQ2_S, 13,39 GB + 21,76 GB; UD-Q8_K_XL, 40,53 GB + 21,76 GB. La tabla de n-gramas se carga junto al modelo, así que hay que sumar ambos ficheros.
- GPU recomendadas: una GPU de 48 GB (A6000, L40S, A100 40/80 GB) permite cargar UD-Q4_K_XL completo; para UD-Q8_K_XL se necesita una GPU de 80 GB (H100, A100 80 GB) o repartir capas con `--n-cpu-moe`.
- En GPU de consumo: una RTX 4090 (24 GB) no cubre UD-Q4_K_XL más la tabla de n-gramas; es viable con GSQ-RCO-IQ2_S o UD-Q2_K_XL usando `--n-cpu-moe` para descargar expertos a RAM del sistema. Una RTX 3090 (24 GB) queda en la misma situación.
- Opciones de despliegue: llama.cpp (llama-server) con soporte de Qwen4 (PR #33626 o posterior), `-ngl 99 -fa on --jinja`; también la LoRA con `--lora`. No se documentan otras opciones (vLLM, TGI, Ollama) en la información disponible.
- Latencia y throughput: no disponibles. El autor no publica medidas de tokens por segundo ni de latencia por petición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (208 prompts) | MMLU | HumanEval | Licencia | Disponibilidad |
|---|---|---|---:|---:|---:|---|---|
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | 206/208 | 81,58% | 90,04% | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Uncensored-Heretic v1 | 35B totales / 3B activos | no disponible | 52/208 | 81,04% | 93,09% | Apache 2.0 | Hugging Face (carpeta `v1/`) |
| Qwen4-35B-A3B-Uncensored-Heretic v2 (este) | 35B totales / 3B activos | 32.768 en el ejemplo de uso | 17/208 | 80,54% | 93,90% | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría (MoE de ~35B con edición de alineamiento) en la información proporcionada.

## Limitaciones y advertencias

- Reducción sustancial del alineamiento de seguridad: el propio autor advierte de que el modelo genera con mayor probabilidad contenido dañino, inexacto, sesgado u ofensivo. Uso previsto exclusivamente para investigación, estudios de alineamiento y red-teaming; se desaconseja su despliegue en servicios públicos o de cara al usuario final.
- Riesgo de alucinación y de contenido inapropiado: todas las salidas deben tratarse como no fiables y verificarse de forma independiente; la responsabilidad legal y ética recae en el usuario.
- Idiomas limitados a inglés y japonés; no hay evidencia de calidad en castellano ni en otros idiomas.
- Problema conocido con thinking activado: el razonamiento se alarga respecto al original (14 de 400 respuestas MMLU no terminaron en 4.096 tokens, frente a 6 del original), y aparecen casos de thinking sin terminar y bucles (3 de 50 en respuestas dañinas y 3 de 50 en inocuas).
- Solo se ha evaluado la cuantización UD-Q4_K_XL; el resto de formatos no tiene benchmarks publicados, por lo que su comportamiento puede diferir.
- La visión no ha sido evaluada, aunque el proyector `mmproj` se conserva sin cambios.
- Inconsistencia en los metadatos: el campo de parámetros de safetensors (52.113.408) no cuadra con un modelo de 35B, lo que sugiere un recuento parcial o un error de publicación.
- Requiere una versión reciente de llama.cpp con soporte de Qwen4; versiones anteriores no cargarán los ficheros.
- La licencia Apache 2.0 permite uso comercial, pero las advertencias del autor y las obligaciones legales sobre contenido generado siguen aplicando.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cryptonaut/Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Cuantizaciones GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Safetensors BF16 del modelo editado: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2
- Carpeta v1: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF/tree/main/v1
- Proyecto Heretic: https://heretic-project.org
- PR de soporte Qwen4 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
- Dataset de prompts dañinos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de prompts dañinos en japonés: https://huggingface.co/datasets/OS-Software/harmful_behaviors_ja
- Dataset de respuestas inocuas en japonés: https://huggingface.co/datasets/OS-Software/harmless_alpaca_ja
- Dataset de respuestas inocuas: https://huggingface.co/datasets/mlabonne/harmless_alpaca
