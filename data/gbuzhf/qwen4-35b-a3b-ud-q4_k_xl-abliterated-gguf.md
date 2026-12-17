# gbuzhf/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF

## Resumen

`gbuzhf/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF` es una cuantización GGUF de Qwen4-35B-A3B, un modelo MoE de 35.000 millones de parámetros totales con 3.000 millones activos, publicado por el usuario gbuzhf sobre los pesos cuantizados de Unsloth. La particularidad del repositorio es que aplica una edición de "abliteración" (ablación direccional de rechazo) sobre 78 tensores del modelo, tomada de OpenUncensored, para reducir las negativas del modelo a petición sin reentrenar.

El repositorio no se limita al archivo de pesos: incluye un llama.cpp parcheado (`llama-q4-cp10`), lanzadores para servir el modelo con 262.144 tokens de contexto en una GPU de 8 GB de VRAM más 32 GB de RAM del sistema, una plantilla de chat denominada Arrow y varios conjuntos de benchmarks y demos. La licencia declarada es Apache-2.0, la misma que los pesos originales.

Su relevancia práctica es que demuestra inferencia de un MoE de 35B con contexto de hasta 425.984 tokens (con K/V en `q4_1`) en hardware de consumo, con ganancias medidas frente al llama.cpp estándar de +27% en decodificación en chat, +34% tras un prompt de 93k tokens y +128% en copia literal.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con Gated DeltaNet (atención lineal) y atención estándar; expertos enrutados y experto compartido |
| Parámetros totales | 35.000 millones (según el identificador del modelo; recuento no verificado) |
| Parámetros activos | 3.000 millones (según el identificador del modelo; recuento no verificado) |
| Longitud de contexto | Hasta 425.984 tokens con K/V en `q4_1`; 262.144 tokens con K/V en `q8_0` |
| Tipos de cuantización | `UD-Q4_K_XL` (Unsloth Dynamic, dos shards, 36,2 GB); también IQ3_XXS de ISTA-DASLab (GSQ-RCO) y variante de alta precisión con K/V en F16 y gates DeltaNet en F32 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), dos shards: `Qwen4-35B-A3B-UD-Q4_K_XL-ablit-00001-of-00002.gguf` y `...-00002-of-00002.gguf`; tamaño total del repo 131,5 GB |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un MoE de 35B totales y 3B activos que combina capas de Gated DeltaNet (atención lineal con estado recurrente) con capas de atención clásica, más un experto compartido y 256 expertos enrutados por capa. La edición de abliteración sustituye 78 tensores: la salida de Gated DeltaNet (`ssm_out`, 20 tensores), la salida de atención (`attn_output`, 6), el `ffn_down_shexp` del experto compartido (26) y el `ffn_down_exps` de los 256 expertos enrutados (26). La transformación es `W' = W - 1,5 B Bᵀ W` sobre el lado de salida de anchura 2.048, con B formado por dos direcciones ortonormales por tensor y aplicada en las capas 8 a 33.

El procedimiento de edición es destacable por su rigor: cada tensor se tomó en BF16 desde el GGUF BF16 de Unsloth, se editó en float64 y se recuantizó con el cuantizador de ggml al tipo original (Q8_0, Q6_K o Q5_K) usando la imatrix de Unsloth, incluida la imatrix por experto para los expertos enrutados. El autor justifica no descomprimir-editar-recomprimir: en un tensor experto de la capa 20 (Q6_K) ese atajo añade un 37% más de error de redondeo (0,0245 frente a 0,0178 relativo). Como comprobación, la misma receta sin editar reconstruye los 52 tensores Q8_0 byte a byte y los 26 tensores K-quant de expertos al 97,7-99,9% de bytes con el mismo error. Los 19,0 GB fuera de los 78 tensores son idénticos al shard 1 de Unsloth. No se dispone de datos sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO).

