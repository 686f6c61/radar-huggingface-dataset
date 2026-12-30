# EncodexLabs/Qwen3-30B-A3B-ZeroLattice

## Resumen

Qwen3-30B-A3B-ZeroLattice es un repositorio de EncodexLabs asociado al modelo base Qwen/Qwen3-30B-A3B-Instruct-2507. No contiene pesos del modelo: aloja recetas de cuantizacion verificadas (qwen3_30b_recipes.json) y una prueba de fidelidad de distribucion que demuestra que el motor de cuantizacion ZeroLattice transfiere correctamente a arquitecturas MoE con atencion densa como Qwen3-30B-A3B, despues de haber sido validado en modelos hibridos SSM/MoE.

El interes del proyecto reside en que consigue comprimir un MoE de 30.000 millones de parametros totales por debajo de la mitad de la huella de Q4_K_M (8,63 GB frente a 18,56 GB) con una divergencia KL frente al profesor BF16 de 0,1751, un 4,03 veces menor que UD-IQ1_S de llama.cpp, y una tasa de acierto Top-1 del 90,6 %. Ademas, el motor esta escrito en C++20 sin dependencias de PyTorch y apunta a GPUs Blackwell (sm_120a, RTX 5090), con soporte de cache KV en 2 bits y ejecucion en una sola GPU.

El modelo base Qwen3-30B-A3B-Instruct-2507 sigue una arquitectura MoE con 30.000 millones de parametros totales y 3.000 millones activos. El repositorio se publica bajo licencia MITNC-1.0 con opcion comercial dual Apache-2.0, y esta pensado para desarrolladores que quieran reproducir la cuantizacion o integrar el runtime ZeroLattice, no para servir directamente el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atencion densa (modelo base Qwen3-30B-A3B-Instruct-2507); motor de cuantizacion ZeroLattice en C++20 sin PyTorch |
| Parametros totales | 30.000 millones (modelo base Qwen3-30B-A3B) |
| Parametros activos | 3.000 millones (modelo base Qwen3-30B-A3B) |
| Longitud de contexto | no disponible (la model card no especifica la ventana del modelo base) |
| Tipos de cuantizacion | MoE a 2,0625 bpw (e8_2b) en receta Sub9; 2,6338 bpw (TriaPrima: e8_2b + nvfp4) en receta Flagship; cache KV 2 bits (S5b_CausalSnap_50_20_K8V4); curacion LDLQ+H4; adaptive_top_p 0,9 |
| Idiomas soportados | no disponible |
| Licencia | MITNC-1.0 (other) con licencia comercial dual Apache-2.0 |
| Formato de pesos | no disponible: el repositorio no contiene shards de pesos, solo recetas JSON y documentacion; el runtime objetivo usa safetensors segun la referencia a los pesos de otro modelo del ecosistema |

## Arquitectura y entrenamiento

El modelo base Qwen3-30B-A3B-Instruct-2507 es un transformer MoE con atencion densa estandar, 30.000 millones de parametros totales y 3.000 millones activos por token. La aportacion de este repositorio no es el entrenamiento del modelo, sino el proceso de cuantizacion posterior. ZeroLattice aplica una combinacion de formatos de bajo bit: e8_2b para la receta Sub9 (2,0625 bits por peso en las capas MoE) y TriaPrima, que mezcla e8_2b con nvfp4, para la receta Flagship (2,6338 bpw). La curacion se realiza con LDLQ+H4, un metodo de compensacion de error por capas, y la cache KV se comprime a 2 bits con el esquema S5b_CausalSnap_50_20_K8V4.

La innovacion tecnica del proyecto es el motor de ejecucion: un runtime en C++20 sin PyTorch, especifico para arquitecturas Blackwell (sm_120a), con capa de adaptacion de modelo documentada en docs/MODEL_ADAPTATION_GUIDE.md que ocupa aproximadamente el 10 % del codigo. Segun la model card, esta capa permite portar el motor desde modelos hibridos SSM/MoE a MoE con atencion densa como Qwen3. Los numeros de rendimiento de las recetas Qwen3 se midieron con el runner de referencia inicial en Python/Triton, antes de portar el runtime C++20. No se detallan datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto y razonamiento, heredados del modelo base Qwen3-30B-A3B-Instruct-2507.
- Ejecucion en una sola GPU con cuantizacion MoE de 2 a 2,6 bits por peso y cache KV de 2 bits.
- Inferencia con el runtime ZeroLattice en C++20 para arquitecturas Blackwell (sm_120a), sin dependencias de PyTorch.
- Reproducibilidad de la cuantizacion mediante recetas JSON versionadas (qwen3_30b_recipes.json) y archivo llms.txt orientado a agentes de codigo.
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada; dependen del modelo base y no se documentan en esta model card.
- Capacidades de vision y audio: no disponible.

