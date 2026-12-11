# Krishando/GLM-5.3-CPTC-EXL3

## Resumen

GLM-5.3-CPTC-EXL3 es una cuantización comunitaria del modelo GLM-5.3 desarrollado por Zhipu AI (zai-org). Se trata de un transformer de arquitectura MoE (mixture of experts) con 743.000 millones de parámetros totales y 40.800 millones activos por token, que conserva los 256 expertos enrutados por capa sin poda ni fusión. La versión aquí descrita es la variante "faithful base quant" de la familia REDXIII publicada por Krishando, que comprime únicamente los expertos MoE a 1,0 bpw mediante el esquema CPTC K1 (trellis de 1 bit con adaptadores de bajo rango y transformadas de Hadamard), manteniendo el backbone de atención, indexador disperso, capas densas, embeddings y cabecera de salida en ECF8 (FP8 con codificación entrópica sin pérdida).

El objetivo de esta cuantización es hacer viable el despliegue del modelo completo en un único dispositivo de 128 GiB de memoria unificada, concretamente una NVIDIA DGX Spark (GB10), preservando la ventana de contexto nativa de 262.144 tokens. Frente a la versión post-entrenada REDXIII, esta variante CPTC-EXL3 prioriza la fidelidad token a token respecto a la publicación oficial en FP8, con una KLD global de 0,454 y un 77,07% de acuerdo top-1 sobre aproximadamente 220.000 tokens de evaluación.

La relevancia actual reside en que demuestra que un modelo de 743B puede servirse en hardware de sobremesa profesional con contexto completo, a costa de un throughput de decodificación moderado (del orden de 13-19 tok/s) y de una ligera degradación en la distribución de probabilidades respecto al original. Es una pieza pensada para evaluación e investigación, no para producción de alta concurrencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención MLA y indexador disperso DSA (glm_moe_dsa) |
| Parametros totales | 64.409.437.440 (según safetensors del repo); 743B según la model card del autor |
| Parametros activos | 40,8B por token (dato de la model card) |
| Longitud de contexto | 262.144 tokens (262k) |
| Tipos de cuantizacion | CPTC K1 (1,0 bpw) en expertos enrutados; ECF8 (FP8 sin pérdida) en backbone; BF16/FP32 en routers, norms y sesgos; BF16 en embeddings y lm_head |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | glm-5.3 (license: other, con enlace a LICENSE en el repo) |
| Formato de pesos | safetensors (repo de 126,0 GB; checkpoint activo ~102,9 GiB) |

## Arquitectura y entrenamiento

El modelo base GLM-5.3 emplea una arquitectura MoE con atención MLA (multi-head latent attention) y un indexador disperso DSA que selecciona dinámicamente las claves y valores relevantes para cada consulta, lo que permite sostener contextos de 262k tokens con un coste de atención subcuadrático en la práctica. Cada capa conserva 256 expertos enrutados, además de expertos compartidos y tres capas densas iniciales (L00-L02). La cuantización de Krishando mantiene bit-exactos todos los componentes sensibles (proyecciones de atención q_a, q_b, kv_a, kv_b, o_proj; indexador DSA con wq_b, wk y weights_proj; expertos compartidos; capas densas; embeddings y lm_head) mediante almacenamiento ECF8, y comprime exclusivamente los 256 expertos enrutados de las capas L03-L77 a 1,0 bpw con trellis CPTC K1, transformadas de Hadamard suh/svh y adaptadores de bajo rango (rank=64) en las capas L30-L77.

No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La model card no documenta el proceso de post-entrenamiento del GLM-5.3 original, únicamente el proceso de cuantización y las mediciones de fidelidad de la variante comunitaria. La innovación técnica destacable de esta release es el esquema de compresión híbrido ECF8 + CPTC K1, que permite reducir el checkpoint de 743B a ~102,9 GiB manteniendo cero poda de expertos, y el uso de un drafter especulativo emparejado (DSpark de 3 capas) que acelera la decodificación con una tasa de aceptación de hasta el 71-81% en edición de código.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 262.144 tokens.
- Razonamiento de varios pasos y modo de pensamiento (la model card mide "reasoning KLD" específicamente, lo que indica soporte de cadenas de razonamiento).
- Tool calling y function calling, con métricas de fidelidad específicas para tool-call KLD (0,088 en esta variante).
- Soporte de agentes y razonamiento multi-paso, con cierre de tool-calls en streaming verificado en vivo.
- Capacidades de código: la model card reporta aceptación especulativa del 71-81% en edición de código.
- Capacidades multilingües limitadas a inglés y chino según los metadatos del modelo.
- Decodificación especulativa mediante drafter emparejado DSpark de 3 capas (2,58 tokens aceptados esperados en modo greedy, 2,43 a T=1,0).
- No se documentan capacidades de visión ni audio en la información disponible.

