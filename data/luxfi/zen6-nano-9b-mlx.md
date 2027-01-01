# luxfi/zen6-nano-9b-mlx

## Resumen

Zen 6 Nano 9B MLX 4-bit es una edición cuantizada para Apple Silicon de un modelo de lenguaje denso de 9.000 millones de parámetros publicado por luxfi como distribución de la "Lux Network Edition" del modelo canónico `zenlm/zen6-nano-9b-mlx`, desarrollado originalmente por Hanzo AI, Inc. y Zoo Labs Foundation. El modelo está empaquetado en formato MLX con cuantización afín de 4 bits (`group_size=64`) y una ventana de contexto declarada de 262.144 tokens, lo que lo orienta a despliegue en nodos L0/L1 de Lux Network con atestación post-cuántica e inferencia verificable on-chain.

La arquitectura es un transformer denso de 32 capas con tamaño oculto de 4.096 y 262.144 posiciones máximas según el `config.json` del repositorio. Los pesos se distribuyen en 1.275 tensores repartidos en 4 shards de safetensors que suman 6.436.808.672 bytes (6,4 GB de repositorio), coherente con una cuantización de 4 bits de un modelo de 9B.

Su relevancia práctica es limitada pero específica: es un modelo pequeño, con licencia Apache 2.0 y disponible en formato nativo para el stack de inferencia de Apple (`mlx_lm`, Hanzo Engine), pensado para ejecución en memoria unificada de equipos Apple Silicon y para despliegues de borde. No obstante, el repositorio se creó el 1 de enero de 2027 y no acumula descargas ni "likes", por lo que su adopción y validación pública son nulas por el momento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso, 32 capas, hidden size 4.096, 262.144 posiciones máximas (`config.json`) |
| Parámetros totales | 9B (según el nombre del modelo; recuento de parámetros sin verificar) |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | MLX affine 4-bit, `group_size=64` |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 1.275 tensores en 4 shards; 6.436.808.672 bytes |
| Librería | mlx |
| Plantilla de chat | `chat_template.jinja` |
| Modelo base | `zenlm/zen6-nano-9b-mlx` (relación: finetune) |
| Edición GGUF compañera | `zenlm/zen6-nano-9b` |

## Arquitectura y entrenamiento

La información disponible describe un transformer denso con 32 capas, dimensión oculta de 4.096 y soporte de hasta 262.144 posiciones de contexto. No se especifica si emplea atención lineal, decodificación especulativa ni mecanismos de atención alternativa; tampoco se indica la dimensión de las cabezas de atención ni el tipo de normalización. El paquete distribuido por luxfi es una conversión y cuantización a MLX affine 4-bit (`group_size=64`) a partir de los pesos canónicos de Zen 6 Nano 9B de Hanzo AI y Zoo Labs Foundation, con 1.275 tensores repartidos en 4 shards safetensors.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del corpus, la existencia de fases de RLHF, DPO o ajuste con instrucciones, ni sobre el procedimiento de cuantización (calibración, clipping por grupo, etc.). La model card tampoco documenta innovaciones técnicas como decodificación especulativa o atención lineal. La única referencia de calidad de proceso es la presencia de un fichero `SHA256SUMS` para verificar la integridad de los ficheros descargados y la posibilidad de fijar una revisión concreta del snapshot mediante `--revision <full-commit-sha>`.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Soporte multilingüe declarado: inglés, chino y otros idiomas.
- Razonamiento, código y matemáticas: no documentado explícitamente en la información disponible.
- Tool calling / function calling: no documentado.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Modo de pensamiento ("etiquetas think"): no documentado.
- Visión, audio u otras modalidades: no documentadas; el modelo es exclusivamente de texto.
- Ejecución en inferencia MLX con plantilla de chat Jinja propia.

## Casos de uso