La variante de alta precisión mantiene K/V de atención en F16, los gates de DeltaNet en F32, el embedding en Q8_0 y la tabla n-gram de Unsloth en Q8_0 (error de fila 0,5% frente a 7,6%), con 10,6 GB más de disco.

## Capacidades

- Generación de texto y razonamiento en modo "thinking" (etiquetas think), con velocidades medidas de 24,5 t/s en fase de pensamiento.
- Generación de código: en la demo el agente escribió 1.781 líneas (71 KB) de JavaScript/three.js en una sola pasada y las depuró con 19 parches.
- Uso de herramientas y agentes multi-paso: la demo emplea Hermes Agent con 39 ejecuciones en navegador y 10 comprobaciones de visión.
- Contexto largo de hasta 425.984 tokens, con 141.814 tokens usados en la última llamada de la demo.
- Multilingüe: no disponible (los idiomas del modelo base no se documentan en la información proporcionada).
- Sin censura: la edición de abliteración elimina las direcciones de rechazo en las capas 8-33, orientada a reducir negativas a petición.
- Decodificación especulativa por n-gram (sin MTP) y plantilla de chat Arrow 4.2.2.

## Casos de uso

- Agentes de programación autónomos: el modelo puede escribir, ejecutar y depurar proyectos completos en una sesión larga; la demo de un dungeon crawler en three.js se completó en 73 min 13 s desde un único prompt, con 15k tokens de diseño y 141k tokens de contexto en la última llamada.
- Asistentes con memoria de sesión extensa: con 262.144 tokens en `q8_0` o 425.984 en `q4_1` cabe un historial de agente con transcripciones, archivos de memoria `.arrow` y salidas de herramientas sin compactación frecuente.
- Inferencia en equipos de consumo: los lanzadores permiten servir el modelo en 8 GB de VRAM (por ejemplo, RTX 3070 Ti Laptop) más 32 GB de RAM, lo que habilita prototipos locales de un MoE de 35B.
- Procesamiento de documentos largos: la ventana de 425k tokens permite analizar repositorios, expedientes o libros completos en una sola pasada, con la penalización de velocidad conocida (19 t/s a ~140k tokens en la demo).
- Generación de código en pipelines de CI/CD: el formato GGUF y el llama.cpp parcheado permiten integrar el modelo en scripts de revisión o generación de parches con tool calling, aunque la ausencia de datos de benchmarks de código impide garantizar calidad.
- Investigación sobre abliteración y alineación: el repositorio documenta la receta exacta (direcciones, fuerza 1,5, capas 8-33) y las comprobaciones de error de cuantización, útil para reproducir o evaluar el efecto de la ablación direccional.
- Chat sin filtros de rechazo en entornos controlados: la variante sin censura reduce las negativas a petición, adecuada para investigación de seguridad o generación creativa, con las advertencias legales correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos son de rendimiento de inferencia, comparando el llama.cpp parcheado `llama-q4-cp10` con el llama.cpp estándar en el mismo commit, sobre RTX 5060 Ti 16 GB, Xeon E5-2696 v4, 63 GB de RAM, Linux, con ISTA GSQ-RCO IQ3_S, contexto de 262k y K/V en `q8_0`:

| Métrica | llama.cpp estándar | llama-q4-cp10 | Diferencia |
|---|---|---|---|
| Decodificación, chat | 29,0 t/s | 36,9 t/s | +27% |
| Decodificación tras prompt de 93k tokens | 22,1 t/s | 29,6 t/s | +34% |
| Copia literal | 61,0 t/s | 138,9 t/s | +128% |
| Prefill, prompt de 93k tokens | 1.070 t/s | 911 t/s | -15% |

En la demo sobre RTX 3070 Ti Laptop 8 GB (i7-12700H, 32 GB de RAM, Windows 11) con IQ3_S y contexto de 425.984 tokens: 27,1 t/s generando código, 24,5 t/s en modo pensamiento y 19 t/s a ~140k tokens de contexto.

## Requisitos de hardware

