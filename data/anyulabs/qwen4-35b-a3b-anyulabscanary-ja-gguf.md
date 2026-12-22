# AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-JA-GGUF

## Resumen

Qwen4-35B-A3B-AnyuLabsCanary-JA-GGUF es un checkpoint experimental en cuantizacion GGUF derivado del modelo base Qwen/Qwen4-35B-A3B, desarrollado por AnyuLabs. Se trata de un modelo MoE de arquitectura Qwen4 con 35.896.231.808 parametros totales, especializado en japones mediante un proceso de post-entrenamiento con refuerzo online continuo (3.273 pasos, 52.368 trayectorias on-policy) ejecutado con el pipeline interno AnyuSDK. El checkpoint corresponde al snapshot final `canary-20261213` y el repositorio ha sido archivado: no recibira nuevas actualizaciones.

El modelo incorpora una capa Per-Layer Embeddings (PLE) de aproximadamente 20B parametros adicionales, obligatoria para la inferencia, y soporta entrada de imagen mediante un proyector multimodal separado. La cuantizacion emplea el esquema KLC (Kullback-Leibler Calibration) de AnyuLabs, con dos variantes de pesos core: IQ3_S (17,2 GiB) e IQ2_XS (13,1 GiB). El repositorio tiene un tamano total de 77,4 GB y acumula 3.858 descargas.

Es relevante ahora como referencia historica de una linea de validacion experimental en japones, y como ejemplo de despliegue MoE cuantizado con PLE offload a CPU en llama.cpp. Para uso estable, el autor recomienda los repositorios Mainline (Edition1.0 BF16 o su version GGUF).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4, con capa Per-Layer Embeddings adicional) |
| Parametros totales | 35.896.231.808 (core) + ~20B en capa PLE |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el autor menciona `-c 32768` como ejemplo de configuracion) |
| Tipos de cuantizacion | KLC-Ultra IQ3_S, KLC-Ultra IQ2_XS, PLE IQ4_NL, mmproj BF16 |
| Idiomas soportados | ja (japones) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con archivo PLE separado y mmproj opcional |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen4-35B-A3B, una arquitectura MoE de 35B parametros core que anade una capa Per-Layer Embeddings (PLE) de escala ~20B parametros (Layer-2 N-gram). En BF16 el conjunto completo ocupa aproximadamente 106 GiB; en GGUF el PLE se distribuye como archivo independiente (`Qwen4-35B-A3B-PLE-IQ4_NL.gguf`, 10,7 GiB) de descarga obligatoria. La cuantizacion KLC (Kullback-Leibler Calibration) de AnyuLabs busca preservar la precision de las rutas de inferencia criticas frente a la perdida de calidad de la cuantizacion uniforme a bajo bit.

El post-entrenamiento consistio en refuerzo online continuo con AnyuSDK sobre el modelo base oficial, acumulando 3.273 pasos y 52.368 trayectorias on-policy hasta el snapshot `canary-20261213`. El autor reporta mejoras internas en validadores deterministas: la tasa de paso de codigo, matematicas y formato subio de 94,6% a 98,1% (+3,5 pt), la retencion de estado multi-turno de 90,5% a 95,0% (+4,5 pt), y el indice de contaminacion por caracteres no japoneses cayo de 67,4 a 10,7 (-84,1%) respecto a la linea base ampliada. No se especifica el numero de tokens de preentrenamiento ni la composicion del dataset original.

## Capacidades

- Generacion de texto conversacional en japones, con enfasis en reducir contaminacion por caracteres no japoneses.
- Razonamiento, codigo y matematicas (validados internamente en el bucle de RL).
- Soporte de tool calling / function calling segun los tags del repositorio.
- Capacidades multimodales de imagen a texto mediante `--mmproj mmproj-Qwen4-35B-A3B-BF16.gguf`.
- Razonamiento multi-paso y agentes (tag `tool-use`, validacion de retencion de estado multi-turno).
- Capacidad de mantener estado en conversaciones multi-turno (16 turnos en la suite interna).
- No se menciona modo thinking explicito ni soporte de audio.

## Casos de uso

