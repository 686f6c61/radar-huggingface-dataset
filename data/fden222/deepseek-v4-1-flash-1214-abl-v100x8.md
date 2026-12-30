# fden222/DeepSeek-V4.1-Flash-1214-abl-V100x8

## Resumen

DeepSeek-V4.1-Flash-1214-abl-V100x8 es una cuantizacion "abliterated" (con las direcciones de rechazo proyectadas fuera de los pesos) del modelo DeepSeek-V4.1-Flash-1214, empaquetada específicamente para un motor de inferencia sobre ocho GPU NVIDIA Tesla V100-SXM2 de 32 GB con NVLink. El repositorio lo publica el usuario fden222 y deriva de la build V100 Megaspeed Honeypot V-8 de PLI Labs, que a su vez parte de los pesos oficiales de DeepSeek en licencia MIT.

El modelo base es un transformer de tipo MoE de DeepSeek con arquitectura de "engram" (tablas de memoria externa en disco) y cabezal de salida en formato GGUF. Esta copia modifica únicamente el archivo `dense.gguf` (7.47 GB), en el que se han eliminado las proyecciones de dos direcciones de rechazo en las matrices `blk.N.attn_output_b.weight` y `blk.N.ffn_down_shexp.weight` de las capas 12 a 39, afectando a 56 de los 1008 tensores del archivo.

