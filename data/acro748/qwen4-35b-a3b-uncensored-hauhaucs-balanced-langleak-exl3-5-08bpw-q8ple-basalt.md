# Acro748/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced-Langleak-EXL3-5.08bpw-Q8PLE-Basalt

## Resumen

Este repositorio contiene un paquete de pesos cuantizados en formato `.basalt` del modelo Qwen4-35B-A3B, una variante MoE de 35.000 millones de parámetros totales y 3.000 millones activos según la nomenclatura del identificador, derivada de la rama "Uncensored HauhauCS Balanced" y fusionada con un LoRA de corrección (langleak-fix). El paquete ha sido producido por el usuario Acro748 mediante el conversor de basalt y está pensado para ejecutarse en el runtime de inferencia basalt.

Técnicamente destaca por combinar varias técnicas en un único artefacto: cuantización ExLlamaV3 a ~5,08 bits por peso con codebook `mul1`, copia densa en Q8 y PLE (copia parcial de baja precisión), tensores de visión restaurados del repositorio oficial Qwen/Qwen4-35B-A3B y una sección drafter DFlash2 para decodificación especulativa. El resultado es un archivo de 43,45 GiB que conserva la torre de visión funcional y reduce el coste de memoria frente al checkpoint original.

Es relevante ahora porque ilustra el ecosistema de cuantizaciones comunitarias de tercera generación (EXL3 + empaquetado propietario + drafter integrado) aplicadas a modelos multimodales MoE, aunque su adopción está condicionada al soporte del runtime basalt y a la ausencia de benchmarks públicos de capacidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer con torre de visión (image-text-to-text); detalles internos no disponibles |
| Parámetros totales | 35B (según identificador del modelo); valor exacto no disponible |
| Parámetros activos | 3B (según identificador del modelo, sufijo A3B); valor exacto no disponible |
| Longitud de contexto | No disponible (la suite de calidad se ejecuta con `--kv nvfp4 256k`, lo que sugiere soporte de hasta 256k en el runtime) |
| Tipos de cuantización | ExLlamaV3 ~5,08 bpw (objetivo 5,0 bpw con `--hq`), codebook `mul1`, copia densa Q8, PLE, i8 para `dense-i8` y `head-i8`, fp8 para `hc-fp8` |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (paquete único de 43,45 GiB) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer multimodal con mezcla de expertos (MoE) y torre de visión, del que no se detallan en la información disponible el número de capas, la composición del dataset ni si hubo RLHF o DPO. La variante "Uncensored HauhauCS Balanced" procede de un fine-tuning comunitario orientado a eliminar filtros de rechazo, sobre el que se ha fusionado el LoRA `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` (190 módulos) junto con `lm_head` en una única operación simultánea.

El proceso de construcción del paquete sí está documentado: se parte de un checkpoint dequantizado en safetensors (`DavCd/...-Dequantized-Safetensors`), se sobrescriben por completo los 333 tensores de visión con los originales de Qwen/Qwen4-35B-A3B para reparar la torre visual, se fusiona el LoRA y se cuantiza con ExLlamaV3 usando `mul1`, `-mae 0.01`, `-cr 250` y `-cc 2048`. Finalmente se empaqueta en basalt con una cadena escalonada (`--ngram-from-base --dense-q8-0`, `--dense-i8 only`, `--head-i8 --hc-fp8 --drafter Dflash2`, `--one-copy`), integrando el drafter DFlash2 de `RadixArk/Qwen4-35B-A3B-Dflash2` para decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con la torre de visión restaurada desde el modelo oficial.
- Decodificación especulativa integrada mediante el drafter DFlash2, orientada a reducir la latencia de generación.
- Capacidad de razonamiento multi-paso presumible por su naturaleza MoE de la familia Qwen, aunque no documentada en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte multilingüe: no disponible (idiomas no declarados).
- Modo "uncensored": el fine-tuning de origen elimina mecanismos de rechazo, lo que amplía el rango de respuestas pero también el riesgo de contenido inapropiado.

## Casos de uso

- Investigación sobre cuantización extrema en MoE: el paquete permite medir la degradación real (KLD, PPL, coincidencia top-1) frente al checkpoint de referencia en un escenario reproducible con la suite de calidad de basalt.
- Evaluación de decodificación especulativa: al incluir el drafter DFlash2, sirve para comparar throughput con y sin speculative decoding en el runtime basalt sobre hardware de gama alta.
- Análisis de visión comparativa: al haberse restaurado los 333 tensores de visión del modelo oficial, permite estudiar el impacto de la cuantización EXL3 sobre tareas image-text-to-text.
- Experimentación con modelos sin filtros de rechazo: útil en estudios de seguridad y alineación sobre comportamiento de modelos "uncensored" y su relación con la cuantización.
- Prototipado de asistentes multimodales en entornos controlados: con 256k de contexto sugerido, permite probar conversaciones largas con entrada de imagen en laboratorio.
- Reproducción de pipelines de conversión: la receta documentada (dequant → restauración de visión → merge LoRA → EXL3 → basalt) sirve como plantilla para otros modelos MoE multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se publica la suite de calidad de basalt, que mide fidelidad de la cuantización frente al checkpoint base, no rendimiento de tareas. Protocolo: `--kv nvfp4 256k`, 417/417 conversaciones (conv 416, 600 filas).

