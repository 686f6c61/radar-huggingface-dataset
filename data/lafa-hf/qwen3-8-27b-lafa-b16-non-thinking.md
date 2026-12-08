# lafa-hf/Qwen3.8-27B-LAFA-b16-non-thinking

## Resumen

Qwen3.8-27B-LAFA-b16-non-thinking es un modelo borrador (draft model) especializado en decodificación especulativa para el modelo objetivo Qwen/Qwen3.8-27B. Lo desarrolla el usuario lafa-hf y no es un modelo de lenguaje autónomo: su función es proponer bloques de 16 tokens que el modelo objetivo verifica, acelerando así la inferencia sin alterar la distribución de salida. Implementa el algoritmo LAFA (Large Flow Language Models), descrito en el preprint arXiv:2610.28559, y se distribuye como complemento del servidor SGLang mediante un fork concreto (PR #56177).

El checkpoint contiene 3.747.728.640 parámetros en safetensors (aproximadamente 3,75 mil millones) y ocupa 7,5 GB en el repositorio, lo que corresponde a pesos en bfloat16. Está construido sobre DFlash2 y deriva del modelo base Qwen3.8-27B mediante fine-tuning. La variante "non-thinking" está diseñada para trabajar con el modo de razonamiento desactivado del modelo objetivo (`enable_thinking=False`), y la variante "b16" indica que propone bloques de 16 tokens por paso de verificación.

Su relevancia es práctica: en las mediciones publicadas por el autor sobre una H200 con TP1 y BF16, LAFA mejora el throughput entre un 8,0 % y un 38,5 % frente a DFlash2 según el conjunto de datos y la concurrencia, y eleva la longitud de aceptación de aproximadamente 6 a entre 7,7 y 9,9 tokens. Es, por tanto, una pieza de infraestructura de inferencia más que un modelo para uso directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador de decodificación especulativa (LAFA) construido sobre DFlash2; arquitectura interna no detallada en la información disponible |
| Parametros totales | 3.747.728.640 (3,75 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens en la configuración de servicio publicada (context-length del servidor) |
| Tipos de cuantizacion | no disponible; los pesos se sirven en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería declarada: sglang) |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificación especulativa que propone bloques de 16 tokens candidatos para que el modelo objetivo Qwen3.8-27B los verifique. Se apoya en el algoritmo LAFA presentado en "Large Flow Language Models" (Chavan et al., 2026) y se construye sobre DFlash2, del que hereda el selector/verificador nativo. La model card no detalla la arquitectura interna del borrador (número de capas, dimensiones, mecanismo de atención), por lo que ese dato no está disponible. El identificador "non-thinking" indica que está ajustado para operar con el modo de razonamiento del objetivo desactivado.

El autor no publica el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación destacable es el propio esquema LAFA: propuestas en bloque de 16 tokens con un selector nativo que sigue la temperatura de la petición (propuestas argmax a T=0 y propuestas condicionales top-16 a T=1), junto con soporte de caché y replay para capas SSM lineales en SGLang (`--enable-linear-replayssm-spec`, `--linear-replayssm-cache-len 16`, `--mamba-ssm-dtype float32`). La verificación la realiza siempre el modelo objetivo, de modo que la calidad de la salida final no se degrada por el borrador.

## Capacidades

- Generación de texto especulativa: propone bloques de 16 tokens por paso para el modelo objetivo, que los valida o rechaza.
- Aceleración de decodificación en modo no-thinking: pensado para servir Qwen3.8-27B con `enable_thinking=False`.
- Compatibilidad con decodificación greedy (temperatura 0, propuestas argmax) y con muestreo (temperatura 1, propuestas condicionales top-16 con `top_p=1` y `top_k=-1`).
- Integración con SGLang mediante el algoritmo `DFLASH` y el backend de atención `fa3`.
- Soporte de caché SSM/Mamba con estrategia `extra_buffer` y tamaño máximo de caché configurable (64 en el ejemplo).
- No es un modelo de chat autónomo: no se invoca directamente, requiere siempre el modelo objetivo.
- Capacidades multilingües: no disponible.
- Tool calling, agentes, visión, audio: no disponibles (no se declaran).

## Casos de uso

- Servicio de Qwen3.8-27B con mayor throughput: desplegar el objetivo junto con este borrador en SGLang para elevar los tokens por segundo por GPU entre un 8 % y un 38,5 % según carga, sin cambiar la distribución de salida.
- Reducción de coste por token en producción: al aumentar la longitud de aceptación de ~6 a ~9,5 tokens en GSM8K a T=0, se reducen los pasos de verificación y, por tanto, el coste computacional por token generado.
- Razonamiento matemático por lotes: con concurrencia 8 en GSM8K a T=0 se alcanzan 2.560,12 TPS frente a 2.010,76 de DFlash2, adecuado para pipelines de evaluación masiva de problemas aritméticos.
- Generación de código a gran escala: en HumanEval a T=0 y concurrencia 1 se obtienen 455,13 TPS con longitud de aceptación de 9,824, útil para tareas de autocompletado o generación de tests en CI/CD.
- Despliegue en una sola GPU H200: la configuración publicada usa `--tp-size 1`, lo que permite servir el objetivo más el borrador en un único acelerador con 131.072 tokens de contexto.
- Inferencia con muestreo controlado: a T=1 el borrador mantiene ganancias de aceptación del 27 % al 42 %, adecuado para aplicaciones que requieren diversidad de salida (por ejemplo, generación de variantes de texto).
- Evaluación comparativa de técnicas de decodificación especulativa: sirve como referencia reproducible frente a DFlash2 con los mismos conjuntos (GSM8K, MATH500, HumanEval) y las mismas condiciones de hardware.

## Benchmarks y rendimiento

Mediciones del autor sobre H200 TP1, BF16, thinking off, `top_p=1`, `top_k` sin restricción y hasta 2.048 tokens de salida. TPS es la media de tokens de salida por segundo por GPU incluyendo prefill; la longitud de aceptación es el total de tokens de salida dividido entre los pasos de verificación, incluido el token de bonificación.

T=0, thinking off:

| Dataset | Concurrencia | DFlash2 TPS | LAFA TPS | Ganancia TPS | Acept. DFlash2 | Acept. LAFA | Ganancia acept. |
|---|---:|---:|---:|---:|---:|---:|---:|
| GSM8K | 1 | 331,87 | 459,74 | +38,5 % | 6,151 | 9,535 | +55,0 % |
| GSM8K | 8 | 2.010,76 | 2.560,12 | +27,3 % | 6,153 | 9,567 | +55,5 % |
| MATH500 | 1 | 353,78 | 445,67 | +26,0 % | 6,312 | 8,796 | +39,4 % |
| MATH500 | 8 | 2.294,63 | 2.697,66 | +17,6 % | 6,301 | 8,799 | +39,6 % |
| HumanEval | 1 | 354,42 | 455,13 | +28,4 % | 6,801 | 9,824 | +44,5 % |
| HumanEval | 8 | 1.807,22 | 2.197,87 | +21,6 % | 6,756 | 9,876 | +46,2 % |

T=1, thinking off:

| Dataset | Concurrencia | DFlash2 TPS | LAFA TPS | Ganancia TPS | Acept. DFlash2 | Acept. LAFA | Ganancia acept. |
|---|---:|---:|---:|---:|---:|---:|---:|
| GSM8K | 1 | 313,19 | 405,71 | +29,5 % | 5,943 | 8,466 | +42,4 % |
| GSM8K | 8 | 1.962,35 | 2.297,70 | +17,1 % | 5,912 | 8,399 | +42,1 % |
| MATH500 | 1 | 329,92 | 384,16 | +16,4 % | 6,035 | 7,677 | +27,2 % |
| MATH500 | 8 | 2.209,74 | 2.387,33 | +8,0 % | 6,026 | 7,680 | +27,4 % |
| HumanEval | 1 | 329,07 | 406,77 | +23,6 % | 6,442 | 8,818 | +36,9 % |
| HumanEval | 8 | 1.803,82 | 2.021,26 | +12,1 % | 6,509 | 8,830 | +35,7 % |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval como evaluación de corrección, GSM8K como exactitud) en la información disponible; las cifras anteriores son de rendimiento de inferencia.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 7,5 GB en bfloat16 para los 3,75 mil millones de parámetros del borrador. A ello hay que sumar la memoria del modelo objetivo Qwen3.8-27B y las cachés KV/SSM; la configuración publicada reserva `--mem-fraction-static 0.80` y `--max-mamba-cache-size 64`.
- GPU recomendada: una H200 por instancia con `--tp-size 1`, según el ejemplo oficial.
- GPU de consumo: no disponible; la configuración de referencia exige CUDA 13, backend `fa3` y no se documenta soporte en GPU consumer.
- Software: Linux x86-64, Python 3.12, CUDA 13, toolchain de Rust y el fork de SGLang del PR #56177 (commit b4263325487bfadd9e39b44a8cc754ae1ffc9791).
- Despliegue: exclusivamente SGLang con `--speculative-algorithm DFLASH` y `--speculative-num-draft-tokens 16`; no se documentan opciones en vLLM, llama.cpp, Ollama ni TGI.
- Throughput: entre 384,16 y 2.697,66 TPS en las pruebas del autor, según dataset, temperatura y concurrencia (1 a 8 peticiones simultáneas).
- Latencia: no se publican métricas de latencia por token (TPOT/TTFT).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-LAFA-b16-non-thinking | 3,75 mil millones | 131.072 (config. de servicio) | Borrador especulativo, bloques de 16 | apache-2.0 | Hugging Face (checkpoint privado con autenticación) |
| DFlash2 (incoai/Qwen3.8-27B-DFlash2) | no disponible | no disponible | Borrador especulativo de referencia | no disponible | Hugging Face |
| Qwen/Qwen3.8-27B | 27 mil millones (según nombre) | no disponible | Modelo objetivo generativo | no disponible | Hugging Face |

