# foobarbif/Qwen4-35B-A3B-MLX-Q4-G32-MTP

## Resumen

Qwen4-35B-A3B-MLX-Q4-G32-MTP es una cuantización comunitaria de 4 bits del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario foobarbif. No se trata de un modelo entrenado desde cero, sino de un checkpoint derivado que aplica cuantización afín de 4 bits con tamaño de grupo 32 (q4-g32) sobre el modelo base, preservando la cabeza de predicción multi-token (MTP) de una capa que el modelo original incluye para decodificación especulativa. La relevancia del artefacto reside en que combina una cuantización agresiva con la conservación de la cabeza MTP, algo poco habitual en releases comunitarios, y en que viene acompañado de un port del motor TensorFold a la arquitectura XPU de Intel (Level Zero, Xe2 DPAS) para ejecutarse en una única tarjeta Intel Arc Pro B70 de 32 GB.

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 35 mil millones de parámetros nominales y aproximadamente 3 mil millones activos por token, según la nomenclatura A3B. El checkpoint cuantizado reporta 56.376.690.595 parámetros reales en sus ficheros safetensors, cifra que incluye la tabla de embeddings n-grama por capa (PLE) y la cabeza MTP, y que supera el nominal porque el conteo físico abarca todos los expertos y componentes auxiliares. El repositorio ocupa 36 GB y separa los pesos principales de GPU (21,57 GiB) de la tabla PLE (11,93 GiB), que se mantiene en RAM de host mediante mmap para no consumir VRAM.

La propuesta es relevante para desarrolladores que quieran evaluar un MoE de gran tamaño en hardware consumer o de gama profesional no NVIDIA, con cifras de rendimiento publicadas por el autor (hasta 171 tok/s en decodificación MTP y 149,1 tok/s de media en un servidor HTTP) y paridad bit a bit verificada por SHA-256 entre decodificación normal y especulativa. La licencia Apache 2.0 del modelo base se hereda en este derivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con cabeza MTP de 1 capa y embeddings PLE n-grama; inferencia sobre MLX y port XPU (TensorFold) |
| Parametros totales | 56.376.690.595 (conteo real en safetensors; el modelo base se denomina 35B-A3B) |
| Parametros activos | Aproximadamente 3B por token (según nomenclatura A3B del modelo base) |
| Longitud de contexto | Hasta 204.800 tokens en la configuración MTP d=8 c=-0.2; 131.072 tokens en la configuración d=6 c=-0.4 |
| Tipos de cuantizacion | Afín 4 bits grupo 32 (u32 empaquetado 8x4 bits + escalas bf16 + sesgos bf16); BF16/F32 preservado en embed_tokens, RMSNorms, conv1d, A_log, dt_bias y routers MoE |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model-main-001..006 y model-ple-001..004); tokenizer y plantilla de chat en JSON/Jinja |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con atención y componentes propios de la familia Qwen4, incluyendo una cabeza de predicción multi-token (MTP) de una capa que actúa como borrador para decodificación especulativa. Esta cuantización no reentrena ni ajusta el modelo: aplica cuantización post-entrenamiento afín de 4 bits con grupo 32 sobre las proyecciones lineales, atención, proyecciones HC y PLE, expertos MoE, LM head, MTP y shards PLE, mientras mantiene en BF16 o F32 los embeddings, todas las RMSNorm, las convoluciones GDN (conv1d, A_log, dt_bias) y los routers MoE. Las proyecciones fusionadas experts.gate_up_proj se dividen en switch_mlp.{gate,up,down}_proj para compatibilidad con TensorFold y MLX.

