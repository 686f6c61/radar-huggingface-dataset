# Freakwinsea/Dory2.0-4B-stock-baseline-GGUF

## Resumen

Dory2.0-4B stock baseline-GGUF es un repositorio de cuantizaciones GGUF del modelo NVIDIA Nemotron-Labs Dory2.0-4B en precisión BF16, publicado por el usuario Freakwinsea. El modelo subyacente es un modelo de generación de texto de NVIDIA con 4.116.202.816 parámetros (aproximadamente 4,1 mil millones), pensado para conversación y generación de texto en inglés. El problema que resuelve este repositorio no es el modelado en sí, sino ofrecer copias reproducibles y verificables del modelo original en formatos comprimidos ejecutables con llama.cpp.

La relevancia de esta publicación es metodológica: sus archivos son "stock", es decir, generados con el cuantizador estándar de llama.cpp sin matrices de importancia ajustadas, y se publican junto con tuplas SHA-256 para que terceros puedan reproducir exactamente las mediciones. El autor los define explícitamente como líneas base de referencia para experimentos de compresión, no como las mejores cuantizaciones disponibles para uso en producción.

El repositorio ocupa 8,6 GB e incluye seis archivos GGUF que cubren desde Q2_K hasta Q4_K_M, además de dos variantes IQ con tensores no cubiertos fijados a Q8_0. La licencia es OpenMDW 1.1 y el idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura exacta no disponible en la informacion proporcionada) |
| Parametros totales | 4.116.202.816 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q3_K_M, Q3_K_S, Q2_K, IQ3_XXS-Q8pin, IQ2_M-Q8pin |
| Idiomas soportados | Ingles |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | GGUF (convertidos desde safetensors BF16) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base NVIDIA Nemotron-Labs Dory2.0-4B, solo que se trata de un modelo de 4.116.202.816 parametros distribuido originalmente en safetensors BF16 (revision `d6a003a0790b0bf3b9b03a3b3f9e452b4b50d5be`) y etiquetado para generacion de texto conversacional en ingles. No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset ni metodos de alineacion como RLHF o DPO.

El proceso de cuantizacion si esta documentado con detalle. La conversion a GGUF BF16 se realizo con una build concreta de llama.cpp procedente del fork `shan18/llama.cpp` (commit `c7a2009584dce855eb7dece379010e89f1ceb521`, variante Vulkan). Las cuantizaciones K se generaron con `llama-quantize` sin matriz de importancia. Las dos variantes IQ se construyeron con una matriz de importancia calculada sobre 2.048 ventanas de texto de FineWeb, pero el recolector de imatrix de esa build no registra los tensores del bloque con bucle, de modo que 466 tensores (546 MB) se fijaron a Q8_0 mediante sobrescritura con `--tensor-type`. El resultado es que los archivos IQ3_XXS e IQ2_M son mas grandes de lo habitual para esos tipos. La model card tambien menciona un parametro de "loop count k" (k=1 y k=4) en las mediciones, lo que sugiere que el modelo base admite ejecucion en modo recurrente o de bucle, aunque no se detalla su funcionamiento.

## Capacidades

- Generacion de texto en ingles, con perfil conversacional segun los metadatos del repositorio.
- Ejecucion local via llama.cpp en formatos GGUF con distintos niveles de compresion (Q2 a Q4).
- Soporte de ejecucion con recuento de bucle variable (k=1 y k=4) segun las mediciones publicadas.
- Compatibilidad con endpoints estandar de inferencia de texto (tag `endpoints_compatible`).
- Capacidades de razonamiento, codigo, matematicas, tool calling o agentes: no disponibles en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Modos especiales (vision, audio, thinking): no disponibles en la informacion proporcionada.

## Casos de uso

- Linea base de referencia en experimentos de compresion: el repositorio existe para que otros grupos puedan comparar sus cuantizaciones contra estos mismos bytes verificando SHA-256, sin ambiguedad de receta.
- Inferencia local en equipos con GPU de consumo: los archivos Q4_K_M (2,69 GB) y Q3_K_M (2,19 GB) caben en GPUs de 8 GB o menos y permiten ejecutar el modelo via llama.cpp en estaciones de trabajo sin acelerador dedicado de datacenter.
- Evaluacion de degradacion por cuantizacion: la tabla de perplejidad y KL frente a BF16 permite elegir el nivel de compresion en funcion de la tolerancia de perdida de calidad (Q4_K_M supone +0,7% de perplejidad, Q2_K +39,1%).
- Reproducibilidad de resultados academicos: al publicarse las recetas exactas (build de llama.cpp, commit, tensores fijados a Q8_0), sirve para validar resultados de articulos sobre cuantizacion de modelos de 4B.
- Despliegue de prototipos conversacionales en ingles: integrable con llama.cpp, Ollama u otros runners GGUF para pruebas internas de generacion de texto conversacional.
- Benchmarking de rendimiento en hardware modesto: la model card aporta tokens/s de `llama-bench tg128` en una GPU AMD de consumo con Vulkan (17,7 a 18,5 tok/s en k=1 y 7,2 a 7,7 tok/s en k=4 para los cuants), util para planificar capacidad de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si incluye mediciones de calidad de cuantizacion sobre 100 ventanas retenidas de 511 tokens, con divergencia KL de vocabulario completo frente al modelo BF16 (perplejidad BF16: 17,63 en k1 y 16,59 en k4):

