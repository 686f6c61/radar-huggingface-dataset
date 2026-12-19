# LokkenJP/Qwen3-VL-H3_optimized_learned

## Resumen

Qwen3-VL-H3_optimized_learned es un conjunto de tres codificadores de texto (text encoders) cuantizados y ajustados por activaciones, derivados del encoder Qwen3-VL de 32 mil millones de parámetros que Comfy-Org distribuye específicamente para el modelo de difusión de vídeo MiniMax H3. Su autor, LokkenJP, parte del checkpoint BF16 original y reajusta las 350 proyecciones del bloque de lenguaje sobre activaciones de tokens capturadas, ofreciendo tres variantes con presupuestos de memoria distintos: Micro (13,10 GB), Compact (17,15 GB) y HQ (22,25 GB).

El modelo no es un asistente conversacional ni un generador de vídeo: es un componente de condicionamiento que traduce prompts de texto (y, en su caso, referencias visuales) a embeddings que consume el transformer de MiniMax H3. Su relevancia radica en que permite ejecutar el encoder de 32B en GPUs de consumo o en flujos de ComfyUI con memoria limitada, reduciendo el error de reconstrucción frente a alternativas como NVFP4 AWQ o INT8 ConvRot según las mediciones del autor.

La arquitectura subyacente es un transformer multimodal Qwen3-VL con torre de visión en BF16 y proyecciones de lenguaje cuantizadas en formatos W3A8, W4A8, W5A8, W6A8 e INT8, con soporte de ConvRot en ComfyUI. La licencia es la MiniMax H3 Community License Agreement.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3-VL (torre de visión + bloque de lenguaje) |
| Parametros totales | 32B (según nombre del modelo base Qwen3-VL-32B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W3A8, W4A8, W5A8, W6A8, INT8; cuantización activation-aware con ConvRot; torre de visión en BF16 |
| Idiomas soportados | no disponibles |
| Licencia | minimax-h3-community-license-agreement |
| Formato de pesos | safetensors |

Variantes publicadas:

| Variante | Tamano en disco | Precision de proyecciones de lenguaje | Torre de vision |
|---|---:|---|---|
| Micro | 13,10 GB | W3 a W6, con 8 matrices de vision merger en INT8 | BF16 |
| Compact | 17,15 GB | W4/W6 + INT8 | BF16 |
| HQ | 22,25 GB | W6 + INT8 | BF16 |

## Arquitectura y entrenamiento

El checkpoint base es el encoder Qwen3-VL-32B específico para MiniMax H3 distribuido por Comfy-Org en BF16. Sobre él, LokkenJP aplica una cuantización activation-aware: captura activaciones de tokens y ajusta (fittea) las 350 proyecciones del bloque de lenguaje para minimizar el error de reconstrucción frente al modelo original. La torre de visión se mantiene en BF16 en las tres variantes, y en la variante Micro ocho matrices del merger de visión se cuantizan a INT8.

No se dispone de información sobre el dataset de entrenamiento original de Qwen3-VL ni sobre procesos de RLHF o DPO. La innovación técnica destacable es el ajuste aprendido de proyecciones sobre activaciones reales (en lugar de cuantización post-entrenamiento estándar) y el uso de ConvRot con soporte nativo en ComfyUI, que permite combinar formatos W3A8/W5A8/W6A8 en un mismo checkpoint. El autor reporta mediciones de error relativo L2 frente a BF16 sobre 40 prompts: Micro reduce el error downstream medio un 9,91 % respecto a NVFP4 AWQ y gana en 29 de 40 prompts; Compact reduce el error un 7,77 % frente a la v1 del mismo tamaño y gana en 34 de 40; HQ reduce el error del encoder un 38,91 % frente a INT8 ConvRot, aunque tras el refinamiento de H3 la ventaja se estrecha al 4,94 % (27 de 40 prompts).

## Capacidades

- Codificación de prompts de texto para condicionamiento del transformer MiniMax H3 (no genera texto ni vídeo por sí mismo).
- Procesamiento multimodal: torre de visión en BF16 para prompts con referencias de imagen.
- Tres niveles de precisión/memoria intercambiables (Micro, Compact, HQ) que pueden mezclarse libremente con distintos transformers H3.
- Compatible con flujos de ComfyUI mediante el loader de text encoders con tipo MiniMax H3.
- Soporte de cuantización W3A8, W4A8, W5A8, W6A8 e INT8 con ConvRot.
- No dispone de interfaz de chat, tool calling, function calling ni modo de razonamiento de agentes: es un componente de condicionamiento.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Generación de vídeo con MiniMax H3 en ComfyUI: el encoder traduce el prompt de texto a embeddings que alimentan al transformer de difusión; la variante Compact es la opción general y HQ la recomendada para prompts detallados con varias referencias.
- Flujos con presupuesto de VRAM ajustado: Micro (13,10 GB) libera memoria para el transformer de vídeo y el resto del grafo, útil en GPUs de consumo o en configuraciones con offloading.
- Prompts complejos con múltiples referencias visuales: HQ (22,25 GB) ofrece mayor precisión cualitativa en escenarios con varias imágenes de referencia, según las pruebas del autor.
- Pipelines de producción con requisitos de verificación: los archivos SHA-256 y los mapas de cuantización (.quantization.json) permiten auditar la integridad y la precisión de cada checkpoint antes de desplegarlo.
- Investigación en cuantización activation-aware: el repositorio incluye el informe técnico con mapas de precisión, errores de cola y límites de medición, útil para reproducir o comparar métodos de cuantización de encoders de 32B.
- Migración de flujos existentes: los encoders v1 y las releases nativas W4/W6 y W6/INT8 se conservan en subcarpetas para mantener compatibilidad con grafos antiguos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí reporta métricas de fidelidad de condicionamiento sobre 40 prompts, medidas como error relativo L2 frente a BF16 en la salida de Qwen y tras la proyección H3, el token refiner y la normalización final:

| Comparación | Variante | Diferencia de tamano | Reduccion de error | Prompts ganados |
|---|---|---:|---:|---:|
| vs NVFP4 AWQ | Micro | -2,59 GB | 9,91 % (downstream medio) | 29/40 |
| vs Compact v1 | Compact | mismo tamano | 7,77 % (downstream medio) | 34/40 |
| vs INT8 ConvRot | HQ | -4,89 GB | 38,91 % (encoder) / 4,94 % (tras refinamiento H3) | 27/40 |

El propio autor advierte que un promedio menor no garantiza mejor resultado en cada prompt y que las mediciones se realizaron solo con texto.

## Requisitos de hardware

- VRAM estimada: al menos el tamano en disco de la variante elegida (13,10 GB Micro, 17,15 GB Compact, 22,25 GB HQ), más el consumo del transformer H3 y del resto del grafo; el uso real depende de la longitud del prompt, las referencias y el offloading.
- GPU recomendadas: no disponibles en la información proporcionada; por tamano, las variantes Compact y HQ encajan en GPUs de 24 GB o más, y Micro en GPUs de 16 GB con margen limitado.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 (24 GB) con Compact o Micro; no confirmado por el autor.
- Opciones de despliegue: ComfyUI con Comfy Kitchen actualizado y soporte nativo de INT8 ConvRot; Micro requiere además soporte de W3A8 y W5A8. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-VL-H3 Compact (este) | 32B | no disponible | 17,15 GB | MiniMax H3 Community | W4/W6 + INT8, vision BF16 |
| Qwen3-VL-H3 HQ (este) | 32B | no disponible | 22,25 GB | MiniMax H3 Community | W6 + INT8, vision BF16 |
| Qwen3-VL-H3 Micro (este) | 32B | no disponible | 13,10 GB | MiniMax H3 Community | W3-W6, 8 matrices vision en INT8 |
| NVFP4 AWQ (referencia del autor) | 32B | no disponible | ~15,7 GB (inferido) | no disponible | Peor error downstream que Micro según el autor |
| INT8 ConvRot (referencia del autor) | 32B | no disponible | ~27,1 GB (inferido) | no disponible | Peor error de encoder que HQ según el autor |
| Encoder BF16 original de Comfy-Org | 32B | no disponible | no disponible | MiniMax H3 Community | Referencia de fidelidad máxima |

## Limitaciones y advertencias

- No es un modelo de chat ni genera texto o vídeo: solo produce condicionamiento para transformers MiniMax H3 compatibles.
- Los pesos están modificados mediante cuantización; el autor advierte que un error medio menor no garantiza mejor resultado en todos los prompts.
- Las mediciones de fidelidad se hicieron solo con texto; el comportamiento con referencias visuales se evaluó cualitativamente.
- Requiere una versión actual de ComfyUI y Comfy Kitchen con soporte de INT8 ConvRot; Micro exige además W3A8 y W5A8, y un loader antiguo no puede añadir esos formatos solo por el nombre del archivo.
- La licencia MiniMax H3 Community License Agreement impone restricciones de uso comercial que deben revisarse antes de desplegar en producción.
- Idiomas soportados y sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica directamente al ser un encoder de condicionamiento, pero errores de reconstrucción pueden degradar la fidelidad del vídeo generado.
- El repositorio ocupa 139,1 GB e incluye variantes antiguas y archivos auxiliares; solo el .safetensors es necesario para ejecutar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LokkenJP/Qwen3-VL-H3_optimized_learned
- Modelo base: https://huggingface.co/Comfy-Org/MiniMax-H3
- Encoder BF16 original: https://huggingface.co/Comfy-Org/MiniMax-H3/blob/912b6e38b2092ec4d2e86d24183e0d59ea059d48/text_encoders/qwen3vl_32b_minimax_h3_bf16.safetensors
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Transformer ErosMax H3: https://huggingface.co/LokkenJP/TenEros_Max_optimized_learned
- Workflows de ejemplo: https://huggingface.co/LokkenJP/TenEros_Max_optimized_learned/tree/main/SampleWorkFlowTwoPassOptimized/Newer%20Ref2va%20ErosMax
- Informe técnico: https://huggingface.co/LokkenJP/Qwen3-VL-H3_optimized_learned/blob/main/QWEN3VL_H3_V2B_TECHNICAL_OVERVIEW.md
- Encoders anteriores (v1): https://huggingface.co/LokkenJP/Qwen3-VL-H3_optimized_learned/tree/main/Older_learned
- Releases nativas W4/W6 y W6/INT8: https://huggingface.co/LokkenJP/Qwen3-VL-H3_optimized_learned/tree/main/Older_native
