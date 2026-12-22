# 0xBakeer/TandemLLM-Nemotron-Labs-Cascade-3-30B-A3B-EXL3-6.0

## Resumen

TandemLLM-Nemotron-Labs-Cascade-3-30B-A3B-EXL3-6.0 es una cuantización EXL3-SC autocalibrada del modelo base NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, publicada por el usuario 0xBakeer para su uso con TandemEngine v0.25.0 o superior sobre hardware NVIDIA DGX Spark (GB10, 128 GB de memoria unificada). El modelo mantiene la arquitectura híbrida del original: 52 capas compuestas por 23 capas Mamba-2, 6 capas de atención global NoPE GQA y 23 capas MoE con activación ReLU² no gateada, con 128 expertos enrutados más un experto denso compartido.

La cuantización emplea pesos trellis EXL3 de solo enteros con un codebook `mul1` y 6,06 bits efectivos por peso (5.899 bloques en K6, 31 en K7 y 75 en K8), junto con una cabeza de salida `lm_head` de 8 bits. Los 238 tensores no cuantizados (embeddings, gates y biases del router MoE en FP32, convoluciones y normas Mamba-2, pesos RMSNorm de atención) se conservan exactos dentro del repositorio, por lo que no se necesita descargar por separado el checkpoint base. El pack ocupa 25,313 GB en disco repartidos en 7 shards de safetensors y está pensado para contextos de hasta 1.048.576 tokens (1M) con 8 carriles concurrentes.

