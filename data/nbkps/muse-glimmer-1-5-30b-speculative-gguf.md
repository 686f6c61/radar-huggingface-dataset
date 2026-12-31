# nbKPS/Muse-Glimmer-1.5-30B-Speculative-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Speculative-GGUF es un repositorio de cuantizaciones GGUF en formato FITQ2 del cabezal borrador (draft head) DFlash-2 de cinco capas del modelo `meta-models/Muse-Glimmer-1.5-30B-assistant`. Lo publica el usuario nbKPS con el toolkit `kith-incubator` (Rust puro) y está pensado para decodificación especulativa sin pérdida junto al modelo objetivo `meta-models/Muse-Glimmer-1.5-30B`. Cada fichero se obtiene directamente de los pesos originales de Meta, sin ajuste fino ni ablación: la verificación de tokens la hace el modelo objetivo sin modificar.

Su relevancia práctica está en el ahorro de memoria y el aumento de velocidad en despliegues con mucha concurrencia. El borrador reduce la huella total para 48 ranuras de 3,86 GiB (MXFP4 oficial con KV FP16) a 1,00–1,15 GiB (FITQ2 con KV de 4 bits y ventana de 512), liberando 2,71–2,86 GiB para la caché KV del modelo principal. Las mediciones del autor en una AMD Radeon AI PRO R9700 de 32 GB dan hasta 74,12 tok/s en un solo flujo y 272,16 tok/s con cuatro usuarios, por encima del borrador MXFP4 oficial.

Es una pieza de infraestructura de inferencia, no un modelo de uso general: su licencia Apache 2.0, su idioma declarado (inglés) y su idoneidad dependen del modelo base al que acompaña. Requiere el motor Annul (`annul_muse_serve`) y no carga en builds estándar de llama.cpp por sus overlays FTQ2 personalizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezal borrador DFlash-2 de 5 capas (speculative decoding) sobre el modelo objetivo Muse-Glimmer-1.5-30B; cuantizacion FITQ2 en GGUF |
| Parametros totales | 876.723.616 (metadatos del Hub para los pesos del repo) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (la ventana de borrador recomendada es de 2048 tokens; el autor recomienda `--dflash-swa-window 2048`) |
| Tipos de cuantizacion | FITQ2 (GGUF): variante 3.12 bpw y variante 2.63 bpw |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros: 991 MiB y 836 MiB) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado desde cero, sino dos cuantizaciones del borrador DFlash-2 de cinco capas que acompaña al modelo objetivo Muse-Glimmer-1.5-30B. La cuantización FITQ2 se aplica en Rust puro con `kith-incubator` (sin PyTorch) directamente sobre los pesos originales del asistente. El borrador de 3,12 bpw usa 3,5 bits FITQ2 en fusión de taps, atención de consulta/salida y convoluciones causales dinámicas, y 3 bits en K/V y MLP (41 matrices); el de 2,63 bpw usa 3 bits en fusión de taps, atención y convoluciones, y 2,5 bits en MLP (41 matrices).

La decodificación especulativa propone candidatos (hasta 32 nodos en el árbol de verificación con `--verify-bucket 32 --coupled-gumbel`) que el modelo objetivo verifica: verificación exacta codiciosa a temperatura 0 y rechazo con muestreo Gumbel-Max acoplado a temperatura mayor que 0. En carga, Annul lee solo 4,58 MiB de normas 1D y parámetros de convolución base del directorio del asistente y omite su bloque MXFP4 de 1,52 GiB. No hay RLHF, DPO ni entrenamiento adicional: la identidad, el comportamiento de seguridad y la plantilla de chat proceden íntegramente del modelo objetivo.

## Capacidades

- Aceleración de decodificación especulativa: propone tokens candidatos que el modelo objetivo Muse-Glimmer-1.5-30B verifica sin pérdida de calidad.
- Verificación exacta a temperatura 0 y muestreo Gumbel-Max acoplado a temperatura mayor que 0.
- Soporte de concurrencia alta: hasta 48 ranuras de borrador con KV cuantizado a 4 bits (`--dflash-kv-quant tq4`).
- Ventanas deslizantes de borrador configurables (512 o 2048 tokens recomendados).
- Generación de texto en inglés (heredada del modelo objetivo), incluida salida JSON para tool calling.
- Edición de código y refactorización en los benchmarks declarados por el autor (Rust, Python asíncrono, JSON de planes de despliegue).
- No es un modelo autónomo: no genera texto por sí mismo, solo alimenta el proceso de especulación del modelo objetivo.

## Casos de uso

