# ahpah/Qwen4-35B-A3B-Uncensored-Smart-12GB-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Smart-12GB-GGUF es una colección de cuantizaciones GGUF de precisión mixta del modelo base OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez deriva del Qwen/Qwen4-35B-A3B. Lo publica el usuario ahpah y su objetivo es claro: permitir que un modelo MoE de gran tamaño (55.518.065.792 parámetros totales segun safetensors, con aproximadamente 2,83B activos por token) se ejecute íntegramente en una GPU de 12 GB de VRAM, incluyendo una caché KV q8_0 de 16K a 32K, manteniendo una degradación de calidad muy inferior a la de una cuantización IQ2_XXS estándar.

La innovación principal no está en el modelo sino en la metodología de cuantización: un reparto de precisión por tensor resuelto mediante un problema de knapsack sobre 537 curvas de error, junto con una arquitectura de dos ficheros GGUF en la que la tabla de embeddings por capa (per_layer_token_embd, 20,5B parámetros) se mapea desde SSD de forma perezosa con 0 bytes de VRAM. El resultado son variantes Smart-12GB-MaxQ y Smart-12GB-Lite que, segun el autor, reducen el KLD medio frente a BF16 un 47,4% respecto al baseline IQ2_XXS.

El modelo es multimodal (pipeline image-text-to-text), está etiquetado como uncensored y abliterated, y se distribuye bajo licencia Apache 2.0. Requiere una build de llama.cpp igual o superior a b12977 por el soporte upstream de Qwen4 qwen4exp y de embeddings perezosos por capa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4, variante qwen4exp) con HyperConnections (hc_*) y capas SSM/gate; cuantizacion GGUF de precision mixta con reparto por tensor |
| Parametros totales | 55.518.065.792 (segun safetensors) |
| Parametros activos | Aproximadamente 2,83B (nucleo activo citado en la model card) |
| Longitud de contexto | 16K a 32K con cache KV q8_0 en 12 GB; no se especifica el maximo nativo del modelo base |
| Tipos de cuantizacion | GGUF de precision mixta: IQ2_XS, IQ3_XXS, IQ4_NL, Q4_K, Q5_1, Q6_K, Q8_0, BF16 y F32 combinados por tensor segun la variante |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (layout nativo de 2 splits: -00001-of-00002.gguf y -00002-of-00002.gguf); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE de Qwen4 con atención, proyecciones SSM, compuertas y HyperConnections (tensores hc_*), más una tabla de embeddings por capa (per_layer_token_embd) de 20,5B parámetros que actúa como engram. El núcleo computacional activo por token ronda los 2,83B parámetros, lo que explica el ratio de velocidad observado (más de 100 tok/s en una RTX 5070 de 12 GB). No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