La relevancia de esta ficha radica en que se trata de una cuantización de alta fidelidad orientada a despliegue en un único DGX Spark: reduce la divergencia KL frente a BF16 en 2,7 veces respecto al pack de 4,04 bits, con un 96,96 % de Top-1 medio en dominios reales y un rendimiento medido de 68,4 tok/s en un solo carril y 247,0 tok/s con 8 carriles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: 52 capas (23 Mamba-2, 6 atención global NoPE GQA, 23 MoE ReLU² no gateadas) |
| Parámetros totales | 12.654.877.760 (según metadatos del Hub); el nombre del modelo indica 30B-A3B |
| Parámetros activos | No disponible (el nombre del modelo sugiere 3B activos, sin confirmación en la información) |
| Longitud de contexto | 1.048.576 tokens (1M) por defecto, con 8 carriles concurrentes y `kv_pool` activado |
| Tipos de cuantización | EXL3 trellis de solo enteros, codebook `mul1`, 6,06 bits efectivos por peso (K6/K7/K8), cabeza `lm_head` de 8 bits |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW-1.1 (`license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | Safetensors (7 shards, 25,313 GB en disco), librería `tandemengine` |

## Arquitectura y entrenamiento

El modelo base es una arquitectura híbrida denominada `nemotron_h` que combina tres tipos de capas en un backbone de 52 capas: 23 capas Mamba-2 (modelo de espacio de estados), 6 capas de atención global NoPE con GQA y 23 capas MoE con activación ReLU² no gateada, 128 expertos enrutados y 1 experto denso compartido. Esta mezcla busca combinar la eficiencia de Mamba-2 en secuencias largas con la capacidad de recuperación de la atención global, manteniendo un coste de cómputo reducido por token gracias a la activación dispersa del MoE.

No se dispone de información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) en la documentación proporcionada. La innovación destacable de este repositorio es la cuantización EXL3-SC autocalibrada: todos los 6.005 bloques cuantizados usan pesos trellis EXL3 con codebook `mul1`, con una auditoría de cobertura de expertos (`expert_coverage_audit.json`) que confirma cero expertos sin calibrar en las 23 capas MoE. Además, el pack incluye `self_check` en tiempo de carga con 67 de 67 casos bit-exactos (`rows=64`, `first_diff=None`) sobre DGX Spark GB10, y decodificación especulativa mediante `--drafter lookup`.

## Capacidades

- Generación de texto conversacional y de propósito general (`pipeline: text-generation`).
- Razonamiento matemático y de sentido común, con etiquetas think para modos de razonamiento extendido.
- Programación agéntica (`agentic-coding`) y generación de diffs de código.
- Uso de herramientas (`tool-use`) y function calling.
- Razonamiento multi-paso y flujos agénticos.
- Recuperación en contexto largo: needle-in-a-haystack supera 6 de 6 pruebas exactas (8k inicio/medio/final/código y 16k medio/final).
- Capacidades multilingües: no disponible.
- Visión o audio: no disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener el historial completo de un cliente y documentación de producto en la misma ventana sin truncar.
- Generación de código en producción: soporta `agentic-coding` y `tool-use`, por lo que puede integrarse en pipelines de CI/CD para generar diffs, revisar cambios o invocar herramientas de build y test.
- Asistentes de programación con contexto de repositorio: los 1M tokens de contexto permiten cargar ficheros completos o múltiples módulos de un proyecto y razonar sobre ellos sin técnicas de recuperación externas.
- Razonamiento matemático asistido: el modelo muestra un PPL de 3,6146 en el dominio de math reasoning (frente a 3,6096 en BF16), adecuado para resolución de problemas paso a paso con etiquetas think.
- Procesamiento de documentos largos: resúmenes, extracción de información y preguntas sobre contratos, informes o bases de conocimiento de cientos de miles de tokens, con degradación controlada del throughput (25,03 tok/s a 900k tokens en un carril).
- Despliegue en un único DGX Spark: el pack ocupa 30,30 GiB en disco/memoria y deja entre 87 y 90 GiB libres en un GB10 de 128 GB, lo que permite servir 8 carriles concurrentes (247,0 tok/s agregados) en una sola máquina.
- Agentes autónomos con tool calling: la combinación de `tool-use`, razonamiento multi-paso y contexto largo lo hace apto para orquestación de agentes que consultan APIs y mantienen estado a lo largo de muchas iteraciones.

## Benchmarks y rendimiento

Calidad frente a BF16 en cuatro dominios retenidos (DGX Spark GB10, TandemEngine v0.25.0):

| Dominio | BF16 PPL | K6mix-H8 PPL (este pack) | K6mix-H8 KL | K6mix-H8 Top-1 | K6mix-H8 Top-5 | K4mix-H6 KL | K4mix-H6 Top-1 |
|---|---|---|---|---|---|---|---|
| Razonamiento matemático | 3,6096 | 3,6146 | 0,0055 | 98,00 % | 99,95 % | 0,0194 | 96,04 % |
| Prosa WikiText-2 | 9,0280 | 9,0385 | 0,0112 | 95,26 % | 99,95 % | 0,0374 | 91,26 % |
| Diffs de código | 3,6630 | 3,6600 | 0,0184 | 97,61 % | 99,85 % | 0,0378 | 95,75 % |
| Agentic XML (sintético, alta entropía) | 22,4697 | 22,7620 | 0,0893 | 89,84 % | 99,32 % | 0,1335 | 89,26 % |
| Global (4 dominios) | 7,1965 | 7,2229 | 0,0311 | 95,18 % | 99,77 % | 0,0570 | 93,08 % |

Prefill en frío y decodificación en un carril (C1):

| Longitud de contexto | Prefill en frío (s) | Prefill en frío (tok/s) | Decodificación C1 (ms/tok) | Decodificación C1 (tok/s) |
|---|---|---|---|---|
| 2.048 | 0,345 | 5.929,5 | 14,63 | 68,36 |
| 8.192 | 1,182 | 6.930,2 | 14,71 | 67,97 |
| 16.384 | 2,400 | 6.825,3 | 14,91 | 67,09 |
| 32.768 | 5,114 | 6.408,0 | 15,18 | 65,88 |
| 65.536 | 11,702 | 5.600,4 | 16,27 | 61,46 |
| 131.072 | 29,629 | 4.423,8 | 17,91 | 55,83 |
| 262.144 | 81,091 | 3.232,7 | 21,98 | 45,50 |
| 524.288 | 241,821 | 2.168,1 | 29,43 | 33,98 |
| 900.000 | - | - | 39,96 | 25,03 |

Decodificación multi-carril a 8k de contexto:

| Carriles | Verify + commit (tok/s) | Direct-write (tok/s) | Por carril en régimen (tok/s) |
|---|---|---|---|
| C=1 | 67,97 | 67,97 | 67,97 |
| C=2 | 114,92 | - | 57,46 |
| C=4 | 186,64 | - | 46,66 |
| C=8 | 237,65 | 247,01 | 30,88 |

## Requisitos de hardware

- VRAM/memoria estimada: 30,30 GiB en disco/memoria para el pack completo; 25,313 GB en disco en 7 shards de safetensors. Con KV en BF16 a 6.144 B/token sobre las 6 capas globales NoPE.
- GPU recomendadas: NVIDIA DGX Spark con GB10 (sm_121a, 128 GB de memoria unificada LPDDR5x, 121,6 GiB utilizables), dejando entre 87 y 90 GiB libres.
- GPU de consumo: no hay datos de despliegue en RTX 4090 u otras consumer GPU; el pack está diseñado y medido exclusivamente para DGX Spark GB10.
- Opciones de despliegue: TandemEngine v0.25.0 o superior (librería `tandemengine`), con TandemApp v0.20.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 68,4 tok/s en C1 y 247,0 tok/s en C8 a 8k de contexto; prefill en frío entre 5.929,5 y 2.168,1 tok/s según longitud de contexto (2k a 524k); decodificación C1 degrada de 68,36 tok/s a 2k hasta 25,03 tok/s a 900k.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (Top-1 4 dominios) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TandemLLM Nemotron-Labs-Cascade-3-30B-A3B EXL3-6.0 (este pack) | 12.654.877.760 (metadatos Hub) | 1.048.576 | 95,18 % (96,96 % en dominios reales) | OpenMDW-1.1 | Hugging Face, 25 descargas |
| TandemLLM Nemotron-Labs-Cascade-3-30B-A3B EXL3-4.0 | No disponible | 1.048.576 | 93,08 % | OpenMDW-1.1 | Hugging Face, 17,151 GB en disco |
| NVIDIA Nemotron-Labs-Cascade-3-30B-A3B (BF16 base) | No disponible | 1.048.576 | Referencia BF16 | OpenMDW-1.1 | Hugging Face |

El pack de 4,04 bits es la alternativa directa dentro de la misma colección: ocupa 17,151 GB, usa cabeza `lm_head` de 6 bits y alcanza 99,0 tok/s en C1 y 343,5 tok/s en C8, a costa de un KL medio de 0,0570 frente a 0,0311 del pack de 6,06 bits. El modelo base BF16 sirve como referencia de calidad y requiere descargar el checkpoint completo por separado.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de factualidad; el dominio sintético de alta entropía (Agentic XML) muestra la mayor divergencia frente a BF16 (KL 0,0893, Top-1 89,84 %), lo que sugiere mayor degradación en entradas de alta entropía.
- Limitaciones de contexto o idioma: el rendimiento decae con la longitud de contexto (de 68,36 tok/s a 2k hasta 25,03 tok/s a 900k en C1); no hay datos de idiomas soportados.
- Restricciones de licencia: OpenMDW-1.1 (`license: other`); es necesario revisar los términos en https://openmdw.ai/license/1-1/ antes de uso comercial.
- Caveats para producción: el pack está medido y validado exclusivamente sobre DGX Spark GB10 con TandemEngine v0.25.0 y configuración bloqueada (`QWEN38_PREFILL_WINDOW=16384`, `CASCADE3_EXL3_GR=4`, `--drafter lookup`); no hay evidencia de funcionamiento en otras GPU o runtimes. La cuantización EXL3-SC requiere la librería `tandemengine` y código personalizado (`custom_code`).
- El número de parámetros en metadatos del Hub (12.654.877.760) no coincide con el nombre del modelo (30B-A3B); conviene verificar el tamaño real antes de planificar recursos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/0xBakeer/TandemLLM-Nemotron-Labs-Cascade-3-30B-A3B-EXL3-6.0
- Colección EXL3-SC para TandemLLM: https://huggingface.co/collections/0xBakeer/nemotron-labs-cascade-3-30b-a3b-exl3-sc-for-tandemllm-6b2830f1814d3f2c25b68f64
- Pack compacto 4,04 bpw: https://huggingface.co/0xBakeer/TandemLLM-Nemotron-Labs-Cascade-3-30B-A3B-EXL3-4.0
- Modelo base BF16: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Repositorio TandemEngine: https://github.com/TandemLLM/TandemEngine
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
