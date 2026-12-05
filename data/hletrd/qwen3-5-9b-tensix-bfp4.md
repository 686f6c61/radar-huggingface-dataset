# hletrd/Qwen3.5-9B-Tensix-BFP4

## Resumen

Qwen3.5-9B-Tensix-BFP4 es una cuantización de los pesos de Qwen/Qwen3.5-9B realizada por hletrd (Xylolabs) para su ejecución sobre aceleradores NPU de Tenstorrent con arquitectura Tensix (Wormhole y Blackhole). El modelo base es un transformer multimodal de la familia Qwen3.5, diseñado por el equipo Qwen para tareas de agente nativo y razonamiento multimodal, con aproximadamente 9.650 millones de parámetros. Esta variante no modifica la arquitectura: reempaqueta los pesos en formatos de coma flotante por bloques (block floating point) bfloat4_b y bfloat8_b, propios del stack tt-metal/ttnn de Tenstorrent.

La relevancia de esta ficha radica en que permite desplegar un modelo de ~9,6B parámetros en hardware NPU de Tenstorrent con un tamaño de pesos empaquetado de 7,96 GB (BFP4) o 11,42 GB (BFP8), frente a los 17,91 GB del BF16 original. La cuantización se aplica selectivamente a las capas de atención, DeltaNet y MLP, manteniendo el resto en bf16/float32. El autor reporta una divergencia KL media frente a BF16 de 0,03473 para BFP4 y 0,00074 para BFP8 sobre 16.312 posiciones de texto en inglés y coreano.

El modelo se distribuye bajo licencia Apache 2.0, igual que el modelo base, e incluye scripts de empaquetado y verificación (`pack_tensix.py`, `verify_grid.py`). Está pensado para entornos de inferencia sobre Tenstorrent, no para GPU convencional, aunque los pesos también pueden cargarse con Transformers en modo bf16 para validación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con capas de atención, DeltaNet y MLP; detalles completos no disponibles en la informacion proporcionada |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (bfloat4_b) y BFP8 (bfloat8_b) sobre atención, DeltaNet y MLP; resto en bf16/float32 |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetados para tt-metal/ttnn) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B es un transformer multimodal de la familia Qwen3.5, orientado a agentes multimodales nativos según la cita del equipo Qwen. La arquitectura incluye capas de atención, capas DeltaNet (mecanismo de estado recurrente lineal presente en la familia Qwen) y bloques MLP. No se dispone en la informacion proporcionada del número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

La innovación técnica de esta variante es la cuantización en coma flotante por bloques para el formato Tensix: cada matriz se empaqueta como bfloat4_b o bfloat8_b y se carga directamente en DRAM del dispositivo mediante `ttnn.as_tensor` con layout TILE_LAYOUT. El autor incluye un script de verificación (`verify_grid.py`) que comprueba la ida y vuelta de los valores empaquetados, y un modo `--device` para validar el round-trip en hardware. La evaluación de calidad se hace mediante divergencia KL frente a BF16 sobre WikiText-2 y Wikipedia en coreano, con un límite de 1,5 veces la KL de referencia de Q4_K_M.

## Capacidades

