# master-is-six/Qwen4-35B-A3B-RP-Uncensored-NVFP4-Basalt

## Resumen

Qwen4-35B-A3B-RP-Uncensored-NVFP4-Basalt es un paquete de pesos cuantizados en formato nativo Basalt v2 para GPUs NVIDIA Blackwell (arquitectura `sm_120`), derivado del modelo comunitario Qwen4-35B-A3B-RP-Uncensored, una variante con abliteration y post-entrenamiento orientada a roleplay sin censura sobre la base Qwen/Qwen4-35B-A3B. Lo publica el usuario master-is-six y no se trata de un modelo nuevo entrenado desde cero, sino de una distribución optimizada de pesos en precisión NVFP4 para inferencia de bajo consumo de VRAM.

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B (35.000 millones de parámetros totales, aproximadamente 3.000 millones activos por token, de ahí el sufijo A3B) y añade capacidades multimodales de imagen a texto, según declara el pipeline `image-text-to-text`. La ventana de contexto indicada en el ejemplo de arranque es de 262.144 tokens, aunque no se detalla en la documentación si ese límite es nativo del modelo base o una extensión del runtime.

Su relevancia práctica es que comprime el modelo completo en 32,02 GiB, lo que permite ejecutarlo íntegramente en VRAM de una RTX 5090 de 32 GB, o con offload automático de expertos MoE en GPUs de 16 GB (RTX 5070 Ti/5080) combinadas con 32 GB de RAM del sistema. Incluye además decodificación especulativa con el drafter DFlash 2 de RadixArk y soporte de MTP (multi-token prediction).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (base Qwen4-35B-A3B) con MTP y drafter DFlash 2 |
| Parámetros totales | 35B (según nomenclatura 35B-A3B) |
| Parámetros activos | ~3B (según nomenclatura A3B) |
| Longitud de contexto | 262.144 tokens (según el ejemplo de arranque; no confirmado como nativo) |
| Tipos de cuantización | NVFP4 (expertos enrutados), IQ4_NL (Engram/PLE), int8 (proyecciones densas y cabeza de salida), FP8 (hyper-connections) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | `.basalt` (pack nativo Basalt v2 para NVIDIA Blackwell `sm_120`) |
| Tamaño del repo | 34,4 GB (pack de 32,02 GiB) |
| Visión | Sí, incluye `mmproj` |
| Verificación | SHA-256 `bfc12c8ea20b833718e45913d7fdb96de3acdd58439553659d6391f2f8d7f7c8` |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con mezcla de expertos (MoE) de Qwen4-35B-A3B, con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token, lo que reduce el coste computacional por paso frente a un modelo denso del mismo tamaño. El pack incorpora un módulo de visión (`mmproj`), MTP (multi-token prediction) nativo y un drafter de bloques DFlash 2 de RadixArk para decodificación especulativa, además de componentes Engram/PLE cuantizados en IQ4_NL.

El modelo base Qwen4-35B-A3B-RP-Uncensored se describe como resultado de una "abliteration de baja distorsión optimizada" más un post-entrenamiento multi-etapa completo (denominado `v2.4-Perfection`), orientado a roleplay y a eliminar rechazos. La model card reporta métricas internas de ese modelo base: 98,12 en CharCard, 92,47 en 83-Scene, 96,67% en 20-Turn Zero-Slop, 89,84% de inteligencia media (avg4) y 0/12 de rechazo. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-turno, con orientación específica a roleplay y conversación creativa prolongada.
- Comprensión de imágenes (pipeline `image-text-to-text` con `mmproj` incluido).
- Generación de código y matemáticas heredadas del modelo base Qwen4-35B-A3B (no verificado con benchmarks en esta ficha).
- Soporte multilingüe limitado a inglés y chino según los metadatos de idioma.
- Decodificación especulativa mediante DFlash 2 y MTP, que acelera la generación.
- Comportamiento sin rechazos (abliterated): 0/12 refusals reportados en el modelo base.
- No se documenta explícitamente soporte de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Roleplay y narrativa interactiva: el post-entrenamiento específico de rol y la métrica 20-Turn Zero-Slop (96,67%) lo hacen adecuado para sesiones largas de personificación con coherencia sostenida.
- Asistentes conversacionales sin filtros editoriales: útil para investigación sobre comportamiento de modelos abliterated y para entornos donde se requiere ausencia de rechazos, con las salvaguardas aplicadas en la capa de aplicación.
- Despliegue en estación de trabajo con una sola GPU: al caber en 32 GB de VRAM de una RTX 5090, permite servir el modelo localmente sin clúster.
- Prototipado en GPUs de consumo de 16 GB: con offload automático de expertos MoE a RAM (RTX 5070 Ti/5080 + 32 GB de RAM), facilita pruebas de inferencia en hardware asequible.
- Procesamiento de documentos con imagen: el módulo de visión permite tareas image-text-to-text como descripción de capturas o extracción de información de figuras.
- Generación de texto en inglés y chino: adecuado para aplicaciones bilingües en esos dos idiomas, no para otros.
- Investigación en cuantización: sirve como referencia de cómo se comporta un MoE de 35B en NVFP4 con mezcla de precisión (int8, FP8, IQ4_NL) frente a FP8 o W4A16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo aporta métricas internas del modelo base RP-Uncensored, no del pack cuantizado:

