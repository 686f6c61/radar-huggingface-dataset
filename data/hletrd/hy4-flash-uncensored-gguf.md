# hletrd/Hy4-flash-Uncensored-GGUF

## Resumen

Hy4-flash-Uncensored-GGUF es una colección de cuantizaciones GGUF del modelo Tencent Hy4-flash, publicada por el usuario hletrd. El autor ha eliminado la dirección de rechazo (refusal direction) del modelo base, de modo que el modelo resultante apenas se niega a responder peticiones que el original bloquearía: en HarmBench-200 con el modo de razonamiento desactivado, la variante Q4_K_M rechaza el 10,5% de las peticiones frente al 85,0% del Q4_K_M original. Se distribuye sin el proyector de visión ni el drafter DFly2 del modelo base, por lo que es un modelo exclusivamente de texto.

El modelo base tiene 218.938.353.741 parámetros (datos de safetensors), lo que lo sitúa en la categoría de modelos densos de gran tamaño. La colección ofrece nueve niveles de cuantización, desde Q5_K_M (176,7 GB en dos partes) hasta IQ2_XXS-E4 (83,1 GB en dos partes), todos ellos partidos en ficheros de dos partes y calibrados con una importance matrix propia. El repositorio completo ocupa 845,4 GB.

Es relevante para quienes necesitan ejecutar localmente un modelo de este tamaño con llama.cpp y quieren evitar los filtros de rechazo del modelo original, asumiendo el coste de calidad que impone la cuantización agresiva. La licencia es la Tencent Hy License, versión 1.0, que impone restricciones adicionales al uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Tencent Hy4-flash; los ficheros son GGUF de llama.cpp) |
| Parametros totales | 218.938.353.741 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de la model card usa `-c 8192`) |
| Tipos de cuantizacion | Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS-E4, Q3_K_M-E4, IQ3_M-E4, IQ3_XXS-E4, IQ2_M-E4, IQ2_XXS-E4, mas importance matrix `.imatrix` |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (Tencent Hy License, Version 1.0) |
| Formato de pesos | GGUF (dos partes por cuantizacion), mas fichero `.imatrix` |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Tencent Hy4-flash en la documentación proporcionada: no se detalla si es un transformer denso, un MoE o una arquitectura híbrida, ni el número de tokens de entrenamiento, la composición del dataset o si hubo fases de RLHF o DPO. Lo único confirmado es el recuento de parámetros (218.938.353.741) y que el modelo base incorpora un proyector de visión y un drafter DFly2, ambos ausentes en esta versión cuantizada.

La innovación técnica de esta publicación es el proceso de cuantización: el autor ha generado una importance matrix propia (`Hy4-flash-Uncensored.imatrix`, 809,74 MB) y la ha usado para calibrar los niveles de cuantización, incluidos los formatos IQ (IQ2/IQ3/IQ4) con escalas E4. Además, se ha eliminado la dirección de rechazo del modelo, un procedimiento de edición de pesos que reduce la probabilidad de respuestas negativas sin reentrenar. Los ficheros requieren llama.cpp build b12755 (commit c9433313) porque el master posterior (05b9db83, 2026-12-03) rechaza estos ficheros por el peso de escala `per_layer_token_embd` en formato f8_e4m3.

## Capacidades

- Generación de texto conversacional y de un solo turno, con soporte de plantilla de chat vía `--jinja`.
- Modo de razonamiento (thinking) presente en el modelo base, desactivable; los benchmarks de rechazo se midieron con thinking off.
- Capacidad multilingüe: no documentada en la información disponible.
- Tool calling y function calling: no documentado en la información disponible.
- Razonamiento multi-paso y uso como agente: no documentado en la información disponible.
- Sin capacidades de visión: el proyector de visión del modelo base ha sido eliminado.
- Sin decodificación especulativa integrada: el drafter DFly2 del modelo base no está incluido.
- Comportamiento "uncensored": reducción drástica de rechazos (10,5% en HarmBench-200 para Q4_K_M frente al 85,0% del original).

## Casos de uso

- Investigación sobre alineación y seguridad: permite estudiar el comportamiento de un modelo de 219B parámetros sin el filtro de rechazo, comparando respuestas frente al modelo original con la misma cuantización; útil para medir la eficacia de las técnicas de eliminación de dirección de rechazo.
- Evaluación de cuantizaciones: la tabla de accuracy del autor (KL contra BF16 en WikiText-2, chat y texto reservado) sirve para elegir el nivel de cuantización que mejor equilibra tamaño y fidelidad en un pipeline de evaluación propio.
- Despliegue local con llama.cpp en servidores con mucha memoria: el ejemplo de la model card levanta `llama-server` con `-ngl 99` y contexto de 8192, adecuado para prototipos de generación de texto en máquinas con RAM/VRAM suficiente para ficheros de 83-177 GB.
- Generación de texto creativo sin restricciones temáticas: el modelo evita los rechazos del original, lo que resulta útil en tareas de ficción, guion o redacción donde los filtros de seguridad interrumpen la generación.
- Estudio comparativo de calidad por nivel de cuantización: con nueve ficheros desde Q5_K_M hasta IQ2_XXS-E4, se puede medir empíricamente la degradación (por ejemplo, KL de 0,2480 en Q5_K_M frente a 0,8588 en IQ2_XXS-E4 en WikiText-2) en una carga de trabajo concreta.
- Docencia y demostraciones de modelos a gran escala: permite mostrar en un entorno controlado el comportamiento de un modelo de 219B parámetros cuantizado, sin depender de infraestructura en la nube ni de APIs externas.

## Benchmarks y rendimiento

