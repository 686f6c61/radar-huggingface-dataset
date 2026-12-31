# nabshah/Nemotron-Labs-Cascade-3-30B-A3B-MLX-RWF-10.5G

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-MLX-RWF-10.5G es una cuantización mixta en formato MLX del modelo nvidia/Nemotron-Labs-Cascade-3-30B-A3B, publicada por el usuario nabshah. El modelo base es una arquitectura híbrida Mamba-2 + MoE de 128 expertos con 6 capas de atención GQA, con 31,58 mil millones de parámetros totales y 3,5 mil millones activos. Esta versión cuantizada reduce el peso a 10,68 GiB para ejecutarse íntegramente en memoria unificada de Apple Silicon de 16 GB con mlx-lm estándar, sin forks personalizados.

La relevancia de esta ficha radica en que demuestra que un modelo MoE de más de 30B parámetros puede ejecutarse de forma nativa en un Mac de 16 GB, con velocidades medidas de 56,26 tokens/s en generación y 129,44 tokens/s en prefill sobre un M1 Pro. Está orientada a cargas de trabajo de razonamiento, generación de código agéntico y tool calling en hardware de consumo Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 + MoE (128 expertos) + 6 capas de atención GQA (nemotron_h) |
| Parametros totales | 31,58B (según model card del autor) |
| Parametros activos | 3,5B |
| Longitud de contexto | Hasta 256K verificado con 4-bit KV; 384K falla por OOM en 16 GB; 1M requiere 24 GB+ |
| Tipos de cuantizacion | MLX affine groups de 64, 2 o 3 bits en pesos de expertos; mayor precisión en SSM, atención, expertos compartidos, routers, embeddings y output head |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida que combina capas Mamba-2 (state-space model con estados O(1)) con un MoE de 128 expertos y 6 capas de atención GQA. Esta combinación permite mantener una ventana de contexto larga con coste de memoria de KV cache reducido: solo 6 capas requieren KV cache, mientras que las capas Mamba-2 mantienen estados de tamaño constante. El modelo base fue entrenado por NVIDIA; la model card de esta cuantización no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La cuantización aplicada por nabshah usa grupos affine de 64 (las dimensiones de experto 2.688 y 1.856 son divisibles por 64) y asigna 2 o 3 bits a los pesos de expertos según calibración, manteniendo mayor precisión en capas críticas. El resultado son 10,68 GiB de pesos y un pico de 11,82 GiB de RAM Metal, verificado en un M1 Pro de 16 GB con mlx-lm 0.32.2 sin ajustes de sysctl.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso.
- Generación de código con soporte de razonamiento extendido (etiquetas think) y presupuesto de razonamiento configurable.
- Tool calling y function calling, orientado a flujos agénticos.
- Codificación agéntica: resolución de tareas de terminal (Harbor Terminal-Bench 2.1).
- Matemáticas de nivel competición (AIME 2024, MATH-500).
- Contexto largo verificado hasta 256K tokens con KV en 4 bits; recuperación de passkey exacta a 16K y 32K.
- Capacidades multilingües: no disponible en la información proporcionada.
- Sin capacidades de visión ni audio documentadas.

## Casos de uso

