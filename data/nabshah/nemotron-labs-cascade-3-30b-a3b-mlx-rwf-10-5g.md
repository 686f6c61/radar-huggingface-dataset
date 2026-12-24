# nabshah/Nemotron-Labs-Cascade-3-30B-A3B-MLX-RWF-10.5G

## Resumen

`Nemotron-Labs-Cascade-3-30B-A3B-MLX-RWF-10.5G` es una cuantización mixta nativa para Apple Silicon (formato MLX) del modelo `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`, publicada por el usuario nabshah. Se trata de una arquitectura híbrida que combina 23 capas Mamba-2 en espacio de estados con 6 capas de atención GQA y un MoE de 128 expertos, con 31,58B de parámetros totales y 3,5B activos. El objetivo declarado es que el modelo completo quepa de forma residente en la memoria unificada de un Mac de 16 GB, algo que no consiguen las cuantizaciones GGUF estándar de tipo K-quant/I-quant por problemas de alineación de bloques y del trapizoidal `ReLU²`.

La ficha del modelo reporta verificación física en un Apple M1 Pro de 16 GB (límite Metal por defecto de 11,84 GiB): pesos de 10,68 GiB, pico de 11,82 GiB de RAM Metal, 56,26 tok/s de decodificación (`tg128`) y 129,44 tok/s de prefill (`pp512`), sin ajustes `sysctl` ni forks personalizados de `mlx-lm`. Es relevante ahora porque demuestra que un modelo de clase 30B activo-3,5B, orientado a razonamiento, código agéntico y tool calling, puede ejecutarse de forma local en un portátil Apple con 16 GB manteniendo un 95% de retención respecto al BF16 oficial de NVIDIA en LiveCodeBench v6.

Se distribuye bajo licencia `openmdw-1.1`, formato de pesos `safetensors` en MLX con cuantización de 4 bits por defecto en la capa de carga, y está pensado para su uso con la librería `mlx-lm`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: 23 capas Mamba-2 (SSM) + 6 capas de atención GQA + MoE de 128 expertos (tipo `nemotron_h`) |
| Parámetros totales | 31,58 B |
| Parámetros activos | 3,5 B |
| Longitud de contexto | Verificado en producción hasta 32K tokens con KV en FP16 y validado en decodificación hasta 256K tokens con caché KV de 4 bits; la longitud de contexto nominal del modelo base no está disponible en la información proporcionada |
| Tipos de cuantización | Mixta: `g64` affine de 2 y 3 bits en expertos MoE (2,68 bpw efectivos), 4–6 bits/BF16 en espina dorsal (Mamba-2, atención GQA, expertos compartidos, routers, embeddings y `lm_head`) |
| Idiomas soportados | No disponible |
| Licencia | `openmdw-1.1` (openmdw.ai/license/1-1/) |
| Formato de pesos | `safetensors` (MLX), repo de 11,5 GB; carpeta total de 10,70 GiB con tokenizador |

## Arquitectura y entrenamiento

La arquitectura sigue el patrón `nemotron_h` de NVIDIA: una combinación de capas de espacio de estados Mamba-2 con capas de atención GQA y capas MoE de 128 expertos. Las dimensiones internas son `d_model = 2688` y `moe_intermediate = 1856`, ninguno de los cuales es divisible por 256, lo que en la ficha del autor se describe como la causa principal de que las cuantizaciones GGUF K-quant e I-quant estén excluidas en el 93,3% de los parámetros. Además, la activación `ReLU²` del bloque MoE (`W_down · relu(W_up x)²`) amplifica de forma cuadrática los sesgos de cuantización simétrica sin punto cero, lo que hace caer la perplejidad de WikiText-2 de 8,24 a 30,13 en formatos de 2 bits sin puntos de cero.

Esta versión cuantizada se generó directamente a partir de los pesos BF16 oficiales de NVIDIA, aplicando cuantización affine nativa de MLX con bloque `g64` y una asignación de bits sensible a la activación y por capa. Los expertos MoE se cuantizan a 2–3 bits, mientras que la espina dorsal (23 capas Mamba-2, 6 capas de atención GQA, expertos compartidos, routers, embeddings y `lm_head`) se mantiene en 4–6 bits o BF16. La ficha no detalla el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF o DPO, ni innovaciones del entrenamiento original: esa información no está disponible en la información proporcionada.

## Capacidades

