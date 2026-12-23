# nagisanzeninz/Qwen3-1.7B-SHq-OPKL-3.125bpw

## Resumen

Qwen3-1.7B-SHq-OPKL-3.125bpw es un checkpoint cuantizado a 3,125 bits por peso (bpw) del modelo Qwen3-1.7B de Qwen (Alibaba), publicado por el usuario nagisanzeninz. La cuantizacion se ha realizado con la tecnica SHq-OPKL (v0.2.0), que combina cuantizacion post-entrenamiento (PTQ) de 3 bits con destilacion on-policy para preservar el rendimiento de razonamiento del modelo original. El checkpoint contiene una representacion FP16 ortogonalmente plegada de los pesos cuantizados, pensada para verificacion sin plugins en vLLM, SGLang y transformers.

El modelo base Qwen3-1.7B es un transformer denso de 1.720.574.976 parametros con soporte de modo de razonamiento (etiquetas think), generacion de codigo, matematicas y conversacion multilingue. La relevancia de esta variante radica en su reduccion de huella de memoria: segun el autor, el kernel Triton W3A16 asociado logra una reduccion de VRAM de 4,89x a 4,93x y hasta 3,13x de aceleracion en decodificacion sobre un modelo de 8B, lo que permite ejecutar un modelo de razonamiento de 1,7B en hardware muy limitado.

La ficha se limita a los datos disponibles en el repositorio y la model card; los datos no publicados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 3,125 bpw (SHq-OPKL, K=1, LUT de 16 bytes por capa, g=128); representacion FP16 plegada para verificacion |
| Idiomas soportados | no disponibles (los del modelo base Qwen3-1.7B) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de Qwen3 con 1.720.574.976 parametros. Sobre el se aplica SHq-OPKL, un metodo de cuantizacion de 3,125 bpw que combina cuantizacion post-entrenamiento con una tabla de consulta (LUT) de 16 bytes por capa y grupo g=128, seguida de destilacion on-policy (OPKL) con calibracion centrada en matematicas para recuperar capacidad de razonamiento. El checkpoint publicado almacena una representacion FP16 ortogonalmente plegada de los pesos cuantizados (W_orig = W_rot Q, con |ΔKL| = 7,15e-6), lo que permite verificar el comportamiento cuantizado sin plugins en vLLM, SGLang o transformers.

La inferencia real empaquetada a 3 bits requiere el kernel Triton W3A16 incluido en el repositorio shq-opkl. El autor reporta una reduccion de VRAM de 4,89x a 4,93x y hasta 3,13x de aceleracion en decodificacion sobre un modelo de 8B. No se dispone de datos sobre el numero de tokens de entrenamiento del modelo base ni sobre el proceso de RLHF/DPO original de Qwen3.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, compatible con text-generation-inference y endpoints).
- Razonamiento en modo thinking (etiquetas think), desactivable con enable_thinking=False; los benchmarks publicados se midieron con thinking desactivado.
- Razonamiento matematico: GSM8K y MATH-500 evaluados en la model card.
- Generacion de codigo y respuesta a prompts de codigo (metrica Code KL en la evaluacion de cuantizacion).
- Salida estructurada JSON: el autor reporta 50,0% de cumplimiento estricto en esta variante, inferior al 100,0% del profesor FP16.
- Capacidades multilingues heredadas del modelo base Qwen3-1.7B (no se detallan idiomas concretos en la informacion disponible).
- No se menciona soporte explicito de tool calling, function calling, agentes ni vision en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico en entornos con poca VRAM: el checkpoint mantiene un 62,80% de media en GSM8K y MATH-500 frente al 68,77% del profesor FP16, por lo que es adecuado para resolver problemas aritmeticos y de competicion en GPUs consumer o incluso CPU con el kernel adecuado.
- Asistente conversacional local: el modelo base Qwen3-1.7B soporta conversacion multi-turno y modo thinking; la variante cuantizada permite desplegarlo en portatiles o estaciones sin GPU dedicada.
- Generacion de codigo en pipelines ligeros: la evaluacion incluye Code KL (0,1828 frente a 0,0000 del profesor), lo que indica degradacion moderada; sirve para autocompletado y generacion de fragmentos en entornos con restricciones de memoria.
- Verificacion de cuantizacion en investigacion: el checkpoint plegado en FP16 permite reproducir el comportamiento del modelo a 3,125 bpw en vLLM, SGLang o transformers sin compilar el kernel Triton, util para validar pipelines de evaluacion.
- Despliegue en edge o dispositivos con memoria limitada: con 3,125 bpw y el kernel W3A16, el autor reporta reducciones de VRAM de 4,89x a 4,93x, lo que facilita ejecutar un modelo de razonamiento en hardware con 4-6 GB de memoria.
- Experimentos de destilacion on-policy: el metodo SHq-OPKL y sus resultados comparativos con llama.cpp IQ3_XXS y Q3_K_M sirven como referencia para investigar cuantizacion de baja precision en modelos de razonamiento.
- Evaluacion comparativa de cuantizacion: los datos de KL en C4, codigo y matematicas permiten usar este checkpoint como baseline en estudios sobre trade-offs de precision.

## Benchmarks y rendimiento

Resultados publicados en la model card (Qwen/Qwen3-1.7B, greedy, temp=0, enable_thinking=False):