- Servicio de inferencia multi-usuario en producción: con el borrador FITQ2 de 3,12 bpw y KV de 4 bits, 48 ranuras consumen 1,15 GiB en lugar de 3,86 GiB, de modo que el modelo objetivo dispone de 2,71 GiB adicionales de caché KV y mejora el rendimiento a 4 usuarios en un 12,6 %.
- Despliegue en una GPU de 12 GB: la combinación del borrador de 2,63 bpw (836 MiB) con el objetivo `Muse-Glimmer-1.5-30B-FITQ2-2.74bpw.gguf` (8,90 GiB) ocupa ~9,72 GiB de pesos, permitiendo decodificación especulativa en tarjetas de consumo o estación de trabajo.
- Generación de código en asistentes de IDE: el borrador acelera la generación token a token en tareas de edición de código (110,6 tok/s medidos en edición de código con la variante de 2,63 bpw), lo que reduce la latencia percibida en completado.
- Agentes con salida JSON y tool calling: el pico de rendimiento en salida JSON de herramientas alcanza 195,64 tok/s con la variante de 3,12 bpw, adecuado para agentes que emiten llamadas estructuradas a APIs.
- Investigación sobre decodificación especulativa: permite comparar exportaciones FITQ2 frente a MXFP4 oficial con el mismo modelo objetivo y las mismas condiciones de KV, sirviendo como referencia reproducible para estudiar aceptación (tok/step) y huella de memoria.
- Servidores de razonamiento en inglés de contexto medio (~32.000 tokens): el autor recomienda ventana de borrador de 2048 tokens tras observar que 512 degrada el rendimiento en su modelo Loomed con loop sidecar, por lo que esta variante es la indicada para sesiones largas en inglés.

## Benchmarks y rendimiento

Mediciones del autor en una AMD Radeon AI PRO R9700 de 32 GB, mismo objetivo `Muse-Glimmer-1.5-30B-FITQ2-3.03bpw.gguf`, KV 4-bit TQ4 (`--kv-quant tq4 --kv-blendq balanced --prefill-iu4 --graphs`) y verificación en árbol de 32 nodos:

| Configuracion del borrador | Un flujo (`t=0.0`) | 4 usuarios (`t=0.0`) | Media HTTP de 4 prompts | Pico JSON de herramientas | Huella 48 ranuras |
|---|---:|---:|---:|---:|---:|
| MXFP4 oficial DFlash-2 + KV FP16 (ventana 2048) | 61,95 tok/s (2,69/step) | 241,61 tok/s | 93,11 tok/s | 185,91 tok/s | 3,86 GiB |
| FITQ2 3,12 bpw + KV 4-bit (ventana 512) | 74,12 tok/s (+19,6 %, 3,03/step) | 272,16 tok/s (+12,6 %) | 97,54 tok/s (+4,8 %) | 195,64 tok/s | 1,15 GiB (−2,71 GiB) |
| FITQ2 2,63 bpw + KV 4-bit (ventana 512) | 68,24 tok/s (+10,2 %, 2,82/step) | 260,99 tok/s (+8,0 %) | 102,11 tok/s (+9,7 %) | no disponible | 1,00 GiB (−2,86 GiB) |

La suite HTTP de 4 prompts (256 tokens por prompt, temperatura 0,0) cubre programación Rust sin bloqueos, razonamiento sobre memoria GPU, salida JSON para plan de despliegue y refactorización de Python asíncrono. A ventana 2048 y 48 ranuras, la memoria de borrador calculada (no medida) es de 1,57 GiB (3,12 bpw) o 1,42 GiB (2,63 bpw). No hay benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM del borrador: 991 MiB (3,12 bpw) o 836 MiB (2,63 bpw); con KV cuantizado TQ4 y ventana 512, la huella total para 48 ranuras es 1,15 GiB o 1,00 GiB respectivamente. Con ventana 2048, 1,57 GiB o 1,42 GiB (cálculo del autor).
- GPU de referencia: AMD Radeon AI PRO R9700 de 32 GB, donde se midieron todos los benchmarks.
- Combinación en 12 GB: borrador 2,63 bpw (836 MiB) más objetivo `Muse-Glimmer-1.5-30B-FITQ2-2.74bpw.gguf` (8,90 GiB) suma ~9,72 GiB, por lo que cabe en una GPU de 12 GB de consumo (RTX 4070, 3060 de 12 GB o similares).
- Opciones de despliegue: motor Annul (`annul_muse_serve`, commit `c3d4946` o posterior); los builds estándar de llama.cpp no cargan estos overlays FTQ2. No se declara soporte de vLLM, Ollama ni TGI.
- Dependencias del runtime: la cuantización se construyó con `kith-incubator`; Annul lee del directorio del asistente solo 4,58 MiB de normas 1D y parámetros de convolución base, omitiendo su bloque MXFP4 de 1,52 GiB.
- Latencia y throughput: hasta 74,12 tok/s en un flujo y 272,16 tok/s con 4 usuarios según las mediciones indicadas; la latencia individual por petición no está disponible.