- Generación de texto conversacional y razonamiento de múltiples pasos, incluido un modo de razonamiento activable mediante etiquetas think que la ficha del autor menciona en su protocolo de evaluación.
- Programación y código agéntico: HumanEval completo 150/164 (91,46%) y LiveCodeBench v6 24/30 (80,00%) según la ficha del autor.
- Matemáticas de competición y razonamiento simbólico: MATH-500 38/50 (76,00%) y AIME 2024 16/30 (53,33%).
- Tool calling y function calling declarados en las etiquetas del modelo.
- Ejecución de tareas agénticas en terminal con entornos Docker: Terminal-Bench 2.0 y 2.1 con empate exacto 5/20 frente a una cuantización GGUF de 16,96 GiB.
- Recuperación de contexto largo: Passkey retrieval exacto al 100% a 16K y 32K con KV en FP16, y decodificación viva hasta 256K tokens con caché KV de 4 bits.
- Capacidades multilingües: no disponible (la ficha no declara idiomas).
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente local de código en portátil Apple: un desarrollador puede lanzar `mlx-lm` con este modelo en un Mac de 16 GB y emplearlo para autocompletar, explicar y refactorizar código con HumanEval de 91,46% y un throughput de 56 tok/s de decodificación, sin depender de la nube.
- Agente de terminal en local: las etiquetas declaran agentic-coding y tool calling; el modelo resuelve tareas como `fix-git`, `git-leak-recovery`, `polyglot-c-py` o `pypi-server` en entornos Dockerizados, lo que permite montar agentes de reparación de repositorios gestionando la sesión desde un script.
- Tutor de matemáticas y razonamiento largo: con un presupuesto de razonamiento amplio (`max_tokens=65536`) obtiene 76% en MATH-500 y 53,33% en AIME 2024, adecuado para explicaciones paso a paso en un entorno de estudio sin conexión.
- Asistente de análisis de documentos largos: soporta Passkey exacto a 32K y decodificación hasta 256K con KV de 4 bits, por lo que sirve para resumir contratos, informes o transcripciones de varias decenas de miles de tokens en local.
- Herramienta de CI/CD para revisión de parches: integrable vía `mlx-lm` en un runner macOS con Apple Silicon; la combinación de tool calling y agente multi-paso permite abrir issues, aplicar cambios y verificar tests dentro de un pipeline.
- Evaluación de cuantizaciones en investigación: el repo incluye registros JSON por benchmark en `results/`, lo que lo convierte en referencia reproducible para comparar cuantizaciones mixtas (MLX vs GGUF K-quant/I-quant) en tareas de razonamiento y código.
- Despliegue educativo y prototipado offline: con licencia `openmdw-1.1` y pesos de 10,68 GiB, permite demostrar un modelo de 30B activo-3,5B en aula o laboratorio con hardware de consumo.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Resultado | Velocidad | Pico RAM Metal |
|---|---|---:|---:|---:|
| Throughput estándar | `pp512` / `tg128` | pesos 10,68 GiB | 129,44 prefill / 56,26 decode tok/s | 11,82 GiB |
| GSM8K-50 | sin límite de tokens, `max_tokens=8192` | 46/50 (92,0%; 95,8% completos) | 54,32 tok/s mediana | 11,38 GiB |
| Live Passkey 16K | KV FP16 | PASS exacto 100% | 126,2 pp / 53,7 tg | 11,10 GiB |
| Live Passkey 32K | KV FP16 | PASS exacto 100% | 125,7 pp / 52,2 tg | 11,19 GiB |
| HumanEval (n=164) | sin límite | 150/164 (91,46%) | n/d | n/d |
| LiveCodeBench v6 (n=30) | sin límite | 24/30 (80,00%) | n/d | n/d |
| MATH-500 (n=50) | sin límite, L1-L5 estratificado | 38/50 (76,00%) | n/d | n/d |
| MMLU-Pro STEM (n=60) | sin límite | 43/60 (71,67%) | n/d | n/d |
| AIME 2024 (n=30) | sin límite | 16/30 (53,33%) | n/d | n/d |
| WikiText-2 PPL | 60 chunks × 2048 | 9,3976 ± 0,100 | n/d | n/d |
| Terminal-Bench 2.0 + 2.1 | 20 tareas, `--reasoning-budget 1536` | 5/20 (25,0%) | n/d | n/d |

Comparativas proporcionadas por la ficha del autor: el modelo supera a `Q8_0` (31,28 GiB) en HumanEval por 3,7 puntos, a `ShimQuant` (10,45 GiB, fork) por 9,8 puntos, empata con `IQ4_XS` (16,96 GiB) en Terminal-Bench 5/20, y mejora la perplejidad de WikiText-2 respecto a `IQ4_XS` (9,4557) y WarpBit-T2.5 (12,0153). No se han publicado datos del modelo base BF16 de NVIDIA más allá de la referencia a un 84,2% en LiveCodeBench v6 mencionada en la ficha.

