# moconnor/Inkling-2-Mini-QB2-ttq

## Resumen

Inkling-2-Mini-QB2-ttq es un paquete de pesos pre-empaquetados del modelo base `thinkingmachines/Inkling-2-Mini`, preparado por el usuario `moconnor` para su ejecución en hardware Tenstorrent QuietBox 2 (2× p300c, equivalente a 4 ASICs Blackhole en tensor paralelo TP=4). El repositorio no contiene un modelo nuevo, sino una conversión del modelo original a un único fichero `.ttq` (formato propietario de Tenstorrent) de 21,7 GiB, con cuantización mixta BFP4/BFP8 optimizada para el backend `moconnor/inkling2-mini-qb2-regen`.

El modelo subyacente es un transformer MoE con backbone "looped" de 24 capas: 6 capas de entrada no repetidas (L0..5), un núcleo repetido L6..19 y 4 capas de salida (L20..23), con un total de 48 visitas de capas MoE. Incluye además un encoder de visión ViT de 23 capas, tokenizador Tiktoken/BPE con vocabulario de 200.058 tokens y dos drafters especulativos co-residentes (MTP/DSpark de 3 capas y DFlash2 de 5 capas). Su relevancia radica en ser un ejemplo de despliegue de un LLM multimodal MoE en aceleradores Tenstorrent mediante cuantización de precisión mixta y decodificación especulativa integrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con backbone looped (24 capas, 48 visitas MoE) + ViT 23 capas para visión |
| Parametros totales | no disponible (el bundle empaquetado ocupa 21,7 GiB en BFP4/BFP8) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (software-RNE) en núcleo looped L6..19; BFP8 en capas de entrada/salida, atención, LM-head, KV cache y drafters |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ttq` (single-file bundle propietario de Tenstorrent); safetensors no disponible en este repo |

## Arquitectura y entrenamiento

El modelo base `thinkingmachines/Inkling-2-Mini` emplea una arquitectura MoE con un diseño "looped": las capas L0..5 se ejecutan una sola vez, el núcleo L6..19 se recorre repetidamente hasta completar 48 visitas MoE totales, y las capas L20..23 actúan como salida. En esta conversión, el núcleo looped (38/48 = 79,2 % de las visitas MoE) se cuantiza a BFP4 con redondeo RNE por software, mientras que las capas no repetidas y las proyecciones densas se mantienen en BFP8. El KV cache se almacena en BFP8 con RNE hardware, descrito como lossless en la model card.

El paquete incorpora dos drafters especulativos co-residentes en TP=4: MTP/DSpark (3 capas, BFP8, activo por defecto) y DFlash2 (5 capas, BFP8, opcional mediante `--dflash2`). También incluye el encoder de visión ViT de 23 capas y el tokenizador Tiktoken/BPE (vocabulario de 200.058 tokens) dentro del mismo bundle. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto con razonamiento y backbone MoE de 24 capas (48 visitas).
- Capacidades multimodales: encoder de visión ViT de 23 capas integrado en el bundle.
- Decodificación especulativa nativa con dos drafters (MTP/DSpark y DFlash2).
- Tokenizador Tiktoken/BPE con vocabulario de 200.058 tokens.
- Soporte de tool calling verificable mediante `tt-model check --tools` (según la model card).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Tenstorrent QuietBox 2: el bundle está diseñado específicamente para servir el modelo en 4 ASICs Blackhole con TP=4 mediante `tt-model serve`, siendo el caso de uso principal para el que se publica este repositorio.
- Despliegue con decodificación especulativa: los drafters MTP/DSpark y DFlash2 co-residentes permiten acelerar la generación en el backend `inkling2-mini-qb2-regen` sin infraestructura adicional.
- Aplicaciones multimodales en edge/on-premise: el encoder ViT integrado permite tareas de descripción de imágenes o VQA ejecutadas íntegramente en el acelerador Tenstorrent sin GPU auxiliar.
- Flujos con tool calling: el soporte de function calling (verificable con `tt-model check --tools`) permite integrar el modelo en agentes que invocan APIs externas, aunque la información sobre latencia y throughput no está disponible.
- Evaluación de cuantización BFP4/BFP8: útil para investigadores que quieran medir el impacto de la cuantización software-RNE BFP4 en el núcleo MoE frente a BFP8 en capas de entrada/salida.
- Prototipado de pipelines de inferencia en hardware Tenstorrent: el bundle single-file simplifica el despliegue reproducible (con `SHA256SUMS` incluido) frente a la gestión de pesos safetensors por separado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent QuietBox 2 (2× p300c = 4 ASICs Blackhole, TP=4). No está pensado para GPU convencional.
- VRAM equivalente: el bundle ocupa 21,7 GiB en disco; el requisito de memoria del dispositivo es el de los 4 Blackhole en TP=4 (capacidad exacta no disponible en la información proporcionada).
- GPU recomendadas: no aplica; el formato `.ttq` es específico de Tenstorrent y no se puede cargar en CUDA/ROCm directamente.
- Despliegue: mediante `tt-model-manager` (`tt-model pull`, `tt-model serve --port 20000`, `tt-model check --tools`, `tt-model stop`) y el backend `moconnor/inkling2-mini-qb2-regen`. vLLM, llama.cpp, Ollama y TGI no son compatibles con este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Inkling-2-Mini-QB2-ttq (este repo) | no disponible | no disponible | `.ttq` | Apache 2.0 | QuietBox 2 (4× Blackhole) |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas de otros proveedores | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con modelos equivalentes; la única referencia directa es el modelo base `thinkingmachines/Inkling-2-Mini`, del que este repositorio es una conversión de pesos.

## Limitaciones y advertencias

- El formato `.ttq` es propietario de Tenstorrent: no se puede usar en GPU NVIDIA/AMD ni con vLLM, llama.cpp, Ollama o TGI.
- La cuantización BFP4 en el núcleo looped (79,2 % de las visitas MoE) puede introducir degradación de calidad frente al modelo base en BFP8/FP16; no se han publicado benchmarks que lo cuantifiquen.
- La model card no documenta idiomas soportados, sesgos conocidos, riesgo de alucinación ni limitaciones de contexto.
- El repositorio tiene 0 descargas y 0 likes; es una conversión reciente sin validación comunitaria.
- La licencia Apache 2.0 permite uso comercial, pero el backend `moconnor/inkling2-mini-qb2-regen` y las herramientas `tt-model-manager` pueden tener sus propias condiciones que conviene revisar.
- Requiere hardware Tenstorrent QuietBox 2 específico; no es desplegable en infraestructura convencional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moconnor/Inkling-2-Mini-QB2-ttq
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Backend de servicio: https://huggingface.co/moconnor/inkling2-mini-qb2-regen
