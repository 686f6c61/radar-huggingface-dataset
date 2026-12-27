# kingjones777/Granite-4.1-30B-ROCmFP4-GGUF

## Resumen
Granite-4.1-30B-ROCmFP4-GGUF es una cuantización en formato GGUF del modelo denso ibm-granite/granite-4.1-30b, publicada por el usuario kingjones777. El paquete incluye cuatro variantes cuantizadas (4, 6 y 8 bits con tipos de tensor ROCmFP4 y ROCmFPX) construidas directamente desde el GGUF BF16 oficial de IBM, sin reconversión desde safetensors. Está orientado a hardware AMD, en concreto a las APU Strix Halo (gfx1151, como el Ryzen AI MAX+ 395 con 128 GB de memoria unificada) bajo ROCm 7.2.4.

El modelo base lo desarrolla IBM y pertenece a la familia Granite 4.1. La cuantización busca reducir el tamaño y preservar la precisión de las cabezas de atención mediante tipos de tensor FP4/FP8 nativos de AMD, que no existen en llama.cpp estándar. Esto implica una dependencia estricta del fork ROCmFPX de llama.cpp: los archivos no cargan en builds convencionales como Ollama, LM Studio o llama.cpp mainline.

La relevancia de esta publicación radica en que ofrece puntos de operación medidos y verificados para un modelo de 28.865.728.512 parámetros que, en 4 bits (4,53 bits por peso), ocupa 16,34 GB y alcanza 13,07 tokens/s en decodificación sobre Strix Halo, con 292,81 tokens/s en prefill de 512 tokens. Es el primer paquete ROCmFP4/ROCmFPX publicado para este modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso, 64 capas, hidden 4096, FFN 32768, GQA (el resto de detalles no disponibles) |
| Parámetros totales | 28.865.728.512 (metadatos del Hub; 30B nominales) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_0_ROCMFP4_COHERENT (4,53 BPW), Q6_0_ROCMFPX_AGENT (7,43 BPW), Q8_0_ROCMFPX (8,25 BPW), Q8_0_ROCMFPX_AGENT (8,39 BPW) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantizado con tipos ROCmFP4/ROCmFPX) |

Detalle por variante:

| Archivo | Cuantización | BPW | Tamaño (bytes) | Tamaño (GiB) | `token_embd` | Decode (t/s) | pp512 (t/s) |
|---|---|---:|---:|---:|---|---:|---:|
| `granite-4.1-30b-Q4_0_ROCMFP4_COHERENT.gguf` | 4 bits | 4,53 | 16.348.341.472 | 15,23 | Q6_K | 13,07 | 292,81 |
| `granite-4.1-30b-Q6_0_ROCMFPX_AGENT.gguf` | mixta 6/8 bits | 7,43 | 26.820.404.448 | 24,98 | Q8_0 | 7,73 | 210,63 |
| `granite-4.1-30b-Q8_0_ROCMFPX.gguf` | 8 bits | 8,25 | 29.785.777.376 | 27,74 | Q8_0 | 7,05 | 297,23 |
| `granite-4.1-30b-Q8_0_ROCMFPX_AGENT.gguf` | 8 bits | 8,39 | 30.272.316.640 | 28,19 | Q8_0 | 6,87 | 309,14 |

Las normas y escalas se conservan en FP32. ROCmFP4 emplea 4,5 bits por peso con dos escalas por cada 32 pesos. El repo completo ocupa 103,2 GB.

## Arquitectura y entrenamiento
El modelo base es un transformer denso de 64 capas con dimensión oculta de 4096, FFN de 32768 y atención con consultas agrupadas (GQA). Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. Tampoco se detallan innovaciones técnicas del modelo base más allá de su configuración arquitectónica.

Las innovaciones relevantes de esta publicación están en la cuantización. ROCmFP4 es un formato de 4 bits diseñado para GPU AMD que mantiene 4,5 bits por peso con dos escalas por bloque de 32 pesos. Los tipos ROCmFPX incluyen variantes FP4 y FP8 nativas añadidas por el fork ROCmFPX de llama.cpp, ausentes en el código principal. Las variantes AGENT conservan más tensores de salida de atención en mayor precisión, lo que favorece el uso de tool calling; no obstante, Granite-4.1-30B no incluye cabeza de borrador (draft head), por lo que no hay decodificación especulativa disponible y las variantes AGENT incurren en una pequeña pérdida de velocidad a cambio de precisión. Un detalle técnico relevante: el modelo tiene `tie_word_embeddings = true` y carece por completo de tensor `output.weight`; en consecuencia, `--output-tensor-type` es una opción sin efecto y solo `--token-embedding-type` protege realmente la cabeza de salida durante la cuantización.

