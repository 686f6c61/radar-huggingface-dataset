# EncodexLabs/Qwen3-30B-A3B-Instruct-2507-ZeroLattice

## Resumen

Qwen3-30B-A3B-Instruct-2507-ZeroLattice es un repositorio de EncodexLabs que documenta y valida las recetas de cuantizacion del metodo ZeroLattice aplicadas al modelo MoE Qwen3-30B-A3B-Instruct-2507 de Alibaba Qwen. El modelo base es un transformer MoE de 30B parametros totales y 3B activos, con 48 capas, 128 expertos y enrutamiento top-8. ZeroLattice busca reducir el peso del modelo a regimenes de 2 bits por peso (bpw) manteniendo la calidad de tareas mediante codificacion de retícula y preservacion de activaciones dispersas.

El hallazgo relevante es que la receta transfiere correctamente a modelos MoE con atencion densa estandar, no solo a hibridos. La variante Flagship ocupa 10,70 GB (2,63 bpw) y obtiene 68/82 en la suite interna de 82 tareas, frente a 69/82 del Q4_K_M de llama.cpp con 18,56 GB. La variante Sub9 ocupa 8,63 GB (2,06 bpw) y logra 65/82, superando al UD-IQ1_S de llama.cpp (60/82) con menos peso.

Importante: este repositorio **no contiene pesos safetensors subidos** (tamano del repo 0.0 GB). Solo aloja recetas JSON y evidencia de benchmarks. Para pesos servibles del ecosistema ZeroLattice, el autor remite a otro repositorio (NemoChonk-Nano-95B-A7B-Preview-ZeroLattice-2.18bpw).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion densa estandar (48 capas, 128 expertos, top-8) |
| Parametros totales | ~30B (modelo base); variantes cuantizadas de 8,63 GB y 10,70 GB |
| Parametros activos | ~3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2-bit por peso mediante ZeroLattice: Sub9 (e8_2b LDLQ+H4, 2,06 bpw) y Flagship (TriaPrima LDLQ+H4, 2,63 bpw) |
| Idiomas soportados | no disponibles |
| Licencia | MITNC-1.0 (MIT No-Claude License); Apache-2.0 o licencia comercial bajo peticion; harness Apache-2.0; figuras CC-BY-4.0 |
| Formato de pesos | safetensors (no subidos aun); recetas JSON (`qwen3_30b_recipes.json`) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-30B-A3B-Instruct-2507, un modelo de mezcla de expertos con 48 capas, 128 expertos y seleccion top-8, lo que da ~30B parametros totales con ~3B activos por token. ZeroLattice actua en la cuantizacion: usa codificacion de retícula con doble cuantizacion (LDLQ+H4) y preservacion de activaciones dispersas para mantener la calidad en regimenes de ~2 bpw. Las dos recetas documentadas son `e8_2b LDLQ+H4` (Sub9) y `TriaPrima LDLQ+H4` (Flagship).

Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) no se detallan en la informacion proporcionada: el repositorio documenta cuantizacion, no preentrenamiento. La innovacion principal es demostrar que las recetas ZeroLattice transfieren de modelos hibridos GDP+DSA a MoE con atencion densa, logrando reduccion de peso con caida acotada de calidad (Flagship 68/82 frente a 70/82 del BF16 teacher de 61,07 GB).

## Capacidades

- Generacion de texto e inferencia con el modelo base Qwen3-30B-A3B-Instruct-2507 (capacidades heredadas del modelo base; no se detallan en el repositorio).
- Razonamiento de codigo: evaluado en la suite interna (Code, con 21/25 en Flagship y 19/25 en Sub9).
- Matematicas: evaluado en la suite interna (Math, 23/25 en ambas variantes).
- Logica y tareas needle: evaluado en la suite interna (Logic 13/20; Needle 11/12).
- Inyeccion de precision por capa mediante recetas JSON: permite configurar precision por capa/expertos.
- Ejecucion en una sola GPU: disenado para despliegue en GPU unica (el tag incluye rtx-5090).
- No se documentan en este repositorio capacidades de tool calling, agentes, vision, audio ni modo thinking del modelo base.

## Casos de uso

- Despliegue de un MoE de 30B en GPU consumer: la variante Sub9 (8,63 GB) cabe en GPU de 16-24 GB y permite servir el modelo base en una unica tarjeta domesticada, algo imposible con el BF16 de 61,07 GB.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye recetas y resultados por tarea, util para reproducir pruebas de 2 bits y comparar con `llama.cpp Q4_K_M` o `UD-IQ1_S`.
- Investigacion de cuantizacion de MoE: los JSON de recetas por capa permiten replicar y extender el metodo a otros MoE con atencion densa.
- Grafo/etapa de CI de reproduccion: el harness de evaluacion (Apache-2.0) y el dataset de benchmarks habilitan pipelines automatizados de validacion de recetas.
- Prototipado de inferencia en memoria restringida: con 8,63-10,70 GB de pesos, encaja en flujos donde la VRAM es el cuello de botella.
- Entrenamiento/ajuste de tecnicas de decodificacion: los datos por tarea y los tiempos (86-98,8 tok/s en kernels Python/Triton) sirven como referencia para optimizacion de kernels.
- Pruebas de calidad de codigo y matematicas en cuantizacion agresiva: la suite Code/Math permite validar si la cuantizacion de 2 bpw degrada tareas concretas.