- Asistente de código local en Mac de 16 GB: el modelo puede generar código con razonamiento extendido y tool calling usando mlx-lm, integrándose en editores o CLIs sin necesidad de GPU dedicada, gracias a sus 3,5B parámetros activos y 10,68 GiB de pesos.
- Agente de terminal autónomo: con soporte de tool calling y razonamiento multi-paso, puede resolver tareas como reparación de repositorios git o configuración de servidores (verificado en Terminal-Bench 2.1 con 3/8 tareas resueltas).
- Razonamiento matemático con presupuesto de tokens configurable: útil para pipelines de verificación de problemas STEM donde se puede ajustar el presupuesto de razonamiento (8K a 64K tokens) según la dificultad.
- Procesamiento de documentos largos en local: la ventana de hasta 256K tokens con KV en 4 bits permite resumir o consultar documentos extensos en un Mac de 16 GB, con decodificación verificada a 14,26 tokens/s a 256K.
- Generación de código en CI/CD local: HumanEval de 150/164 (91,46%) lo hace viable para tareas de autocompletado y generación de tests en entornos de desarrollo sin conexión.
- Prototipado de agentes de investigación: el MoE con 3,5B activos ofrece latencia baja (56 tokens/s en generación) para iteraciones rápidas de agentes multi-paso en hardware de consumo.
- Evaluación de modelos en Apple Silicon: sirve como referencia para comparar cuantizaciones MLX frente a GGUF (IQ4_XS) en tareas STEM y de código con presupuesto de razonamiento fijo.

## Benchmarks y rendimiento

Resultados medidos en un Apple M1 Pro de 16 GB con mlx-lm 0.32.2:

| Benchmark | Protocolo | Resultado | Velocidad | Pico RAM Metal |
|---|---|---|---|---|
| Throughput estándar | pp512 / tg128 | 10,68 GiB pesos | 129,44 pp / 56,26 tg tok/s | 11,82 GiB |
| GSM8K-50 | test[0:50], temp=1.0, top_p=0.95 | 46/50 (92,0%) | 54,32 tok/s mediana | 11,38 GiB |
| Passkey @ 16K | FP16 KV, needle @ 50% | PASS (100% exacto) | 126,2 pp / 53,7 tg | 11,10 GiB |
| Passkey @ 32K | FP16 KV, needle @ 50% | PASS (100% exacto) | 125,7 pp / 52,2 tg | 11,19 GiB |
| Decode @ 64K | FP16 KV | Sin OOM | 36,56 tok/s | 11,24 GiB |
| Decode @ 128K | 4-bit KV | Sin OOM | 21,90 tok/s | 11,10 GiB |
| Decode @ 256K | 4-bit KV | Sin OOM | 14,26 tok/s | 11,38 GiB |

Resultados STEM y código con protocolo de reintentos (presupuesto final 64K tokens):

| Benchmark | 8k/16k | 32K | 64K final | Trunc restantes | Precisión en completados |
|---|---:|---:|---:|---:|---:|
| GSM8K-50 | 46/50 (92,00%) | — | 46/50 (92,00%) | 2/50 | 46/48 (95,8%) |
| HumanEval (n=164) | 144/164 (87,80%) | 150/164 (91,46%) | 150/164 (91,46%) | 0/164 | 150/164 (91,5%) |
| LiveCodeBench v6 (n=30) | 16/30 (53,33%) | 20/30 (66,67%) | 24/30 (80,00%) | 4/30 | 24/26 (92,3%) |
| MATH-500 (n=50) | 35/50 (70,00%) | 38/50 (76,00%) | 38/50 (76,00%) | 1/50 | 38/49 (77,6%) |
| MMLU-Pro STEM (n=60) | 35/60 (58,33%) | 42/60 (70,00%) | 43/60 (71,67%) | 2/60 | 43/58 (74,1%) |
| AIME 2024 (n=30) | 8/30 (26,67%) | 13/30 (43,33%) | 16/30 (53,33%) | 12/30 | 16/18 (88,9%) |
| Suite 334 problemas | 238/334 (71,26%) | 263/334 (78,74%) | 271/334 (81,14%) | 19/334 | 271/315 (86,0%) |
| Terminal-Bench 2.1 | 3/8 (37,5%) | — | 3/8 (37,5%) | 4 timeouts | — |

Comparación con presupuesto de razonamiento fijo (145 preguntas idénticas):

