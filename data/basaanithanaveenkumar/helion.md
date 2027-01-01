# basaanithanaveenkumar/helion

## Resumen
Helion es una familia de modelos de lenguaje de código abierto publicada bajo licencia Apache 2.0 por el autor basaanithanaveenkumar. Incluye variantes densas, de mezcla de expertos (MoE, 17 expertos: 1 compartido + 16 enrutados) y Elastic-Loop Recurrent (ELR), pensadas para investigar el cómputo elástico en inferencia, el razonamiento recurrente en profundidad y el preentrenamiento con bajo consumo de memoria. El proyecto está disponible en Hugging Face y en un repositorio de GitHub con página de proyecto asociada.

La idea central de las variantes con bucle es reutilizar un núcleo recurrente compartido `k` veces por token (`k ∈ {1..4}`, `{1..5}`, `{1..6}` o `{1..8}`), de modo que un mismo checkpoint permite intercambiar cómputo de inferencia por razonamiento más profundo, manteniendo anclado el rendimiento con `k = 1` mediante mezcla de gradientes de profundidad variable por paso. La familia se divide en dos escalas: 700M (`d_model = 2048`, 17 capas en el patrón 4+9+4, embeddings atados, `max_seq_len = 8192`) y 8B (`d_model = 3072`, embeddings desatados, `max_seq_len = 8192`).

