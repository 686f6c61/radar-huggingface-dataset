# balllvin/Qwen4-35B-FP8

## Resumen

Qwen4-35B-FP8 es una cuantización a 8 bits en formato FP8 del modelo OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, un transformer de arquitectura MoE (mixture of experts) de 35B parámetros totales con 3B activos por token, derivado de la familia Qwen4. Lo publica el usuario balllvin y está pensado para ejecutarse en Macs con Apple Silicon de 64 GB o más, así como en GPUs NVIDIA de 80 GB o más (H100, A100, RTX PRO 6000). El modelo incluye adaptadores opcionales de codificación y agentes (PEFT y MLX) y un drafter especulativo DFlash2, ambos descartables en la descarga.

El modelo resuelve el problema de desplegar un MoE de 35B con contexto muy largo (hasta 1M de tokens) en hardware de gama alta para consumidores y estaciones de trabajo, manteniendo una alta fidelidad respecto a los pesos BF16 originales. Según la model card, alcanza un 97,92% de coincidencia top-1 frente a BF16 en 72 pruebas de hasta más de 200 turnos, con una divergencia KL de 0,0155, lo que lo sitúa como la opción de mayor fidelidad de la tabla publicada.

Es relevante ahora porque combina tres elementos poco habituales en un mismo paquete: cuantización FP8 con soporte de caché KV en NVFP4, decodificación especulativa con DFlash2 y adaptadores que mejoran de forma notable el rendimiento en tareas de agente y terminal (por ejemplo, de 20,4% a 77,8% en UltraTerminal pass@1). Todo ello bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), multimodal image-text-to-text |
| Parametros totales | 55.964.637.075 (~56B, según safetensors); la model card lo denomina 35B MoE |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | Hasta 1M tokens (256K, 512K y 1M configurables; 262144 por defecto en el ejemplo de servicio) |
| Tipos de cuantizacion | FP8 (este modelo); también existen NVFP4 y GGUF de 4 bits del mismo autor |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); exportable a MLX; vista vLLM con compressed-tensors |
| Caché KV | NVFP4 (recomendado), INT8 o BF16 |
| Tamaño en disco | 54,0 GB (55,0 GB con complementos) |
| Tamaño del repo | 58,8 GB |

## Arquitectura y entrenamiento

El modelo es una cuantización FP8 del checkpoint OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, que a su vez es una variante "abliterated" (con los mecanismos de rechazo eliminados) de un MoE Qwen4 de 35B parámetros totales y 3B activos. La arquitectura es de tipo mixture of experts con atención multimodal (pipeline image-text-to-text), lo que permite procesar entradas de imagen y texto. El checkpoint incluye una tabla n-gram que se mantiene en SSD porque cargarla en RAM no aporta velocidad, según indica el autor.

La model card no detalla el número de tokens de entrenamiento ni la composición del dataset del modelo base. Sí documenta el proceso de cuantización: los pesos se convierten a FP8 y se ofrece una vista vLLM fusionada de expertos 3D con configuración compressed-tensors, además de exportación a MLX. Los adaptadores opcionales (PEFT y MLX) se entrenaron para tareas de codificación y agentes, y el drafter DFlash2 habilita decodificación especulativa. La fidelidad frente a BF16 se midió con 72 pruebas de hasta más de 200 turnos, con una divergencia KL de 0,0155 y un 97,92% de coincidencia top-1.

## Capacidades

- Generación de texto conversacional multi-turno con contexto muy largo (hasta 1M tokens).
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Razonamiento y codificación, con mejora sustancial al aplicar el adaptador opcional.
- Uso de agentes y razonamiento multi-paso: la model card reporta mejoras notables en benchmarks de terminal y trabajo en equipo multi-agente con el adaptador.
- Decodificación especulativa mediante el drafter DFlash2, con modo greedy y modos abiertos.
- Caché KV configurable en NVFP4, INT8 o BF16 para ajustar memoria y contexto.
- Capacidades multilingües limitadas al inglés según la etiqueta de idioma.
- Compatibilidad con endpoints (tag endpoints_compatible) y despliegue en vLLM y SGLang.

## Casos de uso

- Agentes autónomos de terminal: con el adaptador opcional, el modelo pasa de 20,4% a 77,8% en UltraTerminal pass@1, lo que lo hace adecuado para tareas de línea de comandos y automatización de sistemas en producción.
- Asistencia de codificación en pipelines de CI/CD: el adaptador eleva el pass@1 en tareas reservadas de 61,6% a 84,8%, por lo que puede integrarse en revisión de código y generación de parches automatizados.
- Conversaciones de atención al cliente con contexto largo: la ventana de hasta 256K tokens por sesión (y hasta 1M) permite mantener historiales extensos y múltiples agentes en paralelo (5 agentes de 256K consumen 7,8 GiB de KV en NVFP4).
- Trabajo en equipo multi-agente: el adaptador sube el pass@1 de 46,3% a 79,2% en tareas de colaboración entre agentes, útil para orquestación de flujos complejos.
- Procesamiento de documentos con imágenes: al ser image-text-to-text, puede extraer y razonar sobre contenido visual combinado con texto en tareas de análisis documental.
- Despliegue local en estaciones de trabajo Apple Silicon: con `qwen4-mac` y `--expert-memory 23G` cabe en un Mac de 64 GB, lo que permite prototipado y desarrollo sin GPU dedicada.
- Servicio de inferencia en GPU NVIDIA: la vista vLLM con expertos fusionados y caché NVFP4 permite servir el modelo en H100 o A100 de 80 GB con contexto largo.

