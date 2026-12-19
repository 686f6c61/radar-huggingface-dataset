# asdas213tdjndg/LFM2.5-VL-24B

## Resumen

LFM2.5-VL-24B es un modelo de lenguaje multimodal (image-text-to-text) de tipo MoE con 24,0B de parámetros totales y 2,45B activos por token, desarrollado por Liquid AI y publicado en el espacio `asdas213tdjndg` como variante derivada del base `LiquidAI/LFM2.5-24B-A2B-Base`. Combina una arquitectura híbrida de bloques de convolución corta con compuerta doble y atención GQA, con 40 capas y 64 expertos por bloque MoE con enrutamiento top-4.

El modelo está orientado a agentes rápidos y privados en dispositivo ("on-device"), con una ventana de contexto de 131.072 tokens y soporte para 16 idiomas. Su relevancia actual radica en que ofrece capacidades de razonamiento y uso de herramientas con un coste de inferencia equivalente a un modelo de ~2B activos, lo que permite despliegues en hardware de consumo y en el borde.

La ficha se basa únicamente en la información disponible en Hugging Face y en la model card del autor; los datos no publicados se indican explícitamente como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 30 bloques de convolución corta con compuerta doble + 10 bloques de atención GQA; MoE con 64 expertos y enrutamiento top-4 |
| Parametros totales | 24,0B |
| Parametros activos | 2,45B |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | FP8 (block-wise FP8 weights, dynamic FP8 activations), GGUF, ONNX, MLX-4bit |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es, pt, it, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (license: other) |
| Formato de pesos | safetensors (nativo), FP8, GGUF, ONNX, MLX-4bit |
| Pipeline | image-text-to-text (text-generation en metadatos) |
| Libreria | transformers |
| Vocabulario | 128.000 tokens |
| Tamano del repo | 41,9 GB |

## Arquitectura y entrenamiento

La arquitectura es híbrida y no un transformer denso convencional: 40 capas en total, de las cuales 30 son bloques de convolución corta con compuerta doble (double-gated short convolution) y 10 son bloques de atención con consultas agrupadas (GQA). El componente MoE consta de 64 expertos por bloque con enrutamiento top-4, lo que reduce los parámetros activos a 2,45B por token pese a los 24,0B totales. El vocabulario es de 128.000 tokens.

El presupuesto de entrenamiento indicado es de 36 billones (trillion) de tokens. La model card no detalla la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, por lo que esos datos se consideran no disponibles. El modelo es una variante post-entrenada para cargas agénticas (la model card base corresponde a LFM2.5-24B-A2B), con modo de razonamiento siempre activo mediante etiquetas think en la plantilla de chat. Se menciona un modelo borrador DSpark para decodificación especulativa con SGLang, marcado como "coming soon".

## Capacidades

- Generación de texto y razonamiento: el modelo piensa antes de responder (modo de razonamiento con etiquetas think en la plantilla de chat).
- Procesamiento multimodal image-text-to-text (entrada de imágenes y texto, según el pipeline declarado).
- Uso de herramientas (tool calling / function calling), con rendimiento destacado en tareas agénticas según la model card.
- Razonamiento multi-paso y ejecución de agentes.
- Capacidades multilingües en 16 idiomas: inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, español, vietnamita, tailandés, indonesio, hindi, ruso y polaco.
- Contexto largo de 131.072 tokens para conversaciones y documentos extensos.
- Compatible con endpoints (tag `endpoints_compatible`) y con la librería transformers.

## Casos de uso

- Agentes de uso de herramientas en dispositivo: el modelo puede invocar funciones y APIs en flujos multi-paso con 2,45B de parámetros activos, lo que reduce el coste por token de razonamiento frente a MoE de mayor tamaño.
- Atención al cliente automatizada: gestiona conversaciones multi-turno con hasta 131.072 tokens de contexto, manteniendo el historial completo de la interacción sin truncar.
- Asistentes de código en local: con soporte de tool calling puede integrarse en editores y pipelines para sugerencias y ejecución de comandos, aprovechando su despliegue en hardware de consumo.
- Procesamiento de documentos con imágenes: al ser image-text-to-text, puede extraer información de capturas, formularios o diagramas combinados con texto.
- Razonamiento con recuperación (RAG): la model card recomienda emparejarlo con recuperación o búsqueda web para tareas intensivas en conocimiento, aprovechando su fortaleza en uso de herramientas.
- Despliegue en el borde y movilidad: las variantes ONNX y MLX-4bit permiten inferencia en dispositivos Apple Silicon y entornos móviles o de borde.
- Traducción y atención multilingüe: cubre 16 idiomas, útil para soporte y generación de contenido en mercados internacionales.

