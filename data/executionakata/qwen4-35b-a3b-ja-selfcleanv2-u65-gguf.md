# executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-GGUF

## Resumen

Qwen4-35B-A3B-JA-SelfCleanV2-u65-GGUF es una compilación de cuantizaciones GGUF de un ajuste en japonés del modelo MoE Qwen4-35B-A3B, publicada por el usuario executionakata el 24 de diciembre de 2026. El autor parte del repositorio oficial de cuantizaciones de Unsloth (9 variantes desde UD-Q4_K_S hasta UD-Q8_K_XL) y les aplica una LoRA propia en japonés ("Self Clean v2", r=16, alpha=32, 1 época, 887 muestras de entrenamiento y 47 de validación) fusionada con un factor de 0,65, además de una modificación selectiva de la matriz de salida `output.weight`.

El objetivo declarado es un modelo conversacional en japonés e inglés más limpio en japonés: se anulan 53.510 filas de la cabeza de salida para evitar contaminación con otros idiomas (etiqueta "no-zh-leak"), y se ofrecen dos perfiles diferenciados, `Coding` (diálogo técnico y código) y `Novel` (prosa y creación literaria larga). Los expertos MoE, las capas auxiliares y el segundo shard PLE se conservan idénticos bit a bit respecto a la distribución original de Unsloth.

Su relevancia actual es práctica: ofrece un modelo MoE de gran tamaño listo para llama.cpp, LM Studio y Ollama, con licencia Apache-2.0 y con configuraciones cuantizadas de entre 34,18 GB y 62,29 GB, pensadas para ejecución en GPU de consumo o estaciones de trabajo con descarga parcial de expertos a CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y componentes Gated DeltaNet; 911 tensores por configuración |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (indicado por la denominación A3B; no se detalla por capa) |
| Longitud de contexto | No disponible en la información proporcionada (la prueba de humo usa `-c 4096`) |
| Tipos de cuantizacion | UD-Q4_K_S, UD-Q4_K_M, UD-Q4_K_XL, UD-Q5_K_S, UD-Q5_K_M, UD-Q5_K_XL, UD-Q6_K, UD-Q6_K_XL, UD-Q8_K_XL; cabeza de salida en Q6_K, Q8_0 o Q8_0 según variante |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), sharded en 2 archivos por configuración (`00001-of-00002.gguf` / `00002-of-00002.gguf`) |

## Arquitectura y entrenamiento

El modelo base, Qwen/Qwen4-35B-A3B, es un transformer con mezcla de expertos (MoE) que incluye proyecciones de atención y capas Gated DeltaNet, además de un componente PLE (per-layer embeddings) distribuido en el segundo shard. Sobre esa arquitectura, el autor aplica una LoRA en japonés entrenada con 887 ejemplos y 47 de validación durante 1 época, con rango 16 y alpha 32, fusionada con un factor de 0,65 mediante su kit de herramientas público (Qwen4-35B-A3B-ja-kit v0.6.0). Tras la fusión en BF16, las 130 proyecciones de atención y Gated DeltaNet se re-codifican al tipo de tensor original de cada cuantización, de modo que la disposición de 911 tensores coincide con la distribución de Unsloth.

La innovación principal está en la cabeza de salida condicionada por perfil. Mediante una sonda "Paired Loop-Invariant" v0.6.0 se anulan exactamente 53.510 filas de `output.weight` en ambos perfiles; el perfil `Coding` añade un decaimiento condicionado de 92.205 filas de prosa en inglés y mantiene intactas 102.605 filas de japonés, código, Rust y tokens especiales, mientras que el perfil `Novel` aplica un cierre de vías de escape sobre 134.316 filas mediante lista de permitidos invertida y conserva 60.494 filas de japonés, abreviaturas cotidianas y tokens especiales. No se describe el corpus de entrenamiento de la LoRA ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en japonés e inglés, en modalidad "thinking" (etiquetas think) con modo de razonamiento recomendado.
- Programación y asistencia técnica en japonés, con mezcla de explicación y código; el perfil `Coding` está orientado a OpenCode y flujos de desarrollo.
- Escritura creativa en japonés: relatos, ensayo y conversaciones largas en el perfil `Novel`.
- Formato de chat compatible con plantilla Jinja (`--jinja`), pensado para LM Studio, Ollama y llama-server.
- Compatible con endpoints de la API de Hugging Face (`endpoints_compatible`).
- Compatibilidad con los componentes opcionales Vision (`mmproj`) y MTP (borrador de decodificación especulativa) del repositorio original de Unsloth, que no se modifican.
- No se documentan capacidades de tool calling, uso de agentes ni multimodalidad propias; el modelo base puede tenerlas, pero no constan en la información disponible.

