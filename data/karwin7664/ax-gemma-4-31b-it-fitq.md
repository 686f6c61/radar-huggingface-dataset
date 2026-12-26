# karwin7664/AX-Gemma-4-31B-it-FITQ

## Resumen
AX-Gemma-4-31B-it-FITQ es un repositorio de pesos cuantizados en formato GGUF del modelo Google Gemma 4 31B instruct, publicado por el usuario karwin7664 para su uso con el motor de inferencia AmpereXceed-Dense (`axd`), del ecosistema CUDAXceed. No se trata de un modelo entrenado desde cero, sino de una conversión directa del modelo oficial `google/gemma-4-31B-it` mediante el cuantizador trellis FITQ (FITQ 1.0 / FITQ-128), con 30.697.345.340 parámetros en los metadatos del Hub y un tamaño total del repositorio de 28,5 GB.

El interés del repositorio reside en ofrecer variantes cuantizadas de baja precisión (FITQ_T3, FITQ_T3P5 y FITQ_T4) pensadas para ejecutarse en GPUs Ampere (A100, RTX 30, CMP 170HX), con soporte nativo en el fork correspondiente, e incluir un drafter de decodificación especulativa (DFlash, 5 capas, bloque 16) empaquetado junto con los pesos principales. Esto permite montar generación acelerada con verificación sin pérdida en GPUs de 12 a 24 GB.

La relevancia es práctica: permite ejecutar un modelo denso de ~31B con cuantización agresiva y decodificación especulativa en hardware Ampere asequible o de centro de datos, usando un stack CUDA alternativo a llama.cpp/vLLM. El proyecto es de autor individual, con 1.786 descargas y 0 likes en el momento de redactar esta ficha, y advertencia clara: la información disponible sobre arquitectura interna, tokens de entrenamiento o benchmarks comparativos es escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelo base Gemma 4 31B IT, denso; cuantización con trellis FITQ, según el README: LocalFFN, Attn/GlobFFN y Head con distintos niveles FITQ) |
| Parametros totales | 30.697.345.340 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso; el repositorio usa el tag `amperexceed-dense`) |
| Longitud de contexto | No disponible de forma explícita; el ejemplo de arranque usa `--ctx 32768` |
| Tipos de cuantizacion | FITQ_T3, FITQ_T3P5 y FITQ_T4 (trellis, FITQ 1.0 / FITQ-128); drafter en FITQ_T4 |
| Idiomas soportados | No disponibles de forma explícita (el README valida generación coherente en inglés y coreano; el modelo base Gemma es multilingüe) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (compatible con `axd`, no con llama.cpp/vLLM según la documentación disponible) |

## Arquitectura y entrenamiento
El repositorio no incluye información sobre el entrenamiento del modelo base: no se detallan número de tokens, composición del dataset ni si Gemma 4 31B IT usó RLHF o DPO. Lo único indicado es que es una conversión directa de `google/gemma-4-31B-it` oficial a GGUF mediante FITQ, una cuantización de tipo trellis con niveles T3, T3P5 y T4.

La parte técnica propia del repositorio es la cuantización heterogénea: se aplica FITQ_T3 al bloque LocalFFN, FITQ_T3P5 a Attn/GlobFFN y, en la variante superior, FITQ_T4 a Attn/GlobFFN/Head. El drafter de 5 capas y tamaño de bloque 16 (con SQNR de 21,59 dB en T4) se incluye como archivo separado para decodificación especulativa con verificación sin pérdida. No se documenta si el modelo base usa attention lineal, sliding window u otras innovaciones de Gemma 4.

## Capacidades
- Generación de texto en inglés y coreano coherente según verificación del autor (ampliables al multilingüismo del modelo base Gemma, sin confirmación explícita).
- Decodificación especulativa con drafter incluido (DFlash 5 capas, B=16) con verificación sin pérdida.
- Ejecución nativa en GPU NVIDIA Ampere mediante el motor AmpereXceed-Dense (`axd`) o el hub unificado CUDAXceed; soporte indicado en forks Volta, Turing, Ada y Blackwell como compatibles.
- Soporte de servidor HTTP local mediante `axd serve --model ... --port 8080`.
- Compatibilidad de endpoint indicada en las etiquetas del Hub (`endpoints_compatible`).
- Capacidades de tool calling, agentes, visión, audio o modo razonamiento: no disponibles en la información del repositorio (el modelo base Gemma 4 31B IT podría tenerlas, pero no se documentan aquí).

## Casos de uso
- Servidor de chat local de largo contexto: `axd serve` expone un endpoint HTTP compatible y permite ventanas de 32.768 tokens, adecuado para asistentes de desarrollo en estaciones de trabajo con A100 o RTX 3090.
- Generación de código en GPU Blackwell/Ampere de gama alta (24 GB o centro de datos): la combinación T3P5_T4 más DFlash reporta 151,52 tok/s en V100 con `sparkDash EN Code` a temperatura 0 y E[τ]=9,81, lo que resulta útil para autocompletado y pipelines de generación de código interactivos.
- Despliegue en GPUs de 12 GB: la variante `fitq_t3` (12,05 GiB) está pensada para RTX 3060 12GB en modo "3-Way Hybrid" o para 16 GB en VRAM completa, útil en pruebas y prototipos en hardware de consumo.
- Evaluación de un stack CUDA alternativo (CUDAXceed) sobre los mismos pesos que el ecosistema estándar (llama.cpp/vLLM), aprovechando los checksums en `SHA256SUMS.txt` para validar integridad.
- Servicios de generación de prosa en coreano o inglés con verificación sin pérdida: la configuración con DFlash reporta 33,75 tok/s en V100 con prosa coreana (E[τ]=2,22), útil para prototipos de bajada de latencia sin cambiar la distribución de salida.
- Punto de partida para estudios de cuantización trellis (FITQ): el repositorio incluye tres niveles con tamaños (12,05 GiB, 13,75 GiB, 756 MiB) que permiten comparar precisión/velocidad entre configuraciones sobre el mismo base model.

