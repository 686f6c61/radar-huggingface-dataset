# crackerben/eidosper

## Resumen

Eidosper es un ajuste fino con alineación de preferencias del modelo base `OpenUncensored/Qwen4-35B-A3B-Uncensored`, desarrollado por el usuario de Hugging Face `crackerben`. Su objetivo es replicar la persona, el estilo analítico y la voz de un conocido divulgador tecnológico chino de Zhihu llamado Eidosper, especializado en semiconductores nacionales, ecosistema HarmonyOS, mercado de telefonía móvil y sector de la IA. No es un modelo de propósito general nuevo, sino un especialista de estilo y punto de vista sobre una arquitectura Qwen4 MoE existente.

El modelo se distribuye en dos formatos: por un lado, los pesos completos en BF16 (33 shards de safetensors, 122,4 GB de repositorio) con el LoRA fusionado de forma sin pérdida sobre la base; por otro, un adaptador PEFT LoRA de rango 64 y alpha 128 (aproximadamente 293 MiB). La arquitectura subyacente es un transformer híbrido MoE de 40 capas que combina GatedDeltaNet con atención completa, mantiene 256 expertos enrutados congelados y una tabla PLE de n-gramas de 41 GB.

Su relevancia actual radica en dos aspectos: por un lado, demuestra una ingeniería de ajuste fino viable en una única GPU L4 de 24 GB mediante cuantización INT4 de los expertos, kernels Triton personalizados y offloading de la tabla PLE; por otro, valida una alineación en dos fases (SFT y DPO con pares contrastivos y on-policy) con métricas cuantitativas sobre un conjunto de validación estrictamente reservado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con 40 capas: 30 capas GatedDeltaNet y 10 capas de atención completa, más 256 expertos enrutados, expertos compartidos, tabla PLE de n-gramas y cabeza MTP de decodificación especulativa |
| Parametros totales | No disponible (la etiqueta `qwen4-35b-a3b` sugiere 35B totales, dato no verificado en la información proporcionada) |
| Parametros activos | No disponible (la etiqueta sugiere A3B, es decir, aproximadamente 3B activos, dato no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el repositorio; la cuantización INT4 se emplea durante el entrenamiento (expertos enrutados) y la tabla PLE se convierte a INT8 en memoria |
| Idiomas soportados | Chino (`zh`) e inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors BF16 (33 shards), adaptador PEFT LoRA en safetensors, MTP y tabla PLE en el mismo formato |

## Arquitectura y entrenamiento

El modelo hereda del base `Qwen4-35B-A3B-Uncensored` una arquitectura híbrida de 40 capas: 30 capas GatedDeltaNet (atención lineal recurrente con kernel Triton `fla`) y 10 capas de atención completa estándar. Dispone de 256 expertos enrutados, expertos compartidos por capa, una tabla de características PLE de n-gramas de 41 GB y una cabeza MTP (multi-token prediction) para decodificación especulativa. Un codificador visual (`model.visual.*`) también forma parte del base, aunque el ajuste no lo modifica.

El ajuste se restringe a 250 módulos lineales densos en BF16: las proyecciones `in_proj_qkv`, `in_proj_z` y `out_proj` de las 30 capas GatedDeltaNet, las proyecciones `q/k/v/o_proj` de las 10 capas de atención completa y las proyecciones `gate/up/down_proj` de los expertos compartidos en las 40 capas. Todo lo demás (los 256 expertos enrutados, la tabla PLE, el codificador visual y la cabeza MTP) permanece congelado y byte a byte idéntico al base.

El entrenamiento se estructura en dos fases. La fase 1 (SFT, 718 pasos, LoRA `r=32, alpha=64`) se ejecutó sobre 11.483 pares de instrucción de la persona Eidosper, con la etiqueta `reasoning_effort="off"` para forzar respuestas directas sin modo thinking. La fase 2 (DPO, 24 pasos, `r=32, alpha=64`) emplea 396 pares de preferencia: 200 pares Anti-Base (respuestas reales de alta votación frente a salidas de tono IA del base) y 196 pares On-Policy (respuestas reales frente a muestreos de alta temperatura de la fase 1), con anclaje RPO (`beta=0.1`, `rpo_alpha=0.05`). Ambos LoRA se combinan algebraicamente en un único adaptador `r=64, alpha=128` de tamaño equivalente a la suma, y luego se fusiona sin pérdida en los pesos BF16.

La ingeniería de entrenamiento incluye cuantización simétrica INT4 por fila de los expertos enrutados, un `autograd.Function` de MoE fusionado con `torch._grouped_mm`, decodificación de la tabla PLE a una lookup table INT8 de 19,37 GiB en memoria, y pérdida de la cabeza LM con checkpoints en bloques de 256 tokens sobre un vocabulario de 248k entradas.

## Capacidades

- Generación de texto en chino e inglés con un registro específico: análisis tecnológico en primera persona, tono directo, referencias a cadena de suministro y metáforas coloquiales.
- Escritura de respuestas largas o medianas en estilo de respuesta divulgativa (mediana de 118 a 187 palabras en las evaluaciones internas).
- Razonamiento en modo de respuesta directa (`reasoning_effort="off"`), sin fase de pensamiento explícito ni etiquetas think en la salida.
- Capacidad de seguir un system prompt de persona detallado para ajustar el estilo.
- El base subyacente conserva codificador visual y cabeza MTP, aunque la información disponible no documenta si el ajuste preserva usos multimodales en la práctica.
- Soporte de tool calling y function calling: no documentado en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado en la información proporcionada.

## Casos de uso

- Generación de contenido divulgativo en chino para medios tecnológicos o newsletters, manteniendo la voz de un columnista concreto sobre semiconductores y HarmonyOS. El ajuste está específicamente entrenado para reproducir ese registro.
- Respuestas de preguntas y respuestas en foros o secciones de comentarios donde se desea un tono analítico y directo, con menos fórmulas de cortesía automática (buena tasa de reducción de muletillas IA en las evaluaciones internas).
- Prototipado de personajes o voces editoriales con system prompt: el LoRA de 293 MiB permite activar o desactivar el estilo sobre el base en producción sin duplicar pesos.
- Evaluación comparativa de técnicas de alineación: al publicar métricas NLL, PPL, precisión DPO y margen de recompensa, sirve como referencia reproducible en artículos sobre SFT+DPO.
- Investigación en entrenamiento con recursos limitados: el notebook reproducible en Colab y las técnicas (INT4 en expertos, offloading PLE) son una base para experimentos similares en modelos MoE grandes.
- Despliegue local en Apple Silicon con oMLX, usando `--ple-offload` y `--mtp` para conservar la velocidad de decodificación especulativa.
- Análisis de diferencias culturales y estilísticas entre modelos chinos ajustados y modelos base, mediante un conjunto de 30 preguntas ciegas publicado por el autor.

## Benchmarks y rendimiento

Resultados proporcionados por el autor sobre un conjunto de validación de 252 ejemplos estrictamente reservados y 30 preguntas ciegas:

| Métrica | Base (`Qwen4-35B-A3B-Uncensored`) | Stage 1 (SFT) | Stage 2 (SFT + DPO) |
|---|---:|---:|---:|
| Val NLL | 3,9285 | 3,3554 | 3,3560 |
| Val PPL | 50,832 | 28,657 | 28,673 |
| Tasa de rechazo | 0/30 | 0/30 | 0/30 |
| Fugas de etiqueta think | 0/30 | 0/30 | 0/30 |
| Muletillas IA | 0/30 | 0/30 | 0/30 |
| Mediana de palabras | 1072 | 187 | 118 |
| Media de palabras | 1012,1 | 296,6 | 200,6 |
| Precisión DPO (val) | — | — | 84,62 % (pico 88,46 %) |
| Margen de recompensa (DPO) | — | — | +1,707 (pico +1,892) |
| Tiempo de entrenamiento (L4 24 GB) | — | 341,3 min | 68,0 min |

La evolución de la validación NLL en la fase SFT fue 3,9285 (base) → 3,4659 (150 pasos) → 3,4388 (300) → 3,4217 (450) → 3,4087 (600) → 3,4067 (718). No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. A modo orientativo, el repositorio tiene 122,4 GB en BF16 y una tabla PLE de 41 GB que puede offloadearse a SSD o RAM.
- GPU de entrenamiento usada: NVIDIA L4 de 24 GB, con cuantización INT4 de los expertos y offloading de la tabla PLE. El autor menciona Google Colab con L4 24 GB, A100 y H100 para reproducir el notebook.
- Despliegue en GPU: vLLM y `transformers` soportados según el autor. No se mencionan llama.cpp ni Ollama, y al no haber pesos GGUF en el repositorio, la cuantización GGUF no está documentada.
- Despliegue en Apple Silicon: oMLX con `--ple-offload` (tabla PLE de 41 GB en SSD bajo demanda) y `--mtp` (decodificación especulativa).
- Uso solo del adaptador LoRA: 293 MiB adicionales sobre el base en BF16; el requisito real de memoria vendrá de cargar el base completo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Relación | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `crackerben/eidosper` | — | No disponible (etiqueta 35B-A3B) | No disponible | Apache-2.0 | Hugging Face, 906 descargas, 0 likes |
| `OpenUncensored/Qwen4-35B-A3B-Uncensored` | Base directo | Mismo que el base de la etiqueta | No disponible | No disponible | Hugging Face |
| Otros ajustes de persona sobre Qwen | No disponible | — | — | — | — |

El único comparable significativo es su propio modelo base, que actúa como referencia en todas las métricas publicadas. No hay comparaciones públicas con otros ajustes de persona de la misma familia en la información disponible.

## Limitaciones y advertencias

- El ajuste está entrenado exclusivamente para reproducir una persona concreta (un divulgador de Zhihu), por lo que puede perder generalidad en otras tareas o dominios ajenos al tecnológico.
- Sesgo de estilo marcado: el modelo puede sonar sesgado hacia el análisis de cadena de suministro industrial y adoptar posturas críticas o provocadoras no adecuadas para contextos profesionales o institucionales.
- Riesgo de alucinación en datos y afirmaciones sobre empresas, productos o cifras: el entrenamiento no verifica hechos, solo replica estilo y contenido de las respuestas de referencia.
- Idiomas limitados a chino e inglés; puede haber degradación en otros idiomas no documentados.
- Licencia Apache-2.0 en la tarjeta, pero el repositorio no incluye un fichero LICENSE visible en la información proporcionada; conviene verificar el cumplimiento antes de uso comercial.
- El modelo base es "uncensored"; no existe documentación sobre filtros de seguridad aplicados, por lo que el responsable del despliegue debe aplicar moderación propia.
- La etiqueta de parámetros de la tarjeta no está verificada y no sirve para estimar tamaño real ni VRAM.
- No hay resultados de benchmarks estándar publicados; las métricas son todas internas y orientadas al estilo.
- La cuantización GGUF y el despliegue con llama.cpp/Ollama no están soportados según la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/crackerben/eidosper
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Dataset de entrenamiento: https://huggingface.co/datasets/crackerben/eidosper
- Notebook reproducible: `eidosper-qwen.ipynb` en la raíz del repositorio.
- Informe de evaluación: `eval_report.md` en la raíz del repositorio.