| Metodo | Linear bpw | C4 KL ↓ | Code KL ↓ | Math KL ↓ | GSM8K ↑ | MATH-500 ↑ | Avg Math ↑ | Strict JSON ↑ | Loop % ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| FP16 Teacher | 16,000 | 0,0000 | 0,0000 | 0,0000 | 78,54% | 59,00% | 68,77% | 100,0% | 2,50% |
| llama.cpp IQ3_XXS (+imatrix) | ~3,06 (3,47) | — | — | — | 56,71% | 32,80% | 44,76% | 100,0% | — |
| llama.cpp Q3_K_M (+imatrix) | ~3,95 (4,20) | — | — | — | 71,19% | 51,60% | 61,40% | 100,0% | — |
| SHq g=16 (4-bit PTQ) | 4,000 | 0,1213 | 0,1872 | 0,1672 | 72,86% | 47,40% | 60,13% | — | — |
| SHq-OPKL (este modelo) | 3,125 | 0,1799 | 0,1828 | 0,1016 | 74,00% | 51,60% | 62,80% | 50,0% | 2,97% |

El autor senala que la calibracion on-policy centrada en matematicas maximiza el razonamiento (62,80% de media, +2,67 pp sobre SHq-g16 de 4 bits y +1,40 pp sobre llama.cpp Q3_K_M), pero reduce el cumplimiento estricto de JSON al 50,0% y eleva el KL de prosa C4 a 0,1799. Para uso general con 100,0% de JSON estricto recomienda la variante Balanced-v2.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 1.720.574.976 parametros a 3,125 bpw el peso teorico ronda los 0,67 GB, mas overhead de activaciones y KV cache no cuantificado. El autor reporta reducciones de VRAM de 4,89x a 4,93x con el kernel W3A16.
- GPU recomendadas: no especificadas en la informacion disponible; por tamano, cabe en GPUs consumer de gama media y baja (p. ej. RTX 3060, RTX 4060) y en GPUs de datacenter (A100, H100) con holgura.
- Cabe en GPU consumer: si, segun el tamano del modelo y la reduccion de VRAM reportada; no se detallan modelos concretos.
- Opciones de despliegue: vLLM, SGLang y transformers para verificacion sin plugins; el kernel Triton W3A16 del repositorio shq-opkl para inferencia empaquetada a 3 bits. No se menciona soporte de llama.cpp ni Ollama para este formato.
- Latencia y throughput: el autor reporta hasta 3,13x de aceleracion en decodificacion sobre un modelo de 8B con el kernel W3A16; no hay cifras absolutas de latencia o tokens por segundo para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Avg Math | Strict JSON | Licencia | Disponibilidad |
|---|---|---|---:|---:|---:|---|---|
| Qwen3-1.7B (FP16) | 1,72B | 16 bpw | no disponible | 68,77% | 100,0% | apache-2.0 | Hugging Face |
| SHq-OPKL 3.125 bpw (este) | 1,72B | 3,125 bpw | no disponible | 62,80% | 50,0% | apache-2.0 | Hugging Face |
| SHq g=16 (4-bit PTQ) | 1,72B | 4,000 bpw | no disponible | 60,13% | no disponible | no disponible | no disponible |
| llama.cpp Q3_K_M (+imatrix) | 1,72B | ~3,95 bpw | no disponible | 61,40% | 100,0% | apache-2.0 (base) | llama.cpp |
| llama.cpp IQ3_XXS (+imatrix) | 1,72B | ~3,06 bpw | no disponible | 44,76% | 100,0% | apache-2.0 (base) | llama.cpp |

La variante Balanced-v2 del mismo autor (nagisanzeninz/Qwen3-1.7B-SHq-OPKL-Balanced-v2-3.125bpw) es la alternativa recomendada para uso general con JSON estricto.

## Limitaciones y advertencias

- Trade-off de calibracion: el entrenamiento on-policy centrado en matematicas degrada la prosa general (C4 KL 0,1799) y reduce el cumplimiento estricto de JSON al 50,0%, frente al 100,0% del profesor y de llama.cpp Q3_K_M.
- La inferencia real a 3 bits requiere el kernel Triton W3A16 del repositorio shq-opkl; el checkpoint en safetensors es una representacion FP16 plegada para verificacion, no pesos empaquetados de 3 bits, por lo que no ofrece por si solo la reduccion de VRAM anunciada.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de sesgos; al ser un modelo de 1,7B cuantizado, el riesgo de alucinacion es mayor que en modelos de mayor tamano.
- Idiomas soportados no documentados en esta ficha; las capacidades multilingues dependen del modelo base Qwen3-1.7B.
- Longitud de contexto no disponible en la informacion proporcionada.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3-1.7B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en 2026-12-22; no hay evidencia de uso en produccion ni de validacion independiente de los resultados reportados por el autor.
- No se menciona soporte de tool calling ni de agentes en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/nagisanzeninz/Qwen3-1.7B-SHq-OPKL-3.125bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Variante Balanced-v2: https://huggingface.co/nagisanzeninz/Qwen3-1.7B-SHq-OPKL-Balanced-v2-3.125bpw
- Repositorio de codigo, kernel Triton y pruebas Lean 4: https://github.com/nagisanzenin/shq-opkl
- Blog tecnico (post-mortem): https://nagisanzenin.github.io/shq-opkl/
- DOI Zenodo: https://doi.org/10.5281/zenodo.25540637