## Capacidades
- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`), uso previsto para modelos base cuantizados.
- Razonamiento y operaciones aritméticas básicas: la verificación del autor comprueba 17*23 = 391, capital de Japón = Tokio y días de 2024 = 366.
- Uso con `endpoints_compatible` según los tags del repositorio, lo que indica compatibilidad con API tipo endpoints de Hugging Face.
- Compatibilidad con tool calling y agentes a través de las variantes AGENT, que retienen más tensores de atención en mayor precisión; el grado real de soporte depende del modelo base y no se detalla en la información disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponibles en la información proporcionada.
- Nota: el autor indica explícitamente que el modelo base no incluye cabeza de decodificación especulativa (MTP/EAGLE/draft head).

## Casos de uso
- Inferencia local en APU Strix Halo: despliegue de un modelo de ~29.000 millones de parámetros sobre Ryzen AI MAX+ 395 con 128 GB de memoria unificada; la variante de 4 bits ocupa 15,23 GiB y deja margen ample para el contexto y el sistema operativo, con 13,07 tokens/s sostenidos.
- Asistentes conversacionales de baja latencia en hardware AMD: la variante Q4_0_ROCMFP4_COHERENT ofrece más del doble de velocidad que las de 8 bits con menos de la mitad de huella, adecuada para chat interactivo en un equipo de escritorio con ROCm.
- Procesamiento por lotes de documentación: los 292,81 tokens/s de prefill (pp512) permiten ingestas de texto con contexto largo en entornos con GPU única; útil para clasificación, extracción de campos o resúmenes en pipelines offline.
- Prototipado de agentes y tool calling en equipos de desarrollo AMD: la variante Q8_0_ROCMFPX_AGENT conserva mayor precisión en tensores de salida de atención (y 309,14 tokens/s de prefill), lo que reduce errores en salidas estructuradas durante pruebas de integrantes de agentes.
- Evaluación de cuantizaciones de precisión mixta: la variante Q6_0_ROCMFPX_AGENT (7,43 BPW) permite estudiar la curva de calidad frente a BPW y comparar con la de 4 bits en el mismo hardware.
- Despliegue compatible con clientes tipo endpoints en plataformas AMD: dado el tag `endpoints_compatible`, puede servirse mediante un servidor que exponga la API compatible y ser consumido por aplicaciones web o scripts de terceros.
- Experimentación en investigación con modelos de la familia Granite: permite correr Granite 4.1 30B en una máquina personal Strix Halo sin depender de GPUs de datacenter, aunque restringido al fork ROCmFPX.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K y similares) en la información disponible. El autor solo aporta métricas de rendimiento de inferencia y una verificación funcional 3/3 (17*23 = 391, capital de Japón = Tokio, días de 2024 = 366) con `max_tokens: 1024`.

Rendimiento medido en AMD Ryzen AI MAX+ 395 (Strix Halo, gfx1151), 128 GB unificados, ROCm 7.2.4, con `llama-bench -n 300 -p 512 -r 3`, mediana de 3 ejecuciones:

| Cuantización | Decode (t/s) | pp512 (t/s) | Ancho de banda efectivo (GB/s) | % del pico (~256 GB/s) |
|---|---:|---:|---:|---:|
| Q4_0_ROCMFP4_COHERENT | 13,07 | 292,81 | 213,7 | 83,5 % |
| Q6_0_ROCMFPX_AGENT | 7,73 | 210,63 | 207,3 | 81,0 % |
| Q8_0_ROCMFPX | 7,05 | 297,23 | 210,0 | 82,0 % |
| Q8_0_ROCMFPX_AGENT | 6,87 | 309,14 | 208,0 | 81,2 % |

La relación de velocidad 4 bits/8 bits (1,85×) sigue la relación inversa de tamaños (1,82×), coherente con un modelo denso limitado por ancho de banda.

## Requisitos de hardware
- VRAM o memoria unificada estimada: 15,23 GiB para la variante de 4 bits; entre 24,98 y 28,19 GiB para las variantes de 6 y 8 bits, más el espacio de contexto y estado.
- GPU recomendadas: AMD Ryzen AI MAX+ 395 / Strix Halo (gfx1151) con 128 GB de memoria unificada, que es el único hardware verificado por el autor. No se proporcionan pruebas en otras GPU AMD o NVIDIA.
- ¿Cabe en GPU de consumo? Sí en APUs Strix Halo con memoria unificada de 128 GB. En tarjetas con 16 o 24 GB de VRAM dedicada solo cabe, en principio, la variante de 4 bits con contexto reducido (comportamiento no verificado por el autor).
- Opciones de despliegue: exclusivamente builds de llama.cpp con soporte ROCmFPX (fork ROCmFPX) y ROCm. Con el comando de carga `-ngl 999 -c 4096 -fa on -fit off`. No son compatibles con llama.cpp mainline, Ollama ni LM Studio.
- Latencia y throughput medidos en Strix Halo: 13,07 t/s de decodificación y 292,81 t/s de prefill para la variante de 4 bits; 6,87 t/s y 309,14 t/s para la variante de 8 bits AGENT. No se han medido tiempos de latencia de primer token ni throughput en vLLM o TGI (etiqueta vLLM y TGI: no disponibles).

## Comparativa con modelos similares
No hay datos comparativos de calidad en la información proporcionada; la comparación se limita a las cuatro variantes del mismo repositorio y a su formato frente a QQ estándar.

| Variante | BPW | Tamaño | Decode (t/s) | pp512 (t/s) | Licencia | Formato |
|---|---:|---:|---:|---:|---|---|
| Q4_0_ROCMFP4_COHERENT | 4,53 | 15,23 GiB | 13,07 | 292,81 | Apache-2.0 | GGUF ROCmFP4 |
| Q6_0_ROCMFPX_AGENT | 7,43 | 24,98 GiB | 7,73 | 210,63 | Apache-2.0 | GGUF ROCmFPX mixta |
| Q8_0_ROCMFPX | 8,25 | 27,74 GiB | 7,05 | 297,23 | Apache-2.0 | GGUF ROCmFPX |
| Q8_0_ROCMFPX_AGENT | 8,39 | 28,19 GiB | 6,87 | 309,14 | Apache-2.0 | GGUF ROCmFPX |

Frente a cuantizaciones GGUF estándar del mismo modelo base (por ejemplo, Q4_K_M o Q8_0 en llama.cpp mainline): no disponible en la información proporcionada; no hay comparaciones publicadas ni resultados de calidad (perplejidad, benchmarks) que permitan una equivalencia numérica.

## Limitaciones y advertencias
- Dependencia estricta de árbol: los archivos requieren un build de llama.cpp con ROCmFPX; no cargan en llama.cpp mainline, Ollama ni LM Studio.
- Verificación limitada: solo se validó en AMD Ryzen AI MAX+ 395 (gfx1151) bajo ROCm 7.2.4; el comportamiento en otras GPU AMD, NVIDIA o CPU no está documentado.
- No hay cabeza de decodificación especulativa, por lo que no se puede explotar decodificación especulativa con este modelo.
- La variante Q6_0_ROCMFPX_AGENT no es un punto intermedio: se situa en 7,43 BPW y rinde como las de 8 bits; debe elegirse por precisión, no por tamaño.
- Las variantes AGENT son algo más lentas a cambio de mayor precisión en tensores de atención; no ha sido cuantificado el beneficio de calidad.
- Calidad del modelo base y cuantización no evaluada con benchmarks estándar en esta ficha; riesgo de degradación por cuantización a 4 bits no medido.
- Sesgos, idiomas y contexto del modelo base: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado; al ser un modelo de generación de texto, existe riesgo inherente.
- Licencia Apache-2.0 heredada del modelo base; no se indican restricciones adicionales por parte del autor de la cuantización, aunque conviene revisar los términos del modelo base.
- El repositorio ocupa 103,2 GB por incluir las cuatro variantes; descargar solo el archivo necesario.
- No se han publicado métricas de calidad (perplejidad, MMLU u otras) para estas cuantizaciones.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/kingjones777/Granite-4.1-30B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-30b
- Fork llama.cpp con soporte ROCmFPX: https://github.com/charlie12345/ROCmFPX