## Casos de uso

- Evaluación de fidelidad de cuantizaciones: investigadores que necesiten medir el impacto de esquemas de compresión agresivos (1,0 bpw) sobre un modelo de 743B pueden usar esta variante como referencia "faithful base quant" y comparar su KLD (0,454) frente a alternativas post-entrenadas.
- Despliegue en hardware de memoria unificada limitada: el modelo cabe en una DGX Spark de 128 GiB con contexto completo de 262k, lo que permite servir un modelo de clase 743B en un único dispositivo sin clúster multi-GPU.
- Procesamiento de documentos largos: con 262k tokens de contexto y prefill de 49.907-57.264 tok/s en prefijos cálidos de 16k, es adecuado para analizar contratos, informes o bases de código extensas en una sola pasada.
- Asistencia de código en local: la tasa de aceptación especulativa del 71-81% en ediciones de código y el throughput de 15,2-19,7 tok/s en tareas de coding lo hacen viable para autocompletado y edición asistida en un entorno de desarrollo aislado.
- Agentes con tool calling: el soporte de function calling con KLD de 0,088 y el cierre de tool-calls en streaming verificado permiten construir agentes que invocan APIs externas en flujos multi-paso.
- Investigación en decodificación especulativa: el drafter DSpark emparejado y las métricas de aceptación publicadas sirven como banco de pruebas para estudiar el equilibrio entre velocidad y fidelidad en modelos MoE cuantizados.
- Experimentación con contextos extremos: el benchmark de escalado (512, 2k, 16k, 65k, 131k) con 0 errores hasta 131k permite validar técnicas de atención dispersa y caché de prefijos en producción.

## Benchmarks y rendimiento

Datos medidos por el autor sobre la variante REDXIII y la CPTC-EXL3 comparadas con la publicación oficial en FP8:

| Checkpoint | KLD global | KLD razonamiento | KLD tool-call | Acuerdo top-1 | Top-1 confiado (margen >= 1) | Tasa de bucle (T=0,8, n=200) |
|---|---|---|---|---|---|---|
| GLM-5.3 oficial FP8 | 0,000 | 0,000 | 0,000 | 100,0% | 100,0% | no disponible |
| GLM-5.3-CPTC-EXL3 (220.209 tok) | 0,454 | 0,192 | 0,088 | 77,07% | 86,67% | 0/200 (0,0%) |
| GLM-5.3-REDXIII (199.440 tok) | 0,472 | 0,150 | no disponible | 76,39% | 85,97% | no disponible |

Rendimiento en una DGX Spark (GB10, 128 GiB UMA) a contexto 262k:

| Carga | Decodificación (tok/s) | Prefill (tok/s) | TTFT |
|---|---|---|---|
| Suite de 6 prompts (320 tok/prompt, 262k) | 14,29 (T=0,2) / 14,35 (T=0,0) / 13,53 (T=1,0) | no disponible | 0,72-1,47 s |
| Prompt corto en frío (15-24 tok) | 11,2-15,2 | no disponible | 0,20-0,34 s |
| Coding (T=1,0) | 15,2-19,7 | 49-120 | 0,89-1,54 s |
| Multi-turno cálido 2k | 10,2-15,3 | 5.138-6.811 | 0,29-0,38 s |
| Multi-turno cálido 16k | 13,3-19,8 | 49.907-57.264 | 0,28-0,32 s |
| Escalado de contexto (512/2k/16k/65k/131k) | 16,8 / 13,3 / 16,0 / 14,5 / 12,9 | 279 / 439 / 496 / 485 / 441 | 297,2 s a 131k |

Comparativa de suites de evaluación a 262k (tres niveles de servicio):

| Suite | CPTC/REDXIII (1x Spark, 1,0 bpw) | mixed-K-EXL3 (2x Spark, 2,15 bpw) | Flash-FP4 (2x Spark, 320B/18B) |
|---|---|---|---|
| core (bugs ex-oracle) | 17/20 (85,0%) | 22/23 (95,7%) | 21-23/23 (91-100%) |
| tool_calling | 4/5 | 5/5 | 5/5 |

## Requisitos de hardware

