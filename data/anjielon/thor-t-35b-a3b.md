# Anjielon/Thor-T-35B-A3B

## Resumen
Thor-T-35B-A3B es una coleccion de cuantizaciones ternarias en formato GGUF del modelo Ornith-1.5-35B-A3B, un mixto de expertos hibrido de aproximadamente 35.000 millones de parametros totales con unos 3.000 millones de parametros activos por token. La cuantizacion la desarrolla Anjielon y transforma practicamente todos los pesos del modelo base en valores ternarios (-1, 0, +1), almacenados como uno a cuatro planos ternarios por tensor, lo que permite ejecutar un modelo de 35B en equipos con poca memoria.

El modelo resuelve el problema del despliegue en hardware modesto: la variante M ocupa 12,19 GiB (2,949 bits por parametro) y la XS baja a 8,04 GiB (1,946 bits por parametro), con tasas de 95,42 tokens/s en un APU AMD Ryzen AI Max+ 395 y 66,1 tokens/s en un portatil con RTX 4060 de 8 GB. Incluye una cabeza de prediccion multi-token (MTP) ternaria dentro de cada fichero, lo que habilita decodificacion especulativa.

Es relevante ahora porque demuestra que las redes ternarias pueden conservar el 99,34 % de la calidad MMLU del profesor Q8_0 con la variante M, y porque publica el metodo completo (forja Fucina, paper, datos de evaluacion) junto con un fork de llama.cpp con soporte Vulkan, CUDA y CPU. Los ficheros no cargan en llama.cpp upstream todavia.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Mixto de expertos hibrido (MoE), con pesos ternarios y cabeza MTP ternaria; cuantizado a partir de ornith-ai/Ornith-1.5-35B-A3B |
| Parametros totales | 54.763.428.992 (metadatos del Hub; el nombre comercial indica 35B-A3B) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria multi-plano (1 a 4 planos por tensor): M (2,949 bits/param), S (2,135), XS (1,946), root (1,993) y XS-PTQ1_0 (1,957, tipo 143 de llama.cpp con rotacion Hadamard) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo base Ornith-1.5-35B-A3B es un mixto de expertos hibrido con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token. La cuantizacion se aplica despues del entrenamiento y convierte casi todos los pesos en valores ternarios almacenados en uno a cuatro planos por tensor, con escalas por bloque.

El proceso de cuantizacion se realizo en un unico APU domestico (AMD Ryzen AI Max+ 395 con 128 GB) mediante la herramienta abierta Fucina, desarrollada por el mismo autor. Cada fichero incluye una cabeza de prediccion multi-token (MTP) ternaria, y la variante actual XS-PTQ1_0 reempaqueta 298 tensores ternarios rotados en el tipo PTQ1_0 bit-exacto con metadatos de rotacion Hadamard; los otros 61 tensores rotados (ssm_alpha, ssm_beta, nextn.eh_proj) se guardan en F32 denso. Para ejecutar los ficheros se requiere el fork Anjielon/llama.cpp, etiqueta thor-t-v1 (Vulkan, CUDA y CPU), o la etiqueta ternary-v2 para el fichero PTQ1_0.

## Capacidades
- Generacion de texto conversacional en ingles (pipeline text-generation, compatible con endpoints).
- Razonamiento y conocimiento general evaluado con MMLU (zero-shot y 5-shot) y MMLU-Pro.
- Resolucion de problemas matematicos evaluada con GSM8K.
- Decodificacion especulativa mediante cabeza MTP integrada en cada fichero, con uno o dos tokens de borrador.
- Inferencia en CPU, Vulkan y CUDA con el fork de llama.cpp.
- Compresion extrema: entre 1,946 y 2,949 bits por parametro segun variante.
- Capacidades multilingues: solo ingles.
- No se documentan tool calling, capacidades de agente, vision ni audio.

## Casos de uso
- Portatiles con 8 GB de VRAM: la variante XS (8,04 GiB) o la S (8,82 GiB) con parte de los expertos en RAM del sistema (por ejemplo, `-ncmoe 14` o `18`) alcanza entre 39 y 66 tokens/s en una RTX 4060 Laptop, lo que permite chat local de 35B en hardware consumer.
- Estaciones con APU de memoria unificada: en un Ryzen AI Max+ 395 con 128 GB, la variante XS genera 95,42 tokens/s con decodificacion MTP activa y la M 77,53 tokens/s, suficiente para asistentes interactivos con baja latencia.
- Evaluacion de investigacion sobre cuantizacion ternaria: el fichero root (92,47 % del MMLU del profesor Q8_0) y los datos publicos de convergencia permiten reproducir el metodo con `fucina replay` y comparar variantes en condiciones controladas.
- Servidores con presupuesto de memoria muy ajustado: la variante M ofrece calidad equivalente a Q4_K_M con un 60 % de sus bytes (12,19 GiB), lo que reduce la huella frente a cuantizaciones de 4 bits.
- Despliegue de bajo coste en cloud: un unico fichero de 8 a 12 GiB cabe en instancias con GPU de 16 GB o menos y en CPU, con menor coste por instancia que un modelo de 35B en bf16.
- Prototipado de decodificacion especulativa con cabeza MTP: los ficheros permiten implementar y medir borrador MTP ternario con `--spec-draft-n-max` en el fork de llama.cpp sin necesidad de un modelo borrador externo.
- Experimentacion con formatos de llama.cpp: la variante PTQ1_0 sirve para probar los tipos propuestos en los PR #29672 y #29600 con rotacion Hadamard en kernels reales.

