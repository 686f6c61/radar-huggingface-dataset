# kindlingai/muse-glimmer-1.5-30b-exlr8

## Resumen

Muse Glimmer 1.5 30B (EXLR8) es una cuantizacion multi-ancho del backbone de texto del modelo `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario `kindlingai` bajo la libreria Tessera. El modelo base cuenta con un backbone de texto en BF16 de 52 capas de decodificador, y esta version aplica una cuantizacion EXLR8 con codebook `pmul1x-f16` que reduce el peso de los pesos manteniendo las capas de normalizacion en BF16 exacto.

La relevancia de esta publicacion radica en su enfoque de cuantizacion multi-ancho: ofrece cuatro niveles de compresion (k4, k3, k2p5 y k2) que van de 4,0 a 2,0 bits por peso, permitiendo descargar solo el nivel necesario junto con un shard de vocabulario compartido de 5,01 GiB. Esto facilita el despliegue en entornos con restricciones de memoria sin necesidad de reentrenar ni convertir manualmente el modelo.

El repositorio ocupa 41,6 GB en total e incluye checksums por matriz (`xxhash64`) y un archivo `SHA256SUMS` para verificar la integridad de los pesos. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (52 capas de decodificador, backbone de texto) |
| Parametros totales | 30B (segun el nombre del modelo base; no se detalla desglose) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXLR8 multi-ancho: 4,0 bpw (k4), 3,0 bpw (k3), 2,5 bpw (k2p5), 2,0 bpw (k2) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (shards por capa y shard de vocabulario compartido) |

## Arquitectura y entrenamiento

El modelo base `Muse-Glimmer-1.5-30B` emplea una arquitectura de transformer decoder con 52 capas. Esta version EXLR8 no modifica la arquitectura, sino que cuantiza el backbone de texto mediante un esquema de trellis quantization con codebook `pmul1x-f16` y parametros de refinamiento `--refine 64,32,96` con `damping=0.025`. Las capas de normalizacion (`input_layernorm`, `post_attention_layernorm`, `pre_feedforward_layernorm`, `post_feedforward_layernorm`) se mantienen en BF16 exacto para preservar la estabilidad numerica.

El shard de vocabulario compartido (`dense/exlr8-vocab.safetensors`, 5,01 GiB) contiene `embed_tokens`, `norm` y `lm_head` en BF16, almacenados una sola vez y reutilizados por todos los niveles de ancho. Cada nivel descarga el shard de vocabulario mas 52 shards de capa. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: capacidades esperables del modelo base, aunque no se detallan explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (los idiomas no estan listados).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Despliegue en GPUs con VRAM limitada: el nivel k2 (10,88 GiB de descarga total) permite ejecutar un modelo de 30B en GPUs consumer de gama alta como la RTX 4090 (24 GB) o en GPUs de datacenter con 16 GB, algo inviable con el modelo base en BF16.
- Servidores de inferencia con multiples instancias: el nivel k3 (13,81 GiB) equilibra calidad y memoria, permitiendo cargar varias instancias en una A100 de 80 GB para servir peticiones concurrentes.
- Evaluacion comparativa de cuantizacion: los cuatro niveles (k4 a k2) permiten medir la degradacion de calidad frente al modelo base BF16 en tareas concretas del usuario antes de fijar un nivel en produccion.
- Pipelines de generacion de texto en produccion: el modelo se integra mediante la libreria Tessera y el formato safetensors, adecuado para entornos que ya usan ese ecosistema.
- Prototipado rapido en estaciones de trabajo: el nivel k2p5 (12,35 GiB) cabe en una GPU de 16 GB y permite iterar sobre prompts y aplicaciones conversacionales sin infraestructura de datacenter.
- Verificacion de integridad en entornos regulados: los checksums `xxhash64` por matriz y el `SHA256SUMS` del repositorio permiten auditar que los pesos descargados no han sido alterados, util en despliegues con requisitos de trazabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tier, solo pesos, sin overhead de KV cache):
  - k4 (4,0 bpw): 16,74 GiB de descarga total.
  - k3 (3,0 bpw): 13,81 GiB de descarga total.
  - k2p5 (2,5 bpw): 12,35 GiB de descarga total.
  - k2 (2,0 bpw): 10,88 GiB de descarga total.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano de pesos, k2 y k2p5 caben en GPUs de 16 GB (A4000, T4 con cuantizacion adicional no aplicable aqui) y en RTX 4090 (24 GB); k3 y k4 requieren 24 GB o mas (RTX 4090, A6000, A100).
- Cabe en consumer GPU: si, en RTX 4090 (24 GB) para todos los niveles; en GPUs de 16 GB solo los niveles k2 y k2p5, dejando poco margen para KV cache.
- Opciones de despliegue: libreria Tessera (unica indicada en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B (EXLR8, este) | 30B | No disponible | EXLR8 2,0-4,0 bpw | Apache 2.0 | Hugging Face (kindlingai) |
| Muse-Glimmer-1.5-30B (base) | 30B | No disponible | BF16 | Apache 2.0 | Hugging Face (meta-models) |
| Alternativas de 30B comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento ni de especificaciones de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion EXLR8 introduce perdida de precision frente al modelo base en BF16; el nivel k2 (2,0 bpw) es el mas agresivo y previsiblemente el que mayor degradacion presenta, aunque no se publican metricas que lo cuantifiquen.
- No se dispone de informacion sobre sesgos del modelo base ni sobre su comportamiento en dominios sensibles.
- Riesgo de alucinacion: no evaluado en la informacion disponible; es un riesgo inherente a los modelos de generacion de texto de 30B.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento en castellano ni en otros idiomas.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto largo.
- La licencia Apache 2.0 permite uso comercial, pero se indica que existe un `USAGE_POLICY.md` heredado del modelo base que debe revisarse antes de desplegar en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de su funcionamiento en produccion.
- La unica libreria de despliegue indicada es Tessera; no se confirma compatibilidad con ecosistemas estandar como vLLM, llama.cpp u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/kindlingai/muse-glimmer-1.5-30b-exlr8
- Repositorio Tessera: https://github.com/kindlingai/tessera
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