- VRAM/memoria: el checkpoint ocupa ~102,9 GiB y en ejecución con caché KV de 262k alcanza ~111,3 GiB. Requiere un dispositivo con al menos 128 GiB de memoria unificada o VRAM.
- GPU recomendadas: NVIDIA DGX Spark (GB10, 128 GiB UMA), que es el objetivo declarado y el hardware sobre el que se midieron los datos. No se documenta funcionamiento en A100 (80 GiB) ni H100 (80 GiB) por insuficiencia de memoria para el contexto completo.
- GPU de consumo: no cabe en ninguna GPU de consumo actual (RTX 4090 con 24 GiB, RTX 5090 con 32 GiB) sin offloading a RAM del sistema, lo que degradaría severamente el throughput.
- Opciones de despliegue: el autor reporta un servidor propio con captura de grafo CUDA, caché de prefijos en NVMe y decodificación especulativa con el drafter DSpark. No se mencionan vLLM, llama.cpp, Ollama ni TGI como soportados para este formato CPTC/ECF8, que requiere un runtime específico.
- Latencia y throughput: decodificación de 10,2-19,8 tok/s según carga; prefill de 279-496 tok/s en frío y hasta 57.264 tok/s con prefijo cálido de 16k; TTFT de 0,20-1,54 s en la mayoría de cargas y 297,2 s para prefill completo de 131k en frío.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-CPTC-EXL3 (este) | 743B totales / 40,8B activos | 262k | 1,0 bpw expertos + ECF8 backbone | glm-5.3 | Hugging Face, comunidad |
| GLM-5.3-REDXIII | 743B totales / 40,8B activos | 262k | 1,0 bpw + post-entrenamiento | glm-5.3 | Hugging Face, comunidad |
| GLM-5.3-mixed-K-EXL3 | 743B totales / 40,8B activos | 262k | 2,15 bpw | glm-5.3 | Hugging Face, comunidad; requiere 2x Spark |
| GLM-5.3-Flash-FP4 | 320B totales / 18B activos | 262k | FP4 | glm-5.3 | Hugging Face, comunidad; requiere 2x Spark |

La variante CPTC-EXL3 ofrece la mayor fidelidad global (KLD 0,454) entre las alternativas de 1 bpw, mientras que REDXIII mejora el razonamiento (KLD 0,150) a costa de un KLD global ligeramente superior. Las variantes de 2,15 bpw y Flash-FP4 obtienen mejores resultados en las suites de evaluación (95,7% y 91-100% en core) pero requieren dos dispositivos Spark.

## Limitaciones y advertencias

- Degradación de fidelidad medible: KLD global de 0,454 y acuerdo top-1 del 77,07% respecto al FP8 oficial implican que aproximadamente una de cada cuatro predicciones top-1 difiere del modelo original.
- Pérdida de rendimiento en tareas de razonamiento y core: la suite core cae al 85,0% frente al 95,7% de la variante de 2,15 bpw, y el tool_calling al 4/5 frente al 5/5 de las alternativas.
- Throughput bajo: 10-20 tok/s de decodificación limita su uso a escenarios de un solo usuario o evaluación, no a producción con concurrencia.
- Idiomas limitados: solo inglés y chino; no hay soporte declarado de castellano ni de otros idiomas.
- Licencia restrictiva: license: other con nombre glm-5.3; es necesario revisar el archivo LICENSE del repositorio antes de cualquier uso comercial. La model card indica explícitamente que ni los proyectos ni los autores acreditados han revisado ni respaldado esta release.
- Riesgo de alucinación: no se documentan evaluaciones de veracidad factual; la cuantización agresiva de expertos puede amplificar derivas en dominios poco representados.
- Dependencia de runtime específico: el formato CPTC/ECF8 no es compatible con los runners estándar (llama.cpp, vLLM, TGI, Ollama), lo que limita la portabilidad.
- Memoria ajustada: en la DGX Spark quedan 1,2-2,0 GiB de MemAvailable tras el prefill de 16k, lo que deja poco margen para picos de caché KV o procesos concurrentes.
- Sin datos de sesgos: la información disponible no incluye evaluaciones de sesgo demográfico, toxicidad ni robustez adversarial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Krishando/GLM-5.3-CPTC-EXL3
- Modelo base: https://huggingface.co/zai-org/GLM-5.3
- Variante post-entrenada REDXIII: https://huggingface.co/Krishando/GLM-5.3-REDXIII
- Drafter especulativo DSpark: https://huggingface.co/Krishando/GLM-5.3-REDXIII-DSpark
- Licencia del modelo: https://huggingface.co/Krishando/GLM-5.3-CPTC-EXL3/blob/main/LICENSE
- Papers, blogs, repos y demos adicionales: no disponible en la información proporcionada.