## Benchmarks y rendimiento

La model card menciona un resultado de 48,09 en LiveClaw frente a 38,19 de Qwen3.6-35B-A3B en tareas agénticas y de uso de herramientas. No se han publicado en la información disponible resultados detallados de MMLU, HumanEval, GSM8K u otros benchmarks estándar.

| Benchmark | LFM2.5-24B-A2B | Qwen3.6-35B-A3B |
|---|---|---|
| LiveClaw (agéntico) | 48,09 | 38,19 |

Rendimiento de inferencia declarado: hasta 1,7× más rápido que MoE comparables en dispositivo, 184 tok/s en Apple M5 Max y hasta 21K tokens de salida por segundo en una única GPU NVIDIA B300.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 24,0B de parámetros totales en FP16/BF16 se requiere del orden de 48 GB de memoria, y en FP8 aproximadamente 24 GB (estimación basada en el tamaño de parámetros, no publicada por el autor).
- GPU recomendadas: NVIDIA B300 para máximo throughput (hasta 21K tok/s de salida según la model card); GPUs de datacenter tipo A100/H100 para servicio de alto rendimiento con vLLM o SGLang.
- Hardware de consumo: Apple M5 Max alcanza 184 tok/s; las variantes GGUF y MLX-4bit están orientadas a CPU y Apple Silicon, por lo que el modelo puede ejecutarse en equipos de consumo con cuantización.
- Opciones de despliegue: transformers, vLLM, SGLang, llama.cpp (GGUF), ONNX Runtime, MLX (Apple Silicon), y decodificación especulativa con DSpark en SGLang (próximamente).
- Latencia y throughput: 184 tok/s en Apple M5 Max y hasta 21K tok/s de salida en NVIDIA B300; el resto de cifras no está disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Rendimiento agéntico |
|---|---|---|---|---|---|
| LFM2.5-VL-24B | 24,0B | 2,45B | 131.072 | lfm1.0 | 48,09 (LiveClaw) |
| Qwen3.6-35B-A3B | ~35B | ~3B | no disponible | no disponible | 38,19 (LiveClaw) |
| LFM2.5-24B-A2B (base) | 24,0B | 2,45B | 131.072 | lfm1.0 | no disponible |

La comparativa se limita a los datos proporcionados en la model card; no se dispone de información sobre otros modelos de la misma categoría.

## Limitaciones y advertencias

- La model card advierte de que el modelo no está recomendado para tareas intensivas en conocimiento por sí solo; debe emparejarse con recuperación o búsqueda web.
- Riesgo de alucinación inherente a modelos de lenguaje; no se documentan tasas específicas.
- Sesgos conocidos: no disponible en la información proporcionada.
- Licencia lfm1.0 (license: other): es necesario revisar los términos del archivo LICENSE antes de cualquier uso comercial.
- El modelo es de razonamiento siempre activo (etiquetas think), lo que incrementa el número de tokens generados por respuesta y el coste asociado.
- El repositorio pertenece a un espacio de usuario (`asdas213tdjndg`) y no al espacio oficial de Liquid AI; conviene verificar la procedencia y los pesos antes de usarlo en producción.
- Los datos de cuantización y despliegue se refieren a las variantes oficiales de Liquid AI; no se confirma que estén disponibles en este repositorio derivado.

## Enlaces

- Hugging Face: https://huggingface.co/asdas213tdjndg/LFM2.5-VL-24B
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B-Base
- Modelo oficial: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B
- Blog: https://www.liquid.ai/blog/lfm2-5-24b-a2b
- Documentación: https://docs.liquid.ai/lfm/getting-started/welcome
- Playground: https://playground.liquid.ai/
- Discord: https://discord.com/invite/liquid-ai
- Paper (arXiv): arxiv:2511.23404
