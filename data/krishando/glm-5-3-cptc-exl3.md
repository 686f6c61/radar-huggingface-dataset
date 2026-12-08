# Krishando/GLM-5.3-CPTC-EXL3

## Resumen

GLM-5.3-CPTC-EXL3 es una cuantizacion comunitaria del modelo GLM-5.3 desarrollado por zai-org (Zhipu AI). Se trata de un modelo de lenguaje de tipo Mixture of Experts (MoE) con 743.000 millones de parametros totales y 40.800 millones de parametros activos por token, disenado para generacion de texto, razonamiento y uso de herramientas. Esta version, publicada por el usuario Krishando, aplica una cuantizacion agresiva que reduce el checkpoint a aproximadamente 102,9 GiB, permitiendo ejecutar el modelo completo en un unico dispositivo NVIDIA DGX Spark con 128 GiB de memoria unificada.

La innovacion principal de esta release es la estrategia de cuantizacion selectiva: mientras que las proyecciones de atencion, el indexador disperso DSA, las capas densas, los expertos compartidos, los embeddings y la cabeza de salida se mantienen en FP8 sin perdida mediante el formato ECF8, unicamente los 256 expertos enrutados por capa se comprimen a 1,0 bits por peso con el esquema CPTC K1. Esto preserva la fidelidad del "backbone" del modelo mientras reduce drasticamente el peso de la parte mayoritaria de los parametros.

El resultado es una alternativa practica para investigadores que necesitan ejecutar un modelo de 743B en hardware de un solo nodo sin acceso a clusters multi-GPU. La model card reporta una divergencia KL de 0,454 en todos los tokens frente a la release oficial FP8, con una tasa de concordancia top-1 del 77,07% y una tasa de bucles degenerativos del 0% en pruebas de estres.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion MLA y DSA (DeepSeek Sparse Attention), 78 capas (L00-L77) |
| Parametros totales | 64.409.437.440 (segun safetensors del repo); la model card declara 743B para el modelo base completo |
| Parametros activos | 40.800 millones por token |
| Longitud de contexto | 262.144 tokens (262k) |
| Tipos de cuantizacion | CPTC K1 (1,0 bpw) en expertos enrutados; ECF8 (FP8 sin perdida) en backbone; BF16/FP32 en routers, RMSNorms y sesgos |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | glm-5.3 (other, definida en LICENSE del repo) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

GLM-5.3 es un transformer MoE con 78 capas que emplea atencion MLA (Multi-head Latent Attention) combinada con un indexador disperso DSA (DeepSeek Sparse Attention) para gestionar contextos de hasta 262.144 tokens. Cada capa contiene 256 expertos enrutados mas expertos compartidos, con un total de 743B parametros de los cuales 40,8B se activan por token. Las tres primeras capas (L00-L02) son densas.

Esta release concreta no entrena el modelo desde cero: es una cuantizacion fiel del checkpoint oficial FP8 de zai-org/GLM-5.3. La estrategia de compresion mantiene bit-exactos los componentes sensibles (atencion, indexador, expertos compartidos, embeddings y lm_head) mediante almacenamiento ECF8 con codificacion entropica, y aplica cuantizacion de trellis a 1,0 bpw con transformadas de Hadamard (suh/svh) y adaptadores de bajo rango (rank=64) en las capas L30-L77 sobre los expertos enrutados. No se elimina ni fusiona ningun experto. La model card no detalla la composicion del dataset de entrenamiento original ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento multi-paso con modo de pensamiento configurable (thinking budget entre 1024 y 6144 tokens segun la model card).
- Uso de herramientas y function calling, con una divergencia KL especifica de 0,088 en tool-calls frente al modelo oficial.
- Soporte de agentes y razonamiento encadenado gracias a la ventana de 262k tokens.
- Generacion de codigo y matematicas (evaluado en GSM8K + OpenMathInstruct-2 con 73,3% de acierto).
- Salida estructurada mediante gramatica JSON estricta.
- Capacidad de decodificacion especulativa cuando se combina con el drafter DSpark de la familia REDXIII (no incluido en este repo).

## Casos de uso