Frente a DFlash2, LAFA ofrece entre un 8,0 % y un 38,5 % más de TPS y una longitud de aceptación superior en todos los escenarios medidos. No se dispone de datos para comparar con otros borradores especulativos de la misma categoría.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere obligatoriamente Qwen/Qwen3.8-27B como verificador; no genera salida válida por sí solo.
- Solo cubre el modo no-thinking; no se ha validado con el razonamiento activado del objetivo.
- Dependencia de un fork no fusionado de SGLang (PR #56177) y de un stack muy concreto (CUDA 13, Python 3.12, Rust, backend `fa3`), lo que complica el despliegue y la actualización.
- El checkpoint es privado y requiere autenticación en Hugging Face, pese a la licencia apache-2.0.
- El repositorio registra 0 descargas y 0 likes, y no hay evidencia de validación independiente de los resultados; todas las cifras proceden del autor.
- Las ganancias de rendimiento se reducen al aumentar la concurrencia (por ejemplo, MATH500 a T=1 pasa de +16,4 % con concurrencia 1 a +8,0 % con concurrencia 8).
- No se documentan sesgos, tasa de alucinación ni cobertura idiomática; al delegar la verificación en el objetivo, los sesgos del borrador deberían quedar filtrados, pero no hay análisis publicado.
- No se especifican requisitos de memoria del borrador en cuantizaciones distintas de bfloat16.
- La licencia apache-2.0 se aplica al checkpoint, pero el uso en producción depende además de las condiciones del modelo base y del fork de SGLang.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lafa-hf/Qwen3.8-27B-LAFA-b16-non-thinking
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- DFlash2: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Paper: https://arxiv.org/abs/2610.28559
- SGLang PR #56177: https://github.com/sgl-project/sglang/pull/56177
- Prerrequisitos de instalación de SGLang: https://github.com/sgl-project/sglang/blob/b4263325487bfadd9e39b44a8cc754ae1ffc9791/docs/docs/get-started/install.mdx#prerequisites
- Repositorio SGLang: https://github.com/sgl-project/sglang