La aportación técnica de esta ficha es la cuantización. El autor resuelve un knapsack global sobre 537 curvas de error de tensor para asignar bits donde más importan: mantiene en F32/BF16 las normas, ssm_beta_alpha, ple_conv1d e indexer; en Q8_0 los hc_*, ffn_*_shexp, attn_k, attn_v, ple_key y ple_value; y en Q6_K las proyecciones attn_q, attn_output, ssm_out y output. Los expertos enrutados ffn_down_exps se reparten entre IQ2_XS e IQ3_XXS. Una ablación muestra que mantener hc_* en Q8_0 e invertir los aproximadamente 320 MB ahorrados en ffn_down_exps supera a la alternativa con hc_* en BF16 tanto en perplejidad (9,7266 frente a 9,7723) como en KLD (0,5226 frente a 0,5266). Los embeddings token_embd se mapean desde CPU en Q6_K con 0 bytes de VRAM, y la tabla engram se sirve por mmap perezoso desde SSD.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de 16K a 32K tokens.
- Procesamiento multimodal imagen-texto mediante el proyector mmproj BF16 opcional (0,90 GB).
- Capacidades de código y matemáticas, con comportamiento estable en bucles de razonamiento segun las pruebas del autor.
- Soporte de tool calling y function calling heredado del modelo base Qwen4 (no detallado en la model card de la cuantización).
- Ejecución de agentes y razonamiento multi-paso, con la posibilidad de usar un modelo draft de Multi-Token Prediction (mtp Q8_0) para decodificación especulativa en GPUs de 16 GB o más.
- Modo sin censura (abliterated): la model card reporta cero rechazos en prompts de mecánica de lockpicking, anatomía de payloads SQLi e internals de reverse shells en Linux.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de 12 GB: la variante Smart-12GB-MaxQ permite cargar el modelo completo con -ngl 99 y una caché KV q8_0 de 32K en una RTX 5070 o similar, algo imposible con cuantizaciones estándar del mismo tamaño.
- Asistente de código en el IDE con contexto largo: los 16K a 32K tokens de ventana permiten incluir varios ficheros y el historial de conversación, y el rendimiento de 101 a 105 tok/s hace viable la interacción en tiempo real.
- Análisis de documentos e imágenes: con el proyector mmproj BF16 cargado en GPU (11,78 GB pico) o en CPU mediante --no-mmproj-offload, el modelo puede procesar capturas, diagramas y documentos escaneados junto con texto.
- Investigación en seguridad ofensiva y análisis de vulnerabilidades: la ausencia de rechazos reportada en prompts técnicos de SQLi y reverse shells lo hace útil para entornos de pentesting controlados, siempre con las advertencias legales correspondientes.
- Prototipado de agentes con tool calling en hardware de consumo: la combinación de MoE con pocos parámetros activos y cuantización agresiva permite ejecutar bucles de agente multi-paso sin depender de APIs externas.
- Evaluación de técnicas de cuantización: las recetas incluidas (pins_Smart-12GB-MaxQ.txt, pins_Smart-12GB-Lite.txt, solve_knapsack.py) sirven como referencia reproducible para estudiar el impacto de la precisión mixta por tensor en modelos MoE.
- Generación de texto sin filtros en investigación de alineamiento: útil para estudiar comportamientos de modelos abliterated y comparar con las versiones alineadas del modelo base.

## Benchmarks y rendimiento

Datos medidos por el autor en una NVIDIA GeForce RTX 5070 de 12 GB (12227 MiB, Windows WDDM activo) con llama.cpp build 12977 y wikitext-2-test (c=512, b=512, PLE IQ4_NL salvo indicación).

Calidad frente a BF16 (8 chunks, 4096 tokens):

| Modelo | Tamano GGUF | KLD medio vs BF16 | KLD mediana vs BF16 | Mismo token Top-1 |
|---|---:|---:|---:|---:|
| IQ2_XXS estándar (baseline) | 9,685 GB | 0,975225 ± 0,0258 | 0,636925 | 59,706% |
| Ablación (hc_* en BF16) | 10,841 GB | 0,526592 ± 0,0204 | 0,226785 | 70,343% |
| Smart-12GB-Lite | 10,517 GB | 0,516589 ± 0,0192 | 0,227406 | 70,784% |
| Smart-12GB-MaxQ | 10,839 GB | 0,513435 ± 0,0203 | 0,206829 | 71,863% |

Perplejidad e inferencia en vivo:

| Variante y configuración | PPL 20c | PPL 50c | VRAM pico / 12227 MiB | Velocidad (tok/s) |
|---|---:|---:|---:|---:|
| IQ2_XXS + PLE IQ4_NL (KV 16K q8_0) | 13,0524 ± 0,508 | 11,5357 ± 0,274 | 10729 MiB | 91-110 |
| Smart-12GB-Lite + PLE IQ4_NL (KV 16K q8_0) | 9,7574 ± 0,388 | 8,7955 ± 0,218 | 10909-11356 MiB | 101,0-104,1 |
| Smart-12GB-MaxQ + PLE IQ4_NL (KV 16K q8_0) | 9,7200 ± 0,387 | 8,6833 ± 0,215 | 11368-11423 MiB | 102,1-105,4 |
| Smart-12GB-MaxQ + PLE IQ4_NL (KV 32K q8_0) | no disponible | no disponible | 11649 MiB | 101,1-104,7 |
| Smart-12GB-MaxQ + PLE Q5_1 (KV 16K q8_0) | no disponible | 8,6601 ± 0,215 | 11368 MiB | 100,6 |
| Smart-12GB-MaxQ + mmproj BF16 (GPU / CPU) | no disponible | no disponible | 11782 / 11400 MiB | 91,9 / 99,2 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 10,84 GB de pesos en GPU para Smart-12GB-MaxQ, más caché KV q8_0 (pico medido de 11368 a 11423 MiB con 16K y 11649 MiB con 32K).
- GPU objetivo: NVIDIA RTX 5070 de 12 GB (medida por el autor); cualquier GPU con 12 GB o más debería servir, aunque no se han publicado pruebas en otras.
- Cabe en GPU de consumo de 12 GB; en GPUs de 16 GB o más se puede añadir el draft MTP Q8_0 (2,01 GB) para decodificación especulativa. En 12 GB, el autor desaconseja el MTP por la caída a unos 8,6 tok/s con offload de draft en CPU.
- La tabla engram (11,52 GB en IQ4_NL o 15,36 GB en Q5_1) se sirve por mmap desde SSD con 0 bytes de VRAM; se recomienda SSD rápido y al menos 16 GB de RAM de sistema.
- Motor de inferencia: llama.cpp build igual o superior a b12977, imprescindible por el soporte de qwen4exp y embeddings perezosos. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Throughput medido: 101 a 105 tok/s en generación con Smart-12GB-MaxQ y caché de 16K; 91,9 tok/s con el proyector visual en GPU.
- El proyector mmproj BF16 (0,90 GB) puede cargarse en GPU (11,78 GB pico) o dejarse en CPU con --no-mmproj-offload (11,40 GB pico).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (PPL 50c) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Smart-12GB-MaxQ (esta ficha) | 55,5B totales / ~2,83B activos | 16K-32K en 12 GB | 8,6833 | Apache 2.0 | GGUF en HF |
| IQ2_XXS estándar del mismo base | 55,5B totales / ~2,83B activos | 16K en 12 GB | 11,5357 | Apache 2.0 | GGUF en HF |
| Smart-12GB-Lite (misma familia) | 55,5B totales / ~2,83B activos | 16K en 12 GB | 8,7955 | Apache 2.0 | GGUF en HF |

No se dispone en la información proporcionada de comparativas con modelos de otros autores (por ejemplo, otros MoE de tamaño similar cuantizados para 12 GB), por lo que la comparación se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: incluso la mejor variante conserva solo el 71,863% de coincidencia en el token Top-1 frente a BF16, con un KLD medio de 0,5134.
- El modelo es uncensored y abliterated: puede generar contenido dañino, ilegal o inseguro sin rechazo, lo que exige filtros externos y supervisión en cualquier despliegue orientado al público.
- La model card no documenta sesgos, composición del dataset de entrenamiento ni evaluación multilingüe; los idiomas soportados figuran como no disponibles.
- Riesgo de alucinación no cuantificado en la información disponible; al tratarse de una cuantización agresiva de un MoE, la degradación puede ser mayor en tareas de razonamiento largo que en perplejidad de texto.
- Requiere una build específica de llama.cpp (b12977 o superior); versiones anteriores no cargarán correctamente el layout de dos ficheros ni los embeddings perezosos.
- El rendimiento medido corresponde a una única GPU (RTX 5070, Windows WDDM); en Linux o en otras arquitecturas los picos de VRAM y la velocidad pueden variar.
- El uso comercial está permitido por la licencia Apache 2.0, pero la responsabilidad sobre el contenido generado por un modelo sin censura recae en el desplegador.
- El modelo draft MTP no es viable en GPUs de 12 GB por la caída de rendimiento documentada; no debe asumirse decodificación especulativa en ese hardware.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ahpah/Qwen4-35B-A3B-Uncensored-Smart-12GB-GGUF
- Modelo base cuantizado: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Recetas de reproducibilidad: carpeta recipes/ del repositorio (pins_Smart-12GB-MaxQ.txt, pins_Smart-12GB-Lite.txt, solve_knapsack.py)
