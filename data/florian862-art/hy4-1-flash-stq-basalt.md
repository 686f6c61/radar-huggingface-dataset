# florian862-art/Hy4.1-flash-STQ-Basalt

## Resumen
Hy4.1-flash-STQ-Basalt es una familia de tres paquetes cuantizados en formato STQ (`PAIR1` v8) derivados directamente del checkpoint oficial en BF16 de `tencent/Hy4.1-flash`, un modelo multimodal (image-text-to-text) de arquitectura MoE con torre de visión SigLIP2, publicados por el usuario `florian862-art` junto con su toolchain Skalith y el runtime Basalt.

El modelo resuelve el problema de desplegar un MoE multimodal grande en estaciones de trabajo PC con GPU consumer o servidores de 64–96 GB: empaqueta en un único archivo `.basalt` el tronco denso en `Q8_0`/BF16, el engram de 59,01 GiB en `F8_E4M3_RAW` (mapeado en 0 GiB de RAM de forma opcional), la torre de visión SigLIP2 y un borrador especulativo `DFly2.1`, en tres niveles (`4.000`, `3.500` y `3.000` bpw) con 78,2, 69,5 y 60,9 GiB de memoria activa respectivamente.

Es relevante porque es uno de los pocos formatos cuantizados que audita y publica métricas de fidelidad frente al BF16 original (KLD y Top-1), con el pack de 4.000 bpw superando a NVFP4 en KLD (0,19599 frente a 0,22734) y Top-1 (87,36 % frente a 85,97 %) usando menos memoria activa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text) con tronco denso Q8_0/BF16, encuadre SigLIP2 para visión, "engram" y borrador especulativo DFly2.1 |
| Parametros totales | no disponible (el repo ocupa 421,7 GB; 41 capas MoE con 20.992 expertos enrutados) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | STQ PAIR1 v8 en tres niveles: 4.000 bpw (78,2 GiB activos), 3.500 bpw (69,5 GiB activos) y 3.000 bpw (60,9 GiB activos); tronco denso 100 % Q8_0/BF16; engram F8_E4M3_RAW sin pérdida (59,01 GiB) |
| Idiomas soportados | en, zh, de (multilingüe segun etiquetas del repo) |
| Licencia | tencent-hy-license (Tencent Hy License v1.0) |
| Formato de pesos | `.basalt` (STQ PAIR1 v8), empaquetado binario propio del runtime Basalt |

## Arquitectura y entrenamiento
El modelo subyacente `tencent/Hy4.1-flash` es un MoE multimodal con 41 capas de expertos y 20.992 expertos enrutados. El paquete incluye, sin re-cuantizar, el tronco denso en Q8_0/BF16 al 100 %, la torre de visión SigLIP2 (encoder y projector, con `--vision dynamic`), un componente auxiliar denominado engram de 59,01 GiB almacenado en `F8_E4M3_RAW` y que puede ejecutarse sin ocupar RAM mediante `--ple-io direct` sobre NVMe, y un borrador especulativo `DFly2.1` para decodificación especulativa.

La cuantización se realizó directamente desde los pesos BF16 oficiales de `tencent/Hy4.1-flash` (commit `e08355106a4203e212bc512c809912a28d2509ff`), sin usar GGUF ni repacks de terceros. El autor publica verificación end-to-end frente a BF16 mediante KLD y acuerdo Top-1, además de controles de estabilidad de bucle y de visión/tool calling, con una herramienta de verificación local en CPU (`skalith-verify`). No se dispone en la información proporcionada de detalles del corpus de entrenamiento, número de tokens, ni de si se aplicó RLHF/DPO en el modelo original.

## Capacidades
- Generación de texto y conversación multi-turno en formato image-text-to-text.
- Comprensión de imágenes mediante la torre SigLIP2 incluida en el paquete.
- Razonamiento multimodal: acepta imágenes y las integra en la generación de texto.
- Soporte de tool calling y function calling (el autor cita gates de verificación de herramientas).
- Soporte multilingüe en inglés, chino, alemán y otras lenguas (según etiquetas del repositorio).
- Decodificación especulativa con el borrador `DFly2.1` integrado para acelerar la generación.
- Ejecución con multi-GPU (`--gpu-mode peer`, prefill paralelo `StqPeerPrefill`) y decodificación AVX2 en CPU.
- Capacidad de operar con el engram descargado de RAM (NVMe directo), pensada para hosts con memoria limitada.

## Casos de uso
- Atención al cliente multimodal: el modelo puede recibir capturas de pantalla o fotos del usuario junto con texto y responder con contexto; la decodificación especulativa `DFly2.1` reduce la latencia en turnos largos.
- Análisis de documentos con imágenes: procesar facturas, etiquetas o tickets en formato imagen-texto para extraer campos estructurados, usando el runtime Basalt en un servidor de 96 GB.
- Generación de código asistida en pipelines de desarrollo: con soporte de tool calling, integrar el modelo en un agente de código que invoque herramientas de compilación y pruebas.
- Investigación sobre cuantización: usar los tres niveles de bpw para estudiar la curva de degradación KLD frente a BF16 en un MoE multimodal real, dado que el autor publica KLD y Top-1 y ofrece `skalith-verify` para replicar las mediciones.
- Despliegue en estaciones de trabajo con GPU consumer de 64–96 GB: el tier 3.000 bpw (60,9 GiB activos) deja margen para contexto extendido en una única tarjeta de 96 GB, sin necesitar clúster.
- Sistemas de agentes multi-paso que combinan visión y herramientas: el modelo acepta imágenes y puede encadenar llamadas a funciones, adecuado para automatización de flujos de escritorio o web donde haya que interpretar el estado de la pantalla.
- Servicio de inferencia con memoria constreñida: el engram en `--ple-io direct` permite ejecutar el bundle en hosts con poca RAM pero almacenamiento NVMe rápido, útil en laboratorios con máquinas heterogéneas.