- Atencion al cliente en japones: el modelo mantiene estado en conversaciones multi-turno (validado hasta 16 turnos) y reduce la mezcla de caracteres no japoneses, adecuado para respuestas consistentes en idioma.
- Generacion de codigo en pipelines internos: soporta tool calling y fue validado con tasas de paso de 98,1% en validadores de codigo, matematicas y formato.
- Asistentes con entrada de imagen: mediante el proyector mmproj BF16 puede procesar imagenes junto a texto para tareas de descripcion o extraccion de informacion.
- Evaluacion de tecnicas de cuantizacion KLC: el repositorio sirve como referencia reproducible para investigar el impacto de IQ3_S e IQ2_XS en modelos MoE con PLE.
- Despliegue en hardware de consumo con llama.cpp: las variantes IQ2_XS (13,1 GiB core) e IQ3_S (17,2 GiB core) permiten ejecucion en GPUs de 16-24 GB con offload de PLE a CPU.
- Experimentacion academica en RL online para idiomas: el historial de snapshots y tags (`canary-20261210`, `canary-20261213`) permite reproducir la evolucion del entrenamiento.
- Prototipado de agentes multi-paso en japones: el tag `tool-use` y la retencion de estado lo hacen apto para pruebas de flujos con llamadas a herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo reporta metricas internas del bucle de RL online:

| Metrica interna | Inicio (Step 1-212) | Final (Step 3.174-3.273) |
|---|---:|---:|
| Tasa de paso codigo/matematicas/formato | 94,6% | 98,1% |
| Retencion de estado multi-turno | 90,5% | 94,6% |
| Cumplimiento de criterios de seguridad | 99,9% | 100,0% |
| Indice de contaminacion no japonesa | 67,4 (base ampliada) | 10,7 (-84,1%) |

## Requisitos de hardware

- VRAM estimada (core): IQ3_S 17,2 GiB; IQ2_XS 13,1 GiB. El PLE (10,7 GiB) puede offloadearse a CPU con `-ot per_layer_token_embd.weight=CPU`, reduciendo su consumo de VRAM a 0 MB.
- RAM del sistema: 24 GB minimo, 32 GB recomendado en GPU discreta. En memoria unificada, IQ2_XS requiere 32 GB o mas; IQ3_S requiere 36 GB (48 GB recomendado con `-c 32768` o `--mmproj`).
- GPU recomendadas: VRAM 24 GB o mas para IQ3_S (por ejemplo RTX 4090, A100 40GB, H100); VRAM 16-24 GB para IQ2_XS.
- Cabe en GPU de consumo: si, en GPUs de 16-24 GB con offload de PLE a CPU.
- Opciones de despliegue: llama.cpp (formato GGUF nativo). Para Apple Silicon existe la variante hermana Canary-JA-MLX-3bit. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-AnyuLabsCanary-JA-GGUF | 35,9B core + ~20B PLE | no disponible | apache-2.0 | GGUF archivado |
| Qwen/Qwen4-35B-A3B (base) | 35,9B core + ~20B PLE | no disponible | no disponible | modelo base oficial |
| AnyuLabs Qwen4-35B-A3B-AnyuLabsEdition1.0 (BF16) | 35,9B core + ~20B PLE | no disponible | apache-2.0 | BF16 mainline |
| AnyuLabs Qwen4-35B-A3B-AnyuLabsEdition1.0-GGUF | 35,9B core + ~20B PLE | no disponible | apache-2.0 | GGUF mainline |
| AnyuLabs Canary-KO-GGUF | 35,9B core + ~20B PLE | no disponible | apache-2.0 | GGUF coreano archivado |

No hay datos de rendimiento comparativo publicados entre estas variantes; la diferencia principal es el idioma objetivo (ja frente a ko), el canal de publicacion (canary archivado frente a mainline) y el formato (GGUF frente a BF16 o MLX).

## Limitaciones y advertencias

- Repositorio archivado: no habra nuevas actualizaciones ni snapshots; el autor recomienda usar los repositorios Mainline para produccion.
- Checkpoint experimental: el autor lo declara AS IS y desaconseja explicitamente su uso en produccion, ambitos medicos, legales, financieros o de seguridad critica, y en sistemas automaticos sin verificacion humana.
- La capa PLE es obligatoria y anade ~10,7 GiB de descarga y complejidad de despliegue (requiere flag `--ple` y offload a CPU en GPU discreta).
- El contexto maximo no esta documentado; el ejemplo del autor usa `-c 32768`, pero no confirma el limite real.
- Idioma restringido a japones: el modelo no esta validado para castellano ni otros idiomas.
- Riesgo de alucinacion y de codigo defectuoso o vulnerable, segun la advertencia del propio autor.
- La licencia Apache 2.0 no impone restricciones adicionales de campo de uso, pero el autor emite una advertencia tecnica de idoneidad que el usuario debe evaluar.
- Los benchmarks reportados son internos y no comparables con evaluaciones publicas estandar.

## Enlaces

- Hugging Face: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-JA-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Mainline BF16: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0
- Mainline GGUF: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-GGUF
- Canary-JA-MLX-3bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-JA-MLX-3bit
- Canary-KO-GGUF: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-KO-GGUF
- Perfil de AnyuLabs: https://huggingface.co/AnyuLabs