## Casos de uso

- Despliegue de un MoE de 30.000 millones de parametros en una unica RTX 5090: las recetas Sub9 (8,63 GB) y Flagship (10,70 GB) caben en la memoria de una GPU consumer Blackwell, algo inviable con el BF16 de 61,07 GB o con Q4_K_M de 18,56 GB en ese presupuesto.
- Evaluacion de motores de cuantizacion: el repositorio incluye una comparativa medida contra llama.cpp (Q4_K_M y UD-IQ1_S) con metricas de lastKL, Top-1 y regresion sobre una suite interna de 82 items, util para decidir que runtime adoptar.
- Integracion en pipelines de agentes de codigo: el archivo llms.txt y las recetas JSON permiten que agentes automatizados consuman los numeros, licencias y URLs del proyecto sin interpretar la model card.
- Investigacion sobre curacion de cuantizacion: la combinacion LDLQ+H4 y los formatos e8_2b y TriaPrima (e8_2b + nvfp4) se pueden reproducir sobre otros MoE con atencion densa siguiendo la guia de adaptacion.
- Portabilidad de runtime sin PyTorch: el motor C++20 permite desplegar inferencia en entornos donde no se admite la pila de Python ni PyTorch, con un coste de integracion documentado de aproximadamente el 10 % en forma de capa de adaptacion de modelo.
- Servido con cache KV reducida: el esquema S5b_CausalSnap_50_20_K8V4 de 2 bits esta pensado para escenarios de contexto largo donde la cache KV domina el consumo de VRAM; la ventana exacta soportada no esta documentada.

## Benchmarks y rendimiento

| Sistema (Qwen3-30B-A3B-Instruct-2507) | Huella (GB) | MoE bpw | lastKL | Top-1 | Regresion /82* | Throughput (tok/s) |
|---|---:|---:|---:|---:|---:|---:|
| BF16 Teacher (offload en 2 niveles) | 61,07 | 16,00 | 0,0000 | 100,0 % | 70/82* | 1,4 |
| llama.cpp Q4_K_M (-fa on) | 18,56 | no disponible | 0,0306 | 93,8 % | 69/82* | 348,8 |
| llama.cpp UD-IQ1_S (-fa on) | 9,05 | no disponible | 0,7055 | 62,5 % | 60/82* | 349,1 |
| ZeroLattice Sub9 (e8_2b, LDLQ+H4) | 8,63 | 2,06 | 0,1751 | 90,6 % | 65/82* | 98,8 (Python/Triton) |
| ZeroLattice Flagship (TriaPrima, LDLQ+H4) | 10,70 | 2,63 | 0,1794 | 87,5 % | 68/82* | 86,0 (Python/Triton) |

Aviso metodologico de la model card: la columna /82* corresponde a una suite interna de desarrollo y regresion con 16/82 de solapamiento de desarrollo, no a un leaderboard externo ciego. lastKL y Top-1 son mediciones de fidelidad de distribucion profesor-alumno contra el BF16. Los datos de throughput de las recetas ZeroLattice Qwen3 proceden del runner de referencia Python/Triton, antes de portar el runtime C++20 sm_120a.

## Requisitos de hardware