## Benchmarks y rendimiento

Resultados de la suite interna de 82 tareas (con 16/82 de solapamiento con desarrollo divulgado):

| Sistema | GB | MoE bpw | /82 | Code | Math | Logic | Needle | lastKL | tok/s | NVSMI MiB |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 Teacher (2-tier offload) | 61.07 | 16.00 | 70/82 | 22/25 | 24/25 | 13/20 | 11/12 | 0.0000 | 1.4 | 27,939 |
| llama.cpp Q4_K_M (-fa on) | 18.56 | -- | 69/82 | 21/25 | 24/25 | 13/20 | 11/12 | 0.0306 | 348.8 | 23,346 |
| llama.cpp UD-IQ1_S (-fa on) | 9.05 | -- | 60/82 | 17/25 | 22/25 | 12/20 | 9/12 | 0.7055 | 349.1 | 14,314 |
| ZeroLattice Sub9 (`e8_2b LDLQ+H4`) | 8.63 | 2.06 | 65/82 | 19/25 | 23/25 | 12/20 | 11/12 | 0.1751 | 98.8 | 21,791 |
| ZeroLattice Flagship (`TriaPrima LDLQ+H4`) | 10.70 | 2.63 | 68/82 | 21/25 | 23/25 | 13/20 | 11/12 | 0.1794 | 86.0 | 23,919 |

## Requisitos de hardware

- VRAM: no disponible de forma explicita por cuantizacion; los pesos pesan 8,63 GB (Sub9) y 10,70 GB (Flagship). El uso reportado por NVSMI es de 21.791 MiB (Sub9) y 23.919 MiB (Flagship), coherente con GPU de 24 GB.
- GPU recomendadas: no disponible; el tag de la ficha indica `rtx-5090` y `single-gpu`. Cabe en GPU consumer de 24 GB (p. ej. RTX 5090 / RTX 4090) para variantes de 8,63-10,70 GB.
- Opciones de despliegue: descarga e instalacion del repo EncodexLabs/ZeroLattice (`pip install -e .`), con `zerolattice doctor --clear-triton-cache`; kernels Python/Triton. Comparativa con llama.cpp incluida en el repositorio.
- Throughput reportado: 98,8 tok/s (Sub9) y 86,0 tok/s (Flagship) con kernels Python/Triton; llama.cpp alcanza 348,8-349,1 tok/s.
- BF16 teacher: 61,07 GB, requiere offload de dos niveles y rinde 1,4 tok/s.

## Comparativa con modelos similares

| Modelo | Tipo | Peso | Contexto | /82 | Licencia | Disponibilidad |
|---|---|---:|---|---:|---|---|
| ZeroLattice Sub9 (este repo) | MoE 2-bit | 8,63 GB | no disponible | 65/82 | MITNC-1.0 | Solo recetas; pesos no subidos |
| ZeroLattice Flagship (este repo) | MoE 2-bit | 10,70 GB | no disponible | 68/82 | MITNC-1.0 | Solo recetas; pesos no subidos |
| llama.cpp Q4_K_M | MoE 4-bit | 18,56 GB | no disponible | 69/82 | no disponible | Disponible |
| llama.cpp UD-IQ1_S | MoE 1-bit | 9,05 GB | no disponible | 60/82 | no disponible | Disponible |
| Qwen3-30B-A3B-Instruct-2507 BF16 | MoE 16-bit | 61,07 GB | no disponible | 70/82 | no disponible | Disponible como modelo base |

## Limitaciones y advertencias

- Los pesos safetensors no estan subidos: el repositorio tiene 0.0 GB y solo contiene recetas y benchmarks. No es servible tal cual.
- La evaluacion es sobre una suite interna de 82 tareas con 16/82 de solapamiento con desarrollo divulgado; no es un leaderboard externo a ciegas.
- Los kernels Python/Triton rinden a 86-98,8 tok/s frente a 348,8-349,1 tok/s de llama.cpp; el modelo es mas lento que las alternativas C++.
- Licencia MITNC-1.0 (MIT No-Claude): restricciones propias no equivalentes a MIT estandar; la licencia comercial requiere solicitud expresa (contacto indicado en el repositorio).
- Las cifras de latencia/throughput dependen del hardware (RTX 5090 en la medicion) y no estan validadas en otras GPU.
- Los datos de idioma, contexto y capacidades especificas del modelo base no estan documentados en este repositorio.
- No se documentan sesgos conocidos ni riesgos de alucinacion concretos; deben asumirse los del modelo base Qwen3-30B-A3B-Instruct-2507.

## Enlaces

- Hugging Face: https://huggingface.co/EncodexLabs/Qwen3-30B-A3B-Instruct-2507-ZeroLattice
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Codigo: https://github.com/EncodexLabs/ZeroLattice
- Licencia: https://github.com/EncodexLabs/ZeroLattice/blob/main/LICENSE
- Dataset de benchmarks: https://huggingface.co/datasets/EncodexLabs/ZeroLattice-Benchmarks
- Pesos alternativos ZeroLattice: https://huggingface.co/EncodexLabs/NemoChonk-Nano-95B-A7B-Preview-ZeroLattice-2.18bpw
- Zenodo DOI: https://doi.org/10.5281/zenodo.25685996
- Zenodo concepto: https://doi.org/10.5281/zenodo.25685994
- Sitio del proyecto: https://encodex.ai/zerolattice