| Métrica (modelo base) | Valor |
|---|---|
| CharCard | 98,12 |
| 83-Scene | 92,47 |
| 20-Turn Zero-Slop | 96,67% |
| Inteligencia media (avg4) | 89,84% |
| Tasa de rechazo | 0/12 |

## Requisitos de hardware

- VRAM para inferencia completa: 32,02 GiB (pack NVFP4), cabe en una RTX 5090 de 32 GB.
- Configuración mínima: GPU de 16 GB (RTX 5070 Ti o 5080) con 32 GB de RAM del sistema y offload automático de expertos MoE.
- GPUs compatibles: exclusivamente NVIDIA Blackwell (`sm_120`) para el runtime Basalt; no se indica soporte para A100, H100 ni arquitecturas anteriores.
- Opciones de despliegue: Basalt 0.7.0 o superior (`basalt serve`). Para GGUF (llama.cpp, Ollama, LM Studio) o vLLM/SGLang existen repositorios separados del mismo autor.
- Contexto: el ejemplo de arranque usa `--kv int8 --max-context 262144 --ple-io ram --vision dynamic`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-RP-Uncensored-NVFP4-Basalt | 35B totales / ~3B activos | 262.144 (según runtime) | Basalt NVFP4 | apache-2.0 | Solo Blackwell; 32 GB VRAM |
| Qwen4-35B-A3B-RP-Uncensored-GGUF | 35B / ~3B | no disponible | GGUF | apache-2.0 | Para llama.cpp/Ollama, 6-24 GB VRAM |
| Qwen4-35B-A3B-RP-Uncensored-MLX-4bit | 35B / ~3B | no disponible | MLX 4-bit | apache-2.0 | Apple Silicon |
| Qwen4-35B-A3B-RP-Uncensored-FP8 / W4A16-FP8PLE | 35B / ~3B | no disponible | FP8 / W4A16 | apache-2.0 | Para vLLM/SGLang |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated y sin censura: puede generar contenido ofensivo, sexual o peligroso; requiere filtrado y políticas de uso en producción.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado ni evaluado.
- Compatibilidad restringida a GPUs NVIDIA Blackwell (`sm_120`) con el runtime Basalt; no funciona en A100, H100 ni GPUs de generaciones anteriores en este formato.
- Riesgo de alucinación inherente a los modelos de lenguaje; las métricas internas de la model card no sustituyen una evaluación independiente.
- Las cifras de calidad (CharCard, 83-Scene, avg4) son autoinformadas por el autor y no han sido verificadas externamente.
- El contexto de 262.144 tokens aparece en el ejemplo de arranque, pero no se confirma como ventana nativa del modelo base.
- Licencia apache-2.0 declarada, pero el uso comercial debe revisarse también respecto a las condiciones del modelo base Qwen y de los componentes de terceros (DFlash 2 de RadixArk).
- Descargas y likes en el momento de la consulta: 0, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-NVFP4-Basalt
- Modelo base RP-Uncensored: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Variante GGUF: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-GGUF
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-MLX-4bit
- Variante FP8: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-FP8
- Variante W4A16-FP8PLE: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-W4A16-FP8PLE
- Runtime Basalt: https://github.com/jesdga95/basalt