- Investigacion en cuantizacion extrema: sirve como referencia para estudiar el impacto de comprimir expertos MoE a 1 bit manteniendo el backbone intacto, con metricas KLD publicadas y reproducibles.
- Despliegue en hardware de un solo nodo: permite ejecutar un modelo de 743B en un DGX Spark de 128 GiB, habilitando experimentos que de otro modo requeririan un cluster multi-GPU.
- Base para post-entrenamiento y LoRA: al ser una cuantizacion fiel sin desplazamiento por post-entrenamiento, es un punto de partida limpio para ajuste fino o destilacion propia.
- Atencion al cliente multilingue (en/zh): la ventana de 262k tokens permite mantener historiales de conversacion extensos y documentacion de referencia en contexto.
- Pipelines de agentes con tool calling: la baja KLD en tool-calls (0,088) y la salida JSON estricta lo hacen adecuado para orquestacion de funciones en produccion.
- Razonamiento matematico y resolucion de problemas: con thinking budget ajustable y 73,3% en GSM8K, util para asistentes de analisis cuantitativo.
- Evaluacion comparativa de fidelidad de cuantizaciones: util para laboratorios que comparan esquemas de compresion (CPTC vs GPTQ vs AWQ) sobre arquitecturas MoE grandes.

## Benchmarks y rendimiento

| Benchmark / metrica | Resultado | Notas |
|---|---|---|
| KLD todos los tokens (vs FP8 oficial) | 0,454 | Sobre 220.209 tokens de evaluacion |
| KLD razonamiento | 0,192 | — |
| KLD tool-call | 0,088 | — |
| Concordancia top-1 | 77,07% | — |
| Top-1 con margen >= 1 | 86,67% | — |
| Tasa de bucles (T=0,8, n=200) | 0 / 200 (0,0%) | Sin repeticiones degenerativas |
| GSM8K + OpenMathInstruct-2 (n=90, T=0,8) | 73,3% (66/90) | 92,2% de parada limpia |
| Estres de estabilidad de bucles (n=200, T=0,8) | 0,0% | — |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 102,9 GiB de checkpoint y 111,3 GiB en ejecucion incluyendo la cache KV a 262k de contexto.
- GPU recomendada: NVIDIA DGX Spark (GB10) con 128 GiB de memoria unificada, unico hardware validado en la model card.
- No cabe en GPUs de consumo convencionales (RTX 4090 con 24 GiB, RTX 5090 con 32 GiB) sin tecnicas adicionales de offloading no documentadas.
- Opciones de despliegue: la model card menciona parametros de sampling y loop-guard, pero no especifica motores concretos (vLLM, llama.cpp, TGI). El formato safetensors y el esquema EXL3 sugieren compatibilidad con runtimes que soporten EXL3, aunque no se confirma en la informacion disponible.
- Latencia y throughput: no disponibles para esta release. La model card remite a la variante REDXIII para numeros de decodificacion especulativa con el drafter DSpark.
- Parametros de sampling recomendados: temperature 0,2, top-p 0,95, loop-guard activado, thinking-budget 6144, gramatica JSON estricta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-CPTC-EXL3 (este) | 743B totales / 40,8B activos | 262k | safetensors, ~103 GiB | glm-5.3 | Hugging Face, comunidad |
| GLM-5.3-REDXIII | 743B totales / 40,8B activos | 262k | safetensors (post-entrenado) | glm-5.3 | Hugging Face, comunidad |
| zai-org/GLM-5.3 (oficial FP8) | 743B totales / 40,8B activos | 262k | FP8 | glm-5.3 | Hugging Face, oficial |

La comparativa con modelos de otros linajes (DeepSeek-V3, Qwen MoE, Llama) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo comunitario no revisado ni respaldado por zai-org ni por los autores del modelo base, segun declara la propia model card.
- La cuantizacion a 1,0 bpw en expertos introduce degradacion medible: KLD de 0,454 y concordancia top-1 del 77,07% frente al FP8 oficial. No es equivalente al modelo original en fidelidad.
- Solo soporta ingles y chino; no hay cobertura documentada de otros idiomas.
- Riesgo de alucinacion inherente al modelo base, potencialmente amplificado por la compresion de expertos.
- La licencia glm-5.3 es de tipo "other"; es necesario revisar el archivo LICENSE antes de cualquier uso comercial.
- El hardware objetivo es muy especifico (DGX Spark GB10); el despliegue en otras plataformas no esta documentado.
- No se han publicado resultados en benchmarks estandar de la industria (MMLU, HumanEval) para esta cuantizacion.
- Las metricas de fidelidad (KLD, top-1) son autoevaluadas por el autor de la cuantizacion y no han sido verificadas de forma independiente.
- El modelo base declara 743B parametros, pero el safetensors del repo reporta 64,4B; esta discrepancia debe tenerse en cuenta al planificar recursos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Krishando/GLM-5.3-CPTC-EXL3
- Variante post-entrenada REDXIII: https://huggingface.co/Krishando/GLM-5.3-REDXIII
- Drafter especulativo DSpark: https://huggingface.co/Krishando/GLM-5.3-REDXIII-DSpark
- Modelo base oficial: https://huggingface.co/zai-org/GLM-5.3