## Casos de uso

- Asistente de programación en japonés: usar el perfil `Coding` en llama-server con `--jinja` para explicar commits, generar código y comentarios técnicos en japonés sin desviarse a otros idiomas, gracias a la anulación selectiva de filas y al decaimiento de prosa inglesa.
- Escritura literaria y edición de prosa japonesa: el perfil `Novel` sirve para continuar relatos, redactar ensayos y conversaciones largas con un vocabulario japonés preservado y cierre de vías de escape hacia otros idiomas.
- Integración en LM Studio u Ollama para escritorio: las variantes `UD-Q4_K_S` (34,18 GB) y `UD-Q4_K_M` (35,18 GB) permiten ejecutar el modelo en estaciones con una GPU de consumo grande más descarga de expertos MoE a CPU, con la configuración de referencia `--n-cpu-moe 40 -ot "per_layer_token_embd=CPU"`.
- Servidor local de chat multiusuario en japonés: llama-server con `-np 1`, `-fa on` y contexto de 4096 tokens sirve de backend para un asistente interno o un editor integrado (como OpenCode) en entornos de desarrollo japoneses.
- Procesamiento por lotes en GPU de centro de datos: las variantes `UD-Q8_K_XL` (62,29 GB) o `UD-Q6_K_XL` (52,21 GB) encajan en A100 80 GB o H100 con cuantización casi sin pérdida, para tareas de redacción y código con máxima fidelidad.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 18 configuraciones (9 cuantizaciones × 2 perfiles) con el mismo ajuste, lo que permite medir el impacto de la cuantización en japonés para un caso de uso concreto.
- Purificación de salida multilingüe: el mecanismo de anulación de filas de la cabeza de salida y las sondas publicadas (`.npz`) sirven como referencia metodológica para quien quiera reducir contaminación entre idiomas en otros modelos MoE.

## Benchmarks y rendimiento

Los datos publicados corresponden a Strata (PPL y métricas de fuga de idioma) sobre `UD-Q8_K_XL` con la cabeza v0.5.0, no sobre la v0.6.0 ni sobre las cuantizaciones Q4 a Q6. La tabla original aparece truncada en la información disponible; las métricas parcialmente visibles son:

| Condicion (UD-Q8_K_XL, v0.5.0, lp=1, CVEC OFF) | ja_novel PPL | ja_novel ingles/1k | code PPL | english PPL | agent PPL | Top-64 palabras prohibidas | KL vs Unsloth |
|---|---|---|---|---|---|---|---|
| Valores numericos | no disponibles (tabla truncada) | no disponibles | no disponibles | no disponibles | no disponibles | no disponibles | no disponibles |

