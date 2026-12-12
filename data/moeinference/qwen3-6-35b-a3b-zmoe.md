# moeinference/Qwen3.6-35B-A3B-zmoe

## Resumen

Qwen3.6-35B-A3B-zmoe es un checkpoint cuantizado del modelo Qwen/Qwen3.6-35B-A3B, publicado por moeinference para su runtime ZeroMoE. Se trata de una arquitectura híbrida de 40 capas que combina GatedDeltaNet con atención GQA y un esquema Mixture-of-Experts con 256 expertos por capa y enrutamiento top-8 más un experto compartido. El resultado es un modelo de 35B parámetros totales con un número reducido de parámetros activos por token, pensado para inferencia eficiente en hardware de gama media.

La particularidad de esta ficha es el formato de pesos `.zmoe`, un slab de bit-planes `2+2` que separa los expertos enrutados en dos ficheros alineados a bloques de 4 KB: `experts_hi.bin` a 2,50 bits por peso y `experts_lo.bin` a 2,00 bits por peso, ordenados offline por frecuencia de enrutamiento Zipf. Esto permite ofrecer cuatro perfiles de ejecución (L, N, M y S) con distintos compromisos de VRAM y perplejidad, todos cubiertos por una única descarga de 20,2 GB. El repositorio incluye además los pesos NativeMTP y un drafter de decodificación especulativa DFlash empaquetado en el mismo directorio.

