# IteraCompute/Lumine2-MXFP4

## Resumen

Lumine2-MXFP4 es una cuantización de precisión mixta del modelo multimodal LumineResearch/Lumine2, publicada por IteraCompute. El modelo base es un sistema image-text-to-text orientado a agentes que interactúan con entornos gráficos mediante teclado y ratón en tiempo real, con capacidades de agente generalista y de agente de videojuegos. Esta variante reduce el peso de los pesos de 17,98 GiB (BF16) a 8,53 GiB, un 52,6% menos, lo que permite ejecutarlo en GPUs de consumo de 12-16 GB o coejecutarlo junto a juegos AAA en GPUs de 24-32 GB.

La cuantización emplea el formato abierto OCP MXFP4 (grupo de 32 elementos, escalas E8M0 en uint8) exportado en el esquema `mxfp4-pack-quantized` de `compressed-tensors`, ejecutable en vLLM tanto con kernels nativos W4A4 en Blackwell como con kernels Marlin W4A16 en Ampere, Ada y Hopper, además de ROCm en AMD Instinct. El checkpoint conserva en BF16 íntegro el codificador visual, las compuertas de estado del Gated DeltaNet, el cabezal de acciones, `embed_tokens`, `lm_head` y el cabezal MTP de decodificación especulativa.

El modelo cuenta con 9.653.104.368 parámetros totales y está publicado bajo licencia Apache 2.0, con soporte declarado de inglés y chino. Su relevancia actual radica en que permite desplegar un agente multimodal con control de teclado y ratón en hardware de consumo manteniendo una fidelidad de cuantización verificable (SQNR medio de 18,936 dB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atención híbrida Gated DeltaNet (lineal) y atención completa; codificador visual de 27 bloques con merger; cabezal de acciones para teclado y ratón; cabezal MTP de decodificación especulativa |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (W4A4 nativo en Blackwell, W4A16 Marlin en Ampere/Ada/Hopper), grupo de 32, escalas E8M0; núcleo protegido en BF16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, esquema `mxfp4-pack-quantized`), 2 shards, 9,2 GB de repo |

## Arquitectura y entrenamiento

El modelo base combina bloques de atención con Gated DeltaNet, un mecanismo de estado recurrente con compuertas de decaimiento por bloque (`in_proj_a`, `in_proj_b`, `conv1d`, `A_log`, `dt_bias`), junto con un codificador visual de 27 bloques y un merger que proyecta las representaciones visuales al espacio del modelo de lenguaje. Dispone además de un cabezal de acciones especializado con un vocabulario de 85 tokens de control de teclado y ratón, y de tokens de modo `<|thought_start|>` y `<|action_start|>` para separar razonamiento y acción. Incorpora un cabezal MTP (multi-token prediction) para decodificación especulativa.

Esta variante es una cuantización post-entrenamiento, no un reentrenamiento: se generó a partir del commit `64536d015fde3c5b519b05b314ada4c64beb646f` del modelo base. Se cuantizaron 200 matrices del backbone lingüístico con una búsqueda de escala E8M0 por bloque de 32 elementos que evalúa tres candidatos de exponente potencia de dos (`floor(log2(amax/6)) + {-1, 0, +1}`) minimizando el error cuadrático de reconstrucción, lo que arroja un SQNR medio de 18,936 dB. Los tensores sensibles (codificador visual, compuertas de estado DeltaNet, embeddings, `lm_head`, RMSNorms y cabezal MTP) se preservan byte a byte en BF16. No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal: procesa imágenes y texto conjuntamente (pipeline image-text-to-text) y produce cadenas de razonamiento separadas de la acción mediante los tokens de modo correspondientes.
- Control de interfaz gráfica: emite acciones de teclado y ratón a través de un vocabulario dedicado de 85 tokens, pensado para operar aplicaciones y juegos en tiempo real.
- Agente generalista y agente de videojuegos: etiquetado explícitamente como `generalist-agent` y `game-agent`, con soporte para interacción multi-paso en entornos dinámicos.
- Decodificación especulativa: el cabezal MTP en BF16 permite acelerar la generación en vLLM.
- Capacidades multilingües limitadas a inglés y chino según la model card.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Agentes de automatización de escritorio: el modelo puede observar capturas de pantalla y emitir eventos de teclado y ratón para completar tareas en aplicaciones de escritorio, aprovechando su cabezal de acciones específico y su naturaleza multimodal.
- Pruebas automatizadas de videojuegos: sirve como agente jugador que interpreta el frame del juego y genera entradas de control en tiempo real, útil para QA de jugabilidad y detección de regresiones.
- Copiloto de accesibilidad: traduce instrucciones en lenguaje natural a secuencias de control de interfaz para usuarios con movilidad reducida, con la ventaja de ejecutarse en una GPU de consumo de 12-16 GB.
- Asistencia en tareas de oficina guiadas: automatiza flujos en suites ofimáticas o navegadores interpretando la pantalla y decidiendo el siguiente clic o atajo, con razonamiento intermedio auditable mediante los tokens de pensamiento.
- Despliegue en estaciones de trabajo con GPU de consumo: al ocupar 8,53 GiB de pesos, cabe en RTX 4070 Ti, 4080, 5070 Ti o 5080, lo que permite servir el agente en hardware asequible sin depender de clústeres.
- Coejecución con cargas gráficas intensivas: en GPUs de 24-32 GB libera unos 9,5 GiB de VRAM respecto a BF16, lo que posibilita mantener el agente activo mientras se ejecutan juegos AAA u otras aplicaciones 3D.
- Investigación en agentes visuales: la preservación en BF16 del codificador visual y de las compuertas de estado facilita estudios de atribución y ablación sin el ruido de una cuantización agresiva en esas rutas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de fidelidad de cuantización:

