# balllvin/Qwen4-35B-OBLITERATED-FP8

## Resumen

Qwen4-35B-OBLITERATED-FP8 es una cuantización en FP8 del modelo OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, un transformer de tipo Mixture of Experts (MoE) con 35B parámetros totales y 3B activos, derivado de la familia Qwen4. El autor de la conversión es balllvin, que publica esta variante junto con adaptadores opcionales de código y agentes (PEFT y MLX) y un drafter especulativo DFlash2. El objetivo es ofrecer una versión de 8 bits que reduzca el peso en disco a unos 54 GB manteniendo una alta fidelidad respecto al modelo BF16 original.

El modelo resuelve el problema de desplegar un MoE de 35B en hardware de gama alta para consumo (Macs Apple Silicon de 64 GB o más) y en GPUs NVIDIA de 80 GB o más (H100, A100, RTX PRO 6000). Incorpora soporte multimodal image-text-to-text, una ventana de contexto que llega hasta 1M tokens según la configuración de caché KV, y una tabla n-gram que se mantiene en SSD para no consumir RAM.

La relevancia actual radica en su combinación de cuantización FP8 con decodificación especulativa y adaptadores de agente, que según la model card eleva el pass@1 en tareas de terminal de un 20,4% a un 77,8%. La licencia es Apache 2.0 y el modelo está pensado principalmente para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), familia Qwen4 (qwen4_moe), multimodal image-text-to-text |
| Parametros totales | 55.964.637.075 (según safetensors; el nombre comercial indica 35B) |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | Hasta 262.144 tokens por defecto en el ejemplo de despliegue; configuraciones de caché KV para 256K, 512K y 1M |
| Tipos de cuantizacion | FP8 (pesos); caché KV en NVFP4 (recomendado), INT8 o BF16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers); exportación a MLX y vista vLLM con compressed-tensors |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 35B parámetros totales y 3B activos, etiquetado como `qwen4_moe` y derivado de la familia Qwen4. La variante base, OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, es una versión "abliterated", es decir, con las direcciones de rechazo eliminadas del espacio de activaciones, lo que según la model card se traduce en una tasa de rechazo de seguridad de 0/40 en 40 pruebas de texto. Sobre esa base, balllvin aplica una cuantización FP8 con el toolkit `qwen4-mac` y añade adaptadores opcionales de código y agentes entrenados con PEFT, además de un drafter especulativo DFlash2.

La innovación técnica principal es la decodificación especulativa mediante DFlash2, que acelera la generación al proponer tokens que el modelo principal verifica. El despliegue admite tres formatos de caché KV (NVFP4, INT8 y BF16) con consumos declarados de 1,56 GiB, 2,66 GiB y 5,16 GiB por cada 256K de contexto, respectivamente. La tabla n-gram se mantiene en SSD porque cargarla en RAM no aporta velocidad. No se dispone de información sobre el número de tokens de entrenamiento ni la composición del dataset en la documentación proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte declarado de hasta 200+ turnos en las pruebas de la model card.
- Procesamiento multimodal image-text-to-text (pipeline declarado en Hugging Face).
- Razonamiento de varios pasos y uso en agentes, reforzado por el adaptador opcional de agentes.
- Generación de código y tareas de terminal, con un adaptador de código que eleva el pass@1 en pruebas retenidas del 61,6% al 84,8%.
- Trabajo en equipo multi-agente, con una mejora del pass@1 del 46,3% al 79,2% al aplicar el adaptador.
- Soporte de tool calling y function calling a través del adaptador de agentes (implícito en las tareas de terminal y multi-agente evaluadas).
- Capacidades multilingües limitadas al inglés según el campo `language` de la model card.
- Modo de cuantización flexible: pesos FP8 con caché KV en NVFP4, INT8 o BF16.

## Casos de uso

- Asistente de terminal y automatización de operaciones: el adaptador de agentes eleva el pass@1 en UltraTerminal del 20,4% al 77,8%, lo que lo hace adecuado para ejecutar comandos y resolver tareas de shell en pipelines de automatización.
- Generación de código en producción: con un pass@1 del 84,8% en pruebas retenidas y soporte de tool calling, puede integrarse en revisión de código, generación de tests y parcheo automático dentro de CI/CD.
- Agentes multi-paso con contexto largo: la ventana de hasta 256K tokens por defecto y las configuraciones de 512K y 1M permiten mantener conversaciones o sesiones de agente prolongadas sin perder contexto.
- Atención al cliente automatizada: el soporte conversacional multi-turno (200+ turnos en las pruebas) y el contexto largo permiten gestionar hilos de soporte con historial extenso.
- Procesamiento de documentos con imágenes: al ser image-text-to-text, puede extraer y razonar sobre contenido de capturas, diagramas o formularios combinados con texto.
- Despliegue en estaciones de trabajo Apple Silicon: con 64 GB de RAM y `--expert-memory 23G` se ejecuta en un Mac M5 Pro, lo que habilita prototipado local sin GPU dedicada.
- Servicio de inferencia en GPU con concurrencia: en H100 o A100 de 80 GB se pueden atender hasta 12 peticiones concurrentes con caché NVFP4 y decodificación especulativa.

## Benchmarks y rendimiento

Fidelidad y velocidad frente a BF16 completo (72 sondas, Apple M5 Pro de 64 GB, caché NVFP4, DFlash2):

