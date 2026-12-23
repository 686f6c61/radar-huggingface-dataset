# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF es una distribución de cuantizaciones GGUF del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, publicado por el usuario CreeJee. El paquete agrupa nueve niveles de cuantización pre-fusionados (cuatro GSQ-RCO y cinco Unsloth Dynamic), un proyector multimodal `mmproj-BF16.gguf` para visión y una LoRA independiente de 190,4 MiB para aplicar el efecto "Heretic" sobre otras variantes.

La relevancia de este repositorio radica en que combina en un único punto de descarga tres modificaciones sobre el modelo base: la ortogonalización de rechazos "Heretic v3" (abliterated/uncensored), el parche `langleak-fix` de Baguvics y el `Multilingual-Fix v3.2` de LPFchan, todo fusionado en FP32 desde BF16 puro. Además, incorpora drafters de decodificación especulativa (`DFlash2`) y cuantizaciones dinámicas de Unsloth, lo que permite ejecutar un MoE de 35B en GPUs de consumo con 24 GB de VRAM o en configuraciones de servidor con 32-48 GB.

El modelo está orientado a investigación, evaluación de alineamiento y escritura creativa sin restricciones de rechazo, y se distribuye bajo licencia Apache 2.0. El repositorio ocupa 283,7 GB y acumula 34.104 descargas y 5 "likes" en Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), con expertos compartidos y enrutados; soporte multimodal (image-text-to-text) vía proyector `mmproj` |
| Parámetros totales | 35.000 millones (según el nombre del modelo; recuento no verificado por el autor del repositorio) |
| Parámetros activos | 3.000 millones (según el nombre del modelo; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GSQ-RCO: `IQ2_S`, `Q2_K_XL`, `IQ3_XXS`, `IQ3_S`; Unsloth Dynamic: `UD-IQ4_XS`, `UD-Q4_K_XL`, `UD-Q5_K_XL`, `UD-Q5_K_M`, `UD-Q6_K_XL`, `UD-Q8_K_XL`; proyector de visión `mmproj-BF16`; LoRA Heretic en GGUF (190,4 MiB) |
| Idiomas soportados | No disponibles en la información proporcionada (etiquetas mencionan `multilingual-fix` y `korean`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, LM Studio, Ollama) |

Tabla de tamaños por nivel de cuantización (según la model card):

| Nivel | Shard 1 | Shard 2 (PLE) | Total | Nota |
|---|---:|---:|---:|---|
| GSQ-RCO-IQ2_S | 13,19 GiB | IQ4_NL 10,73 GiB | 23,91 GiB | 2,75 bpw |
| GSQ-RCO-Q2_K_XL | 14,12 GiB | IQ4_NL 10,73 GiB | 24,85 GiB | 3,00 bpw |
| GSQ-RCO-IQ3_XXS | 15,08 GiB | IQ4_NL 10,73 GiB | 25,81 GiB | 3,25 bpw |
| GSQ-RCO-IQ3_S | 16,02 GiB | IQ4_NL 10,73 GiB | 26,75 GiB | 3,50 bpw |
| UD-IQ4_XS | 19,49 GiB | IQ4_NL 10,73 GiB | 30,21 GiB | 4 bits ligero |
| UD-Q4_K_XL | 23,14 GiB | IQ4_NL 10,73 GiB | 33,87 GiB | 4 bits "daily driver" |
| UD-Q5_K_XL | 25,93 GiB | Q5_1 14,31 GiB | 40,23 GiB | 5 bits + PLE Q5_1 |
| UD-Q6_K_XL | 28,36 GiB | Q8_0 20,27 GiB | 48,63 GiB | 6 bits + PLE Q8_0 |
| UD-Q8_K_XL | 36,63 GiB | Q8_0 20,27 GiB | 56,90 GiB | 8 bits + BF16 `shexp` |

## Arquitectura y entrenamiento

El modelo base es un Qwen4-35B-A3B, un transformer de mezcla de expertos con aproximadamente 35.000 millones de parámetros totales de los que unos 3.000 millones se activan por token. La model card no detalla el número de capas, la dimensión oculta ni el número exacto de expertos enrutados, pero sí indica que la ortogonalización "Heretic v3" afecta a 44 tensores de proyección BF16 en las capas 18 a 39 y no toca ninguno de los 40 expertos enrutados (`0 / 40`). El modelo incluye además expertos compartidos (`shexp`), que en el nivel `UD-Q8_K_XL` se conservan en BF16 (22 tensores BF16 y 22 Q8_0).

La fusión se realizó en una sola pasada en FP32 a partir de BF16 puro, combinando tres contribuciones: `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic` (ortogonalización de rechazos), `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` (parche de fuga de idioma, `scale=1.0`) y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` (v3.2, `rank=37`, `scale=0.80` sobre `lm_head`). El repositorio incluye verificación de integridad: las nueve variantes pasaron comprobaciones de coseno T1 (`>= 0,997054`), verificación SHA-256 de 44/44 tensores Q8_0/BF16 frente al payload puro BF16 fusionado en FP32 y validación de split de 912 tensores.

Como innovación técnica destacable, el paquete incorpora drafters de decodificación especulativa `DFlash2` bajo el directorio `MTP/`: `dflash-Qwen4-35B-A3B-Q8_0.gguf` (431 MB) y `dflash-Qwen4-35B-A3B-Q4_K_M.gguf` (240 MB). No se especifican en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO).

## Capacidades

- Generación de texto y razonamiento en modo conversacional multi-turno.
- Capacidad multimodal image-text-to-text mediante el proyector `mmproj-BF16.gguf` (0,84 GiB).
- Soporte de decodificación especulativa con drafters `DFlash2` incluidos en el repositorio.
- Modificaciones multilingües (`Multilingual-Fix v3.2`) y corrección de fuga de idioma (`langleak-fix`), con etiqueta específica para coreano.
- Ortogonalización de rechazos ("Heretic v3") que reduce o elimina las negativas de seguridad integradas.
- Compatibilidad con llama.cpp, LM Studio y Ollama por el formato GGUF.
- Capacidad de aplicar la LoRA Heretic de forma independiente (`--lora`) sobre otras variantes "Clean" como `UD-Q4_K_M`.
- No se documentan en la información disponible capacidades de tool calling, function calling ni razonamiento agéntico multi-paso.

## Casos de uso

- Investigación de alineamiento y evaluación de seguridad: el modelo permite estudiar cómo la ortogonalización de rechazos afecta al comportamiento del modelo en prompts sensibles, comparando las variantes Heretic con las versiones base sin modificar.
- Escritura creativa sin restricciones: útil para generar narrativa, diálogos o guiones donde los rechazos automáticos del modelo base interrumpen el flujo creativo; el nivel `UD-Q4_K_XL` ofrece el mejor equilibrio calidad/tamaño para uso diario en una GPU de 24 GB.
- Experimentación local en GPUs de consumo: los niveles GSQ-RCO `IQ3_XXS` (25,81 GiB) e `IQ3_S` (26,75 GiB) permiten ejecutar el MoE en GPUs de 16-24 GB con cuantización agresiva, mientras que `UD-Q4_K_XL` (33,87 GiB) es la opción recomendada para 24 GB o más de VRAM.
- Análisis de imágenes con modelos abiertos: mediante `mmproj-BF16.gguf` y `-mm`, el modelo puede describir imágenes, extraer texto o responder preguntas visuales en un entorno local sin dependencias de API.
- Evaluación de cuantizaciones dinámicas: el repositorio sirve como banco de pruebas para comparar GSQ-RCO frente a Unsloth Dynamic en términos de perplejidad y calidad percibida, dado que cada nivel incluye hashes SHA-256 verificables.
- Despliegue con decodificación especulativa: los drafters `DFlash2` permiten reducir la latencia en inferencia local con llama.cpp, útil para prototipos interactivos donde el throughput importa.
- Ajuste fino posterior: la LoRA Heretic independiente de 190,4 MiB puede aplicarse sobre otras variantes del modelo base para reproducir el efecto uncensored sin descargar el paquete completo.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card incluye una imagen de gráfico (`assets/plots/Qwen4-35B-A3B-benchmarks_bars.png`) pero no se proporcionan los valores concretos en el texto.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 24 GiB (GSQ-RCO-IQ2_S, 23,91 GiB) y 57 GiB (UD-Q8_K_XL, 56,90 GiB) según el nivel elegido, más el proyector de visión (0,84 GiB) si se usa multimodalidad.
- GPU recomendadas: para 24 GB de VRAM, `UD-Q4_K_XL` (33,87 GiB, con offload parcial) o `GSQ-RCO-IQ3_XXS` (25,81 GiB); para 32 GB, `UD-Q5_K_XL` (40,23 GiB, con offload); para 48 GB o más, `UD-Q6_K_XL` (48,63 GiB); para servidores con 64 GB o más, `UD-Q8_K_XL` (56,90 GiB).
- Cabe en GPU de consumo: sí, en GPUs de 24 GB como la RTX 4090 con los niveles GSQ-RCO (IQ2_S a IQ3_S) y con `UD-Q4_K_XL` si se permite offload a RAM del sistema.
- Opciones de despliegue: llama.cpp (soporte nativo GGUF y `--lora`), LM Studio, Ollama; el formato GGUF es compatible con estas herramientas según las etiquetas del repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada; la decodificación especulativa con `DFlash2` está pensada para mejorar la latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF | 35B totales / 3B activos (no verificado) | No disponible | Apache 2.0 | GGUF en Hugging Face |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B / 3B (no verificado) | No disponible | No disponible | Base del merge; disponible en HF |
| ukisai/Swift-Qwen4-35B-A3B | 35B / 3B (no verificado) | No disponible | No disponible | Base del merge; disponible en HF |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B / 3B (no verificado) | No disponible | No disponible | Base de los niveles GSQ-RCO; disponible en HF |

No se dispone de datos de rendimiento comparativo en la información proporcionada, por lo que la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo incorpora ortogonalización de rechazos ("Heretic v3") que reduce o elimina sustancialmente las negativas de seguridad integradas; el autor lo distribuye estrictamente "AS IS" para investigación, evaluación de alineamiento, escritura creativa y experimentación local controlada, y el usuario asume la responsabilidad total sobre las salidas.
- Riesgo de alucinación no cuantificado en la información disponible.
- No se especifican sesgos conocidos ni limitaciones de contexto o idioma más allá de las etiquetas `multilingual-fix` y `korean`.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones uncensored pueden entrar en conflicto con políticas de uso aceptable de plataformas de despliegue; conviene revisar los términos de cada proveedor.
- El recuento de parámetros (35B/3B) no está verificado por el autor del repositorio y procede del nombre del modelo; no debe inferirse VRAM a partir de él sin comprobar los tamaños reales de los ficheros.
- El repositorio ocupa 283,7 GB; descargar todos los niveles no es necesario y conviene seleccionar solo el tier adecuado al hardware.
- Los datos de entrenamiento del modelo base no están documentados en la información proporcionada, lo que limita la evaluación de sesgos y de calidad multilingüe.
- La fusión de LoRAs (langleak-fix y Multilingual-Fix v3.2) puede introducir regresiones no documentadas en tareas específicas; se recomienda validar con pruebas propias antes de usar en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF
- Modelo base Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Modelo base Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo base Swift GGUF: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- Modelo base Swift GSQ-RCO GGUF: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo base GSQ-RCO GGUF: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