| Archivo | PPL vs BF16, k1 / k4 | KL, k1 / k4 | Bytes |
|---|---|---|---|
| Q4_K_M | +0,7% / +0,4% | 0,033 / 0,033 | 2.693.928.384 |
| Q3_K_M | +4,8% / +5,0% | 0,114 / 0,112 | 2.191.726.528 |
| IQ3_XXS-Q8pin | +6,3% / +5,6% | 0,154 / 0,141 | 2.046.210.688 |
| Q3_K_S | +8,5% / +7,6% | 0,167 / 0,156 | 1.939.797.952 |
| IQ2_M-Q8pin | +12,3% / +10,6% | 0,232 / 0,216 | 1.998.459.520 |
| Q2_K | +39,1% / +40,9% | 0,499 / 0,507 | 1.724.789.184 |

Rendimiento de generacion (llama-bench tg128, una GPU AMD de consumo con Vulkan), tokens por segundo en k1 / k4: BF16 13,0 / 6,0; Q4_K_M 17,7 / 7,2; Q3_K_M 18,3 / 7,6; Q3_K_S 18,5 / 7,6; Q2_K 18,4 / 7,7; IQ3_XXS 18,0 / 7,7; IQ2_M 18,0 / 7,5.

## Requisitos de hardware

- VRAM estimada en inferencia: el modelo BF16 completo requiere del orden de 8,2 GB solo para pesos (4,116 pesados en 16 bits), mas KV cache; los cuants GGUF reducen el requisito a 2,69 GB (Q4_K_M), 2,19 GB (Q3_K_M), 2,05 GB (IQ3_XXS-Q8pin), 2,00 GB (IQ2_M-Q8pin), 1,94 GB (Q3_K_S) y 1,72 GB (Q2_K), a los que hay que sumar el espacio de contexto.
- GPU recomendadas: no hay recomendaciones explicitas en la informacion disponible mas alla de que el autor midio una GPU AMD de consumo con Vulkan. Por tamano, los cuants Q3 y Q4 caben en GPUs consumer de 8 GB (RTX 3060, RTX 4060, RTX 3070) y con holgura en 12 GB o mas (RTX 4070 Super, RTX 3090, RTX 4090).
- Cabe en GPU consumer: si, con los cuants Q2 a Q4; el BF16 completo no cabe en GPUs de 8 GB y es marginal en 12 GB.
- Opciones de despliegue: llama.cpp (unica opcion verificada por el autor; los archivos se construyeron y probaron solo con la build `shan18/llama.cpp` en Vulkan, commit `c7a2009584dce855eb7dece379010e89f1ceb521`). Otros runners GGUF como Ollama u otros modos (CUDA, Metal, CPU) podrian funcionar pero no han sido validados por el autor.
- Latencia y throughput: entre 17,7 y 18,5 tokens/s en k=1 y entre 7,2 y 7,7 tokens/s en k=4 para los cuants, medidos con `llama-bench tg128` en una GPU AMD de consumo. BF16 rinde 13,0 / 6,0 tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento reportado |
|---|---|---|---|---|---|
| Dory2.0-4B stock baseline (este repo) | 4.116.202.816 | No disponible | GGUF | OpenMDW 1.1 | PPL/KL de cuantizacion frente a BF16; 17,7-18,5 tok/s en k1 |
| NVIDIA Nemotron-Labs-Dory2.0-4B-BF16 (modelo base) | 4.116.202.816 | No disponible | safetensors BF16 | OpenMDW 1.1 | PPL BF16 17,63 (k1) / 16,59 (k4); 13,0 / 6,0 tok/s |
| Cuants GGUF comunitarios con imatrix ajustada | 4.116.202.816 | No disponible | GGUF | Segun su publicador | No disponible; la model card indica que rinden mejor a igual tamano |
| Otras alternativas de ~4B | No disponible | No disponible | No disponible | No disponible | No disponible |

La model card advierte de que, para uso practico, los cuants comunitarios con matrices de importancia ajustadas probablemente rinden mejor que estos archivos "stock" de igual tamano. No se ofrecen comparaciones con otros modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Estos archivos son deliberadamente "stock": usan el cuantizador estandar de llama.cpp sin matrices de importancia ajustadas en los K-quants, y con tensores fijados a Q8_0 en los IQ. No son la mejor opcion para produccion, solo para reproducibilidad.
- Los dos IQ (IQ3_XXS-Q8pin, IQ2_M-Q8pin) son mas grandes de lo normal porque 466 tensores (546 MB) quedaron sin entradas de imatrix y se fijaron a Q8_0.
- Los archivos fueron construidos y probados solo con una build concreta de un fork de llama.cpp en Vulkan; no hay garantia de comportamiento identico en otras builds o backends.
- El modelo solo declara soporte de ingles; el uso en otros idiomas no esta evaluado.
- Degradacion notable en cuants bajos: Q2_K empeora la perplejidad un +39,1% (k1) y +40,9% (k4) frente a BF16, con KL cercano a 0,5, lo que desaconseja su uso en tareas sensibles a la fidelidad.
- No hay datos de sesgos, tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- La licencia OpenMDW 1.1 impone condiciones especificas de uso y redistribucion; para uso comercial conviene revisar el texto completo en https://openmdw.ai/license/1-1/ antes de desplegar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su creador es un usuario individual, no NVIDIA; la trazabilidad del modelo la da el enlace al repositorio base de NVIDIA.
- No se proporciona longitud de contexto ni datos de entrenamiento del modelo base, lo que limita la planificacion de memoria KV cache y de casos de uso con contexto largo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Freakwinsea/Dory2.0-4B-stock-baseline-GGUF
- Modelo base (NVIDIA): https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Fork de llama.cpp usado: https://github.com/shan18/llama.cpp (commit `c7a2009584dce855eb7dece379010e89f1ceb521`)