## Benchmarks y rendimiento
Solo hay datos del README (best-of-3, `sparkDash EN` y `sparkDash-KO`, temperatura 0, GPU V100):

| Configuración | Suite | Temp | Throughput | E[tau] |
|---|---|---|---|---|
| V100 · FITQ_T3P5_T4 + DFlash | sparkDash EN Code | 0,0 | 151,52 tok/s | 9,81 (sin pérdida) |
| V100 · FITQ_T3P5_T4 + DFlash | sparkDash-KO Prose | 0,0 | 33,75 tok/s | 2,22 (sin pérdida) |
| DFlash 5L B=16 · FITQ_T4 | Drafter | - | - | SQNR 21,59 dB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ni comparativas numéricas con otras cuantizaciones.

## Requisitos de hardware
- VRAM estimada: 12,05 GiB para `gemma4_31b_it_fitq_t3.gguf`; 13,75 GiB para `gemma4_31b_it_fitq_t3p5_t4.gguf`; 756 MiB adicionales para el drafter DFlash. Tamaño total del repo: 28,5 GB.
- GPUs objetivo del autor: Ampere (A100, CMP 170HX, RTX 30) como objetivo primario; compatibles indicados: Volta (V100, Titan V), Turing (Quadro RTX 6000/8000, RTX 2080 Ti, T4), Ada (RTX 40, L40S, RTX 6000 Ada) y Blackwell (RTX PRO 6000, RTX 50, DGX Spark).
- Consumo: cabe en consumer GPU de 16 GB o superior con la variante T3; la variante T3P5_T4 encaja en RTX 3090 24 GB y A100 en VRAM completa.
- Despliegue: exclusivamente mediante `axd` (AmpereXceed-Dense) o los forks CUDAXceed correspondientes; no se menciona soporte en llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput reportados: 151,52 tok/s (código EN) y 33,75 tok/s (prosa KO) en V100 con la configuración T3P5_T4 + DFlash, temperatura 0.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Formato | Rendimiento documentado |
|---|---|---|---|---|---|
| AX-Gemma-4-31B-it-FITQ | 30,7B densos | 32.768 (ejemplo de arranque) | gemma | GGUF (FITQ) | 151,52 tok/s EN / 33,75 tok/s KO en V100 |
| google/gemma-4-31B-it (base) | 31B densos | no disponible | gemma | safetensors (según repo oficial) | no disponible |
| z-lab/gemma-4-31B-it-DFlash (drafter) | 5 capas, bloque 16 | - | no disponible | GGUF FITQ_T4 | SQNR 21,59 dB |
| Alternativas GGUF estándar de Gemma 31B | ~31B | no disponible | gemma | GGUF (llama.cpp) | no disponible en esta búsqueda |

No se dispone de comparativas numéricas frente a cuantizaciones GGUF estándar de Gemma 4 31B en la información proporcionada.

## Limitaciones y advertencias
- Repositorio de autor individual (karwin7664) con 0 likes y 1.786 descargas; la verificación declarada por el autor no equivale a auditoría independiente.
- El motor requerido (`axd`/CUDAXceed) es un stack CUDA propio con forks por generación de GPU; no es compatible con los runtimes estándar (llama.cpp, vLLM, TGI) según la documentación disponible, lo que limita la portabilidad.
- El cuantizador FITQ trellis en niveles T3/T3P5/T4 no está ampliamente contrastado; la pérdida de calidad frente al bfloat16 no está cuantificada salvo por el SQNR del drafter.
- La licencia Gemma impone obligaciones específicas de uso, atribución y restricciones de uso prohibido; revisar antes de uso comercial.
- No se confirma en el repo el soporte de tool calling, agentes, visión u otras capacidades del base model; no asumirlas sin verificar con el modelo oficial.
- Riesgo de alucinación propio del modelo base no mitigado; la cuantización trellis puede ampliar errores en dominios poco representados.
- El idioma de servicio validado por el autor es inglés y coreano; el comportamiento en español no está verificado en esta ficha.

## Enlaces
- Hugging Face: https://huggingface.co/karwin7664/AX-Gemma-4-31B-it-FITQ
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Drafter DFlash: https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork AmpereXceed-Dense: https://github.com/wjsghk7664/AmpereXceed-Dense
- Setup e simulador GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X: https://x.com/CudaXceed
- Sponsors: https://github.com/sponsors/wjsghk7664
- Forks compatibles: https://github.com/wjsghk7664/VoltaXceed-Dense, https://github.com/wjsghk7664/TuringXceed-Dense, https://github.com/wjsghk7664/AdaXceed-Dense, https://github.com/wjsghk7664/BlackwellXceed-Dense
- Cuantizador: https://github.com/wjsghk7664/fitq-Volta
