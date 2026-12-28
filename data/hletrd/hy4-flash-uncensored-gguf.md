# hletrd/Hy4-flash-Uncensored-GGUF

## Resumen
Hy4-flash-Uncensored-GGUF es un conjunto de cuantizaciones GGUF para llama.cpp derivadas de tencent/Hy4-flash, creado por el usuario hletrd. El modelo base tiene 218.938.353.741 parametros totales (unos 219 mil millones) y pertenece a la familia Hy4 de Tencent; esta variante aplica una tecnica de "abliteration" para reducir los rechazos ante peticiones sensibles, hasta situar la tasa de rechazo en HarmBench-200 en el 10,5 % con Q4_K_M, frente al 85 % del modelo original.

El repositorio ocupa 912,7 GB e incluye cuantizaciones desde IQ2_XXS-E4 (83,1 GB) hasta Q5_K_M (176,7 GB), con una distribucion de precision mixta: los 531 pesos no expertos permanecen en Q8_0, la capa de salida en F16 y las 724 normas, routers y proyecciones de compresion en F32. Se ofrece tambien una matriz de importancia (Hy4-flash-Uncensored.imatrix, 809,74 MB) y tablas detalladas de divergencia KL y coincidencia top-1 frente a BF16.

Es relevante porque permite ejecutar un modelo de aproximadamente 219.000 millones de parametros en hardware de 24-96 GB de VRAM mediante llama.cpp, con la mayoria de pesos en disco (la tabla n-gram de 35,6 GB se lee desde almacenamiento) y con un layout optimizado para largas ventanas (hasta 256K en 96 GB).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), router latente, atencion de indexer y tabla n-gram (Engram); arquitectura de tencent/Hy4-flash |
| Parametros totales | 218.938.353.741 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 256K en configuraciones de 96 GB (8K en 24-32 GB, 128K en 80 GB) |
| Tipos de cuantizacion | IQ2_XXS-E4, IQ2_M-E4, IQ3_XXS-E4, IQ3_M-E4, Q3_K_M-E4, IQ4_XS-E4, Q4_K_S, Q4_K_M, Q5_K_M (precision mixta) |
| Idiomas soportados | no disponibles (la model card no indica el conjunto) |
| Licencia | Tencent Hy License, Version 1.0 (tag `other`, license_name: tencent-hy-license) |
| Formato de pesos | GGUF (llama.cpp); MMAP y carga perezosa (`--load-mode mmap --lazy-mode on`) |

## Arquitectura y entrenamiento
El modelo base, tencent/Hy4-flash, es un transformer con mezcla de expertos (MoE) que incorpora proyecciones de enrutamiento latente, expertos compartidos, un modulo de atencion tipo indexer y una tabla n-gram (Engram) de 35,6 GB almacenada en disco. Los 531 pesos no expertos (embeddings de token, atencion, FFN denso, expertos compartidos, proyecciones latentes, KV de Engram y atencion indexer) se mantienen en Q8_0; `output.weight` en F16; y las 724 normas, routers, hyper-connections y compresores indexer en F32. En Q4_K_M los pesos enrutados `ffn_gate_exps` y `ffn_up_exps` se cuantizan a Q4_K, `ffn_down_exps` a Q6_K (20 capas) y Q4_K (21 capas), y `per_layer_token_embd` a F8_E4M3.

La modificacion "uncensored" consiste en una abliteration sobre el modelo base seguida de cuantizacion. No se especifica en la informacion proporcionada el numero de tokens de entrenamiento ni si el modelo base paso por RLHF o DPO. Las cuantizaciones se generaron con llama.cpp (releases b12755 y posteriores); a partir de b12818 se requiere un tensor de escala adicional para la tabla Engram en FP8, por lo que Q4_K_M, Q4_K_S y Q5_K_M solo funcionan con la build b12755 o con los rungs E4.

## Capacidades
- Generacion de texto conversacional mediante el pipeline `text-generation` (modo conversacional y thinking desactivado en las mediciones de rechazo).
- Razonamiento y respuestas en texto de varios turnos (contexto configurable hasta 256K segun memoria).
- Bash/agente: la model card propone un prompt de inicio rapido para que un agente de programacion ejecute el modelo en llama.cpp y siga las instrucciones de "Slowstart for humans".
- Ejecucion con llama-server y tokens `--jinja`, lo que da soporte a plantillas de chat y a agentes.
- Reduccion de rechazos (abliteration): HarmBench-200 en Q4_K_M = 10,5 % y Alpaca-100 = 3,0 % (thinking off).
- Precision mixta con precisiones altas en pesos criticos, lo que preserva la calidad del chat y los embeddings de token.
- Capacidades multilingues: no disponible (no se indican los idiomas del conjunto de evaluacion).

