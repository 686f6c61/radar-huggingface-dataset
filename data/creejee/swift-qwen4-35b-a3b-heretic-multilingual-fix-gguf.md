# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF es un paquete de cuantizaciones GGUF publicado por CreeJee a partir de un modelo base MoE de 35B de parámetros totales y 3B activos, derivado de la familia Qwen4-35B-A3B. El repositorio distribuye nueve niveles de cuantización pre-fusionados (cuatro GSQ-RCO de baja precisión y cinco Unsloth Dynamic), junto con un proyector multimodal `mmproj-BF16.gguf` y una LoRA independiente de 190,4 MiB para aplicar el efecto "Heretic" sobre otras variantes limpias.

La particularidad del modelo es la combinación de tres modificaciones en un único merge FP32 desde BF16 puro: la ortogonalización de rechazos "Heretic v3" (44 tensores de proyección en las capas 18 a 39, sin tocar los 40 expertos enrutados), el parche `langleak-fix` de Baguvics y el `Multilingual-Fix v3.2` de LPFchan (rango 37, escala 0,80 sobre `lm_head`). El resultado es un modelo con rechazos de seguridad incorporados sustancialmente reducidos, orientado a investigación, evaluación de alineamiento y escritura creativa.

Es relevante porque demuestra un flujo reproducible de merge multi-LoRA en un MoE grande y porque ofrece cuantizaciones desde 23,91 GiB hasta 56,90 GiB, permitiendo ejecutar un modelo de 35B/3B activos en GPUs de 16 GB hasta 64 GB con llama.cpp, LM Studio u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), con proyector de visión multimodal y soporte MTP |
| Parametros totales | 35B (según nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (según nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GSQ-RCO: IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S. Unsloth Dynamic: UD-IQ4_XS, UD-Q4_K_XL, UD-Q5_K_XL, UD-Q6_K_XL, UD-Q8_K_XL. Proyector de visión en BF16. LoRA en GGUF |
| Idiomas soportados | no disponibles (etiqueta `multilingual-fix` y `korean` en los tags, sin lista oficial) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (shards de dos partes por nivel; `mmproj-BF16.gguf`; LoRA GGUF) |

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura Mixture-of-Experts, con 35B de parámetros totales y 3B activos por token, según la nomenclatura del repositorio. Incluye un proyector de visión (`mmproj-BF16.gguf`, 0,84 GiB) para tareas image-text-to-text y soporte MTP (multi-token prediction) según los tags. La cuantización de los niveles Unsloth Dynamic separa los expertos enrutados del "trunk" y del PLE (probablemente *parallel layer experts* o módulo equivalente), con tamaños de shard distintos: por ejemplo, `UD-Q8_K_XL` usa 36,63 GiB para la shard 1 y 20,27 GiB en `Q8_0` para el PLE.

El entrenamiento original de Qwen4-35B-A3B no está documentado en la información proporcionada. Lo que sí se documenta es el proceso de merge: un merge en una sola pasada en FP32 desde BF16 puro que combina `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic` (Heretic v3, 44 tensores de proyección en capas 18 a 39, 0 de 40 expertos enrutados modificados), `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` (escala 1,0) y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` (rango 37, escala 0,80 sobre `lm_head`). Los niveles GSQ-RCO se construyen sobre `ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF` y los Unsloth Dynamic sobre `ukisai/Swift-Qwen4-35B-A3B-GGUF`. Todos los niveles pre-fusionados pasaron comprobaciones de coseno T1 (≥ 0,997054), verificación SHA-256 de los 44 tensores escritos en Q8_0/BF16 y validación de split de 912 tensores.

## Capacidades

- Generación de texto y razonamiento en un modelo MoE de 35B con 3B activos.
- Capacidades multimodales image-text-to-text mediante el proyector `mmproj-BF16.gguf` (requiere `-mm mmproj-BF16.gguf` en llama.cpp).
- Soporte de cuantización dinámica Unsloth (UD) con mezcla de tipos por tensor y PLE separado.
- Soporte de LoRA independiente (`--lora`) para aplicar el efecto Heretic sobre niveles limpios adicionales como `UD-Q4_K_M`.
- Modo "uncensored/abliterated": rechazos de seguridad incorporados sustancialmente reducidos o eliminados.
- Capacidades multilingües mejoradas mediante `Multilingual-Fix v3.2` y `langleak-fix` (tags `korean` y `multilingual-fix`).
- Soporte MTP (multi-token prediction) según los tags del repositorio.
- Compatibilidad con llama.cpp, LM Studio y Ollama.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Investigación de alineamiento y evaluación de rechazos: el modelo permite estudiar cómo cambia el comportamiento de rechazo tras ortogonalizar 44 tensores de proyección en capas 18 a 39 sin tocar los expertos enrutados, comparando contra el modelo base limpio.
- Escritura creativa sin filtros: para generar narrativa, guiones o diálogo donde los rechazos del modelo base limitan la producción; adecuado por el efecto Heretic y por el contexto de un MoE de 35B con 3B activos que reduce coste de inferencia.
- Despliegue local en GPU de consumo: los niveles `GSQ-RCO-IQ2_S` (23,91 GiB) y `GSQ-RCO-Q2_K_XL` (24,85 GiB) permiten ejecutar el modelo en GPUs de 24 GB como RTX 4090 o RTX 3090 con llama.cpp u Ollama.
- Procesamiento multimodal en local: con `mmproj-BF16.gguf` (0,84 GiB) se pueden hacer tareas image-text-to-text (descripción de imágenes, OCR asistido, VQA) en el mismo entorno llama.cpp sin depender de APIs externas.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece nueve niveles con hashes SHA-256 verificados y checks de coseno, útil para medir la degradación de calidad entre 2,75 bpw y 8 bits en un MoE grande.
- Servicio de generación en servidor con 48-64 GB de VRAM: los niveles `UD-Q6_K_XL` (48,63 GiB) y `UD-Q8_K_XL` (56,90 GiB) permiten servir el modelo con precisión casi nativa en A100 80GB, H100 o configuraciones multi-GPU.
- Aplicación de la LoRA Heretic sobre otros niveles: la LoRA independiente de 190,4 MiB permite reproducir el efecto uncensored sobre variantes limpias (`UD-Q4_K_M`, etc.) sin re-descargar los niveles pre-fusionados.
- Ajuste multilingüe para coreano y otros idiomas: los parches `Multilingual-Fix` y `langleak-fix` están pensados para corregir fugas de idioma y mejorar cobertura multilingüe, útil en pipelines de traducción o atención al cliente en coreano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye una imagen de benchmarks (`assets/plots/Qwen4-35B-A3B-benchmarks_bars.png`) pero no se han transcrito los valores numéricos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño de bundle y cuantización):
  - `GSQ-RCO-IQ2_S`: 23,91 GiB de pesos; ~24-26 GB de VRAM con overhead de contexto.
  - `GSQ-RCO-Q2_K_XL`: 24,85 GiB; ~25-27 GB.
  - `GSQ-RCO-IQ3_XXS`: 25,81 GiB; ~26-28 GB (objetivo declarado: GPU de 16 GB con offload parcial).
  - `GSQ-RCO-IQ3_S`: 26,75 GiB; ~27-29 GB.
  - `UD-IQ4_XS`: 30,21 GiB; ~31-33 GB.
  - `UD-Q4_K_XL`: 33,87 GiB; ~35-37 GB (objetivo declarado: 24 GB+ VRAM con offload).
  - `UD-Q5_K_XL`: 40,23 GiB; ~41-43 GB (objetivo declarado: 32 GB VRAM).
  - `UD-Q6_K_XL`: 48,63 GiB; ~50-52 GB.
  - `UD-Q8_K_XL`: 56,90 GiB; ~58-60 GB.
  - Proyector de visión: 0,84 GiB adicionales.
  - LoRA independiente: 190,4 MiB adicionales.
- GPU recomendadas: A100 80GB, H100, RTX 6000 Ada (48 GB) para los niveles altos; RTX 4090/3090 (24 GB) para `UD-Q4_K_XL` con offload o para los niveles GSQ-RCO con offload parcial; GPUs de 16 GB (RTX 4060 Ti, RTX 4080) solo con los niveles GSQ-RCO y offload a RAM.
- Cabe en consumer GPU: sí, en RTX 4090/3090 (24 GB) con los niveles GSQ-RCO y `UD-Q4_K_XL` (con offload); en GPUs de 16 GB solo con offload parcial de los niveles GSQ-RCO.
- Opciones de despliegue: llama.cpp (con soporte de `--lora` y `-mm`), LM Studio, Ollama; Unsloth Dynamic y GSQ-RCO son formatos GGUF compatibles con llama.cpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizaciones | Licencia | Notas |
|---|---|---|---|---|---|
| CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF | 35B totales / 3B activos (MoE, no verificado) | no disponible | 9 niveles GGUF (GSQ-RCO + Unsloth UD) + mmproj + LoRA | Apache-2.0 | Uncensored, multimodal, multilingüe |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B / 3B (MoE, no verificado) | no disponible | no disponible | no disponible | Base del efecto Heretic v3 aplicado aquí |
| ukisai/Swift-Qwen4-35B-A3B-GGUF | 35B / 3B (MoE, no verificado) | no disponible | Unsloth Dynamic | no disponible | Base de los niveles UD; sin parches Heretic ni Multilingual |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B / 3B (MoE, no verificado) | no disponible | GSQ-RCO | no disponible | Base de los niveles GSQ-RCO de baja precisión |

## Limitaciones y advertencias

- Modelo uncensored/abliterated: los rechazos de seguridad incorporados están sustancialmente reducidos o eliminados. No es adecuado para producción orientada al público sin filtros adicionales.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de tasas de alucinación en la información disponible.
- El merge Heretic toca 44 tensores de proyección en capas 18 a 39; aunque no modifica los 40 expertos enrutados, puede degradar capacidades de razonamiento o seguridad de formas no medidas.
- Los parches `langleak-fix` y `Multilingual-Fix` están orientados a coreano y multilingüe, pero no hay lista oficial de idiomas ni evaluación por idioma.
- Longitud de contexto no documentada: no se puede planificar uso con ventanas largas sin verificar el valor real.
- Los niveles GSQ-RCO de 2,75-3,5 bpw pueden degradar calidad de forma notable frente a los niveles UD de 4-8 bits; el repositorio no publica comparativa de calidad por nivel.
- El repo ocupa 255,8 GB; descargar todos los niveles no es viable en la mayoría de entornos.
- Licencia Apache-2.0 permite uso comercial, pero el propio autor declara el modelo "AS IS" para investigación, evaluación de alineamiento, escritura creativa y experimentación local controlada, y traslada al usuario la responsabilidad sobre las salidas.
- El recuento de parámetros (35B/3B) no está verificado según la propia nota de Hugging Face; no debe inferirse VRAM del nombre del modelo sin comprobar los tamaños de shard.
- Soporte de tool calling, agentes y function calling no documentado.
- Compatibilidad con vLLM y TGI no documentada; el formato GGUF está orientado a llama.cpp, LM Studio y Ollama.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF
- Modelo base Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Modelo base GGUF Unsloth Dynamic: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- Modelo base GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
