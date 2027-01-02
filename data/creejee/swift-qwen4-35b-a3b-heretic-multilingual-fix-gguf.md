# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF es un repositorio de cuantizaciones GGUF publicado por el usuario CreeJee sobre el modelo Swift-Qwen4-35B-A3B, un transformer de tipo MoE (mezcla de expertos) con 35.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura del identificador del modelo. El paquete combina varias derivaciones: la base Swift de ukisai, la variante Heretic de OS-Software con rechazos ortogonalizados, el ajuste langleak-fix de Baguvics y el parche Multilingual-Fix v3.2 de LPFchan, ademas de una rama GSQ-RCO de ISTA-DASLab.

El repositorio ofrece nueve niveles de cuantizacion pre-mergeados que cubren desde formatos GSQ-RCO de 2 y 3 bits (IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S) hasta Unsloth Dynamic en 4, 5, 6 y 8 bits (UD-IQ4_XS, UD-Q4_K_XL, UD-Q5_K_XL, UD-Q6_K_XL, UD-Q8_K_XL), junto con el proyector multimodal `mmproj-BF16.gguf` y una LoRA standalone en F16 de 83,4 MiB. Es relevante porque permite ejecutar localmente un modelo multimodal con soporte de decodificacion especulativa MTP y despliegue en llama.cpp, LM Studio, Ollama y Strata.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con proyector multimodal y cabezal MTP para decodificacion especulativa |
| Parametros totales | 35.000 millones (segun el identificador del modelo; recuento de parametros no verificado) |
| Parametros activos | 3.000 millones (segun el identificador del modelo; recuento no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S, IQ3_M, IQ4_XS, UD-IQ4_XS, UD-Q4_K_XL, UD-Q5_K_XL, UD-Q6_K_XL, UD-Q8_K_XL, Q5_1, Q8_0; LoRA standalone en F16 |
| Idiomas soportados | No disponible (el modelo incluye un parche denominado Multilingual-Fix y referencias a coreano en las etiquetas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (shards de dos partes), proyector `mmproj-BF16.gguf`, LoRA GGUF, drafters DFlash2 en Q8_0 y Q4_K_M |

## Arquitectura y entrenamiento

El modelo de origen es un transformer MoE con 35.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura del autor. El repositorio distribuye derivados mergeados en una pasada en FP32 a partir de pesos BF16: la base `ukisai/Swift-Qwen4-35B-A3B`, la variante `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic` (que segun la model card aplica ortogonalizacion de rechazo en 44 tensores de proyeccion BF16 de las capas 18 a 39, sin tocar ninguno de los 40 expertos enrutados), el parche `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` con escala 1.0 y el parche `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` (rank 37, escala 0.80, sobre `lm_head`). Tambien se integra la rama GSQ-RCO de `ISTA-DASLab`.

Las cuantizaciones siguen dos lineas: GSQ-RCO, con formatos agresivos de 2 y 3 bits orientados a bajo consumo de memoria, y Unsloth Dynamic v3.5 (commit `61e125a455`), que aplica cuantizacion dinamica por capa con precision especial en tablas PLE (per-layer embedding). El runtime recomendado es llama.cpp a partir de la build `b13077`, con `--spec-type draft-mtp` para activar los 30 tensores MTP `blk.40.*` incluidos en el shard 1 y `-ot per_layer_token_embd=CPU` para mantener la tabla de embeddings en RAM del sistema. No hay datos publicados sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto multimodal: el pipeline es `image-text-to-text` y el repositorio incluye el proyector `mmproj-BF16.gguf`.
- Razonamiento y generacion de codigo: capacidades esperables de la familia Qwen4, aunque el repositorio no documenta resultados que las cuantifiquen.
- Soporte multilingue mejorado mediante el parche Multilingual-Fix v3.2; las etiquetas mencionan coreano de forma explicita.
- Decodificacion especulativa mediante MTP (multi-token prediction) con los drafters DFlash2 incluidos (`dflash-Qwen4-35B-A3B-Q8_0.gguf` de 431 MB y `dflash-Qwen4-35B-A3B-Q4_K_M.gguf` de 240 MB).
- Modo de rechazos reducido o eliminado (Heretic v3), orientado a investigacion de alineacion y escritura creativa sin restricciones.
- Compatibilidad con LoRA en tiempo de ejecucion via `llama.cpp --lora` y `Basalt v0.12.0+ --adapter`.
- Compatibilidad con `--jinja`, flash attention y carga directa en Strata v0.2.47+.
- No se documenta en el repositorio el soporte de tool calling, function calling ni de agentes multi-paso.

## Casos de uso

- Investigacion de alineacion y seguridad: el modelo permite estudiar el efecto de la ortogonalizacion de rechazo en 44 tensores de proyeccion comparando la variante Heretic con la base estandar, en un entorno local con licencia Apache 2.0.
- Escritura creativa sin filtros: para autores que necesitan narrativa sin rechazos automaticos, los niveles UD-Q4_K_XL y UD-Q5_K_XL ofrecen un equilibrio entre calidad y memoria en GPUs de gama alta.
- Evaluacion multilingue local: el parche Multilingual-Fix esta pensado para corregir fugas entre idiomas; puede probarse en tareas de traduccion y generacion en coreano y otras lenguas en equipos sin acceso a la nube.
- Despliegue en equipos con memoria limitada mediante los niveles GSQ-RCO de 2 y 3 bits (IQ2_S, IQ3_XXS), pensados para servidores con poca VRAM o configuraciones con descarga de capas a CPU.
- Aceleracion de inferencia con decodificacion especulativa: los drafters DFlash2 y los tensores MTP permiten reducir la latencia en llama.cpp `b13077` o superior con `--spec-type draft-mtp`.
- Flujos con vision locales: el proyector `mmproj-BF16.gguf` habilita tareas de imagen-texto en LM Studio o llama.cpp sin servicios externos.
- Experimentacion con adaptadores LoRA: la LoRA standalone de Heretic (83,4 MiB, rank <= 256, alpha 0.0) permite alternar entre comportamiento estandar y sin rechazos sobre una base limpia con `--lora`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no se han publicado cifras de VRAM en el repositorio. El tamano del repositorio es de 349,1 GB e incluye todos los niveles de cuantizacion, no una sola descarga.
- Como referencia de pesos, la model card cita `UD-Q5_K_M` con `27,02 + 15,36 GB` en dos shards; el resto de niveles no tienen tamano publicado en la informacion disponible.
- GPU recomendadas: no se especifican modelos concretos (A100, H100, RTX 4090). El repositorio menciona compatibilidad con llama.cpp, LM Studio, Ollama, Strata y una linea AMD ROCm (Radiance IQR-V4) en un repositorio hermano.
- Colocacion recomendada: `-ot per_layer_token_embd=CPU` para mantener la tabla de embeddings PLE en RAM del sistema y reservar la VRAM de la GPU para el tronco y los expertos activos.
- Opciones de despliegue: llama.cpp (build `b13077` o superior obligatoria para MTP), LM Studio, Ollama, Strata v0.2.47+ y Basalt v0.12.0+; para Apple Silicon existe el repositorio hermano Unified-oMLX y para AMD ROCm el repositorio Unified-Radiance.
- Latencia y throughput: no disponible.
- Ajustes recomendados de ejecucion: `--spec-type draft-mtp`, `--jinja`, flash attention activado y muestreo con `--temp 0.7 --top-p 0.95 --top-k 20 --repeat-penalty 1.05`.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos de rendimiento de modelos alternativos de la misma categoria que permitan una comparacion cuantitativa. Como referencia estructural, el propio repositorio enlaza varias variantes de la misma familia (Heretic-GGUF, Multilingual-Fix-GSQ-RCO-GGUF, Multilingual-Fix-Unsloth-UD-GGUF, Heretic-Cyber-GGUF, Strata y Basalt), todas derivadas de la misma base Swift-Qwen4-35B-A3B.

## Limitaciones y advertencias

- El modelo es un derivado con rechazos eliminados o reducidos: la model card advierte explicitamente de que las respuestas de seguridad integradas pueden estar muy disminuidas, y se distribuye "tal cual" para investigacion, evaluacion de alineacion, escritura creativa y experimentacion local controlada.
- El usuario asume la responsabilidad total de las salidas generadas; no es adecuado para produccion sin controles de contenido adicionales.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Recuento de parametros no verificado por Hugging Face: las cifras de 35B totales y 3B activos proceden unicamente del identificador del modelo y no deben usarse para inferir tamano de pesos ni VRAM.
- Compatibilidad de runtime fragil: las builds de llama.cpp entre `b12971` y `b13076` ignoran silenciosamente los 30 tensores MTP `blk.40.*`, desactivando la decodificacion especulativa sin aviso.
- Longitud de contexto, idiomas exactamente soportados y datos de entrenamiento no disponibles.
- Las etiquetas incluyen `image-text-to-text` y `vision`, pero no se detalla la arquitectura del proyector ni las tareas de vision evaluadas.
- La licencia Apache 2.0 permite uso comercial del codigo y los pesos, pero el descargo de responsabilidad del autor traslada al usuario la responsabilidad sobre el contenido generado.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF
- Modelo base principal: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Variante Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- GGUF base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- Ramas GSQ-RCO: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF y https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Repositorios hermanos del autor: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF, https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF, https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX y https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-Radiance