- Huella de pesos de las recetas: 8,63 GB (Sub9) y 10,70 GB (Flagship), frente a 18,56 GB de Q4_K_M y 61,07 GB del BF16.
- GPU objetivo del runtime: Blackwell con capacidad de calculo sm_120a; la RTX 5090 es la tarjeta citada en las etiquetas del repositorio para ejecucion en una sola GPU.
- VRAM total estimada: no disponible de forma explicita; a la huella de pesos hay que anadir la cache KV de 2 bits, cuyo tamano depende de la longitud de contexto, no documentada en esta model card.
- Cabe en GPU consumer: si, segun la propia model card, en una RTX 5090; no se confirma compatibilidad con generaciones anteriores (Ampere o Ada) ni con otras consumer.
- Opciones de despliegue: runtime ZeroLattice en C++20 (sin PyTorch) para sm_120a; runner de referencia Python/Triton para las recetas Qwen3. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para estas recetas.
- Rendimiento observado: 98,8 tok/s con Sub9 y 86,0 tok/s con Flagship en el runner Python/Triton; frente a 348,8 tok/s en Q4_K_M y 349,1 tok/s en UD-IQ1_S con llama.cpp, y 1,4 tok/s del BF16 con offload en dos niveles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZeroLattice Qwen3-30B-A3B (recetas) | 30B totales / 3B activos | no disponible | lastKL 0,1751-0,1794; Top-1 87,5-90,6 %; 65-68/82* | MITNC-1.0 + comercial Apache-2.0 | Solo recetas, sin pesos |
| llama.cpp Q4_K_M del mismo base | 30B totales / 3B activos | no disponible | lastKL 0,0306; Top-1 93,8 %; 69/82* | licencia de Qwen3 (no disponible en esta informacion) | Pesos GGUF ampliamente disponibles |
| llama.cpp UD-IQ1_S del mismo base | 30B totales / 3B activos | no disponible | lastKL 0,7055; Top-1 62,5 %; 60/82* | licencia de Qwen3 (no disponible en esta informacion) | Pesos GGUF ampliamente disponibles |
| BF16 Teacher | 30B totales / 3B activos | no disponible | lastKL 0,0000; Top-1 100 %; 70/82* | licencia de Qwen3 (no disponible en esta informacion) | Pesos completos |

La comparativa con otros MoE de tamano similar ajenos a Qwen3-30B-A3B no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es un paquete de recetas y pruebas, por lo que no se puede servir el modelo descargando unicamente este repositorio.
- La suite /82* no es un benchmark externo ciego y tiene 16/82 de solapamiento de desarrollo, de modo que sus cifras no equivalen a una evaluacion independiente.
- Los datos de throughput de las recetas Qwen3 provienen del runner Python/Triton previo, no del runtime C++20 sm_120a; no hay cifras finales de produccion.
- El runtime esta orientado a sm_120a (Blackwell); no se documenta compatibilidad con otras arquitecturas de GPU.
- lastKL de 0,1751 frente a 0,0306 de Q4_K_M implica una degradacion medible de la distribucion respecto al profesor en las recetas de menor huella.
- La licencia MITNC-1.0 es una licencia propia distinta de MIT y requiere revisar el texto de LICENSE y COMMERCIAL_LICENSE.md antes de uso comercial.
- Los idiomas soportados no estan documentados en la model card del repositorio, y la longitud de contexto tampoco.
- En la model card aparecen enlaces con nombres de repositorio distintos al ID del espacio (por ejemplo, Qwen3-30B-A3B-Instruct-2507-ZeroLattice), un detalle a comprobar antes de automatizar descargas.
- No se detalla el metodo de entrenamiento del modelo base ni sus sesgos, por lo que las advertencias habituales de Qwen3-30B-A3B-Instruct-2507 aplican sin datos especificos aqui.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/EncodexLabs/Qwen3-30B-A3B-ZeroLattice
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- GitHub del proyecto: https://github.com/EncodexLabs/ZeroLattice
- Licencia: https://github.com/EncodexLabs/ZeroLattice/blob/main/LICENSE
- Licencia comercial: https://github.com/EncodexLabs/ZeroLattice/blob/main/COMMERCIAL_LICENSE.md
- Guia de adaptacion de modelos: https://github.com/EncodexLabs/ZeroLattice/blob/main/docs/MODEL_ADAPTATION_GUIDE.md
- Paper en PDF: https://github.com/EncodexLabs/ZeroLattice/blob/main/paper/ZeroLattice_Paper.pdf
- arXiv: https://arxiv.org/abs/2612.23892
- DOI: https://doi.org/10.5281/zenodo.25685994