| Muestra | MLX (10,68 GiB) | IQ4_XS (16,96 GiB) |
|---|---:|---:|
| HumanEval | 35/40 | 36/40 |
| MMLU-Pro STEM | 30/40 | 29/40 |
| LiveCodeBench v6 | 7/20 | 9/20 |
| MATH-500 | 19/30 | 25/30 |
| AIME 2024 | 2/15 | 4/15 |
| Total | 93/145 (64,14%) | 103/145 (71,03%) |

## Requisitos de hardware

- VRAM/unified memory: 10,68 GiB de pesos; pico medido de 11,82 GiB en Metal. Cabe en Mac de 16 GB con macOS estándar (límite por defecto de working set GPU en 11,84 GiB).
- GPU recomendadas: Apple Silicon de 16 GB o más (verificado en M1 Pro de 16 GB). Para contextos de 384K–1M se necesita Mac de 24 GB+ o elevar iogpu.wired_limit_mb a 13500–14000 en 16 GB.
- Cabe en GPU de consumo: sí, en Apple Silicon de 16 GB; no aplica a GPU NVIDIA/AMD porque el formato es MLX.
- Opciones de despliegue: mlx-lm 0.32.2 (stock, sin forks). No compatible con vLLM, llama.cpp, Ollama ni TGI en su formato actual, aunque existe la versión GGUF IQ4_XS del mismo modelo base para esos entornos.
- Latencia y throughput: 56,26 tokens/s en generación y 129,44 tokens/s en prefill (pp512) en M1 Pro 16 GB; a 256K de contexto baja a 14,26 tokens/s con KV en 4 bits.

## Comparativa con modelos similares

| Modelo | Parámetros totales/activos | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B MLX 10.5G | 31,58B / 3,5B | hasta 256K verificado | openmdw-1.1 | MLX (Apple Silicon) | HumanEval 91,46%, GSM8K 92%, suite 334: 81,14% |
| Nemotron-Labs-Cascade-3-30B-A3B IQ4_XS | 31,58B / 3,5B | no disponible en la información | openmdw-1.1 | GGUF | 71,03% en 145 preguntas emparejadas |
| Modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B | 31,58B / 3,5B | no disponible | openmdw-1.1 | safetensors | no disponible en la información |

La comparación directa disponible es entre esta cuantización MLX y la IQ4_XS del mismo modelo base: MLX usa 10,68 GiB frente a 16,96 GiB de IQ4_XS, con un rendimiento inferior en el conjunto emparejado (64,14% frente a 71,03%), especialmente en MATH-500 y AIME 2024.

## Limitaciones y advertencias

- La cuantización agresiva (2-3 bits en expertos) degrada el rendimiento matemático: AIME 2024 cae a 2/15 frente a 4/15 en IQ4_XS con presupuesto fijo.
- En el protocolo de reintentos, 19 de 334 respuestas alcanzaron el límite de salida a 64K tokens; los resultados de AIME 2024 tienen 12/30 truncados, por lo que la precisión reportada (53,33%) es sobre el total, no sobre completados.
- Las pruebas de contexto largo (64K–256K) midieron 32 pasos de decodificación con caché poblada; no establecen precisión de recuperación ni throughput sostenido a esas longitudes.
- El probe de 384K agotó la memoria en 16 GB; contextos superiores requieren Mac de 24 GB+ o ajustar iogpu.wired_limit_mb.
- El formato MLX solo es ejecutable en Apple Silicon; no es portable a GPU NVIDIA/AMD sin reconversión.
- La licencia openmdw-1.1 debe consultarse para restricciones de uso comercial; la model card no detalla condiciones.
- Los benchmarks STEM y de código usan protocolo de reintentos con presupuestos crecientes (8K→32K→64K), lo que puede inflar resultados frente a evaluaciones de un solo intento.
- No hay información sobre sesgos, idiomas soportados ni datos de entrenamiento del modelo base en la documentación disponible.
- El recuento de parámetros está marcado como no verificado en los metadatos de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/nabshah/Nemotron-Labs-Cascade-3-30B-A3B-MLX-RWF-10.5G
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
