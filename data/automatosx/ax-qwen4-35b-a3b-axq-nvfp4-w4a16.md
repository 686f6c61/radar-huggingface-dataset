# AutomatosX/AX-Qwen4-35B-A3B-AXQ-NVFP4-W4A16

## Resumen

AX-Qwen4-35B-A3B-AXQ-NVFP4-W4A16 es una conversión cuantizada del modelo Qwen4-35B-A3B, publicada por AutomatosX bajo el paraguas de su herramienta AX Quant. Se trata de una distribución pensada específicamente para inferencia en CUDA con SGLang, en la que las capas de mezcla de expertos (MoE) se almacenan en formato NVFP4 (4 bits empaquetados) mientras las activaciones se mantienen en 16 bits, dando lugar a una configuración W4A16. El modelo base es un transformer MoE multimodal de Qwen con 56.823.261.843 parámetros totales según los pesos safetensors del repositorio.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino una receta de cuantización concreta sobre un modelo existente, con verificación byte a byte de los 1.386 tensores preservados (incluido el codificador de visión, las tablas PLE y los tensores MTP integrados). El autor declara explícitamente que se trata de una *experimental development release* y no reclama cifras de throughput, precisión de tareas, contexto largo, MTP nativo ni visión.

El pipeline declarado es image-text-to-text, lo que confirma que el modelo conserva la torre de visión del original, aunque la model card no aporta detalles sobre el entrenamiento ni sobre el rendimiento multimodal. La licencia es Apache 2.0, lo que facilita el uso comercial, y el repositorio ocupa 67,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (tipo qwen4_moe) con 40 capas MoE y torre de visión; incluye tensores MTP |
| Parametros totales | 56.823.261.843 (según safetensors del repo) |
| Parametros activos | no disponible (el nombre indica 35B-A3B, es decir, ~3B activos, pero no se detalla en la información proporcionada) |
| Longitud de contexto | no disponible en la model card; el ejemplo de lanzamiento usa `--context-length 1024` con fines de prueba |
| Tipos de cuantizacion | NVFP4 W4A16 (expertos enrutados en NVFP4, activaciones de 16 bits, escalas globales compartidas entre gate y up por experto); tag adicional "8-bit" en Hugging Face |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors; librería sglang |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas MoE según la model card, y un codificador de visión que se conserva íntegro en esta conversión. La cuantización aplicada afecta a los expertos enrutados de las capas MoE, que pasan a NVFP4 empaquetado, mientras las activaciones permanecen en 16 bits (W4A16). Cada experto comparte una escala global entre las proyecciones gate y up, un detalle de diseño que reduce el número de metadatos de cuantización.

No se proporcionan datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO) ni sobre el proceso de calibración de la cuantización. La model card sí menciona la verificación byte a byte de los 1.386 tensores preservados frente al commit fijado del repositorio original, incluidos visión, tablas PLE y MTP. También se documenta el uso de decodificación especulativa con un drafter BF16 externo (RadixArk DFlash2) mediante el algoritmo DFLASH de SGLang, con block size 8 y verificación por bloques.

## Capacidades

- Generación de texto autoregresiva, con soporte de decodificación especulativa vía DFlash2 en SGLang.
- Procesamiento image-text-to-text: conserva el codificador de visión del modelo base, aunque el autor no reclama capacidades de visión verificadas.
- Razonamiento y matemáticas: las pruebas del autor incluyen prompts aritméticos con coincidencia exacta de tokens frente a la generación directa.
- Generación de código: uno de los tres prompts de prueba es de Python; el autor documenta divergencia de tokens respecto a la generación directa a partir del token 16 de 32.
- Tensores MTP (multi-token prediction) integrados, aunque el autor no reclama MTP nativo funcional.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de inferencia en GPU Blackwell con SGLang: la configuración documentada (RTX PRO 6000 Blackwell Server Edition, `--mem-fraction-static 0.90`, `--max-running-requests 1`) sirve como punto de partida para servir el modelo en un nodo único con cuantización NVFP4.
- Evaluación de cuantización NVFP4 frente a BF16: el repositorio permite comparar token a token la salida directa y la asistida por DFlash2, útil para equipos que investigan la fidelidad de la cuantización de 4 bits en MoE.
- Investigación en decodificación especulativa: la receta con drafter RadixArk BF16 y `--speculative-use-block-verification` es un caso práctico para medir la tasa de aceptación de borradores en modelos MoE cuantizados.
- Prototipado de asistentes multimodales: al conservar la torre de visión y el pipeline image-text-to-text, sirve para experimentar con entrada de imagen y texto en entornos de desarrollo, siempre con la cautela de que el autor no verifica el rendimiento visual.
- Pruebas de integración con compressed-tensors y SGLang: útil para validar pipelines de carga de pesos cuantizados en infraestructura propia antes de adoptar el formato en producción.
- Benchmarking interno de latencia y throughput: dado que el autor no publica cifras, el modelo sirve como sujeto de pruebas para que el equipo despliegue su propia medición en hardware Blackwell.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta una prueba cualitativa con tres prompts cortos (32 tokens generados por prompt) en una NVIDIA RTX PRO 6000 Blackwell Server Edition: coincidencia exacta de tokens en el prompt aritmético y en el de capitales, y divergencia a partir del token 16 en el prompt de Python. El autor declara explícitamente que no reclama throughput, precisión de tareas, contexto largo, MTP nativo ni visión.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 67,4 GB en safetensors; con overhead de activaciones y caché KV, se recomienda al menos 80 GB de VRAM para el despliegue documentado.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell Server Edition es la única verificada por el autor; por soporte de NVFP4, se esperan también Blackwell (B200) y, con conversión previa, arquitecturas Hopper.
- GPU de consumo: no hay confirmación de funcionamiento en RTX 4090 u otras GPU consumer; NVFP4 requiere soporte de hardware específico y el autor no lo documenta.
- Opciones de despliegue: SGLang con el contenedor público Qwen4 (`lmsysorg/sglang`, manifiesto linux/amd64 fijado); no se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles; el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AX-Qwen4-35B-A3B-AXQ-NVFP4-W4A16 | 56,8B totales (~3B activos según nombre) | no disponible | NVFP4 W4A16 | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B | no disponible | BF16 original | Apache 2.0 (según tag del repo) | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | drafter BF16 | no disponible | BF16 | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo marcado como *experimental development release*; el propio autor advierte que no garantiza identidad exacta entre generación directa y asistida.
- Divergencia documentada de tokens en generación de código a partir del token 16 de 32; la causa se declara indeterminada.
- Sin cifras publicadas de throughput, precisión, contexto largo, MTP nativo ni visión: no apto para decisiones de producción sin evaluación propia.
- Dependencia de SGLang y del contenedor Qwen4 fijado; no hay soporte documentado para otros motores de inferencia.
- La cuantización NVFP4 puede degradar la calidad en tareas sensibles; no se aportan métricas de degradación.
- Idiomas soportados no declarados; riesgo de comportamiento inconsistente fuera del inglés.
- Riesgo de alucinación inherente al modelo base, no cuantificado en esta conversión.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y del drafter externo antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/AutomatosX/AX-Qwen4-35B-A3B-AXQ-NVFP4-W4A16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit fijado del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Commit fijado del drafter: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/tree/cb9d9b21871526620506c9a6fb4d3f5ffff1bdc7
- Contenedor SGLang de referencia: lmsysorg/sglang@sha256:1a2931d9cb1e2815cc08b05b9c92a83a0e319ccf9519514dc31ccb2affc8165f
