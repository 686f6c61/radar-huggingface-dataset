# FloorIsAwake/recurrent-diffusion-arithmetic

## Resumen

Recurrent Diffusion Arithmetic es una coleccion de checkpoints de investigacion en PyTorch publicada por el autor FloorIsAwake (vinculado al repositorio FloorIsGround/research-papers) para estudiar como distintas arquitecturas y objetivos de entrenamiento afrontan la aritmetica modular exacta. El modelo no es un LLM de proposito general, sino un banco de experimentos de pequena escala (entre 3,6 y 8,0 millones de parametros) disenado para medir generalizacion de longitud: entrenado con modulos de ancho de bits entre 8 y 16, se evalua en cero disparos sobre anchos mayores (`w=32`) y sobre cadenas de acarreo adversariales de 64 bits con 48 bits de acarreo.

La propuesta tecnica combina un transformer recurrente con pesos compartidos ("looped transformer") y un objetivo de difusion discreta enmascarada. El nucleo recurrente incluye bloques con convolucion corta con compuerta (`k=5`) y atencion con sesgos ALiBi direccionales (LSB/MSB/global), con un residuo de ancla de bucle. Se comparan variantes con y sin convolucion corta, con y sin comparticion de pesos, y con distintos objetivos (difusion con autocorreccion T2T, suma directa y solo mascara).