- Inferencia local en Apple Silicon: ejecución mediante `mlx_lm.generate` o `hanzo-engine serve -m luxfi/zen6-nano-9b-mlx --port 36900`, aprovechando el formato MLX affine 4-bit para cargar el modelo de 6,4 GB en memoria unificada de un Mac.
- Nodos de borde de Lux Network (L0/L1): el empaquetado está pensado para distribución soberana de cómputo en nodos con atestación post-cuántica e inferencia verificable on-chain.
- Conteo de contextos largos: con 262.144 tokens de ventana declarada, permite resúmenes o procesamiento de documentos extensos, aunque a 9B y 4-bit la calidad en el extremo superior de la ventana no está validada.
- Procesamiento de documentación bilingüe inglés-chino: adecuado para flujos que requieren alternancia entre ambos idiomas, aunque no hay benchmarks publicados que cuantifiquen su calidad en chino.
- Servicio de chat en local para entornos de desarrollo: integración en herramientas internas de asistencia a la programación o consultas técnicas, con la salvedad de que no hay datos de rendimiento en código.
- Pipelines automatizados de CI/CD con generación de texto y plantilla de chat: puede funcionar como generador de resúmenes o comentarios de commit, si se aceptan las limitaciones de validación del modelo.
- Auditoría de integridad de despliegues: descarga con `hf download` y verificación con `SHA256SUMS`, y fijado de revisión para reproducibilidad en infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni evaluaciones comparativas.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 6,4 GB en safetensors MLX de 4 bits; en memoria unificada la ocupación de pesos es de aproximadamente 6,4 GB más overhead del runtime (KV cache y buffers).
- Fichas de vídeo recomendadas: no hay recomendación explícita; el formato MLX está orientado a Apple Silicon (SoC M-series) con memoria unificada, no a GPU CUDA.
- GPU de consumo: no encaja en el stack CUDA/MLX de las NVIDIA RTX; en Apple Silicon cabe en equipos con al menos 8-16 GB de memoria unificada, si bien no se documenta el consumo real.
- Opciones de despliegue: `mlx_lm` (MLX LM), Hanzo Engine (`hanzo-engine serve`) y la librería MLX; para el formato GGUF equivalente existe `zenlm/zen6-nano-9b`, aunque no se detallan runtimes concretos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| luxfi/zen6-nano-9b-mlx (este) | 9B (sin verificar) | 262.144 | MLX affine 4-bit, group_size 64 | Apache-2.0 | Solo MLX / Apple Silicon; 0 descargas, 0 likes |
| zenlm/zen6-nano-9b | 9B (misma base) | No disponible | GGUF (formato compañero) | Apache-2.0 | Repositorio de referencia |
| zenlm/zen6-nano-9b-mlx | No disponible | No disponible | MLX | Apache-2.0 | Modelo base canónico |
| Otras alternativas de ~9B | No disponible | No disponible | No disponible | No disponible | No se han identificado comparables en la información proporcionada |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a modelos de la misma categoría.

## Limitaciones y advertencias

- Recuento de parámetros sin verificar: el tamaño de 9B proviene del nombre del modelo, no de un recuento auditado.
- Ausencia total de validación pública: 0 descargas y 0 likes en un repositorio creado el 1 de enero de 2027.
- Sin benchmarks: no se ha publicado ninguna métrica de calidad, lo que impide justificar su elección en producción frente a alternativas.
- Sin documentación de datos de entrenamiento, alineamiento (RLHF/DPO) ni calibración de la cuantización.
- Riesgo de alucinación no evaluado y ausencia de datos sobre sesgos.
- Contexto de 262.144 tokens declarado en configuración, pero sin evidencia de calidad efectiva en ventanas largas.
- Idiomas: inglés y chino declarados; el soporte del resto de la etiqueta "multilingual" no está especificado.
- La ejecución está limitada al stack MLX / Apple Silicon y a Hanzo Engine; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Licencia Apache-2.0: permisiva para uso comercial, pero debe conservarse el fichero NOTICE y las atribuciones a Hanzo AI, Inc. y Zoo Labs Foundation.
- El paquete es una derivación finetune de `zenlm/zen6-nano-9b-mlx`, por lo que las condiciones y la calidad deben contrastarse con el repositorio canónico.
- Riesgo de seguridad de cadena de suministro: verificar `SHA256SUMS` y fijar `--revision` antes de desplegar, dado el bajo número de señales de reputación del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luxfi/zen6-nano-9b-mlx
- Modelo base canónico: https://huggingface.co/zenlm/zen6-nano-9b-mlx
- Edición GGUF compañera: https://huggingface.co/zenlm/zen6-nano-9b
- Sumas de verificación: https://huggingface.co/zenlm/zen6-nano-9b-mlx/raw/main/SHA256SUMS
- Licencia: https://huggingface.co/zenlm/zen6-nano-9b-mlx/raw/main/LICENSE
- Avisos y atribuciones: https://huggingface.co/zenlm/zen6-nano-9b-mlx/raw/main/NOTICE
- Zen LM: https://zenlm.io
- Hanzo AI, Inc.: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Network: https://zoo.network
- Lux Network: https://lux.network
