# hletrd/Qwen3.8-27B-Tensix-BFP4

## Resumen
Qwen3.8-27B-Tensix-BFP4 es una cuantización comunitaria del modelo Qwen3.8-27B publicada por el usuario hletrd (vinculada al proyecto Xylolabs) para su ejecución en NPUs Tenstorrent de las familias Wormhole y Blackhole. El modelo base es un transformer denso de 27.000 millones de parámetros con comprensión nativa de imagen, vídeo y texto, desarrollado por Alibaba Qwen.

El modelo en sí no modifica la arquitectura: empaqueta los pesos del modelo base en aritmética de bloques de coma flotante (block floating point) bfloat4_b y bfloat8_b, un formato nativo del silicio Tensix de Tenstorrent. El objetivo es reducir el peso de 47,9 GB del repositorio a una huella de 19,4 GB (BFP4) o 32,8 GB (BFP8), de modo que el modelo quepa en una o varias tarjetas Blackhole de 32 GB y pueda servirse con la pila TT-Metal/TT-NN y el runner `tensix-runner`.

Es relevante para desarrolladores que quieran integrar modelos capaces (código, visión, agentes) en hardware non-GPU, y para quien busque una alternativa al stack NVIDIA. La cuantización acumula una degradación medible: KL medio de 0,02894 en BFP4 y 0,00074 en BFP8 frente al modelo en BF16.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (visión-lenguaje nativo; la model card cita la base arquitectónica de Qwen3.5, con componentes DeltaNet) |
| Parametros totales | 27B (según nombre del modelo; recuento sin verificar; no se debe inferir el peso de los ficheros a partir de él) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 32.768 tokens documentados en la configuración de caché de la cuantización; el modelo base anuncia contexto de hasta 1M en la versión alojada en Qwen Cloud (1M en la API, no confirmado para la cuantización Tensix) |
| Tipos de cuantizacion | bfloat4_b (atención, DeltaNet y MLP), bfloat8_b (LM head; en el paquete BFP8 también atención/DeltaNet/MLP), resto en bf16. Formato block floating point nativo Tensix |
| Idiomas soportados | No disponibles en la ficha; el modelo base Qwen3.8 tiende a ser multilingüe, pero no está confirmado en esta ficha |
| Licencia | Apache 2.0 (coincide con el modelo base) |
| Formato de pesos | safetensors empaquetados en tensores `bfloat4_b`/`bfloat8_b` (carpetas `bfp4-packed/`, `bfp8-packed/`); opción de desempaquetado a BF16 con `tensix-bfp-gptq` |

## Arquitectura y entrenamiento
El modelo es una cuantización post-entrenamiento (PTQ) de Qwen3.8-27B, un transformer denso y multimodal que entiende imágenes, vídeo y texto de forma nativa. La cuantización convierte las matrices de atención, los módulos DeltaNet (una capa de atención lineal/recurrente derivada de la arquitectura Qwen3.5) y las MLP a bloques de coma flotante de 4 u 8 bits de la familia bfloat, mientras la cabeza de salida del LM queda en bfloat8_b y el resto en bf16. El proyecto `tensix-bfp-gptq` (Xylolabs) se encarga del empaquetado, del desempaquetado a BF16 y de calcular la métrica KL de fidelidad.

No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni proceso de RLHF/DPO del modelo base en el material proporcionado. Sí se documenta el post-entrenamiento del modelo base: ajuste para tareas agénticas de horizonte largo, planificación autónoma y uso de herramientas, con control flexible del modo de razonamiento (encendido por defecto, desactivable por petición, con nivel de esfuerzo y retención de contexto de razonamiento en mensajes históricos). La cuantización reporta fidelidad verificada en el chip: coincidencia greedy 32/32 con `transformers` en 1 y 2 chips y PCC por capa ≥ 0,999978.