| Métrica | Valor |
|---|---|
| KLD media | 0,122980 ± 0,005872 (naive ± 0,000826) |
| KLD mediana / p90 / p95 | 0,001807 / 0,337659 / 0,659548 |
| KLD p99 / p99.9 / máx. | 1,764348 / 4,287659 / 11,875838 |
| Coincidencia top-1 | 91,01 ± 0,33 % |
| mean dp / RMS dp | −4,86 ± 0,20 % / 15,82 ± 0,34 % |
| PPL | 1,3138 ± 0,0132 |
| PPL base | 1,1749 ± 0,0061 |
| ln(PPL/base) | 0,111773 ± 0,005316 |
| Ratio PPL | 1,118259 ± 0,005946 |

La ratio de perplejidad de 1,118 indica una degradación medible pero moderada atribuible a la cuantización a ~5 bits por peso.

## Requisitos de hardware

- Tamaño del paquete: 43,45 GiB en disco; la VRAM necesaria para inferencia será al menos del mismo orden, más KV cache (protocolo de calidad con `nvfp4` a 256k sugiere gran consumo de cache en contextos largos).
- No cabe en GPUs de consumo con 24 GB (RTX 4090) ni 32 GB; requiere GPUs profesionales o configuraciones multi-GPU.
- GPUs recomendadas: H100 80 GB, A100 80 GB, o configuraciones de dos tarjetas de 48 GB (RTX 6000 Ada, L40S) en tensor paralelo; no hay datos oficiales de prueba.
- Opciones de despliegue: principalmente el runtime basalt; compatibilidad con vLLM, llama.cpp, Ollama o TGI no disponible (formato `.basalt` propietario).
- Latencia y throughput: no disponibles; la inclusión del drafter DFlash2 apunta a mejoras de velocidad con decodificación especulativa, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Qwen4-35B-A3B EXL3 basalt) | 35B totales / 3B activos | No disponible (256k sugerido) | Calidad de cuantización: ratio PPL 1,118, top-1 91,01 % | Apache-2.0 | Hugging Face, requiere runtime basalt |
| HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced | 35B / 3B activos | No disponible | No disponible | Apache-2.0 | Hugging Face (base del paquete) |
| Qwen/Qwen4-35B-A3B (oficial) | 35B / 3B activos | No disponible | No disponible | Apache-2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B / 3B activos | No disponible | No disponible | No disponible | Hugging Face (origen del drafter) |

No se dispone de datos de rendimiento de tareas para ninguna de las variantes, por lo que la comparación se limita a trazabilidad y licencia.

## Limitaciones y advertencias

- La variante "Uncensored" elimina mecanismos de rechazo: puede generar contenido inapropiado, ilegal o peligroso, y no es apta para aplicaciones de cara al público sin capas adicionales de moderación.
- Riesgo de alucinación característico de modelos de lenguaje, agravado por la cuantización a ~5 bpw; el 8,99 % de discrepancias top-1 respecto al base indica desviaciones en la distribución de salida.
- No hay evaluación de tareas publicada (MMLU, código, matemáticas, visión): el rendimiento real es desconocido.
- Idiomas soportados no declarados: no se puede asumir un comportamiento multilingüe fiable, especialmente en español.
- El formato `.basalt` es propietario y dependiente de un runtime concreto; la portabilidad a otras herramientas es limitada.
- La licencia Apache-2.0 se hereda del modelo base y del LoRA; el repo no documenta condiciones adicionales, pero conviene verificar las licencias de los repositorios enlazados (drafter DFlash2 sin licencia visible en la información).
- El fine-tuning y el merge de LoRA modifican el comportamiento respecto al modelo oficial; los resultados no son extrapolables a Qwen4-35B-A3B original.
- El contexto efectivo de 256k solo está sugerido por la configuración de la suite de calidad, no garantizado por documentación.

## Enlaces

- Hugging Face: https://huggingface.co/Acro748/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced-Langleak-EXL3-5.08bpw-Q8PLE-Basalt
- Modelo base: https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced
- Checkpoint dequantizado: https://huggingface.co/DavCd/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced-Dequantized-Safetensors
- Modelo oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