Su relevancia actual reside en que demuestra que un MoE de 35B puede ejecutarse en una GPU de 24 GB con perplejidad cercana a 4 bits exactos (7,5138 frente a 7,5119 en WikiText-2) liberando unos 7 GiB de VRAM mediante streaming de planos fríos desde RAM del host. La licencia Apache-2.0 del modelo base facilita su uso comercial, aunque el runtime y el formato de pesos son específicos de ZeroMoE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 40 capas GatedDeltaNet + GQA, MoE con 256 expertos por capa, top-8 routing y experto compartido |
| Parametros totales | 35B (según nombre del modelo base) |
| Parametros activos | no disponible (top-8 de 256 expertos + compartido, sin cifra exacta publicada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `.zmoe` bit-plane slab `2+2`: Hi a 2,50 bits/peso, Lo a 2,00 bits/peso; perfiles L (4-bit exacto), N (nested 2+2 exacto 4-bit), M (mixto 4/2-bit), S (2,50 bits/peso) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.zmoe` (`experts_hi.bin`, `experts_lo.bin`), `dflash.safetensors` (drafter DFlash), pesos NativeMTP |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B emplea una arquitectura híbrida de 40 capas que alterna GatedDeltaNet (atención lineal con estado recurrente) y atención GQA clásica, con una capa MoE de 256 expertos por capa, enrutamiento top-8 y un experto compartido siempre activo. Esta combinación busca reducir el coste de atención en contextos largos manteniendo la capacidad expresiva de un MoE grande. El checkpoint de moeinference no reentrena el modelo: parte de la cuantización de `mlx-community/Qwen3.6-35B-A3B-4bit` y reorganiza los pesos en el formato `.zmoe` mediante un proceso de calibración offline.

La innovación técnica principal es la separación de cada experto enrutado en dos planos de precisión ordenados por frecuencia de enrutamiento Zipf: los expertos más consultados residen en HBM como `Hi-2.5b` y, opcionalmente, como 4-bit completo, mientras que los planos `Lo-2.0b` de expertos fríos se transmiten desde RAM del host fijada (pinned UVA) durante la verificación especulativa. El repositorio incorpora además un drafter de difusión por bloques DFlash y pesos NativeMTP para decodificación especulativa, con verificación que preserva la equivalencia exacta de tokens greedy (128/128 en los perfiles M y N). El runtime se apoya en trabajos previos como Any-Precision LLM (ICML 2024), D2MoE (MobiCom 2025), MC-MoE (ICLR 2025), Marconi (MLSys 2025), Twig, EcoSpec, SpecFit y BitNest (arXiv:2610.02800).

## Capacidades

- Generación de texto conversacional y text-generation, según el pipeline declarado.
- Razonamiento multi-paso y soporte de agentes, heredado del modelo base Qwen3.6 (no verificado en la información disponible).
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el campo de idiomas del repositorio aparece vacío.
- Decodificación especulativa integrada mediante el drafter DFlash y los pesos NativeMTP, con verificación exacta de tokens greedy.
- Ejecución con cuatro perfiles de memoria (L, N, M, S) que permiten ajustar el equilibrio entre VRAM y calidad.
- Servido compatible con OpenAI `/v1` a través de `zmoe run --serve`.
- Monitorización de tasas de acierto de tiers en tiempo real con `zmoe top`.

## Casos de uso

- Despliegue de un MoE de 35B en una GPU de 24 GB: con el perfil N, el modelo ocupa 13,06 GiB (25% hot) o 16,64 GiB (50% hot) y mantiene una perplejidad de 7,5138 en WikiText-2, solo 0,0019 por encima del 4-bit completo. Es adecuado para equipos que quieren servir un modelo grande sin adquirir A100/H100.
- Servicio de chat con API compatible OpenAI: `zmoe run qwen3.6-35b --serve --port 8000` expone un endpoint `/v1` que se integra con clientes existentes y permite monitorizar el rendimiento de los tiers con `zmoe top`.
- Generación de código en producción: el benchmark de throughput se realizó sobre HumanEval, con 131,41 tok/s en perfil M y 77,66 tok/s en perfil N sobre una L4 de 24 GB, cifras suficientes para tareas interactivas de autocompletado y generación de funciones.
- Inferencia en estaciones de trabajo con offload a RAM: el modo RAM-Offload (15,22 GiB de VRAM, 13,5 GiB de presupuesto de pesos) alcanza 107,76 tok/s, 2,48 veces más rápido que `llama.cpp -ncmoe 16` y 15,7 veces más rápido que el `UVAOffloader` de vLLM, lo que lo hace viable en máquinas con GPU modesta y mucha RAM.
- Evaluación comparativa de cuantizaciones: los cuatro perfiles permiten medir el impacto de la precisión en la perplejidad (de 7,5119 en L a 8,9765 en S) sobre el mismo checkpoint, útil para investigación en compresión de modelos.
- Prototipado de decodificación especulativa: el repositorio incluye el drafter DFlash y los pesos NativeMTP, lo que facilita experimentar con verificación especulativa y modos `ExpertTree` sin montar el pipeline desde cero.
- Investigación en arquitecturas híbridas GatedDeltaNet + GQA: al estar el modelo base disponible en Apache-2.0, sirve para estudiar el comportamiento de atención lineal combinada con MoE en tareas de texto.

## Benchmarks y rendimiento

| Perfil | Precisión y colocación en GPU de 24 GB | VRAM asignada | WikiText-2 PPL (seq_len=1024) |
|---|---|---:|---:|
| L | 100% 4-bit (Hi + Lo en HBM) | ~21,2 GiB | 7,5119 |
| N | Nested 2+2 exacto 4-bit (100% Hi-2.5b + top Zipf 4-bit en HBM; Lo frío en UVA fijada) | 13,06 GiB (25% hot) / 16,64 GiB (50% hot) | 7,5138 (+0,0019 vs L) |
| M | Mixto 4/2-bit en HBM (top 25% Zipf 4-bit + 75% Hi-2.5b, 0 tráfico PCIe) | 14,06 GiB | 8,5753 |
| S | Compacto 2,50 b/w (100% Hi-2.5b) | ~13,1 GiB | 8,9765 |

Throughput en NVIDIA L4 24 GB sobre HumanEval, decodificación greedy (temperature=0):

| Configuración | VRAM | Tokens/s | Notas |
|---|---:|---:|---|
| Perfil N | 16,64 GiB | 77,66 | Paridad greedy 128/128 vs 4-bit 1-tok; 70,06 tok/s en llama.cpp Full-GPU a 19,60 GiB |
| Perfil M | 14,06 GiB | 131,41 | 138,00 tok/s en Zeta-Edit; paridad greedy 128/128 |
| RAM-Offload | 15,22 GiB | 107,76 | 2,48x más rápido que llama.cpp -ncmoe 16 (43,53 tok/s) y 15,7x que vLLM UVAOffloader (6,86 tok/s) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval accuracy, GSM8K) en la información disponible; solo se reportan perplejidad y throughput.

## Requisitos de hardware

- VRAM estimada: entre ~13,1 GiB (perfil S) y ~21,2 GiB (perfil L) para los pesos; el perfil N requiere 13,06-16,64 GiB según el porcentaje de expertos calientes.
- GPU recomendadas: NVIDIA L4 24 GB es la plataforma de referencia de los benchmarks; cualquier GPU con 24 GB (RTX 4090, A10G, L4) puede ejecutar los perfiles M, N y S. El perfil L deja poco margen para caché KV larga en 24 GB.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con los perfiles N, M o S; el perfil L es ajustado.
- Opciones de despliegue: runtime ZeroMoE (`pip install zeromoe`, `zmoe run`), servidor compatible OpenAI (`--serve`), y `llama.cpp` como alternativa (Full-GPU a 19,60 GiB con 70,06 tok/s en perfil N). vLLM solo aparece como referencia comparativa de offload, no como opción documentada.
- Latencia y throughput: 77,66 tok/s (N), 131,41 tok/s (M) y 107,76 tok/s (RAM-Offload) en L4 24 GB con decodificación greedy sobre HumanEval.
- RAM del host: el perfil N transmite planos fríos desde RAM fijada, por lo que se recomienda disponer de memoria del sistema suficiente para alojar los planos `Lo-2.0b` no residentes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / VRAM | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-zmoe (este) | 35B totales, MoE top-8/256 | no disponible | `.zmoe` 2+2, 13,1-21,2 GiB | Apache-2.0 | Hugging Face, runtime ZeroMoE |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales, MoE top-8/256 | no disponible | BF16 y cuantizaciones de la comunidad (p. ej. MLX 4-bit) | Apache-2.0 | Hugging Face |
| z-lab/Qwen3.6-35B-A3B-DFlash | 35B (drafter DFlash) | no disponible | safetensors | no disponible | Hugging Face |
| mlx-community/Qwen3.6-35B-A3B-4bit | 35B totales | no disponible | 4-bit MLX | no disponible | Hugging Face |

La comparación con alternativas de otros fabricantes no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El formato `.zmoe` y el runtime ZeroMoE son específicos del proyecto; no es un checkpoint cargable directamente en transformers, vLLM o llama.cpp sin conversión (llama.cpp solo se cita como comparativa de rendimiento).
- El perfil L ocupa ~21,2 GiB en una GPU de 24 GB, lo que deja casi sin espacio para caché KV en contextos largos; para producción con contexto extendido conviene usar N, M o S.
- Los perfiles M y S degradan la perplejidad de forma apreciable: 8,5753 y 8,9765 frente a 7,5119 del 4-bit completo.
- Con `M>=6` en proyecciones densas BF16 Tensor-Core, los desempates de logits por debajo de 1e-3 pueden diferir respecto a `M=1` FP32 GEMV tras 65-71 tokens, rompiendo la equivalencia exacta de tokens greedy.
- El perfil N depende de streaming desde RAM fijada; el rendimiento puede degradarse si el ancho de banda PCIe o la memoria del host son limitados.
- No se dispone de información sobre sesgos, riesgo de alucinación ni evaluación de seguridad del modelo base en la documentación proporcionada.
- Idiomas soportados no declarados; no se puede garantizar calidad multilingüe sin evaluación propia.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del runtime ZeroMoE y de los trabajos previos citados antes de un despliegue comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moeinference/Qwen3.6-35B-A3B-zmoe
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Drafter DFlash: https://huggingface.co/z-lab/Qwen3.6-35B-A3B-DFlash
- Cuantización MLX de origen: https://huggingface.co/mlx-community/Qwen3.6-35B-A3B-4bit
- Repositorio ZeroMoE: https://github.com/moeinference/zeromoe
- Logs de benchmarks: https://github.com/moeinference/zeromoe/tree/main/benchmarks/v100
- Paper BitNest: https://arxiv.org/abs/2610.02800
- Paper de referencia del runtime: https://arxiv.org/abs/2312.17238
