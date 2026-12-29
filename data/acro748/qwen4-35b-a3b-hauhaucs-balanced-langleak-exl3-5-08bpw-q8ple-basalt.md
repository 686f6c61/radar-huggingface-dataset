# Acro748/Qwen4-35B-A3B-HauhauCS-Balanced-Langleak-EXL3-5.08bpw-Q8PLE-Basalt

## Resumen

Qwen4-35B-A3B-HauhauCS-Balanced-Langleak-EXL3-5.08bpw-Q8PLE-Basalt es un paquete cuantizado del modelo multimodal Qwen4-35B-A3B en su variante ajustada HauhauCS-Balanced, con un merge posterior del adaptador LoRA langleak-fix. Lo publica el usuario Acro748 en Hugging Face y esta empaquetado en formato `.basalt` para el runtime de inferencia basalt, con una cuantizacion ExLlamaV3 de 5,08 bits por peso y un peso total de 43,45 GiB.

El modelo parte de una arquitectura de mezcla de expertos (MoE) de la familia Qwen4, con 35.000 millones de parametros totales y 3.000 millones activos, y capacidad de procesamiento de imagen y texto segun su pipeline declarado (`image-text-to-text`). El paquete incorpora ademas una seccion de drafter DFlash2 para decodificacion especulativa, lo que reduce la latencia de generacion en el runtime basalt.

Su relevancia es practica: ofrece una version cuantizada y desbloqueada del modelo base con la torre de vision restaurada a partir de los 333 tensores oficiales, pensada para desplegarse en GPUs con menos de 48 GB de memoria. La licencia Apache-2.0 se hereda del modelo base y del repositorio origen del LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con torre de vision |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | No disponible (el protocolo de evaluacion usa 256k como referencia) |
| Tipos de cuantizacion | ExLlamaV3 ~5,08 bpw (dense Q8 + PLE), `mul1` codebook |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (basalt runtime) |
| Tamano del paquete | 43,45 GiB |
| Pipeline | image-text-to-text |
| Libreria | basalt |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos de la familia Qwen4: 35.000 millones de parametros totales de los cuales 3.000 millones se activan por token en cada paso de inferencia. El modelo esta fusionado con el adaptador LoRA `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` (190 modulos) y con la cabeza de salida `lm_head` en un unico merge simultaneo. Ademas, se han sobrescrito los 333 tensores oficiales de vision procedentes del repositorio original `Qwen/Qwen4-35B-A3B` sobre el checkpoint dequantizado.

La cuantizacion se realizo con ExLlamaV3 a un objetivo de 5,0 bpw con la opcion `--hq`, obteniendo un resultado final de 5,08 bpw con codebook `mul1` y los parametros `-mae 0.01 -cr 250 -cc 2048`. El empaquetado basalt se hizo en etapas: `--ngram-from-base --dense-q8-0`, `--dense-i8 only`, `--head-i8 --hc-fp8 --drafter Dflash2` y `--one-copy`. El drafter DFlash2 procede de `RadixArk/Qwen4-35B-A3B-Dflash2` y aporta decodificacion especulativa. La infraestructura de entrenamiento original (numero de tokens, composicion del dataset, tecnicas de RLHF o DPO) no esta documentada en la informacion disponible.

## Capacidades

- Generacion de texto con razonamiento por cadena de pensamiento, soportado por la etiqueta MTP y el drafter DFlash2.
- Generacion de codigo y resolucion de problemas matematicos, segun las caracteristicas de la familia Qwen4.
- Procesamiento multimodal imagen-texto: el modelo acepta imagenes y texto en una unica conversacion.
- Capacidad de funcionamiento como agente y razonamiento multi-paso, por la arquitectura MoE eficiente (3B activos por token).
- Soporte de tool calling y function calling heredado de la familia Qwen4.
- Modo de razonamiento extendido (thinking) no confirmado en la documentacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- **Atencion al cliente multimodal**: el modelo puede gestionar conversaciones que incluyen imagenes (capturas de pantalla, fotografias de productos, documentos) con ventana de contexto larga (el protocolo de evaluacion usa 256k tokens), adecuado para historiales extensos de tickets.
- **Generacion de codigo asistida por imagen**: a partir de diagramas de arquitectura o capturas de errores, el modelo puede proponer codigo o correcciones; los 3B parametros activos mantienen un coste de inferencia bajo.
- **Analisis de documentos escaneados**: el modelo puede extraer y razonar sobre texto presente en imagenes, integrandose en pipelines de procesamiento documental.
- **Agentes automatizados con razonamiento multi-paso**: el soporte de tool calling y la arquitectura MoE permiten orquestar tareas encadenadas sin necesidad de modelos de mayor tamano.
- **Evaluacion de contenido sin restricciones editoriales**: al tratarse de una variante uncensored del modelo base, es adecuado para investigacion en generacion de contenido no filtrado.
- **Despliegue en entornos con memoria limitada**: la cuantizacion ExLlamaV3 de 5,08 bpw y el formato basalt permiten ejecutar el modelo completo en una unica GPU con menos de 48 GB de VRAM.
- **Generacion especulativa de alta velocidad**: el drafter DFlash2 integrado acelera la decodificacion en el runtime basalt, adecuado para aplicaciones interactivas con requisitos de latencia estrictos.