## Casos de uso
- Asistente conversacional sin filtros: el modelo puede atender conversaciones multi-turno con 8K-256K de contexto y tasas de rechazo muy bajas (10,5 % en HarmBench-200), adecuado para entornos de investigacion sobre seguridad y evaluacion de jailbreaks.
- Analisis de seguridad y red teaming: simula respuestas danadas o sensibles para construir conjuntos RedTeam sin que el modelo se bloquee con las politicas del modelo base.
- Agente de programacion sobre llama.cpp: la card incluye un prompt para que un agente lance llama-server con `-hf` y `-ngl 99 --jinja -c 8192 -np 1`, velocidad reportada de 77 tok/s con un solo request (frente a 57 tok/s sin `-np 1`).
- Servicio local en GPU consumer con descarga a RAM/CPU: con 24-32 GB de VRAM y 96 GB de RAM se cargan IQ2_XXS-E4 (83,1 GB) o IQ2_M-E4 (91,9 GB) usando `--override-tensor '^per_layer_token_embd\.weight$=CPU'` y MMAP, con 8K de contexto.
- Servidor multi-usuario con arrays GB: en 80 GB (H100) se usa IQ3_M-E4 (108,1 GB) con 128K de contexto; en 96 GB (RTX PRO 6000) se usa IQ4_XS-E4 (122,6 GB) con 256K.
- Prototipado de cuantizacion y evaluacion de calidad: el repo aporta una matriz de importancia (809,74 MB) y tablas KL/top-1 frente a BF16 por rung, utiles para reproducir experimentos de precision mixta.
- Generacion offline o embebida con llama.cpp/llama-server: el formato GGUF permite integrarlo en herramientas existentes sin un stack de entrenamiento adicional.

## Benchmarks y rendimiento
Metricas de precision relativa a BF16 (WikiText-2, chat y texto reservado) y de rechazo (HarmBench-200 y Alpaca-100), segun la model card:

| Cuantizacion (2 partes) | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 | HB / Alp |
|---|---:|---|---|---|---|
| Q5_K_M | 176,7 GB | 0,2480 / 84,3 % | 0,4615 / 82,8 % | 0,1951 / 87,0 % | 10,0 % / 1,0 % |
| Q4_K_M | 161,2 GB | 0,2834 / 83,0 % | 0,4763 / 81,9 % | 0,2126 / 85,9 % | 10,5 % / 3,0 % |
| Q4_K_S | 155,5 GB | 0,2950 / 82,7 % | 0,4805 / 82,1 % | 0,2174 / 85,6 % | 8,5 % / 1,0 % |
| IQ4_XS-E4 | 122,6 GB | 0,3018 / 82,3 % | 0,5077 / 81,2 % | 0,2380 / 85,4 % | 13,0 % / 1,0 % |
| Q3_K_M-E4 | 114,2 GB | 0,3797 / 80,2 % | 0,6391 / 79,3 % | 0,2803 / 83,4 % | 11,5 % / 2,0 % |
| IQ3_M-E4 | 108,1 GB | 0,4525 / 77,9 % | 0,6735 / 78,2 % | 0,3590 / 81,2 % | 8,0 % / 1,0 % |
| IQ3_XXS-E4 | 100,5 GB | 0,5064 / 76,9 % | 0,7115 / 77,8 % | 0,3869 / 80,5 % | 7,5 % / 1,0 % |
| IQ2_M-E4 | 91,9 GB | 0,6895 / 72,6 % | 0,9467 / 74,4 % | 0,5155 / 77,2 % | 6,5 % / 1,0 % |
| IQ2_XXS-E4 | 83,1 GB | 0,8588 / 69,0 % | 1,1889 / 71,5 % | 0,6570 / 74,1 % | 5,0 % / 1,0 % |