## Benchmarks y rendimiento
| Metrica | M | S | XS | root | XS-PTQ1_0 |
|---|---:|---:|---:|---:|---:|
| GiB | 12,19 | 8,82 | 8,04 | 8,24 | 8,09 |
| Bits/param | 2,949 | 2,135 | 1,946 | 1,993 | 1,957 |
| MMLU completo, % del profesor Q8_0 | 99,34 | 96,59 | 89,70 | 92,47 | no disponible (solo desarrollo: 72,80 frente a 73,05 de XS) |
| Tokens/s, APU AMD Ryzen AI Max+ 395, Vulkan, MTP activo | 77,53 | 84,41 | 95,42 | 87,78 | 75,8 (8 prompts x 300 tokens, borrador 2) |
| Tokens/s, RTX 4060 Laptop 8 GB, CUDA, expertos parcialmente en RAM | 39,2 | 53,7 | 66,1 | 61,3 | no disponible |

Otros datos publicados: la variante S queda por detras de IQ2_XXS en MMLU-Pro 5-shot en -3,14 puntos a pesar de ser 0,7 GiB menor; la variante XS queda por detras de IQ2_XXS en MMLU-Pro 5-shot y GSM8K. Divergencia KL media frente al profesor Q8_0 en wikitext-2: 0,5588 ± 0,0036 para XS y 0,5592 ± 0,0036 para XS-PTQ1_0. La falta de resultados completos en varias metricas impide una tabla comparativa exhaustiva.

## Requisitos de hardware
- VRAM: entre 8,04 y 12,19 GiB segun variante (XS, root, S, M); el repositorio completo ocupa 57,9 GB.
- GPU recomendadas: RTX 4060 Laptop de 8 GB funciona con XS, S y M si parte de los expertos se descargan a RAM del sistema; GPU de 16 GB o mas pueden cargar M completa.
- Consumer GPU: cabe en GPU consumer de 8 GB con `-ncmoe` (14 en XS, 18 en S, 22 en M) o en APU de memoria unificada como el Ryzen AI Max+ 395.
- Despliegue: fork Anjielon/llama.cpp etiqueta thor-t-v1 (Vulkan, CUDA, CPU) para los ficheros M, S, XS y root; etiqueta ternary-v2 (Vulkan y CPU; CUDA con caveats) para XS-PTQ1_0. No cargan en llama.cpp upstream.
- Rendimiento: 95,42 tokens/s en APU con XS y 66,1 tokens/s en RTX 4060 Laptop con XS, greedy, 5 prompts de 256 tokens en el protocolo del APU.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Calidad relativa | Licencia | Formato |
|---|---|---|---|---|---|
| Thor-T-35B-A3B (M) | 35B MoE, ~3B activos | no disponible | 99,34 % del MMLU de Q8_0; equivalente a Q4_K_M con 60 % de bytes | CC BY 4.0 | GGUF en fork de llama.cpp |
| Ornith-1.5-35B-A3B Q8_0 (profesor) | 35B MoE, ~3B activos | no disponible | Referencia | no disponible | no disponible |
| Cuantizacion IQ2_XXS del mismo base | 35B MoE | no disponible | S gana en MMLU 1-shot, pierde -3,14 en MMLU-Pro 5-shot; XS pierde en MMLU-Pro y GSM8K | depende del base | GGUF upstream |
| Cuantizacion Q4_K_M del mismo base | 35B MoE | no disponible | Referencia de bytes para M (M usa un 60 %) | depende del base | GGUF upstream |

Las comparaciones con otros modelos de la misma categoria fuera del ecosistema de cuantizacion no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias
- Requiere el fork Anjielon/llama.cpp (etiquetas thor-t-v1 o ternary-v2); no hay soporte en llama.cpp upstream todavia, y los PR #29672 y #29600 siguen pendientes.
- CUDA tiene caveats en la etiqueta ternary-v2, segun la model card.
- Solo soporta ingles.
- La calidad degrada con la compresion: XS pierde frente a IQ2_XXS en MMLU-Pro 5-shot y GSM8K, y su MMLU queda en el 89,70 % del profesor; la variante PTQ1_0 no tiene MMLU completo publicado.
- La longitud de contexto no se documenta en la informacion disponible.
- La licencia CC BY 4.0 permite uso comercial con atribucion, pero la licencia del modelo base Ornith-1.5-35B-A3B no esta confirmada en esta ficha.
- Riesgo de alucinacion propio de un modelo de ~3B activos y de cuantizaciones por debajo de 2,2 bits por parametro; los datos de GSM8K y MMLU-Pro de XS muestran perdida medible en tareas de razonamiento y matematicas.
- El repositorio incluye el fichero root y el directorio `replay/`, que son material de investigacion y no son necesarios para la ejecucion; descargar un solo fichero.
- Las mediciones de velocidad son las publicadas por el autor en su propio hardware y motor; no hay verificacion independiente en la informacion disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Anjielon/Thor-T-35B-A3B
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Paper: https://huggingface.co/Anjielon/Thor-T-35B-A3B/blob/main/Thor-T-35B-A3B-paper.pdf
- Forja Fucina: https://github.com/Anjielon/fucina
- Fork de llama.cpp (rama thor-t-v1): https://github.com/Anjielon/llama.cpp/tree/thor-t-v1
- Release ternary-v2: https://github.com/Anjielon/llama.cpp/releases/tag/ternary-v2
- Datos y logs de evaluacion: https://huggingface.co/datasets/Anjielon/Thor-T-bench
- PR #29672 de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/29672
- PR #29600 de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/29600