| Modelo | Top-1 match (todas / 101-200+ turnos) | Forward KL | Decode (C=1) | Prefill (4.4K) | Batch |
|---|---:|---:|---:|---:|---:|
| NVFP4 | 97,57% / 98,70% | 0,0387 | 158,7 tok/s | 2.320,8 tok/s | 333,9 (C=5) / 357,0 (C=12) |
| FP8 (este modelo) | 97,92% / 97,92% | 0,0155 | 143,7 tok/s (90,9 con límite 23G) | 2.194,6 tok/s | 234,9 (C=8) / 259,8 (C=12) |
| GGUF 4-bit | no disponible | no disponible | 173,5 tok/s | no disponible | 389,4 (C=8) |

Benchmarks de código y agentes (BF16 completo, sin y con adaptador):

| Benchmark | Base | Base + adaptador |
|---|---:|---:|
| Held-out pass@1 (46 tareas, high / low) | 61,6% / 61,6% | 84,8% / 82,6% |
| UltraTerminal pass@1 (18 tareas, high) | 20,4% | 77,8% |
| Multi-agent teamwork pass@1 | 46,3% | 79,2% |
| UltraTerminal-Hard dev75 (high / low) | 29,3% / 29,3% | 33,3% / 30,7% |
| BSD-1.0-Flash trajectory score (0-4, retenido / dev75) | 2,64 / 1,57 | 3,20 / 1,98 |
| Tasa de rechazo de seguridad (40 pruebas de texto) | 0/40 (0,0%) | 0/40 (0,0%) |

No se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 41,3 GiB de modelo residente; con caché NVFP4, 42,9 GiB a 256K, 44,4 GiB a 512K y 47,5 GiB a 1M de contexto. Con caché BF16 sube a 46,5, 51,6 y 61,9 GiB respectivamente.
- Apple Silicon: Mac con 64 GB o más; se recomienda `--expert-memory 23G` en equipos de 64 GB para mantener la presión de memoria bajo control; en 96 GB o más se pueden mantener todos los expertos residentes.
- GPU NVIDIA: H100, A100 o RTX PRO 6000 con 80 GB o más de VRAM.
- Cabe en GPU de consumo: no según los requisitos declarados (80 GB+ en NVIDIA); en Apple Silicon sí cabe en un Mac de 64 GB.
- Despliegue: `qwen4-mac` (Metal 4) en Apple Silicon, MLX nativo (`oMLX` / `mlx_vlm`), y vLLM o SGLang en NVIDIA mediante una vista `vllm_view` con compressed-tensors.
- Almacenamiento: 54,0 GB en disco (55,0 GB con complementos); la tabla n-gram se mantiene en SSD.
- Rendimiento: 143,7 tok/s en decodificación (C=1) y 2.194,6 tok/s en prefill de 4,4K en M5 Pro; 234,9 tok/s con C=8 y 259,8 tok/s con C=12 en lote.
- Caché KV: 1,56 GiB por cada 256K de contexto en NVFP4; 5 agentes paralelos de 256K consumen 7,8 GiB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-OBLITERATED-FP8 (este) | 35B totales / 3B activos | Hasta 1M (según caché KV) | FP8 | Apache 2.0 | Hugging Face |
| Qwen4-35B-NVFP4 (balllvin) | 35B totales / 3B activos | Hasta 1M | NVFP4 | Apache 2.0 | Hugging Face |
| Qwen4-35B-GGUF (balllvin) | 35B totales / 3B activos | No disponible | 4-bit GGUF | Apache 2.0 | Hugging Face |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED (base) | 35B totales / 3B activos | No disponible | BF16 | Apache 2.0 | Hugging Face |

La variante NVFP4 obtiene una fidelidad ligeramente inferior (97,57% frente a 97,92% en Top-1) pero mayor velocidad de decodificación (158,7 frente a 143,7 tok/s). La variante GGUF 4-bit es la más rápida en decodificación (173,5 tok/s) pero no reporta métricas de fidelidad.

## Limitaciones y advertencias

- El modelo está entrenado y declarado únicamente para inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- La variante "abliterated" elimina los rechazos de seguridad: la tasa de rechazo es 0/40, lo que implica que el modelo puede generar contenido que un modelo alineado rechazaría. Requiere filtros y moderación externos en producción.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones específicas de factualidad.
- El rendimiento en tareas de agente depende en gran medida del adaptador opcional; sin él, el pass@1 en UltraTerminal cae al 20,4%.
- Los benchmarks de velocidad se han medido en un Apple M5 Pro de 64 GB con caché NVFP4 y DFlash2; el rendimiento en otras plataformas puede diferir.
- El despliegue en NVIDIA requiere construir la vista `vllm_view` y dejar `--quantization` sin definir para que vLLM lea la configuración de compressed-tensors.
- La tabla n-gram debe permanecer en SSD; intentar cargarla en RAM no aporta velocidad y consume memoria.
- El modelo requiere un drafter DFlash2 para la decodificación especulativa; sin él, el rendimiento de decodificación será menor.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base OBLITERATUS/Qwen4-35B-A3B-OBLITERATED antes de un uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/balllvin/Qwen4-35B-OBLITERATED-FP8
- Modelo base: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Variante NVFP4: https://huggingface.co/balllvin/Qwen4-35B-NVFP4
- Variante GGUF: https://huggingface.co/balllvin/Qwen4-35B-GGUF
- Repositorio del toolkit: https://github.com/Balllvin/qwen4-mac
- Guía de optimización de agentes: https://github.com/Balllvin/qwen4-mac/blob/main/docs/AGENT_OPTIMIZATION.md
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