La innovación técnica principal es la preservación íntegra de la cabeza MTP dentro del checkpoint cuantizado, lo que permite decodificación especulativa con aceptación medida del 64,0 al 68,2 % en prompts estándar (1,87 a 2,88 tokens por ronda) y del 81,8 al 84,4 % en recuperación de contexto largo NIAH (2,85 a 2,93 tokens por ronda). Además, los 128 shards de la tabla PLE se aíslan en ficheros dedicados para mmap en RAM de host, liberando VRAM. El autor publica un parche de 10 ficheros (+176/-174 líneas) sobre TensorFold para el port a Intel Level Zero Xe2 DPAS, y verifica paridad bit a bit por SHA-256 entre decodificación normal y MTP en modo greedy. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si el modelo base usó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento: el autor reporta puntuaciones de canarios, código, matemáticas, explicación y tareas agénticas en su suite HTTP, con valores de 97,0 a 169,2 según configuración.
- Generación de código: la suite incluye una prueba de código con 97,0 (plain) y 153,7 (MTP) en la métrica del autor.
- Matemáticas: prueba específica con 97,1 (plain) y 169,2 (MTP) en la métrica del autor.
- Razonamiento agéntico y multi-paso: prueba agéntica con 97,1 (plain) y 144,7 a 146,0 (MTP).
- Decodificación especulativa con cabeza MTP: aceptación del 64 al 68 % en prompts estándar y del 81 al 84 % en contexto largo.
- Contexto largo: recuperación NIAH verificada a 10,6K, 42,1K, 84K, 123K y 192K tokens con 3/3 aciertos.
- Modo de razonamiento configurable: el autor menciona reasoning_effort=low, que reduce latencia y mejora la tasa de canarios a 6/6.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Inferencia de un MoE de 35B en una única tarjeta Intel Arc Pro B70 de 32 GB: el checkpoint está diseñado para caber en 25,67 GiB de VRAM a 131K de contexto y 27,46 GiB a 204,8K, con la tabla PLE en RAM de host, lo que permite desplegar un modelo grande en hardware no NVIDIA.
- Servidor HTTP de generación con contexto largo: el autor publica un comando de lanzamiento con tensorfold-native serve y resultados de 149,1 tok/s medios en la suite de cuatro pruebas, adecuado para servicios de chat con ventanas de 131K tokens.
- Recuperación aumentada sobre documentos extensos: la verificación NIAH a 84K, 123K y 192K tokens con 3/3 aciertos permite usar el modelo para responder preguntas sobre corpus largos sin fragmentar en exceso.
- Decodificación especulativa en producción: la cabeza MTP preservada y la paridad bit a bit con la decodificación normal permiten activar MTP sin cambiar las salidas, lo que sirve para acelerar pipelines existentes sin revalidar respuestas.
- Evaluación de cuantizaciones q4-g32: investigadores que comparen calidad y latencia entre precisión completa y 4 bits pueden usar este checkpoint como referencia, dado que el autor documenta checksums SHA-256 y resultados de aceptación MTP.
- Desarrollo y pruebas en Apple Silicon: la librería declarada es MLX, por lo que el checkpoint también está pensado para ejecutarse en el stack MLX de Apple, aunque las cifras publicadas corresponden al port XPU de Intel.
- Prototipado de agentes con razonamiento multi-paso: la prueba agéntica del autor (144,7 a 146,0 en MTP) sugiere uso en flujos de agentes, aunque no se documenta soporte explícito de tool calling.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a su propia suite HTTP y a verificaciones standalone, no a benchmarks académicos estándar como MMLU o HumanEval. Se reproducen a continuación.

| Config | VRAM GPU / RAM PLE | Código | Matemáticas | Explicación | Agéntico | Media 4 | NIAH 10,6K (pf / dc) | NIAH 42,1K (pf / dc) |
|---|---|---:|---:|---:|---:|---:|---|---|
| Plain (--no-draft, 131K ctx) | 25,67 / 11,9 GiB | 97,0 | 97,1 | 97,1 | 97,1 | 97,1 | 1544 / 91,1 (3/3) | 1451 / 87,3 (3/3) |
| MTP d=6 c=-0,4 (131K ctx) | 25,67 / 11,9 GiB | 153,7 | 169,2 | 128,8 | 144,7 | 149,1 | 1540 / 160,5 (3/3) | 1448 / 138,8 (3/3) |
| MTP d=6 c=-0,4 (reasoning_effort=low) | 25,67 / 11,9 GiB | 150,5 | 153,9 | 121,8 | 134,7 | 140,2 | 1547 / 116,0 (3/3) | no disponible |
| MTP d=8 c=-0,2 (204,8K ctx) | 27,46 / 11,9 GiB | 153,5 | 165,8 | 126,2 | 146,0 | 147,9 | 1544 / 151,8 (3/3) | 1451 / 140,8 (3/3) |

Verificación standalone xpu-flashnext en una B70:

| Contexto | Prefill (pf) | Plain (tok/s) | MTP (tok/s) | Aceptación |
|---|---:|---:|---:|---|
| 256 tok | 1.338,5 | 97,5 | 171,0 | 40/45 |
| 8.192 tok | 1.665,3 | 91,9 | 164,7 | 83/87 |
| 32.768 tok | 1.537,5 | 88,9 | 144,9 | 78/103 |
| 65.536 tok | 1.472,1 | 85,0 | 130,6 | 75/105 |
| 131.072 tok | 1.387,4 | no disponible | no disponible | no disponible |