## Benchmarks y rendimiento
El autor publica métricas de fidelidad frente a BF16 y una comparación con NVFP4 para los tres niveles:

| Nivel | Memoria activa | KLD frente a BF16 | Top-1 | Nota |
|---|---|---|---|---|
| 4.000 bpw | ~78,2 GiB | 0,19599 | 87,36 % | −13,8 % KLD y +1,39 pp Top-1 frente a NVFP4 |
| 3.500 bpw | ~69,5 GiB | 0,22329 | 86,32 % | Supera a NVFP4 en KLD y Top-1 |
| 3.000 bpw | ~60,9 GiB | 0,28973 | 83,79 % | 93,65 % Top-1 sobre predicciones con `base_nll ≤ 1,0` |
| NVFP4 (referencia) | no disponible | 0,22734 | 85,97 % | Menor fidelidad que los niveles 4.000 y 3.500 bpw |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM/RAM activa: 78,2 GiB (4.000 bpw), 69,5 GiB (3.500 bpw) y 60,9 GiB (3.000 bpw).
- Memoria adicional: el engram ocupa 59,01 GiB, pero puede evitar consumir RAM con `--ple-io direct` sobre NVMe (0 GiB de RAM adicionales).
- GPU recomendadas: tarjetas de 80–96 GB (A100 80 GB, H100 80 GB, H200, GPU de 96 GB). El tier 3.000 bpw cabe en 64–96 GB de RAM o una GPU de 96 GB con ~35 GiB de margen.
- GPU consumer: los tiers no caben en una RTX 4090 (24 GB); el despliegue en consumer requiere partición multi-GPU o volcado a RAM del sistema con soporte AVX2.
- Multi-GPU: soporte nativo con `--gpu-mode peer` y prefill paralelo `StqPeerPrefill`.
- Opciones de despliegue: runtime Basalt (upstream `jesdga95/basalt`, rama `main`), con kernels CUDA y AVX2 específicos para STQ PAIR1. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; la decodificación especulativa `DFly2.1` está pensada para reducir la latencia de generación.

## Comparativa con modelos similares

| Modelo | Formato | Memoria activa | Fidelidad vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-STQ-Basalt 4.000 bpw | `.basalt` STQ PAIR1 v8 | ~78,2 GiB | KLD 0,19599 / Top-1 87,36 % | Tencent Hy v1.0 | Hugging Face, runtime Basalt |
| Hy4.1-flash-STQ-Basalt 3.500 bpw | `.basalt` STQ PAIR1 v8 | ~69,5 GiB | KLD 0,22329 / Top-1 86,32 % | Tencent Hy v1.0 | Hugging Face, runtime Basalt |
| Hy4.1-flash en NVFP4 | NVFP4 | no disponible | KLD 0,22734 / Top-1 85,97 % | Tencent Hy v1.0 (presumible) | No disponible en la información |
| Pack estándar Q6_K/Q5_K | GGUF-like | ~110 GiB (32 GiB más que el tier 4.000) | no disponible | Tencent Hy v1.0 (presumible) | No disponible en la información |

La comparativa de rendimiento con otros modelos MoE multimodales de tamaño similar no está disponible en la información proporcionada.

## Limitaciones y advertencias
- Licencia Tencent Hy v1.0: hay que revisar las restricciones de uso comercial del archivo LICENSE antes de desplegar en producción.
- Requiere el runtime Basalt en la rama `main` de `jesdga95/basalt`; no se ofrece compatibilidad declarada con vLLM, llama.cpp, Ollama o TGI.
- Se recomienda desconfiar de repacks de terceros sin verificación pública de KLD y drift de logits; el autor advierte de que las re-codificaciones parciales pueden degradar la fidelidad.
- El nivel 3.000 bpw tiene una degradación apreciable frente a BF16 (KLD 0,28973, Top-1 83,79 %), por lo que conviene validar la tarea concreta antes de usarlo en producción.
- Idiomas oficiales del repo: en, zh, de; a pesar de la etiqueta `multilingual`, el soporte real en otras lenguas no está verificado.
- No hay datos publicados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni de latencia o throughput.
- Riesgo de alucinación inherente a los modelos generativos: no se dispone de mediciones específicas de factualidad para este pack.
- El tamaño del repositorio (421,7 GB) exige almacenamiento sólido suficiente si se descargan los tres niveles.
- La torre de visión se conserva, pero no se detalla cuántos idiomas cubre en OCR ni la resolución máxima de imagen soportada.

## Enlaces
- Repositorio del paquete: https://huggingface.co/florian862-art/Hy4.1-flash-STQ-Basalt
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Licencia: https://huggingface.co/florian862-art/Hy4.1-flash-STQ-Basalt/blob/main/LICENSE
- Runtime Basalt: https://github.com/jesdga95/basalt
- Skalith (specs y benchmarks): https://florian862-art.github.io/skalith/
- Repositorio Skalith: https://github.com/florian862-art/skalith
- Perfil del autor: https://huggingface.co/florian862-art
- Contribuciones PR relevantes: https://github.com/jesdga95/basalt/pull/1793, https://github.com/jesdga95/basalt/pull/1887, https://github.com/jesdga95/basalt/pull/2593, https://github.com/jesdga95/basalt/pull/3637, https://github.com/jesdga95/basalt/pull/2215, https://github.com/jesdga95/basalt/pull/2422
- Enlace de donación del autor: https://ko-fi.com/florian862art