- Generación de texto y razonamiento en el modelo base Qwen3.5-9B.
- Procesamiento image-text-to-text (pipeline declarado en Hugging Face).
- Soporte de plantilla de chat (`apply_chat_template`) para conversaciones multi-turno.
- Capacidades de agente y razonamiento multi-paso heredadas del modelo base (orientación "native multimodal agents" según la cita).
- Capacidades multilingües: la evaluación KL cubre inglés y coreano; el conjunto completo de idiomas no está disponible.
- Ejecución en NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante tt-metal y ttnn.
- Carga alternativa en Transformers con `dtype="bfloat16"` para validación en GPU/CPU.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el caso principal es ejecutar Qwen3.5-9B en NPUs Wormhole o Blackhole usando los pesos BFP4/BFP8, reduciendo el espacio en DRAM de 17,91 GB a 7,96 GB con BFP4.
- Inferencia multimodal en edge o servidor con NPU: al ser un modelo image-text-to-text, puede procesar imágenes y texto en pipelines donde el hardware Tenstorrent sustituye a la GPU.
- Validación de cuantización: investigadores pueden usar `verify_grid.py` y las métricas KL publicadas para estudiar el impacto del block floating point en modelos de ~9,6B.
- Prototipado de agentes conversacionales: la plantilla de chat y el contexto multi-turno permiten construir asistentes que se ejecutan íntegramente en hardware Tensix.
- Benchmarking de hardware NPU: comparar throughput y latencia de BFP4 frente a BFP8 y BF16 en la misma máquina Tensix para decidir el formato de producción.
- Investigación en cuantización selectiva: el repositorio separa qué capas van en BFP4/BFP8 y cuáles en bf16, lo que sirve como caso de estudio de cuantización mixta.
- Integración en pipelines tt-forge: el modelo está etiquetado para tt-forge, por lo que puede formar parte de flujos de compilación y despliegue de modelos en Tenstorrent.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica métricas de fidelidad de cuantización:

| Formato | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|
| bfp4 | 7,962 | 0,03473 |
| bfp8 | 11,422 | 0,00074 |
| BF16 (base) | 17,91 | 0 |
| Q4_K_M (llama.cpp) | 5,780 | 0,03669 |

La KL se mide sobre 16.312 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat, con un límite de 1,5 veces la KL de referencia de Q4_K_M.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Wormhole y Blackhole), no GPU convencional.
- VRAM/DRAM: BFP4 requiere 7,96 GB de pesos empaquetados; BFP8, 11,42 GB; BF16, 17,91 GB. Hay que añadir memoria para KV cache y activaciones, no cuantificada en la informacion disponible.
- GPU recomendadas: no aplica para el formato Tensix; para validación en Transformers se puede usar cualquier GPU con suficiente memoria para bf16 (~18 GB de pesos, por ejemplo A100 40 GB, H100 o RTX 4090 24 GB con margen ajustado).
- Cabe en consumer GPU: solo en modo bf16 de validación; el despliegue Tensix requiere la NPU correspondiente.
- Opciones de despliegue: tt-metal v0.81.1 con ttnn, tt-forge; demo `models/demos/blackhole/qwen36/demo/text_demo.py`; Transformers para carga de validación.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Tensix-BFP4 (esta ficha) | 9,65B | no disponible | BFP4/BFP8 safetensors para Tensix | Apache 2.0 | Hugging Face (hletrd) |
| Qwen/Qwen3.5-9B (base) | 9,65B | no disponible | BF16 safetensors | Apache 2.0 | Hugging Face (Qwen) |
| Q4_K_M de llama.cpp (referencia del autor) | 9,65B | no disponible | GGUF | Apache 2.0 | Derivado del base |

No se dispone de datos de benchmarks de tareas para comparar rendimiento entre estas variantes; la única comparación publicada es la KL frente a BF16 recogida en la tabla anterior.

## Limitaciones y advertencias

- Específico de hardware: los pesos están empaquetados para Tensix; no son directamente utilizables en GPU sin pasar por Transformers en bf16.
- La cuantización BFP4 introduce una KL media de 0,03473, superior a la de BFP8 (0,00074); puede degradar tareas sensibles a precisión.
- No se han publicado evaluaciones de sesgo, alucinación ni seguridad para esta variante.
- El conjunto de idiomas soportados no está documentado; la evaluación solo cubre inglés y coreano.
- La longitud de contexto no se indica en la informacion proporcionada; conviene consultar la model card del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero deben conservarse los avisos de `LICENSE` y `NOTICE` del repositorio.
- El repositorio se actualizó el 2026-11-27 fusionando los antiguos repos BFP4 y BFP8; verificar rutas y nombres de carpeta al integrar.
- La demo de referencia requiere compilar tt-metal v0.81.1 y un entorno `MESH_DEVICE` configurado.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3.5-9B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