## Capacidades
- Generación de texto y razonamiento multietapa con modo de thinking controlable por petición (`reasoning_effort`, `preserve_thinking`).
- Capacidad multimodal nativa: comprensión de imágenes y vídeo (diagramas STEM, documentos, contenido visual) con pipeline `image-text-to-text`; en Blackhole requiere `tensix-runner` v0.4.0 o posterior.
- Programación y generación de código (mejoras destacadas en la generación Qwen3.8 frente a Qwen3.5/3.6 según el modelo base).
- Tareas agénticas y de uso de herramientas: planificación autónoma, manejo de retroalimentación del entorno y finalización de tareas de horizonte largo.
- Compatibilidad downstream ampliada con arneses y herramientas de desarrollo populares del ecosistema Qwen.
- Ejecución en NPUs Tenstorrent: empaquetado para Tensix, con runner propio (`tensix-runner`) y kernels optimizados (`tensix-kernels`).

## Casos de uso
- Servicio de chat multimodal en NPUs Tenstorrent: desplegar el paquete BFP4 en una tarjeta Blackhole de 32 GB para atender consultas con imágenes y texto; cabe con 21,6 GB ocupados y deja margen para el contexto.
- Inferencia de código en entornos on-premise sin GPU: integrar el modelo en flujos de revisión asistida o generación de parches con `tensix-runner`, aprovechando las mejoras de la generación 3.8 en programación.
- Asistentes agénticos multi-paso: usar el modo de razonamiento con `reasoning_effort` y `preserve_thinking` para cadenas largas de uso de herramientas en tareas de investigación o automatización de operaciones.
- Procesamiento de documentos y diagramas STEM: consumir PDFs convertidos a imagen y preguntas técnicas, aprovechando la comprensión visual nativa y el contexto de 32K tokens documentado en la cuantización.
- Análisis de vídeo para monitorización industrial: pasar fotogramas clave junto con preguntas de texto; relevante porque el modelo base acepta vídeo y la versión BFP4 reduce el consumo a 3,55 J/token en un chip.
- Evaluación comparativa de eficiencia energética: usar la tabla de rendimiento (pp512, tg128, d4096 y J/token) para analizar coste por token en despliegues CPU/GPU alternativos; útil en estudios de sostenibilidad.
- Prototipado en TT-QuietBox 2: partir del paquete BFP8 (KL 0,00074, casi sin pérdida) en dos o cuatro chips y bajar a BFP4 solo cuando el despliegue lo requiera.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí publica métricas de rendimiento en hardware Tenstorrent Blackhole (p300c, límite 180 W, batch 1, decodificación trazada sin MTP):

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 1.007,73 | 21,26 | 18,08 | 21,93 | 77,8 | 3,550 |
| bfp4-packed | 2 | 1.600,89 | 31,92 | 31,42 | 33,60 | 142,9 | 4,251 |
| bfp4-packed | 4 | 2.231,02 | 51,56 | 48,89 | 48,45 | 231,6 | 4,781 |
| bfp8-packed | 4 | 2.054,60 | 38,72 | 38,07 | 38,53 | 252,9 | 6,564 |

Fidelidad de la cuantización (KL medio frente al modelo base en BF16):

| Carpeta | Tamaño empaquetado (GB) | KL media |
|---|---:|---:|
| Xylolabs BFP4 | 19,414 | 0,02894 |
| Xylolabs BFP8 | 32,770 | 0,00074 |