## Benchmarks y rendimiento

Fidelidad y velocidad frente a BF16 completo (72 pruebas, Apple M5 Pro de 64 GB, KV NVFP4, DFlash2):

| Modelo | Top-1 (todas / 101-200+ turnos) | KL forward | Decode (C=1) tok/s | Prefill (4.4K) tok/s | Batch tok/s |
|---|---:|---:|---:|---:|---:|
| NVFP4 | 97,57% / 98,70% | 0,0387 | 158,7 (190,1 greedy / 108,8-119,5 open) | 2.320,8 | 333,9 greedy code / 260,4 open (C=5) / 357,0 (C=12) |
| FP8 (este modelo) | 97,92% / 97,92% | 0,0155 | 143,7 (90,9 con límite 23G) | 2.194,6 | 234,9 (C=8) / 259,8 (C=12) |
| GGUF 4 bits | no disponible | no disponible | 173,5 | no disponible | 389,4 (C=8) |

Benchmarks de codificación y agentes (BF16 completo, con y sin adaptador):

| Benchmark | Base | Base + adaptador |
|---|---:|---:|
| Held-out pass@1 (46 tareas, high / low) | 61,6% / 61,6% | 84,8% / 82,6% |
| UltraTerminal pass@1 (18 tareas, high) | 20,4% | 77,8% |
| Multi-agent teamwork pass@1 | 46,3% | 79,2% |
| UltraTerminal-Hard dev75 (high / low) | 29,3% / 29,3% | 33,3% / 30,7% |
| BSD-1.0-Flash trajectory score (0-4, held-out / dev75) | 2,64 / 1,57 | 3,20 / 1,98 |
| Tasa de rechazo de seguridad (40 pruebas de texto) | 0/40 (0,0%) | 0/40 (0,0%) |

## Requisitos de hardware

- RAM residente del modelo: 41,3 GiB en `qwen4-mac`; con caché KV NVFP4, 42,9 GiB a 256K, 44,4 GiB a 512K y 47,5 GiB a 1M.
- Con caché KV INT8: 44,0 GiB a 256K y 51,9 GiB a 1M; con BF16: 46,5 GiB a 256K y 61,9 GiB a 1M.
- Apple Silicon: Mac de 64 GB o más; en Macs de 64 GB se recomienda `--expert-memory 23G`; en 96 GB o más se pueden mantener todos los expertos residentes.
- GPU NVIDIA: 80 GB o más (H100, A100, RTX PRO 6000).
- Cabe en GPU de consumo solo en configuraciones de gran VRAM (RTX PRO 6000); no se indica compatibilidad con RTX 4090.
- Despliegue: `qwen4-mac` (Metal 4), MLX nativo (`oMLX` / `mlx_vlm`), vLLM y SGLang en NVIDIA.
- Almacenamiento: 54,0 GB en disco (55,0 GB con complementos); la tabla n-gram se mantiene en SSD.
- Rendimiento medido en Apple M5 Pro de 64 GB: 143,7 tok/s en decodificación (C=1), 2.194,6 tok/s en prefill de 4,4K y 234,9-259,8 tok/s en batch (C=8/C=12).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Top-1 vs BF16 | Decode (C=1) | Licencia |
|---|---|---:|---:|---:|---|
| Qwen4-35B-FP8 (este) | ~56B totales / 3B activos | hasta 1M | 97,92% | 143,7 tok/s | Apache 2.0 |
| Qwen4-35B-NVFP4 | ~56B totales / 3B activos | hasta 1M | 97,57% | 158,7 tok/s | Apache 2.0 |
| Qwen4-35B-GGUF (4 bits) | ~56B totales / 3B activos | no disponible | no disponible | 173,5 tok/s | Apache 2.0 |

## Limitaciones y advertencias

- El modelo base es una variante "abliterated": la model card reporta una tasa de rechazo de seguridad del 0,0% en 40 pruebas de texto, lo que implica que no aplica filtros de rechazo ante solicitudes sensibles. No es adecuado para producción sin capas de moderación externas.
- Idiomas: solo se declara inglés; el rendimiento en castellano u otros idiomas no está documentado.
- El contexto de hasta 1M tokens exige mucha memoria: con caché BF16 a 1M se necesitan 61,9 GiB solo para el modelo y KV, lo que limita el hardware viable.
- La decodificación requiere un drafter DFlash2; omitir `--draft-model` solo funciona si RadixArk/Qwen4-35B-A3B-Dflash2 ya está en la caché de Hugging Face.
- Las mejoras de codificación y agentes dependen del adaptador opcional; sin él, el rendimiento en UltraTerminal cae a 20,4%.
- No se detallan sesgos conocidos ni la composición del dataset de entrenamiento en la información disponible.
- Riesgo de alucinación no cuantificado en la model card; conviene validar salidas en dominios críticos.
- La licencia Apache 2.0 permite uso comercial, pero la naturaleza abliterated del modelo base puede entrañar riesgos reputacionales y de cumplimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/Qwen4-35B-FP8
- Modelo base: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Variante NVFP4: https://huggingface.co/balllvin/Qwen4-35B-NVFP4
- Variante GGUF 4 bits: https://huggingface.co/balllvin/Qwen4-35B-GGUF
- Repositorio de runtime y toolkit: https://github.com/Balllvin/qwen4-mac
- Guía de optimización para agentes: https://github.com/Balllvin/qwen4-mac/blob/main/docs/AGENT_OPTIMIZATION.md
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