## Benchmarks y rendimiento

El autor proporciona resultados de la suite de calidad basalt con protocolo `--kv nvfp4 256k`, 417 conversaciones (conv 416, 600 filas):

| Metrica | Valor |
|---|---|
| KLD mean | 0,122980 ± 0,005872 |
| KLD mediana / p90 / p95 | 0,001807 / 0,337659 / 0,659548 |
| KLD p99 / p99,9 / max | 1,764348 / 4,287659 / 11,875838 |
| same top-1 | 91,01 ± 0,33% |
| mean dp / RMS dp | -4,86 ± 0,20% / 15,82 ± 0,34% |
| PPL | 1,3138 ± 0,0132 |
| PPL base | 1,1749 ± 0,0061 |
| ln(PPL/base) | 0,111773 ± 0,005316 |
| PPL ratio | 1,118259 ± 0,005946 |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: aproximadamente 44-46 GB para el paquete `.basalt` de 43,45 GiB, mas la cache KV; el protocolo de evaluacion usa cuantizacion nvfp4 a 256k de contexto.
- **GPU recomendadas**: A100 80 GB, H100 80 GB, RTX 6000 Ada (48 GB) o cualquier GPU con al menos 48 GB de VRAM.
- **GPU de consumo**: no cabe en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) en esta cuantizacion de 43,45 GiB; requeriria variantes de menor calidad o el uso de offloading.
- **Despliegue**: exclusivamente en el runtime basalt, que es el formato del paquete; no se mencionan opciones de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-HauhauCS-Balanced-Langleak-EXL3-5.08bpw-Q8PLE-Basalt | 35B tot / 3B act | No disponible (256k en evaluacion) | `.basalt` | Apache-2.0 | Hugging Face (199 descargas) |
| HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced (base) | 35B tot / 3B act | No disponible | Safetensors (no disponible en detalle) | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (original) | 35B tot / 3B act | No disponible | Safetensors | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Al tratarse de una variante `uncensored`, el modelo puede generar contenido no filtrado; se recomienda evaluar su adecuacion antes de usarlo en produccion con usuarios finales.
- Existe riesgo de alucinacion inherente a los modelos de lenguaje de este tamano; la cuantizacion a 5,08 bpw introduce ademas una degradacion medida (KLD mean 0,123; PPL ratio 1,12 respecto al base).
- La licencia Apache-2.0 permite uso comercial, pero las condiciones concretas de uso deben verificarse contra la licencia del modelo base Qwen4-35B-A3B y del repositorio de origen del LoRA.
- La libreria basalt y su formato `.basalt` son especificos del runtime basalt; no hay soporte documentado para otros motores de inferencia, lo que limita la portabilidad del paquete.
- El contexto soportado no esta especificado en la documentacion; el valor de 256k solo aparece como parametro del protocolo de evaluacion.
- No hay informacion sobre sesgos, idiomas soportados ni datos de entrenamiento del modelo base en la informacion proporcionada.
- El paquete tiene 199 descargas y 0 likes; su madurez y mantenimiento en la comunidad son limitados a la fecha de creacion (diciembre de 2026).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Acro748/Qwen4-35B-A3B-HauhauCS-Balanced-Langleak-EXL3-5.08bpw-Q8PLE-Basalt
- Modelo base: https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced
- Checkpoint dequantizado: https://huggingface.co/DavCd/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced-Dequantized-Safetensors
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