## Comparativa con modelos similares

| Aspecto | FITQ2 3,12 bpw (este repo) | FITQ2 2,63 bpw (este repo) | MXFP4 oficial DFlash-2 |
|---|---|---|---|
| Tamano del borrador | 991 MiB | 836 MiB | No disponible (con KV FP16 suma 3,86 GiB a 48 ranuras) |
| Bits por peso | 3,5 (atención/fusión/conv) y 3 (K/V, MLP) | 3 (atención/fusión/conv) y 2,5 (MLP) | MXFP4 (4 bits) |
| Renderimiento un flujo | 74,12 tok/s | 68,24 tok/s | 61,95 tok/s |
| Rendimiento 4 usuarios | 272,16 tok/s | 260,99 tok/s | 241,61 tok/s |
| Aceptación | 3,03 tok/step | 2,82 tok/step | 2,69 tok/step |
| Huella 48 ranuras (ventana 512) | 1,15 GiB | 1,00 GiB | 3,86 GiB (con KV FP16, ventana 2048) |
| Licencia | Apache 2.0 | Apache 2.0 | No disponible en la información |
| Motor requerido | Annul | Annul | No especificado (compatible con DFlash-2) |

Alternativas de la misma categoría (otros borradores especulativos para Muse-Glimmer-1.5-30B): no disponible en la información proporcionada. El propio autor referencia `meta-models/Muse-Glimmer-1.5-30B-assistant` como fuente de pesos y `nbKPS/Muse-Glimmer-1.5-30B-FITQ2-GGUF` como objetivo compatible, pero no compara con otros borradores de terceros.

## Limitaciones y advertencias

- No es un modelo independiente: sin el modelo objetivo Muse-Glimmer-1.5-30B y el motor Annul (`annul_muse_serve` commit `c3d4946` o posterior) los ficheros no son funcionales.
- Incompatibilidad declarada con llama.cpp estándar; cualquier despliegue que use llama.cpp, Ollama, vLLM o TGI por defecto no puede cargar estos overlays FTQ2 sin adaptación.
- Solo inglés declarado en los metadatos; cualquier capacidad multilingüe dependerá del modelo objetivo, no del borrador.
- La verificación sin pérdida se garantiza respecto al objetivo sin modificar a temperatura 0 y con Gumbel-Max acoplado a temperatura mayor que 0; no se declaran garantías fuera de esas condiciones.
- Las cifras de memoria para ventana de 2048 son cálculos del autor a partir de tamaños de buffer de Annul, no mediciones.
- El autor recomienda ventana de 2048 tokens porque 512 degradó el rendimiento en su modelo Loomed con loop sidecar (~32.000 tokens); usar 512 en contextos largos es un riesgo de rendimiento.
- Uso comercial: Apache 2.0 permite uso comercial, pero el repositorio incluye `USAGE_POLICY.md` con la política de uso de Meta Muse Glimmer, que puede imponer condiciones adicionales al uso derivado del modelo base; conviene revisarla antes de producción.
- Riesgo de sesgos y alucinaciones: heredado del modelo objetivo Muse-Glimmer-1.5-30B; no hay información específica sobre sesgos en la documentación disponible.
- La cuantización FITQ2 reduce la fidelidad de los pesos originales; aunque el autor la describe como matemáticamente sin pérdida en la decodificación verificada, no se aportan evaluaciones de calidad (MMLU, HumanEval, GSM8K) que lo confirmen.
- Repositorio con 298 descargas y 0 likes en el momento de la consulta: poca validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/nbKPS/Muse-Glimmer-1.5-30B-Speculative-GGUF
- Modelo objetivo: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Asistente base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Objetivo FITQ2 compatible: https://huggingface.co/nbKPS/Muse-Glimmer-1.5-30B-FITQ2-GGUF
- Modelo Loomed con loop sidecar (referencia de ventana): https://huggingface.co/nbKPS/Muse-Glimmer-1.5-30B-Loomed-FITQ2-GGUF
- Motor Annul: https://github.com/Kith-Precision-Services/annul
- Toolkit de cuantización kith-incubator: https://github.com/Kith-Precision-Services/kith-incubator
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
