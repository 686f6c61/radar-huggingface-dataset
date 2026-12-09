# gpustack/MiniCPM5-15B-A2.5B-MLX-4bit-dynamic

## Resumen

MiniCPM5-15B-A2.5B-MLX-4bit-dynamic es una cuantización dinámica de 4 bits en formato MLX del modelo openbmb/MiniCPM5-15B-A2.5B, un transformer de tipo mixture-of-experts (MoE) desarrollado por OpenBMB. El checkpoint lo publica gpustack y está pensado específicamente para ejecutarse en Apple Silicon mediante el motor de inferencia Genie, también de gpustack. El modelo base tiene 15.002.556.640 parámetros totales y, por su naturaleza MoE, activa aproximadamente 2.500 millones por token (según el sufijo A2.5B del nombre).

El problema que resuelve esta variante es el despliegue local en Macs: aplica una cuantización mixta que mantiene en BF16 las partes sensibles (embeddings, lm_head, normas y routers del MoE) y baja a 6 bits las proyecciones más críticas (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj) mientras deja el resto en 4 bits. El resultado ocupa unos 8,79 GiB de pesos repartidos en 6 shards, lo que hace viable cargar un MoE de 15B en memoria unificada de un Mac moderno.

Es relevante ahora porque el ecosistema MLX ha madurado lo suficiente como para servir modelos MoE de forma nativa en hardware Apple, y este checkpoint es un ejemplo de cuantización por módulo (per-module precision overrides) en lugar de un 4-bit plano, buscando preservar calidad donde más importa. La licencia del modelo base y de esta cuantización es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (minicpm5_moe) |
| Parametros totales | 15.002.556.640 |
| Parametros activos | ~2.500 millones por token (según nomenclatura A2.5B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit dinámico mixto: BF16 (lm_head, embed_tokens, normas, routers), 6-bit Q6G64 en 196 overrides (q/k/v/o_proj, gate/up/down_proj y otros), 4-bit Q4G64 en el resto; group_size 64, método RTN, empaquetado affine MLX |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, alineados a cabecera de 64 bytes, 6 shards, ~8,79 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas de mezcla de expertos (MoE), identificado en la model card con el tipo `minicpm5_moe`. La cuantización preserva en BF16 los componentes más sensibles a la precisión: `lm_head`, `embed_tokens`, las normas y los routers del MoE (`mlp.gate` y `e_score_correction_bias`). Aplica 6 bits a 196 overrides de módulos, entre ellos las proyecciones de atención (q, k, v, o) y las proyecciones de las capas FFN/MoE (gate, up, down), y deja el resto de proyecciones cuantizadas en 4 bits. Todo el empaquetado usa el formato affine estándar de MLX con `group_size = 64` y método RTN (round-to-nearest), en safetensors alineados a 64 bytes sin claves de padding virtual.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base usó RLHF, DPO u otras técnicas de alineación, ya que la model card de esta cuantización no los detalla. La innovación técnica destacable de esta variante es precisamente la cuantización dinámica por módulo, que busca un equilibrio entre tamaño (8,79 GiB) y fidelidad numérica, en lugar de un 4-bit uniforme.

## Capacidades

- Generación de texto conversacional: el pipeline declarado es `text-generation` con tag `conversational`.
- Razonamiento y código: el modelo base MiniCPM5 está orientado a tareas generales de lenguaje; la model card no detalla capacidades específicas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas no están listados.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Asistente de código local en Mac: con Genie y este checkpoint se puede servir un MoE de 15B en un Mac con memoria unificada suficiente para autocompletar y generar funciones (el ejemplo de la model card es una función Fibonacci en Python), sin depender de la nube.
- Prototipado de aplicaciones conversacionales en Apple Silicon: `genie serve` expone un endpoint local que permite iterar sobre prompts y flujos multi-turno con un modelo Apache 2.0 sin coste de API.
- Evaluación de modelos MoE en hardware de consumo: al ocupar 8,79 GiB, sirve para medir latencia y calidad de un MoE de 15B en un portátil o Mac Studio antes de comprometerse con despliegues mayores.
- Generación de texto por lotes en local: `genie generate` permite ejecutar tareas de generación one-shot (resúmenes, reescritura, extracción) en pipelines de scripts sin infraestructura GPU.
- Desarrollo de herramientas para macOS: al integrarse con Genie (binario único, kernels Metal/Metal 4, caché de prefijo radix), es adecuado para construir utilidades de escritorio que necesiten un LLM embebido.
- Investigación en cuantización: el esquema de precisión por módulo (BF16/6-bit/4-bit) sirve como referencia para estudiar el impacto de la cuantización mixta en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: los pesos ocupan aproximadamente 8,79 GiB; hay que sumar la memoria para el contexto KV y el runtime de MLX, por lo que se recomienda un Mac con al menos 16 GB de memoria unificada y preferiblemente 24-32 GB.
- GPU recomendadas: Apple Silicon (M-series). La model card exige macOS 14.0+ (recomendado 26.0+) y Node.js 18+ para instalar Genie.
- ¿Cabe en GPU de consumo? Sí, en Apple Silicon con memoria unificada suficiente; no está pensado para GPUs NVIDIA (formato MLX).
- Opciones de despliegue: Genie de gpustack (recomendado, `genie serve`, `genie start`, `genie generate`); al ser MLX, también puede cargarse con la librería `mlx` de Apple.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / plataforma |
|---|---|---|---|---|
| gpustack/MiniCPM5-15B-A2.5B-MLX-4bit-dynamic | 15B totales (~2,5B activos) | no disponible | Apache 2.0 | MLX 4-bit mixto, Apple Silicon |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15B totales (~2,5B activos) | no disponible | Apache 2.0 | safetensors BF16, multiplataforma |
| Otras cuantizaciones GGUF del mismo base | 15B totales | no disponible | Apache 2.0 | GGUF, llama.cpp / Ollama |

El competidor directo es el modelo base sin cuantizar, que ofrece mayor fidelidad numérica pero requiere mucha más memoria. Frente a cuantizaciones GGUF, esta variante está atada al ecosistema MLX/Apple Silicon, mientras que GGUF es portable a más plataformas. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al heredar del modelo base, arrastra los sesgos de sus datos de entrenamiento.
- Riesgo de alucinación: inherente a los modelos generativos; no hay evaluaciones publicadas para esta cuantización.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están indicados en la model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia y los términos del modelo base openbmb/MiniCPM5-15B-A2.5B.
- Caveat de producción: la cuantización a 4/6 bits puede degradar la calidad respecto al BF16 original; el esquema mixto mitiga pero no elimina esta pérdida. El checkpoint está atado a MLX y a Apple Silicon, por lo que no es portable a GPUs NVIDIA sin reconversión.
- Dependencia de herramienta: la model card recomienda Genie; el soporte en otras herramientas MLX no está garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/gpustack/MiniCPM5-15B-A2.5B-MLX-4bit-dynamic
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Genie (motor de inferencia): https://github.com/gpustack/genie