Su relevancia es acotada pero clara: sirve como referencia reproducible para investigadores interesados en razonamiento algoritmico exacto, generalizacion fuera de distribucion en longitud y en el papel del "recurrent depth" frente a la difusion discreta. No esta pensado para despliegue en produccion ni para tareas de lenguaje natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (nucleo recurrente con pesos compartidos) con preludio Gated ShortConv y atencion ALiBi direccional; variantes ablatadas sin convolucion corta y sin comparticion de pesos |
| Parametros totales | 3.649.664 (Full_LoopedCarry), 3.650.688 (ClampedStepEmb), 3.841.856 (NoShortConv), 7.982.912 (NonLooped) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en BF16 PyTorch) |
| Idiomas soportados | no disponible (modelo aritmetico, sin capacidad de lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo se articula en torno a `LoopedCarryDiffusion`: un preludio con convolucion corta con compuerta (`k=5`) seguido de un nucleo recurrente con pesos compartidos compuesto por `GatedShortConvBlock` y `ALiBiAttentionBlock` con pendientes direccionales para LSB, MSB y contexto global. Se anade un residuo de ancla de bucle y ruido de bucle (`loop_noise_std=0.02`), sin embedding de paso. Las variantes ablatadas eliminan la convolucion corta (`use_short_conv=False`), eliminan la comparticion de pesos (`use_loop_sharing=False`, cuatro nucleos no compartidos, `K=4`) o introducen un embedding de paso recortado a cuatro filas (`min(step, 3)`).

El entrenamiento se realizo estrictamente sobre modulos primos disjuntos con anchos de bits `W in {8, 10, 12, 14, 16}`, durante 5.500 pasos, con `batch_size=256`, optimizador AdamW con `lr=8e-4` y precision CUDA BF16. La seleccion de checkpoints se hizo sobre primos de validacion (`val12`/`val16`). El objetivo principal `diffusion_t2t` combina difusion discreta enmascarada (25% de entrada totalmente enmascarada y 75% con `t ~ U(0.05, 1.0)`) con autocorreccion sobre tokens visibles T2T (`self_correct_prob=0.25`) y supervision profunda en el bucle (0,3 intermedios + 0,7 final). Los controles `direct_sum` y `mask_only` igualan digest de parametros iniciales y flujo de batches por par (arquitectura, semilla).

## Capacidades

- Aritmetica modular exacta: suma (`add_mod`), resta (`sub_mod`) y doble suma modular (`dbl_add_mod`) sobre modulos primos.
- Generalizacion de longitud en cero disparos: entrenado con `W` hasta 16, evaluado con exito en `w=32` (100% en la mayoria de variantes con `K=6`).
- Cadenas de acarreo adversariales: evaluacion en `w64_L48` con `K=24` iteraciones, con tasas de acierto entre el 11,3% y el 94,9% segun variante.
- Composicion de operaciones de curva eliptica (secp256k1, 256 bits) con jacobiano directo suministrado, con tasas de acierto en cero disparos entre el 28,7% y el 78,5%.
- Difusion discreta con autocorreccion de tokens visibles (T2T) y supervision profunda del bucle.
- No soporta tool calling, function calling, agentes, vision, audio ni capacidades multilingues.
- No dispone de modo de razonamiento conversacional ni de generacion de texto libre.

## Casos de uso

- Investigacion en generalizacion de longitud: el modelo permite estudiar si una arquitectura recurrente con difusion discreta extrapola de `W<=16` a `w=32` en tareas aritmeticas exactas, comparando variantes con y sin comparticion de pesos.
- Estudio del papel del acarreo en redes neuronales: las cadenas adversariales `w64_L48` con `K=24` sirven para medir como distintas arquitecturas propagan informacion de acarreo a lo largo de 48 bits.
- Referencia reproducible para ablaciones controladas: los pares `direct_sum` y `mask_only` con digest de parametros identico permiten aislar el efecto del objetivo de entrenamiento sin confundirlo con la inicializacion.
- Analisis de comparticion de pesos: comparar `Full_LoopedCarry` (3,6 M) frente a `Ablation_NonLooped` (8,0 M) informa sobre el coste/beneficio del "recurrent depth" frente a profundidad fija.
- Validacion de tecnicas de difusion discreta en dominios simbolicos: util para quien investigue diffusion language models aplicados a tareas no linguisticas con supervision exacta.
- Reproduccion de resultados de un paper: el repositorio incluye hashes SHA-256 por checkpoint y una suite de reproduccion en GitHub, lo que facilita replicar las tablas del articulo.
- Docencia en razonamiento algoritmico: por su tamano reducido (inferior a 8 M de parametros) puede ejecutarse en CPU o GPU de gama baja para demostraciones.

## Benchmarks y rendimiento

Resultados reportados en la model card (porcentaje de acierto; `K` indica iteraciones de bucle o pasos de difusion):

| Modelo | Parametros | Zero-shot `w=32` | Zero-shot 256b secp256k1 | Adv `w64_L48` (`K=24`) |
|---|---:|---:|---:|---:|
| `stage12_full_looped_carry` | 3.649.664 | 100,0% (K=6) | 59,2% (K=6) | 48,4% |
| `stage12_clamped_step_emb` | 3.650.688 | 100,0% (K=6) | 59,0% (K=6) | 48,4% |
| `stage12_no_short_conv` | 3.841.856 | 100,0% (K=6) | 43,0% (K=6) | 94,9% |
| `stage12_non_looped` | 7.982.912 | 100,0% (K=4) | 53,3% (K=4) | 48,4% |
| `matched_no_short_conv_diffusion_t2t_seed2026` | 3.841.856 | 100,0% (K=6) | 50,2% (K=6) | 11,3% |
| `matched_no_short_conv_diffusion_t2t_seed2027` | 3.841.856 | 100,0% (K=6) | 59,0% (K=6) | 55,1% |
| `matched_no_short_conv_diffusion_t2t_seed2028` | 3.841.856 | 99,8% (K=6) | 36,1% (K=6) | 48,4% |
| `matched_no_short_conv_direct_sum_seed2026` | 3.841.856 | 100,0% (K=6) | 56,6% (K=6) | 48,4% |
| `matched_no_short_conv_direct_sum_seed2027` | 3.841.856 | 100,0% (K=6) | 58,6% (K=6) | 44,9% |
| `matched_no_short_conv_direct_sum_seed2028` | 3.841.856 | 100,0% (K=6) | 46,9% (K=6) | 34,8% |
| `matched_no_short_conv_mask_only_seed2026` | 3.841.856 | 96,5% (K=6) | 28,7% (K=6) | 14,5% |
| `matched_full_looped_carry_diffusion_t2t_seed2026` | 3.649.664 | 100,0% (K=6) | 78,5% (K=6) | 48,4% |
| `matched_full_looped_carry_diffusion_t2t_seed2027` | 3.649.664 | 100,0% (K=6) | 46,7% (K=6) | 48,4% |
| `matched_full_looped_carry_diffusion_t2t_seed2028` | 3.649.664 | 100,0% (K=6) | 46,7% (K=6) | 48,4% |
| `matched_full_looped_carry_direct_sum_seed2026` | 3.649.664 | 100,0% (K=6) | 33,0% (K=6) | 48,4% |
| `matched_full_looped_carry_direct_sum_seed2027` | 3.649.664 | 100,0% (K=6) | 47,1% (K=6) | 49,2% |
| `matched_full_looped_carry_direct_sum_seed2028` | 3.649.664 | 100,0% (K=6) | 46,7% (K=6) | 48,4% |
| `matched_full_looped_carry_mask_only_seed2026` | 3.649.664 | 100,0% (K=6) | 67,6% (K=6) | 48,4% |

La varianza entre semillas es alta (por ejemplo, `w=32` en `full_looped_carry_diffusion_t2t` oscila entre 46,7% y 78,5% segun semilla), lo que sugiere que las diferencias entre objetivos deben interpretarse con cautela. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en BF16 para todos los checkpoints (maximo 7,98 M de parametros); en FP32, alrededor de 32 MB por checkpoint.
- GPU recomendadas: cualquier GPU CUDA con soporte BF16 (RTX 3060 en adelante); tambien ejecutable en CPU.
- Cabe holgadamente en GPU de consumo: RTX 4090, RTX 3090, RTX 4060 Ti, e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: al ser un modelo de investigacion con arquitectura propia, requiere el codigo del repositorio de reproduccion en GitHub; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera latencia de milisegundos en GPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Recurrent Diffusion Arithmetic (este) | 3,6-8,0 M | no disponible | Aritmetica modular exacta, curvas elipticas | no disponible | Hugging Face |
| GPT-2 small | 124 M | 1.024 tokens | Lenguaje general | MIT | Hugging Face |
| TinyLlama 1.1B | 1,1 B | 2.048 tokens | Lenguaje general | Apache 2.0 | Hugging Face |
| Modelos de razonamiento aritmetico especializados (por ejemplo, NALU, transformers con posicional aprendido) | variable | no disponible | Aritmetica | variable | variable |

No se dispone de una comparativa directa publicada con modelos de la misma categoria (razonamiento aritmetico exacto con difusion discreta y transformers recurrentes) en la informacion proporcionada. Los modelos de lenguaje general citados no son comparables en tarea ni en escala, y se incluyen solo como referencia de orden de magnitud.

## Limitaciones y advertencias

- Modelo de investigacion: no es un LLM, no genera lenguaje natural ni mantiene conversaciones; su uso esta restringido a tareas aritmeticas y de curva eliptica.
- Alta varianza entre semillas: las tasas de acierto en cero disparos varian de forma notable (por ejemplo, 28,7%-78,5% en secp256k1), lo que limita conclusiones fuertes sobre superioridad de una variante.
- El rendimiento en `w64_L48` con `K=24` es heterogeneo (11,3%-94,9%); no hay garantia de generalizacion fuera de los regimenes evaluados.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- Idiomas: no aplica; no hay capacidades multilingues.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenar sobre primos disjuntos, puede presentar sesgos hacia la distribucion de modulos de entrenamiento.
- Riesgo de alucinacion: no aplica en el sentido habitual, pero el modelo puede producir bits incorrectos sin senal de incertidumbre calibrada.
- Dependencia del codigo del repositorio: los checkpoints no son cargables con `transformers` ni con pipelines estandar; requieren la implementacion del autor.
- Sin datos sobre contexto maximo, cuantizacion ni latencia: no se puede planificar un despliegue en produccion con la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/FloorIsAwake/recurrent-diffusion-arithmetic
- Paper (PDF): https://github.com/FloorIsGround/research-papers/blob/main/papers/recurrent-diffusion-arithmetic/paper/main.pdf
- Codigo y suite de reproduccion: https://github.com/FloorIsGround/research-papers/tree/main/papers/recurrent-diffusion-arithmetic
- Coleccion de papers: https://github.com/FloorIsGround/research-papers