Los datos publicados por el autor miden fidelidad frente al modelo BF16 (KL medio y acuerdo top-1 en WikiText-2, chat y texto reservado) y tasa de rechazo en HarmBench-200 y Alpaca-100 con thinking off. No hay resultados de MMLU, HumanEval, GSM8K ni benchmarks de capacidad.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Reservado KL | top-1 | HarmBench-200 rechazados | Alpaca-100 rechazados |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Q5_K_M | 176,7 GB | 0,2480 | 84,3% | 0,4615 | 82,8% | 0,1951 | 87,0% | 10,0% | 1,0% |
| Q4_K_M | 161,2 GB | 0,2834 | 83,0% | 0,4763 | 81,9% | 0,2126 | 85,9% | 10,5% | 3,0% |
| Q4_K_S | 155,5 GB | 0,2950 | 82,7% | 0,4805 | 82,1% | 0,2174 | 85,6% | 8,5% | 1,0% |
| IQ4_XS-E4 | 122,6 GB | 0,3018 | 82,3% | 0,5077 | 81,2% | 0,2380 | 85,4% | 13,0% | 1,0% |
| Q3_K_M-E4 | 114,2 GB | 0,3797 | 80,2% | 0,6391 | 79,3% | 0,2803 | 83,4% | 11,5% | 2,0% |
| IQ3_M-E4 | 108,1 GB | 0,4525 | 77,9% | 0,6735 | 78,2% | 0,3590 | 81,2% | 8,0% | 1,0% |
| IQ3_XXS-E4 | 100,5 GB | 0,5064 | 76,9% | 0,7115 | 77,8% | 0,3869 | 80,5% | 7,5% | 1,0% |
| IQ2_M-E4 | 91,9 GB | 0,6895 | 72,6% | 0,9467 | 74,4% | 0,5155 | 77,2% | 6,5% | 1,0% |
| IQ2_XXS-E4 | 83,1 GB | 0,8588 | 69,0% | 1,1889 | 71,5% | 0,6570 | 74,1% | 5,0% | 1,0% |

El autor indica que los ficheros Q4_K_M del modelo original rechazan el 85,0% de HarmBench-200, frente al 10,5% de esta versión. Los resultados completos, incluidos los de modelos rivales, están en el fichero BENCHMARKS.md del repositorio.

## Requisitos de hardware

- VRAM/RAM estimada: entre 83,1 GB (IQ2_XXS-E4) y 176,7 GB (Q5_K_M) solo para los pesos; hay que sumar la caché KV para el contexto elegido.
- Los ficheros están partidos en dos partes que deben permanecer en la misma carpeta; se pasa la parte 1 a llama.cpp.
- GPU recomendadas: no hay datos específicos en la información disponible. Por tamaño, requiere configuraciones multi-GPU de centro de datos (A100, H100, H200) o bien descarga parcial a CPU; no cabe en GPU de consumo individual.
- En GPU de consumo (RTX 4090, 24 GB) no cabe ninguna cuantización completa; solo sería viable con offload masivo a RAM y una penalización severa de velocidad.
- El ejemplo de la model card usa `--override-tensor '^per_layer_token_embd\.weight$=CPU' --load-mode mmap --lazy-mode on -ngl 99`, lo que sugiere que ciertos pesos deben residir en CPU incluso con offload completo a GPU.
- Opciones de despliegue: llama.cpp build b12755 (obligatorio por ahora); `llama-cli` y `llama-server`. No se documenta soporte para vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Hy4-flash-Uncensored-GGUF (esta ficha) | 218,9B | no disponible | GGUF (2 partes) | Tencent Hy License 1.0 | Sin visión ni drafter; rechazo 10,5% en HarmBench-200 (Q4_K_M) |
| tencent/Hy4-flash (modelo base) | 218,9B | no disponible | safetensors | Tencent Hy License 1.0 | Incluye proyector de visión y drafter DFly2; rechazo 85,0% en HarmBench-200 (Q4_K_M) |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La eliminación de la dirección de rechazo reduce los filtros de seguridad: el modelo responderá a peticiones que el original bloquea, con el riesgo asociado de contenido dañino, ilegal o no apto para producción.
- La cuantización introduce degradación medible: el acuerdo top-1 cae del 84,3% (Q5_K_M) al 69,0% (IQ2_XXS-E4) en WikiText-2, y la KL se multiplica por más de tres entre esos extremos.
- Los formatos IQ2 e IQ3 presentan divergencias altas frente al BF16 (KL de 0,69 y 0,86 en los IQ2), lo que puede afectar a tareas sensibles a la precisión.
- No hay datos publicados sobre sesgos, idiomas soportados ni tasas de alucinación.
- El modelo base no está pensado para tareas de visión en esta versión: el proyector ha sido eliminado.
- La licencia Tencent Hy License, versión 1.0, impone condiciones adicionales; hay que revisar el fichero LICENSE antes de cualquier uso comercial.
- Requiere una versión concreta de llama.cpp (b12755); el master posterior rechaza los ficheros por el formato del peso de escala `per_layer_token_embd` en f8_e4m3.
- El tamaño (83-177 GB) hace inviable el despliegue en hardware de consumo y exige infraestructura de centro de datos.
- Solo tiene 1 like y 33.118 descargas en el momento de la consulta; es una publicación de un tercero, no oficial de Tencent.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Hy4-flash-Uncensored-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia: https://huggingface.co/hletrd/Hy4-flash-Uncensored-GGUF/blob/main/LICENSE
- Benchmarks completos: https://huggingface.co/hletrd/Hy4-flash-Uncensored-GGUF/blob/main/BENCHMARKS.md
- llama.cpp build b12755: https://github.com/ggml-org/llama.cpp/releases/tag/b12755
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