Prueba de humo funcional (36 respuestas, 18 configuraciones, 2 preguntas: técnica y de prosa, `seed=42`, `max_tokens=2048`): 35 de 36 respuestas cumplieron todos los criterios con `finish=stop` y 0 marcas de caracteres de otro idioma; la única excepción fue `UD-Q8_K_XL` con perfil `Novel` en la pregunta técnica (falta la palabra "Git", `chars=162`). No se evaluaron el rendimiento global por cuantización, la coherencia de narrador en textos largos ni el funcionamiento de MTP. Tampoco se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: depende de la cuantización y del tamaño de la KV cache; los archivos de pesos van de 34,18 GB (`UD-Q4_K_S`) a 62,29 GB (`UD-Q8_K_XL`).
- Configuración de referencia probada: 1 GPU con `-ngl 99` y descarga de 40 capas MoE a CPU (`--n-cpu-moe 40`), más PLE en CPU (`-ot "per_layer_token_embd=CPU"`) y `-fa on`, con `llama.cpp` CUDA 13 backend 2.86.1 integrado en LM Studio. Esa configuración reduce la VRAM necesaria frente a cargar los 34-62 GB completos, a costa de RAM del sistema y mayor latencia.
- GPU recomendadas: A100 80 GB o H100 80 GB para las variantes Q6 y Q8 completas en VRAM; RTX 4090 (24 GB) y GPUs de consumo solo son viables descargando expertos MoE y PLE a CPU, algo que no se ha cuantificado en la información proporcionada.
- No cabe íntegramente en GPU de consumo por tamaño de pesos (mínimo 34,18 GB).
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio y Ollama; también existen variantes nativas `.strata` del mismo autor y variantes GSQ-RCO más ligeras (12-20 GB) para GPUs pequeñas.
- Latencia y throughput estimados: no disponibles. Nota: la cuantización exige `top_k=20` o `min_p >= 0.01`, porque las filas anuladas producen logit 0.0 en lugar de -inf; los principales clientes lo aplican por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-GGUF | 56.376.690.560 totales, 3B activos (denominación) | no disponible | Apache-2.0 | GGUF (9 cuantizaciones × 2 perfiles) | Ajuste japonés con cabeza de salida condicionada y sin fuga a otros idiomas |
| unsloth/Qwen4-35B-A3B-GGUF | mismos | no disponible | Apache-2.0 (según base) | GGUF | Base oficial cuantizada de la que deriva; sin ajuste japonés ni anulación de filas |
| Qwen/Qwen4-35B-A3B | mismos | no disponible | Apache-2.0 | Safetensors | Modelo base MoE con Gated DeltaNet |
| executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-GSQ-RCO-GGUF | mismos | no disponible | Apache-2.0 | GGUF GSQ-RCO (8 cuantizaciones, 12-20 GB) | Versión ligera del mismo ajuste para GPUs con menos memoria |

## Limitaciones y advertencias

- Ramas de cuantización y cabeza de salida: las capacidades de tool calling, agentes y textos largos no están evaluadas; la coherencia de narrador en prosa larga y el funcionamiento de MTP quedan sin validar según el propio autor.
- Riesgo de malformación: las filas anuladas de `output.weight` generan logit 0.0 en lugar de -inf, por lo que usar `top_k` desactivado o `min_p < 0.01` puede producir tokens espurios; la model card marca esta configuración como obligatoria.
- En la prueba de humo, 1 de 36 respuestas (`UD-Q8_K_XL`, perfil `Novel`) omitió la palabra solicitada "Git", lo que indica fragilidad del perfil `Novel` en preguntas técnicas cortas.
- Idiomas: solo japonés e inglés; la anulación de filas busca evitar contaminación con otros idiomas, pero no hay medición de degradación en la tarea original.
- Dos profilos que requieren dos archivos: mezclar shards de distinta cuantización, de distinto perfil o de otro repositorio invalida el modelo; siempre hay que emparejar el mismo directorio y cargar `00001-of-00002.gguf`.
- Contexto y VRAM: el contexto máximo no consta; la configuración de referencia usa solo 4096 tokens y descarga capas a CPU, con latencia no medida.
- Licencia: Apache-2.0 permite uso comercial, pero no se aportan garantías del ajuste ni se documentan sesgos ni el corpus de entrenamiento de la LoRA.
- Inexistencia de likes y de descargas moderadas (5812): el proyecto tiene poca validación externa; merece verificación propia antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-GGUF
- Kit de herramientas del autor (GitHub): https://github.com/executionakata/Qwen4-35B-A3B-ja-kit
- Kit (Hugging Face): https://huggingface.co/executionakata/Qwen4-35B-A3B-ja-kit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones de referencia: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Variante SC117 sin censura: https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GGUF
- Variante GSQ-RCO ligera: https://huggingface.co/executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-GSQ-RCO-GGUF
- Variante GSQ-RCO SC117: https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GSQ-RCO-GGUF
- Variante nativa Strata: https://huggingface.co/executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-Strata
- Variante Strata SC117: https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-Strata
- Variante CHiPS-Abliterated: https://huggingface.co/executionakata/Qwen4-35B-A3B-CHiPS-JA-SelfCleanV2-u65-GGUF
- Versión v0.5.0 sin entrenamiento adicional: https://huggingface.co/executionakata/Qwen4-35B-A3B-ja-coding-GGUF