## Requisitos de hardware
- La cuantización está pensada para NPUs Tenstorrent; no hay un perfil de VRAM de GPU documentado.
- Una tarjeta Blackhole tiene 32 GB. El paquete BFP4 ocupa 19,4 GB y, con la caché de un contexto de 32K (2,1 GB), totaliza 21,6 GB: cabe en un solo chip.
- El paquete BFP8 totaliza 34,9 GB con la caché de 32K, por lo que exige al menos dos chips Blackhole; la medición oficial se ha realizado en cuatro chips.
- Familia Wormhole: la model card indica soporte de Wormhole y Blackhole para los pesos, sin datos de rendimiento en Wormhole.
- No hay indicios de compatibilidad con GPU de consumo (RTX 4090, etc.) para estos pesos empaquetados; existe la opción de desempaquetar a BF16 con `tensix-bfp-gptq` y servir con el stack estándar, pero los requisitos de VRAM de esa conversión no están documentados.
- Opciones de despliegue: `tensix-runner` (v0.4.0 o posterior) con `tensix-kernels` y TT-NN 0.83.0; el modelo base (sin cuantizar) es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed.
- Latencia y throughput: según la tabla anterior; en 1 chip, 21,26 tok/s en tg128 y 1.007,73 tok/s en pp512; en 4 chips, 51,56 tok/s en tg128.
- La primera ejecución compila los kernels y tarda más.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento de calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Qwen3.8-27B-Tensix-BFP4 | 27B (denso) | 32K documentados en la cuantización; base anuncia hasta 1M en API | KL 0,02894 frente a BF16; 21,26 tok/s (1 chip) | Apache 2.0 | Hugging Face; requiere NPUs Tenstorrent |
| Qwen/Qwen3.8-27B (base) | 27B (denso, multimodal) | Hasta 1M en la versión alojada en Qwen Cloud | No disponible | Apache 2.0 | Hugging Face, vLLM, SGLang, TokenSpeed, Qwen Cloud |
| Paquete BFP8 de la misma familia | 27B (denso) | 32K (34,9 GB con caché) | KL 0,00074; 38,72 tok/s (4 chips) | Apache 2.0 | Carpeta `bfp8-packed/` del mismo repo |

No hay disponibles datos de benchmarks de calidad que permitan situar el rendimiento del modelo frente a otros modelos de 27B.

## Limitaciones y advertencias
- La cuantización BFP4 introduce una degradación no trivial (KL 0,02894); para tareas sensibles a la precisión, BFP8 (KL 0,00074) es la opción conservadora, a costa de requerir dos o cuatro chips.
- Los pesos empaquetados solo son utilizables de forma directa en hardware Tensix; para GPU se requiere desempaquetado a BF16, cuyos requisitos de VRAM no están documentados.
- Riesgo de alucinación: no hay evaluación pública en esta ficha; se debe asumir el de los modelos de lenguaje y validar en producción.
- Sesgos: no se documentan sesgos conocidos; deben evaluarse por el uso.
- Los idiomas soportados no se especifican en la ficha; si se necesita multilingüismo como requisito, conviene verificar en el modelo base.
- La ventana de contexto documentada (32K) es inferior al 1M que anuncia Qwen Cloud para la versión gestionada; no hay confirmación de ese límite para la cuantización.
- Contexto MTP (multi-token prediction) desactivado en las mediciones: 21,26 tok/s en 1 chip es el rendimiento bruto, no el máximo. En la documentación se indica que el modelo solo está verificado a 1 y 2 chips con coincidencia 32/32.
- Licencia Apache 2.0 permite uso comercial, pero la ficha es un proyecto comunitario independiente de Tenstorrent; las modificaciones se documentan en `NOTICE`.
- Primer arranque lento por compilación de kernels; requiere `tensix-runner` v0.4.0 o posterior para entrada de imagen.
- El paquete BFP4 con caché de 32K ocupa 21,6 GB de 32 GB: no cabe un contexto mucho mayor en un solo chip.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3.8-27B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- README del modelo base (versión citada): https://huggingface.co/Qwen/Qwen3.8-27B/blob/37561816e66b5b9153b1b64c10968c18c1e6f4a0/README.md
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.8-27b-tenstorrent-tensix/
- Runner de inferencia: https://github.com/XylolabsInc/tensix-runner
- Herramienta de empaquetado/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Kernels Tensix (rama v0.4.0): https://github.com/XylolabsInc/tensix-kernels
- Detalles de benchmarks (BENCHMARKS.md dentro del repo del modelo)
- Versión gestionada en Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