## Requisitos de hardware

- VRAM/unified memory mínima verificada: 16 GB de memoria unificada en Apple Silicon; pico medido de 11,82 GiB de RAM Metal con los pesos de 10,68 GiB y el límite por defecto de Metal (11,84 GiB).
- GPU recomendadas: Apple M1 Pro de 16 GB es la plataforma de verificación; cualquier Mac con Apple Silicon y 16 GB o más debería ser compatible al estar el formato adaptado a Metal. En GPU NVIDIA/AMD no aplica directamente, al estar empaquetado en formato MLX (no GGUF); para esos casos habría que recurrir a la versión original en BF16 o a cuantizaciones GGUF independientes.
- Cabe en GPU de consumo: sí, en Apple Silicon de 16 GB unificados. En tarjetas gráficas discretas, la versión MLX no es ejecutable; se necesitaría al menos ~11–16 GiB de VRAM con otras cuantizaciones (no disponibles en este repo).
- Opciones de despliegue: `mlx-lm` (estándar, sin forks; probado con la versión 0.32.2). No compatible directamente con vLLM, llama.cpp, Ollama o TGI al estar en formato MLX.
- Latencia y throughput medidos: 56,26 tok/s de decodificación (`tg128`) y 129,44 tok/s de prefill (`pp512`) en M1 Pro de 16 GB; 52–54 tok/s a 16K–32K y carga en frío de 4,14 s. A 256K con KV de 4 bits la ficha reporta 14,26 tok/s y 11,38 GiB de pico.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Rendimiento relevante | Disponibilidad |
|---|---|---:|---|---|---|---|
| Este modelo (MLX-RWF-10.5G) | 31,58B totales / 3,5B activos | Verificado 32K FP16 y 256K KV-4bit | MLX safetensors (10,68 GiB) | `openmdw-1.1` | HumanEval 91,46%; PPL 9,40 | HF, repo nabshah |
| `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` (BF16) | 31,58B / 3,5B | No disponible | Safetensors BF16 | `openmdw-1.1` | LiveCodeBench v6 84,2% (según ficha) | HF, repo oficial NVIDIA |
| Cuantización GGUF IQ4_XS (~16,96 GiB) | 31,58B / 3,5B | No disponible | GGUF | `openmdw-1.1` (derivada) | HumanEval 87,8%; PPL 9,46; Terminal-Bench 5/20 | GGUF comunitario |
| ShimQuant 10,45 GiB (fork) | 31,58B / 3,5B | No disponible | MLX fork | `openmdw-1.1` (derivada) | HumanEval 81,7% | HF (fork) |

No se dispone de comparativas frente a modelos de otras familias (Llama, Qwen, Mistral) en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2–3 bits de los expertos MoE introduce una pérdida medible frente al BF16 oficial: en LiveCodeBench v6 pasa de 84,2% a 80,0%, y los benchmarks con límite corto de razonamiento se degradan sensiblemente respecto a los de presupuesto amplio.
- La perplejidad de WikiText-2 (9,40) es sustancialmente peor que la del BF16 oficial (PPL citada de 8,24 en la ficha del autor como referencia del modelo base).
- Riesgo de alucinación y de truncamiento: la evaluación del autor reporta varias respuestas truncadas en los protocolos con límite (`max_tokens` acotado); se recomienda ampliar el presupuesto de razonamiento en producción.
- Idioma: no se declaran idiomas soportados; la ficha está en inglés y no hay evidencia de calidad en castellano u otros idiomas.
- Licencia: `openmdw-1.1`; es necesario revisar los términos completos en https://openmdw.ai/license/1-1/ antes de uso comercial, ya que la ficha no detalla restricciones específicas de atribución o redistribución.
- Portabilidad: solo Apple Silicon (MLX). No se ejecuta en GPU NVIDIA/AMD sin reconvertir, y depende de la librería `mlx-lm` y de su soporte de código personalizado (`custom_code`) para la arquitectura `nemotron_h`.
- Contexto: aunque se ha probado decodificación a 256K con KV de 4 bits, la ficha del modelo base no declara la ventana nominal; no asumir 256K como contexto entrenado.
- Fiabilidad de los números: proceden de evaluaciones del autor del repo cuantizado, con muestras pequeñas en varios benchmarks (n=30, n=50, n=60), no auditadas externamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nabshah/Nemotron-Labs-Cascade-3-30B-A3B-MLX-RWF-10.5G
- Modelo base BF16: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Registros de resultados citados: carpeta `./results/` dentro del repositorio de Hugging Face
- Librería MLX LM: https://github.com/ml-explore/mlx-lm