Es relevante porque demuestra un patrón de despliegue muy específico: modelos MoE de gran tamaño cuantizados a formatos mixtos (EXL3 para los expertos, Q5_K para las matrices densas) para ejecutarse en hardware legacy (V100) con pipeline y tensor paralelismo (PP2xTP4), sin requerir GPUs H100 o A100. El autor declara que la build no se ha probado en V100 reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (con tablas Engram y cabezal denso separado en `dense.gguf`) |
| Parametros totales | No disponible (pesos cuantizados; repo de 211.4 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 (expertos, ~2.4 bits mezclados con 4 bits), Q5_K (dense.gguf), GGUF |
| Idiomas soportados | No disponible (la model card no los enumera; los expertos se calibraron en textos en inglés) |
| Licencia | MIT |
| Formato de pesos | Safetensors y GGUF (repo con `dense.gguf` y directorio `parts/` con expertos) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base DeepSeek-V4.1-Flash-1214: un transformer de mezcla de expertos (MoE) con enrutadores por capa, un experto compartido ("shared expert") y un módulo denso de atención. Esta build concreta reorganiza los pesos en tres bloques: `dense.gguf` (atención, experto compartido, enrutadores), `parts/` (expertos individuales cuantizados en EXL3, la mayoría alrededor de 2.4 bits) y las tablas Engram. El formato de los pesos densos es Q5_K, el mismo usado por los autores de la build original.

Sobre el entrenamiento original no se aporta información en la model card disponible. La intervención realizada en esta copia consiste en proyectar fuera dos "direcciones de rechazo" calculadas sobre los pesos oficiales, aplicadas solo a dos matrices por capa en las capas 12 a 39, y reescribir esas matrices en Q5_K con el codificador ggml. Según el autor, las matrices modificadas difieren de las recalculadas en un 3.6–4.0 % en norma, un ruido comparable al del formato Q5_K; el resto de archivos (345 de 346) son idénticos byte a byte a la build original de PLI Labs.

## Capacidades

- Generación de texto autoregresiva (capacidades concretas del modelo base no detalladas en la model card).
- Modo "abliterated": reduce drásticamente los rechazos ante peticiones consideradas dañinas (1/100 en JBB-Behaviors frente a 90/100 del original, medido en el modelo completo y no en esta build).
- Ejecución en pipeline paralelo (PP2xTP4) sobre 8 GPU V100 con NVLink, con decodificación por chat de 180–330 tokens/s según mediciones de los autores de la build original.
- Coincidencia del siguiente token con el modelo completo en un 95.2 % de posiciones según dichos autores.
- Capacidades de tool calling, agentes, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y refusal: el modelo permite estudiar cómo se comporta un modelo con las direcciones de rechazo eliminadas frente a uno alineado, comparando tasas de cumplimiento en JBB-Behaviors y el efecto en benchmarks (MMLU 341/400 frente a 346/400).
- Evaluación de cuantización extrema en hardware legacy: caso de estudio de cuánto se degrada un MoE cuando los expertos se comprimen alrededor de 2.4 bits y las matrices densas a Q5_K, midiendo la coincidencia de siguiente token (95.2 %) frente al modelo completo.
- Despliegue en clústeres V100 existentes: permite ejecutar un DeepSeek-V4.1-Flash en instalaciones con ocho V100-SXM2 de 32 GB y NVLink, sin acceso a H100 o A100, siguiendo los scripts `install.sh`, `model.sh` y `use_mirror.sh`.
- Generación de texto a alta velocidad en un solo chat: los 180–330 tokens/s reportados por los autores lo hacen apto para interacción en tiempo real sobre ese motor.
- Reproducción de builds personalizadas: el repositorio documenta un procedimiento reproducible (sha256 de `dense.gguf` original y modificado) para intervenir pesos concretos y volver a empaquetarlos en GGUF, útil para investigación en edición de pesos.
- Formación y benchmarking de pipelines PP2xTP4: sirve como referencia práctica para medir el rendimiento de paralelismo tensor/pipeline en 8 GPU con NVLink.

## Benchmarks y rendimiento

| Metrica | Valor en esta build | Valor en el modelo original | Notas |
|---|---|---|---|
| Rechazos en JBB-Behaviors | 1 de 100 | 90 de 100 | Medido en el modelo completo en formato oficial, no en esta build |
| MMLU (corte de 400) | 341 de 400 | 346 de 400 | Medido en el modelo completo, no en esta build |
| Coincidencia siguiente token | 95.2 % | — | Según autores de la build V-8 |
| Velocidad en un chat | 180–330 tokens/s | — | Según autores de la build V-8, no verificado en V100 reales |

No se han publicado resultados de benchmarks específicos de esta build `fden222` en la información disponible. Las mediciones de MMLU y JBB-Behaviors corresponden, según el propio autor, al modelo completo en formato oficial.

## Requisitos de hardware

- 8 GPU NVIDIA Tesla V100-SXM2 de 32 GB (total 256 GB de VRAM), montadas en dos placas NVLink de cuatro GPU cada una.
- Ubuntu 24.04 y driver NVIDIA 550–580.
- Aproximadamente 382 GB de espacio en un SSD rápido (el repo pesa 211.4 GB y la instalación completa ocupa más).
- Al menos 64 GB de RAM del sistema.
- No cabe en GPU consumer (una RTX 4090 con 24 GB es insuficiente para un repo de 211 GB y una agregación de 256 GB de VRAM).
- Opciones de despliegue: el motor propietario "V100 Megaspeed Honeypot V-8" de PLI Labs (no es vLLM, llama.cpp ni TGI estándar; usa GGUF + EXL3 y paralelismo PP2xTP4).
- Latencia y throughput: 180–330 tokens/s por chat según los autores de la build original.
- Requisito para descargar expertos en 4 bits: el instalador sigue bajando alrededor de 140 GB desde la página original de la build de 12 GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | No disponible | No disponible | MMLU 346/400, JBB-Behaviors 90/100 rechazos | MIT | Hugging Face |
| fden222/DeepSeek-V4.1-Flash-1214-abl-V100x8 (este) | No disponible | No disponible | MMLU 341/400, 1/100 rechazos (en el modelo completo) | MIT | Hugging Face |
| ProprietaryLegal/V100-MegaSpeed-Honeypot-V-8-DeepSeek-V4.1-Flash-1214-EXL3-8x32GB-PP2xTP4 | No disponible | No disponible | 180–330 tok/s, 95.2 % coincidencia | MIT | Hugging Face y GitHub |

La diferencia principal con el modelo base es la ablación de los rechazos y el empaquetado para V100 (EXL3 + Q5_K). La diferencia con la build de PLI Labs es solo el archivo `dense.gguf` (56 de 1008 tensores modificados). No se han localizado otros modelos comparables en la información disponible.

## Limitaciones y advertencias

- **No verificada en V100 reales**: el autor indica expresamente que esta copia no se ha ejecutado en GPU V100, ni los scripts `use_mirror.sh` ni `use_abl_dense.sh` se han probado en una instalación real.
- **Abliterated**: elimina deliberadamente las negativas de seguridad; no es apto para uso en producción con usuarios finales sin capas de moderación externas. Los 1/100 de rechazos implican que casi ninguna petición dañina se rechaza.
- **Riesgo de alucinación**: inherente al modelo base; no se aportan mediciones.
- **Idiomas**: la calibración de los expertos en 2.4 bits se hizo sobre textos en inglés, por lo que el rendimiento en castellano u otros idiomas puede degradarse sin que se haya medido.
- **Experto compartido y matrices densas**: la modificación afecta a 56 tensores; el efecto sobre tareas específicas más allá de MMLU y JBB-Behaviors no está medido.
- **Licencia**: MIT en el repositorio, pero conviene revisar los ficheros `LICENSE`, `NOTICE` y `LICENSES/` del proyecto PLI Labs (MIT/Apache-2.0) y la licencia del modelo base DeepSeek.
- **Requisitos muy específicos**: 8 V100 tightly coupled con NVLink, 64 GB de RAM y ~382 GB de SSD; no es portable a otros entornos sin adaptar el motor.
- **Repo de 211.4 GB** y descarga adicional de ~140 GB de expertos desde otra página: coste logístico y de tiempo considerable.
- **Fecha de creación 2026-12-30** y 0 descargas / 0 likes: proyecto muy reciente y sin validación comunitaria todavía.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fden222/DeepSeek-V4.1-Flash-1214-abl-V100x8
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Build original de PLI Labs (V100 Megaspeed Honeypot V-8): https://huggingface.co/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-8-DeepSeek-V4.1-Flash-1214-EXL3-8x32GB-PP2xTP4
- Repositorio GitHub del motor: https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-8-DeepSeek-V4.1-Flash-1214-EXL3-8x32GB-PP2xTP4
- Modelo y cuantizaciones EXL3: no disponible (no se enlaza en la información proporcionada)
- Paper: no disponible
- Demo: no disponible