En NIAH profundo, el autor reporta 84K: 1386 pf / 143,9 tok/s (3/3); 123K: 1340 pf / 138,8 tok/s (3/3); 192K: 1269 pf / 122,5 tok/s (3/3, TTFT 151,5 s). La paridad bit a bit se verifica con SHA-256 en Code (a13800b63e804f9d), Math (b551617deb40a824), Explain (98143f056c73c391) y Agentic (1722a1b2d28bc261) entre Plain, MTP d=6 c=-0,4 y MTP d=8 c=-0,2. No se han publicado resultados de benchmarks académicos estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: 25,67 GiB a 131K de contexto y 27,46 GiB a 204,8K de contexto en GPU, más 11,9 GiB de tabla PLE en RAM de host vía mmap.
- GPU recomendada según el autor: una única Intel Arc Pro B70 de 32 GB (456 GB/s) con WSL2 y Level Zero Xe2 DPAS.
- Compatibilidad con GPU consumer: no se documenta; el checkpoint requiere 32 GB de VRAM en la configuración publicada, por encima de una RTX 4090 de 24 GB, y el port verificado es para Intel XPU, no CUDA.
- Opciones de despliegue: tensorfold-native serve (servidor HTTP), mlx-lm (librería declarada) y el motor TensorFold con el parche XPU del autor; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 149,1 tok/s de media y 171,0 tok/s en el mejor caso standalone con MTP; 97,5 tok/s en decodificación normal a 256 tokens; prefill de 1.338,5 a 1.665,3 pf según contexto; TTFT de 151,5 s a 192K tokens.
- Almacenamiento: 36 GB de repositorio, con 33,50 GiB de pesos divididos en 21,57 GiB para GPU y 11,93 GiB para PLE.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-Q4-G32-MTP (este) | 56,4B reales, ~3B activos | 131K a 204,8K | Apache 2.0 | Hugging Face, 0 descargas | Cuantización 4 bits con MTP y port XPU |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales, ~3B activos | No disponible en la información | Apache 2.0 | Hugging Face | Pesos completos sin cuantizar; referencia de calidad |
| Otras cuantizaciones comunitarias de Qwen4-35B-A3B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |
| Modelos MoE de tamaño similar de otros fabricantes | No disponible | No disponible | No disponible | No disponible | No se dispone de datos en la información proporcionada |

La comparación cuantitativa con alternativas no es posible con los datos disponibles; solo se documenta el modelo base como referencia directa.

## Limitaciones y advertencias

- Es un artefacto comunitario con 0 descargas y 0 likes en el momento de la consulta; no hay validación independiente de los resultados publicados.
- Los benchmarks son una suite propia del autor, no pruebas académicas estándar; no deben compararse directamente con cifras de MMLU, HumanEval o GSM8K de otros modelos.
- La cuantización afín de 4 bits grupo 32 puede degradar la calidad respecto al modelo base en tareas no cubiertas por la suite del autor; no se publican evaluaciones de calidad frente a BF16.
- El rendimiento verificado depende de un parche específico de TensorFold para Intel Level Zero Xe2 DPAS; fuera de ese stack (por ejemplo, CUDA o MLX sin el port) no hay cifras publicadas.
- El contexto máximo práctico está limitado por la VRAM: 204,8K requiere 27,46 GiB en una tarjeta de 32 GB y deja poco margen.
- El TTFT a 192K tokens es de 151,5 s, lo que puede ser inaceptable para aplicaciones interactivas.
- No se documentan idiomas soportados, sesgos conocidos ni comportamiento de tool calling; el autor no publica evaluaciones de alucinación.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base Qwen4-35B-A3B y de las herramientas TensorFold y MLX.
- El repositorio incluye checksums SHA-256 para verificar la integridad de los pesos; se recomienda comprobarlos antes de desplegar.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/foobarbif/Qwen4-35B-A3B-MLX-Q4-G32-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Parche XPU del autor: patches/tensorfold-qwen4-35b-a3b-xpu.patch (incluido en el repositorio del modelo)
- Documentación de MLX: no disponible en la información proporcionada
- Paper o blog del modelo base: no disponible en la información proporcionada