| Metrica | Valor |
|---|---|
| SQNR medio (200 matrices lineales) | 18,936 dB |
| Tamano de pesos (safetensors) | 8,53 GiB (9,15 GB) |
| Reduccion vs BF16 | -52,6% |
| Tensores cuantizados MXFP4 + escalas E8M0 | 3,42 GiB |
| Tensores protegidos en BF16 | 5,11 GiB |

## Requisitos de hardware

- VRAM estimada: 8,53 GiB solo de pesos; con caché KV y overhead de vLLM se recomienda un mínimo de 12 GB para servicio dedicado y 16 GB para margen cómodo.
- GPUs Blackwell (SM100+): ejecuta kernels nativos W4A4 FP4 con FlashInfer; incluye RTX 5090 y RTX PRO 6000.
- GPUs Ampere, Ada y Hopper (SM80+): ejecuta kernels Marlin W4A16; incluye RTX 3090, RTX 4090, A100, L40S y H100.
- AMD: soporte ROCm en AMD Instinct.
- GPU de consumo: sí, cabe en RTX 4070 Ti, 4080, 5070 Ti y 5080; también en RTX 3090 y 4090.
- Despliegue: vLLM es la vía soportada según la model card (`vllm serve` con `--trust-remote-code`); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Peso en disco | SQNR / fidelidad | Licencia | Ecosistema GPU |
|---|---|---|---|---|---|---|
| Lumine2-MXFP4 (este) | 9.653.104.368 | no disponible | 8,53 GiB | 18,936 dB | Apache 2.0 | Blackwell W4A4, Ampere/Ada/Hopper Marlin, ROCm |
| Lumine2-NVFP4 | 9.653.104.368 | no disponible | 8,73 GiB | 20,469 dB | Apache 2.0 | Blackwell (grupo de 16) |
| Lumine2 (BF16) | 9.653.104.368 | no disponible | 17,98 GiB | Referencia | Apache 2.0 | 24-32 GB |

No se dispone de información sobre otros modelos comparables de la misma categoría (agentes visuales con control de teclado y ratón).

## Limitaciones y advertencias

- Idiomas: solo inglés y chino declarados; el rendimiento en castellano no está garantizado ni documentado.
- Riesgo de alucinación: no cuantificado en la información disponible; en tareas de control de interfaz, una acción alucinada puede tener efectos reales sobre el sistema operativo.
- Sesgos: no documentados en la model card.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y esta derivada no incluyen garantías; conviene revisar las condiciones del modelo original.
- Longitud de contexto no especificada: limita la planificación de conversaciones o sesiones de agente prolongadas.
- Ejecución de código remoto: el despliegue en vLLM requiere `--trust-remote-code`, lo que implica ejecutar código del repositorio; auditar antes en entornos de producción.
- Fidelidad de cuantización: el SQNR de 18,936 dB es inferior al de la variante NVFP4 (20,469 dB); si la precisión es crítica y se dispone de Blackwell, NVFP4 es preferible.
- Madurez: 43 descargas y 0 likes en el momento de la consulta, con fecha de creación muy reciente; no hay evidencia de validación independiente.
- Uso en producción: al ser una cuantización de un modelo orientado a agentes, requiere sandboxing estricto de las acciones de teclado y ratón.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Lumine2-MXFP4
- Modelo base: https://huggingface.co/LumineResearch/Lumine2
- Variante NVFP4: https://huggingface.co/IteraCompute/Lumine2-NVFP4
- Toolkit de cuantización: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Colección de modelos FP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