Es relevante ahora porque propone una alternativa al escalado clásico por número de parámetros: en lugar de solo aumentar el tamaño, las variantes ELR permiten ajustar la profundidad efectiva en tiempo de inferencia. No obstante, el propio autor advierte de que el preentrenamiento sigue en curso: los checkpoints publicados son de preentrenamiento base en desarrollo, no versiones finales ajustadas por instrucciones ni alineadas en seguridad, y las puntuaciones finales de benchmarks downstream aún no se han publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención de ventana deslizante (`SWA-1024`, `SWA-2048`) y atención global `GQA`, RMSNorm, QK-Norm, RoPE (`theta = 10000`); variantes densas, MoE (1+16 expertos) y Elastic-Loop Recurrent (ELR) |
| Parametros totales | 700M: 648,62M (denso), 697,23M (denso ELR), 643,61M (MoE 17E), 692,21M (MoE 17E ELR). 8B: 7,42B (denso), 7,66B (denso ELR), 7,66B (MoE 17E), 7,96B (MoE 17E ELR) |
| Parametros activos | MoE 17E: 1 experto compartido siempre activo + 16 enrutados con `top_k = 2`; `d_exp = 160` en 700M y `d_exp = 384` en 8B (no se indica el número exacto de parámetros activos por token) |
| Longitud de contexto | 8192 tokens (`max_seq_len = 8192`) |
| Tipos de cuantizacion | no disponible (el modelo se distribuye en bfloat16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (biblioteca `pytorch`); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento
La arquitectura combina un tronco de atención híbrido con núcleo recurrente. El flujo es: embedding de tokens (`vocab = 65 536`, tokenizador byte-level `super_bpe_64k`) → prelude con capas `SWA-1024`, `SWA-2048` y `GQA` → núcleo recurrente (denso o MoE 1+16) que se ejecuta `k` veces con modulación ELR → coda con capas `SWA`/`GQA` → RMSNorm → cabeza causal de LM. Las capas `GQA` usan 24 cabezas de consulta y 8 de clave/valor en 8B, y 16/4 en 700M, con QK-Norm, RoPE y gating sigmoide posterior a SDPA en las capas SWA.

El mecanismo ELR condiciona cada iteración del núcleo con `(τ_i = i/k, κ = k/k_max)` y `d_cond = 256`. `EntryModulation` normaliza por RMS el estado recurrente desde el bucle 2, aplica una escala aprendida `λ_e(c)`, reinyecta el ancla `η(c)·h_in` y aplica un desplazamiento `μ_e(c)` (`entry_shift: true` en el denso 8B). `AdaptiveDeltaUpdate` aprende tamaños de paso por token y por canal entre bucles. El MoE usa enrutamiento sigmoide con equilibrio dinámico por sesgo (`router_bias_rate = 0.001`) y una pérdida auxiliar ligera (`moe_aux_coeff = 0.001`). En eficiencia destacan `FusedLinearCrossEntropy` (ruta CUDA `cut-cross-entropy` con fallback en PyTorch), despacho automático `FA4 → FA2 → PyTorch SDPA`, gradient checkpointing y el optimizador `Muon8Bit`.

El entrenamiento sigue un currículo WSD (Warmup-Stable-Decay) en dos fases con conjuntos 100 % disjuntos. La fase 1 (45 % inglés, 40 % código, 15 % matemáticas, 8 datasets) incluye `fineweb_edu`, `mixturevitae`, `cosmopedia`, `common_corpus`, `ultradata_math`, `swallow_code_v2`, `ultradata_code_l2_py` y `stackv2_edu_python`. La fase 2 de cooldown (38 % prosa, 32 % código, 30 % matemáticas, 9 datasets disjuntos) incluye `finepdfs_edu`, `nemotron_specialized_generative`, `nemotron_specialized_fact_seeking`, `finemath_4plus`, `proof_pile_2_algebraic_stack`, `numinamath_cot`, `opc_annealing_corpus`, `nemotron_code_concepts` y `nemotron_unconditional_algo`. La validación emplea 12,5M de tokens repartidos a partes iguales entre inglés, código y matemáticas. La información disponible se interrumpe en la descripción de precisión y optimización, por lo que no consta el número total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades
- Generación de texto autoregresiva con ventana de 8192 tokens.
- Preentrenamiento orientado a código y matemáticas (composición de datos con fuerte peso en código y matemáticas en ambas fases).
- Razonamiento de profundidad variable mediante los bucles ELR: el mismo checkpoint puede ejecutarse con `k` de 1 a 4, 5, 6 u 8 iteraciones del núcleo.
- Variantes MoE con 17 expertos (1 compartido + 16 enrutados, `top_k = 2`) para eficiencia paramétrica.
- Capacidades multilingües: limitadas al inglés (`en`).
- Soporte de tool calling / function calling: no disponible en la documentación.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente; las variantes ELR están diseñadas para razonamiento recurrente más profundo.
- Capacidades especiales: etiquetas think no mencionadas; visión y audio no disponibles.

## Casos de uso
- Investigación en cómputo elástico en inferencia: ejecutar el mismo checkpoint con distinto `k` (1 a 8) para medir la relación entre profundidad efectiva, latencia y calidad, comparando el rendimiento de `k = 1` con el de `k > 1` sin reentrenar.
- Experimentos de razonamiento recurrente en profundidad: usar las variantes ELR en tareas de matemáticas y demostraciones algebraicas para evaluar si más iteraciones del núcleo mejoran la precisión en problemas de varios pasos.
- Preentrenamiento con memoria reducida: aprovechar el núcleo recurrente compartido y el gradient checkpointing para estudiar configuraciones de 700M a 8B en infraestructura más limitada que la exigida por un transformer denso equivalente.
- Estudio de arquitecturas híbridas de atención: comparar capas `SWA-1024`, `SWA-2048` y `GQA` globales en tareas de contexto largo dentro de la ventana de 8192 tokens.
- Evaluación de enrutamiento MoE: analizar el comportamiento del enrutador sigmoide con 16 expertos y `top_k = 2` frente a las variantes densas de igual tamaño único (643,61M frente a 648,62M en 700M).
- Base para ajuste posterior (fine-tuning): al ser checkpoints de preentrenamiento en inglés con licencia Apache 2.0, sirven como punto de partida para ajuste supervisado en tareas de código y matemáticas, una vez completado el preentrenamiento.
- Validación de kernels y herramientas de entrenamiento: probar `Muon8Bit`, `FusedLinearCrossEntropy` y el despacho `FA4/FA2/SDPA` en pipelines propios.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que las puntuaciones finales downstream aún no se han publicado porque el preentrenamiento está en curso.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia orientativa derivada del tamaño, en bfloat16 (2 bytes por parámetro) un modelo de 700M requiere aproximadamente 1,4 GB de pesos y uno de 8B aproximadamente 15-16 GB, sin contar la caché KV ni el overhead de activaciones; estas cifras son estimaciones, no datos del autor.
- GPU recomendadas: no disponible en la información proporcionada.
- ¿Cabe en GPU de consumo? No disponible de forma documentada. Por tamaño, las variantes de 700M en bfloat16 serían compatibles con GPU de consumo típicas y las de 8B requerirían GPU de gama alta o cuantización, pero el repositorio no publica pesos cuantizados ni guías de despliegue.
- Opciones de despliegue: no disponible. La model card solo menciona la biblioteca `pytorch`; no documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. El costo de inferencia escala con `k` en las variantes ELR, pero no se publican mediciones.
- Nota: el repositorio ocupa 71,0 GB, lo que refleja la descarga de pesos sin cuantizar de toda la familia; prever espacio en disco además de la VRAM.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye modelos comparables de referencia ni datos de rendimiento que permitan establecer una comparativa con alternativas de la misma categoría.

## Limitaciones y advertencias
- Estado del modelo: son checkpoints de preentrenamiento en desarrollo, no versiones ajustadas por instrucciones ni alineadas en seguridad; el preentrenamiento está activamente en curso.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a los modelos existentes.
- Idiomas: solo inglés (`en`); no hay soporte multilingüe declarado.
- Contexto limitado a 8192 tokens; no hay extensión de contexto documentada.
- Riesgo de alucinación: propio de un modelo base sin alineación; no debe usarse en producción sin evaluaciones y ajuste previos.
- Sesgos: los propios de los corpus utilizados (`fineweb_edu`, `mixturevitae`, `stackv2`, entre otros); no se documenta ningún análisis de sesgo.
- Licencia Apache 2.0: permite uso comercial con atribución, pero los checkpoints base no están alineados y el autor no ofrece garantías de idoneidad para producción.
- El repositorio no publica pesos cuantizados ni herramientas de despliegue (vLLM, llama.cpp, Ollama, TGI), lo que añade trabajo de integración.
- Riesgo de reproducibilidad: las variantes ELR dependen de configuraciones concretas de bucle (`k`) y de modulación; cambiar de `k` altera el comportamiento y conviene validar cada configuración.

## Enlaces
- Hugging Face: https://huggingface.co/basaanithanaveenkumar/helion
- GitHub: https://github.com/basaanithanaveenkumar/Helion
- Página del proyecto / blog: https://basaanithanaveenkumar.github.io/Helion/
- Licencia en GitHub: https://github.com/basaanithanaveenkumar/Helion/blob/main/LICENSE
