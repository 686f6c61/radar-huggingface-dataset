# hletrd/Qwen3-8B-Tensix-BFP4

## Resumen

Qwen3-8B-Tensix-BFP4 es una cuantización del modelo Qwen3-8B de Alibaba Qwen, adaptada específicamente para su ejecución sobre aceleradores NPU de Tenstorrent basados en la arquitectura Tensix. El trabajo lo publica el usuario hletrd bajo el paraguas de Xylolabs, utilizando su herramienta `tensix-bfp-gptq` v0.1.0. No se trata de un modelo nuevo, sino de una conversión de pesos que reemplaza los tensores originales en bf16 por formatos de coma flotante en bloque (block floating point) propios del hardware Tensix: `bfloat4_b` y `bfloat8_b`.

El problema que resuelve es el de llevar un modelo denso de 8.190 millones de parámetros a la memoria y al formato de datos nativos de las NPU Tensix, reduciendo el peso empaquetado de 16,38 GB en BF16 a 7,152 GB en la variante BFP4 y a 9,870 GB en la BFP8. La cuantización se aplica de forma selectiva: en la carpeta `bfp4/` las capas MLP usan bfloat4_b, las de atención bfloat8_b y el resto permanece en bf16; en `bfp8/` atención y MLP pasan a bfloat8_b.

La relevancia es doble: por un lado es una de las pocas conversiones públicas orientadas a hardware Tenstorrent (no a GPU convencional), y por otro incluye métricas de degradación medibles (KL divergence frente a BF16) que permiten evaluar el coste de la cuantización antes de desplegar. El modelo base conserva la licencia Apache 2.0, por lo que la conversión también es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-8B), pesos cuantizados en block floating point para Tensix |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-8B) |
| Tipos de cuantizacion | bfloat4_b (MLP), bfloat8_b (atención), bf16 (resto) en `bfp4/`; bfloat8_b (atención y MLP), bf16 (resto) en `bfp8/` |
| Idiomas soportados | no disponible en la model card; evaluación KL sobre inglés y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos `quant4.json` y scripts `pack_tensix.py`/`verify_grid.py`) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-8B, un transformer denso de la familia Qwen3 (Qwen Team, 2025), descrito en el informe técnico arXiv:2505.09388. Esta publicación no reentrena el modelo: parte de los pesos oficiales de Qwen/Qwen3-8B y aplica una cuantización post-entrenamiento de tipo block floating point, implementada en la herramienta `tensix-bfp-gptq` v0.1.0 de Xylolabs. El proceso asigna formatos distintos por módulo: en la variante BFP4 las proyecciones MLP se empaquetan como bfloat4_b, las de atención como bfloat8_b y el resto (embeddings, normas, cabeza de salida, etc.) se mantiene en bf16.

La innovación técnica no está en el entrenamiento sino en el empaquetado para hardware: los tensores se transponen y se convierten a `ttnn.TILE_LAYOUT` en memoria DRAM del dispositivo Tensix, con verificación de ida y vuelta (`ttnn.to_torch` frente al tensor original). La model card reporta la divergencia KL media frente a BF16 sobre 16.240 posiciones de texto inglés y coreano (WikiText-2 test y Wikipedia en coreano, en texto plano y con plantilla de chat): 0,0342 para `bfp4/` y 0,00100 para `bfp8/`. Como referencia, Q4_K_M de llama.cpp obtiene 0,04236 en el mismo conjunto, de modo que el BFP4 de Tensix queda ligeramente por debajo en degradación que esa cuantización de 4 bits.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del modelo base Qwen3-8B.
- Generación de código y matemáticas (capacidades del Qwen3-8B original; no se han verificado de forma independiente en esta cuantización).
- Soporte de plantilla de chat (`apply_chat_template`), tal como se muestra en el ejemplo de la model card.
- Ejecución en dos modalidades: inferencia estándar con transformers sobre GPU/CPU (cargando los safetensors en bfloat16) y ejecución nativa empaquetada en NPU Tensix vía `ttnn`.
- Conversión y verificación de matrices individuales con `pack_tensix.py` y `verify_grid.py`, incluyendo round-trip opcional con `--device`.
- Capacidades multilingües: la model card solo documenta evaluación KL en inglés y coreano; el resto de idiomas del base no se detalla.
- Tool calling, agentes y modo thinking: no disponibles en la información proporcionada para esta conversión.

## Casos de uso