- VRAM: el `UD-Q4_K_XL` ocupa 36,2 GB en disco; con descarga parcial de capas a RAM del sistema el autor lo sirve en 8 GB de VRAM más 32 GB de RAM. La variante IQ3_XXS cabe igualmente en 8 GB de VRAM con 32 GB de RAM para 425.984 tokens.
- GPU recomendadas: RTX 3070 Ti Laptop 8 GB (demo verificada), RTX 5060 Ti 16 GB (benchmarks verificados). Para el Q4_K_XL completo en GPU se necesita una GPU de 48 GB o superior (A6000, A100 80 GB, H100), aunque no se documenta en la información disponible.
- Cabe en GPU de consumo: sí, en 8 GB con offload a RAM del sistema; en 16 GB con cuantizaciones IQ3 y contexto moderado.
- Despliegue: llama.cpp con el binario parcheado `llama-q4-cp10` (tarballs para Windows y Linux en el repositorio), lanzadores incluidos para 262.144 y 425.984 tokens, plantilla Arrow 4.2.2; vLLM, Ollama y TGI no están documentados para este repositorio.
- Latencia y throughput: 27,1 t/s en código y 24,5 t/s en pensamiento en la demo; 36,9 t/s en chat con el parche frente a 29,0 t/s sin él; prefill de 911-1.070 t/s con prompt de 93k tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (Qwen4-35B-A3B UD-Q4_K_XL abliterated) | 35B totales / 3B activos | Hasta 425.984 tokens | 36,9 t/s decodificación (parche); sin benchmarks de calidad | Apache-2.0 | GGUF en Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | No disponible en la información | No disponible | Apache-2.0 | GGUF en Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales / 3B activos | No disponible | No disponible | No disponible | Hugging Face |
| ISTA-DASLab Qwen4-35B-A3B GSQ-RCO IQ3_XXS | 35B totales / 3B activos | 425.984 tokens con el lanzador de este repo | 36,9 t/s decodificación (misma configuración) | No disponible | Incluido en este repositorio |

## Limitaciones y advertencias

- La abliteración elimina direcciones de rechazo en las capas 8-33; puede degradar la coherencia, la precisión en tareas sensibles y la calibración del modelo, y no hay benchmarks de calidad que cuantifiquen el impacto.
- Riesgo de alucinación: no hay evaluación publicada de fidelidad ni de tasas de alucinación para este modelo ni para su base.
- El contexto de 425.984 tokens exige K/V en `q4_1`, lo que reduce la precisión de la atención; con K/V en `q8_0` el máximo documentado es 262.144 tokens.
- La variante de alta precisión consume 10,6 GB más de disco y provoca compactaciones de contexto más frecuentes en sesiones de agente largas.
- El rendimiento del parche tiene un coste: el prefill cae un 15% frente al llama.cpp estándar.
- El recuento de parámetros (35B/3B) proviene del identificador y no está verificado; no debe usarse para inferir tamaño de pesos ni VRAM.
- Licencia Apache-2.0 en los pesos, pero el uso comercial de una variante sin censura requiere revisar las políticas del proveedor y la legislación aplicable; los idiomas soportados no están documentados.
- El repositorio depende de un llama.cpp parcheado y de lanzadores propios; no hay soporte documentado en vLLM, Ollama ni TGI.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gbuzhf/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF
- Modelo base cuantizado: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Edición de rechazo de origen: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Demo jugable: https://huggingface.co/spaces/gbuzhf/torchlight-depths
- Carpeta de la demo y transcripción: https://huggingface.co/gbuzhf/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF/tree/main/demo_dungeon-crawler
- Benchmarks stock vs cp10: https://huggingface.co/gbuzhf/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF/tree/main/benchmarks/stock-vs-cp10
- Variante de alta precisión: https://huggingface.co/gbuzhf/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF/tree/main/high-precision
- Variante ISTA IQ3_XXS sin censura: https://huggingface.co/gbuzhf/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF/tree/main/ISTA-GSQ-RCO-IQ3_XXS-Uncensored