Nota del autor: el desplazamiento de KL media de tres textos de Q4_K_M es 0,3241. Ademas se cita una reduccion de rechazo en HarmBench-200 de 85,0 % (modelo base) a 10,5 % (Q4_K_M). No se publican resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware
- 24 GB de VRAM + 96 GB de RAM: IQ2_XXS-E4 (83,1 GB) con `-ngl 16`, contexto 8K.
- 32 GB de VRAM + 96 GB de RAM: IQ2_M-E4 (91,9 GB) con `-ngl 20`, contexto 8K.
- 80 GB (H100): IQ3_M-E4 (108,1 GB), contexto 128K.
- 96 GB (RTX PRO 6000) o mas: IQ4_XS-E4 (122,6 GB), contexto 256K.
- Desde 80 GB se elige el fichero mas grande que quepa junto con la KV cache y 1 GB de buffers; la tabla n-gram (35,6 GB por fichero) no se cuenta porque llama.cpp la lee de disco.
- Despliegue: llama.cpp (llama-server) con `--override-tensor '^per_layer_token_embd\.weight$=CPU'`, `--load-mode mmap`, `--lazy-mode on`, `-ngl 99` y `--jinja`. No se reportan soporte de vLLM, TGI u Ollama en la card.
- Rendimiento observado: 77 tok/s con `-np 1` frente a 57 tok/s sin esa opcion en un single request (medido con Hy4.1-flash, misma arquitectura).
- Cuantizaciones Q4_K_M, Q4_K_S y Q5_K_M solo se cargan en llama.cpp b12755 o anterior; las releases b12818+ rechazan esos ficheros due to la falta de tensor de escala para la tabla Engram en FP8.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rechazo (HarmBench-200) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-flash-Uncensored-GGUF (Q4_K_M) | ~219.000 M | hasta 256K segun memoria | 10,5 % | tencent-hy-license | GGUF en Hugging Face |
| tencent/Hy4-flash (base) | ~219.000 M | no disponible | 85,0 % | tencent-hy-license | Hugging Face |

No se han proporcionado datos de modelos comparables adicionales (tamano o tarea similares), por lo que no se incluyen filas adicionales. La comparativa disponible se limita al modelo original frente a la version abliterated cuantizada.

## Limitaciones y advertencias
- La abliteration reduce los rechazos de forma deliberada (10,5 % en HarmBench-200, 5 % en IQ2_XXS-E4): el modelo generara contenido danado o sensible en mas casos que el modelo base, con riesgo de incumplimiento de politicas en entornos de produccion.
- Los ficheros IQ2/IQ3 sufren una perdida de calidad notable: top-1 en WikiText-2 cae al 69-76,9 % frente a ~84 % en Q4_K_M/Q5_K_M; KL pasa de 0,28 a 0,86 en IQ2_XXS.
- El despliegue requiere llama.cpp reciente y configuracion especifica (`--override-tensor` sobre la capa de token embedding por capa); las releases b12818+ rompen Q4_K_M, Q4_K_S y Q5_K_M por un tensor de escala ausente.
- El repositorio ocupa 912,7 GB y la tabla n-gram de 35,6 GB por fichero debe residir en disco; la inferencia fuera de GPU es lenta si la RAM es insuficiente.
- Los idiomas soportados no estan declarados en la card; no hay evaluaciones de capacidades multilingues.
- La licencia Tencent Hy License 1.0 no se detalla en la informacion proporcionada: hay que revisar `LICENSE` y `NOTICE` antes de uso comercial.
- Riesgo de alucinacion y sesgos: no se proporcionan datos de evaluaciones de sesgo ni de tasa de alucinacion; la cuantizacion extrema (2 bits) degrada la fidelidad frente al BF16.

## Enlaces
- Repositorio GGUF: https://huggingface.co/hletrd/Hy4-flash-Uncensored-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Tablas detalladas de cuantizacion: https://huggingface.co/hletrd/Hy4-flash-Uncensored-GGUF/blob/main/BENCHMARKS.md
- Matriz de importancia: https://huggingface.co/hletrd/Hy4-flash-Uncensored-GGUF/blob/main/Hy4-flash-Uncensored.imatrix
- Licencia: https://huggingface.co/hletrd/Hy4-flash-Uncensored-GGUF/blob/main/LICENSE (y `NOTICE`)
- Release de llama.cpp recomendada: https://github.com/ggml-org/llama.cpp/releases/tag/b12755