- Despliegue en hardware Tenstorrent: cargar la carpeta `bfp4/` o `bfp8/` en una NPU Tensix para servir Qwen3-8B con memoria reducida (7,15 GB o 9,87 GB empaquetados frente a 16,38 GB en BF16), aprovechando el formato nativo `ttnn.bfloat4_b`/`bfloat8_b`.
- Evaluación de compromiso precisión/memoria: usar la tabla de KL de la model card para decidir entre `bfp4/` (KL 0,0342, 7,15 GB) y `bfp8/` (KL 0,00100, 9,87 GB) según la tolerancia a degradación del caso de uso.
- Investigación en cuantización block floating point: replicar el pipeline `tensix-bfp-gptq` sobre otros modelos para estudiar la asignación óptima de formatos por módulo (MLP en 4 bits, atención en 8 bits).
- Prototipado en transformers: cargar `bfp4/` con `dtype="bfloat16"` y `device_map="auto"` para validar prompts y plantillas de chat antes de pasar a la NPU.
- Verificación de integridad de pesos: ejecutar `verify_grid.py` con `--device` para comprobar que el empaquetado y desempaquetado en Tensix reproduce los valores originales bit a bit.
- Servicio de generación de texto en entornos con presupuesto de memoria ajustado: la variante BFP4 reduce el peso a menos de la mitad del BF16, lo que permite alojar el modelo en dispositivos Tensix de gama menor.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). El único dato de rendimiento es la divergencia KL frente a BF16:

| Variante | Formatos | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| `bfp4/` | MLP bfloat4_b; atención bfloat8_b; resto bf16 | 7,152 | 0,0342 |
| `bfp8/` | Atención y MLP bfloat8_b; resto bf16 | 9,870 | 0,00100 |
| BF16 (Qwen/Qwen3-8B) | - | 16,38 | 0 |
| Q4_K_M (llama.cpp) | - | 5,028 | 0,04236 |

La KL se mide sobre 16.240 posiciones de inglés y coreano (WikiText-2 test y Wikipedia coreana), en texto plano y con plantilla de chat.

## Requisitos de hardware

- VRAM/memoria: 7,152 GB para `bfp4/` y 9,870 GB para `bfp8/` en pesos empaquetados; el repo completo ocupa 30,3 GB (incluye ambas carpetas y BF16).
- Hardware objetivo: NPU Tenstorrent con arquitectura Tensix (tt-metal, ttnn, tt-forge). No está pensado para GPU convencional como destino principal.
- Inferencia en GPU: posible cargando los safetensors con transformers en bfloat16; en ese caso el consumo se aproxima al del Qwen3-8B original (unos 16 GB en bf16), perdiendo la ventaja de compresión.
- GPU consumer: no se documenta soporte; la cuantización no es GGUF ni GPTQ/AWQ estándar, por lo que no es directamente compatible con llama.cpp u Ollama.
- Opciones de despliegue: transformers (GPU/CPU) y ttnn sobre Tensix. No se mencionan vLLM, TGI ni llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-Tensix-BFP4 (este) | 8,19 B | no disponible | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face (171 descargas) |
| Qwen/Qwen3-8B (base) | 8,19 B | no disponible | BF16 safetensors | Apache 2.0 | Hugging Face |
| Qwen3-8B Q4_K_M (llama.cpp) | 8,19 B | no disponible | GGUF 4 bits | Apache 2.0 | Hugging Face / llama.cpp |
| Qwen3-8B-Tenstorrent-Tensix-BFP8 | 8,19 B | no disponible | BFP8 para Tensix | Apache 2.0 | integrado ahora en este repo |

La comparación relevante es de formato y destino de hardware: frente a Q4_K_M (5,03 GB, KL 0,04236) el BFP4 de Tensix ocupa algo más (7,15 GB) pero logra menor divergencia (0,0342) y está empaquetado para NPU. Frente al BF16 original, ambas variantes sacrifican precisión a cambio de reducir el peso a menos de la mitad.

## Limitaciones y advertencias

- Cuantización con pérdida: la variante BFP4 presenta KL 0,0342 frente a BF16; puede degradar tareas sensibles a precisión (matemáticas, código, razonamiento largo) sin que se hayan publicado evaluaciones específicas.
- Dependencia de hardware: el formato bfloat4_b/bfloat8_b es nativo de Tensix; fuera de esa plataforma hay que cargar los pesos en bf16, perdiendo la compresión.
- Idiomas evaluados limitados: la KL solo se mide en inglés y coreano; el comportamiento en castellano u otros idiomas no está documentado.
- Sin benchmarks de tareas: no hay MMLU, HumanEval ni GSM8K para esta conversión, por lo que la calidad real en uso no está cuantificada.
- Contexto no documentado en la model card: se desconoce si la ventana de contexto del base se preserva íntegra tras la conversión.
- Riesgo de alucinación: inherente al modelo base Qwen3-8B; la cuantización puede incrementarlo ligeramente.
- Sesgos: no evaluados en esta publicación; se heredan los del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el archivo `NOTICE` por los cambios introducidos y las condiciones de las herramientas `pack_tensix.py`/`verify_grid.py`.
- Repositorio con pocas descargas (171) y sin likes: menor validación comunitaria que las cuantizaciones estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3-8B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Informe técnico de Qwen3: https://arxiv.org/abs/2505.09388
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Licencia: https://huggingface.co/Xylolabs/Qwen3-8B-Tenstorrent-Tensix/blob/main/LICENSE
