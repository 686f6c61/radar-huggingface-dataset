# kawa61162240/Muse-Glimmer-1.5-30B-IQ4R-radiance-16gb

## Resumen

Muse-Glimmer-1.5-30B-IQ4R-radiance-16gb es una cuantización del modelo multimodal Muse Glimmer 1.5 30B de meta-models, distribuida por el usuario kawa61162240 en un contenedor propietario Radiance (`.rad`). El paquete incluye el tronco del modelo cuantizado a 4 bits, un `lm_head` de 5 bits, un torre de visión en int8 y el borrador especulativo DFlash2 (Muse-Glimmer-1.5-30B-assistant), todo ello orientado a ejecutarse en GPUs AMD RDNA4 de 16 GB (RX 9060 XT, RX 9070, RX 9070 XT) y de 32 GB (Radeon AI PRO R9700).

El modelo resuelve el problema de servir un modelo de 30B con capacidad de imagen y texto en VRAM muy limitada: el artefacto ocupa 16,17 GiB y, según el autor, permite contextos de hasta 256K-512K con KV cache cuantizada (`i6r`/`i4r`) manteniendo una fidelidad cercana al BF16 de 56 GB (KLD medio de 0,01677 con `i6r` frente a referencia BF16). Es relevante porque demuestra una receta de cuantización calibrada (GPTQ + TCQ con Hessian de 4 sitios en 52 capas) combinada con decodificación especulativa para hardware AMD consumer, un nicho con menos soporte que NVIDIA.

La información disponible no detalla arquitectura interna, número exacto de parámetros ni idiomas soportados más allá de lo que se infiere de la model card. El propio autor advierte que la receta de cuantización y el motor se desarrollaron con agentes de código de IA sin auditoría humana exhaustiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (transformer multimodal imagen-texto; modelo base Muse-Glimmer-1.5-30B con torre de visión y borrador DFlash2) |
| Parametros totales | 30B (según nombre y tamaño del BF16 de referencia: 56 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 256K-512K según preset (ventana deslizante de 2.048 tokens y 13 capas de atención completa según la evaluación KLD) |
| Tipos de cuantizacion | GPTQ + TCQ calibrado (`IQ4R-S-V4`: 4 bits en atención, 3 bits en FFN, FWHT-128, Hessian de 4 sitios); `lm_head` a 5 bits IQR no uniforme; embedding sin cuantizar en BF16 (2,50 GiB); torre de visión int8; borrador DFlash2 a 3 bits TCQ y `draft_head` a 2 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (modelo base incluye además `USAGE_POLICY.md` de Meta) |
| Formato de pesos | Contenedor único Radiance `.rad` (`muse-glimmer-1.5-30b-iq4r-s-v4-lm5-df2.rad`, 16,17 GiB, SHA-256 `f5c00f49829f1271f71568ba0bc4646c81c59d889b41dc9c5054007661048049`) |

## Arquitectura y entrenamiento

El modelo base es un modelo multimodal de 30B parámetros de meta-models (imagen-texto, pipeline `image-text-to-text`), con una torre de visión y una ventana de atención deslizante de 2.048 tokens combinada con 13 capas de atención completa, según se desprende de la descripción de la evaluación KLD. No se dispone de información sobre composición del dataset, número de tokens de entrenamiento ni si hubo RLHF o DPO.

La innovación técnica de esta distribución reside en la cuantización y el motor de inferencia: cuantización GPTQ calibrada con TCQ y transformada FWHT-128, Hessian de 4 sitios sobre 52 capas calibradas con un corpus de 80.000 tokens, `lm_head` cuantizado a 5 bits con codificación de tabla no uniforme (grupo 128, escala BF16) y embedding mantenido en BF16 en RAM fijada del host. Se incorpora el borrador especulativo DFlash2 (Muse-Glimmer-1.5-30B-assistant) para decodificación especulativa, con una opción `draft-share-head: "on"` que reutiliza la cabeza del tronco para ahorrar VRAM en GPUs de 16 GB. La KV cache usa cuantización rotada `i6r` o `i4r`. La plantilla de chat Jinja queda embebida en el contenedor.

## Capacidades

- Generación de texto e inferencia multimodal imagen-texto (pipeline `image-text-to-text`).
- Razonamiento de largo contexto: contextos de hasta 256K-512K según preset, con recuperación multi-needle verificada a 4K, 32K y 120K en el benchmark del autor.
- Generación de código: la evaluación de 18 tareas incluye tareas de C++ validadas con tests unitarios reales de Python y ejecución SQLite3.
- Llamada a herramientas (`tool_calls` en formato OpenAI), con casos de prueba de herramientas anidadas (`tool_nested`).
- Salida estructurada estricta: validación de JSON y aritmética (casos `json_invoice`).
- Traducción japonés-inglés con restricciones técnicas (caso `ja_tech_trans`, 6 restricciones).
- Decodificación especulativa mediante DFlash2 integrado en el contenedor.
- No se dispone de información sobre etiquetas think, modo de razonamiento extendido, audio u otras capacidades especiales.

## Casos de uso

- Atención al cliente automatizada en GPUs económicas: el modelo mantiene contexto efectivo hasta 256K con KV `i6r` ocupando 13,27 GiB de VRAM, lo que permite conversaciones multi-turno largas o recuperación de documentos extensos en una RX 9070 XT.
- Procesamiento de documentos con imágenes en estaciones de trabajo modestas: la torre de visión int8 y la opción de colocarla en RAM (`--vision-tower-placement ram`) permiten extraer información de capturas, facturas y formularios dentro de 16 GB de VRAM.
- Generación de código con verificación en CI/CD: el modelo produce código C++/Python que el autor valida con tests unitarios automáticos; puede integrarse como paso de generación en pipelines con ejecución posterior de pruebas.
- Extracción estructurada de facturas: la tarea `json_invoice` obtuvo salida byte a byte idéntica a BF16 con las cuantizaciones `i6r` e `i4r`; adecuado para pipelines de extracción a JSON donde la reproducibilidad importa.
- Asistentes con uso de herramientas: el soporte de `tool_calls` en formato OpenAI permite orquestar agentes que llaman a APIs externas, con el caso `tool_nested` validado automáticamente.
- Traducción técnica japonés-inglés: la tarea `ja_tech_trans` con 6 restricciones pasó en el benchmark, lo que habilita localización de documentación técnica.
- Búsqueda aumentada con needles largos: la recuperación multi-needle a 120K permite construir aplicaciones de RAG con contextos muy extensos sin infraestructura de clase servidor.

## Benchmarks y rendimiento

El autor publica dos conjuntos de evaluación verificados en Ubuntu 24.04 / ROCm 10.0 sobre Radeon AI PRO R9700 (`gfx1201`) con límites de memoria forzados a 16 GB.

Fidelidad distribucional en contexto 8K (kld-top=256, 14.993 posiciones evaluadas frente a BF16 sin cuantizar):

| Configuración | VRAM Radiance | KLD medio ↓ | P99 KLD ↓ | Top-1 Match ↑ | PPL (Ref 4,9252) |
|---|---:|---:|---:|---:|---:|
| BF16 sin cuantizar (`bf16` KV) | 30,60 GiB + RAM | 0,00000 | 0,000 | 100,00% | 4,9252 (1,0000) |
| Este `.rad` + `bf16` KV (solo pesos) | — | 0,01537 | 0,167 | 95,20% | 4,9410 (1,0032) |
| Este `.rad` + `i6r` KV (`muse-i6r-256k`) | 13,27 GiB | 0,01677 | 0,159 | 95,05% | 4,9291 (1,0008) |
| Este `.rad` + `i4r` KV (`muse-i4r-256k`) | 12,83 GiB | 0,03447 | 0,322 | 92,99% | 5,0192 (1,0191) |

Benchmark práctico automatizado de 18 tareas en 6 categorías (`temperature=0`, límite duro de 16 GB):

| Configuración | VRAM Radiance | Puntuación | Tiempo 15 tareas no largas (`tok/s`) | Notas |
|---|---:|---:|---:|---|
| `muse-i6r-256k` (`i6r`, cap 14,5G) | 13,23 GiB | 18/18 (100%) | 72,2 s (170,2 t/s) | 100% a la primera; idéntico byte a byte a BF16 en `json_invoice` y `long_4k` |
| `muse-i4r-256k` (`i4r`, cap 14,0G) | 12,81 GiB | 18/18 (100%) | 73,6 s (167,0 t/s) | 100% a la primera; idéntico byte a byte a BF16 en `json_invoice` y `long_4k` |
| BF16 sin cuantizar (4 tareas de control) | 30,60 GiB + RAM | 4/4 (100%) | ~1,05 t/s (con offload) | Oráculo de referencia (`json_invoice`, `tool_nested`, `ja_tech_trans`, `long_4k`) |

Los datos proceden de evaluaciones del autor en hardware RDNA4; no hay comparativas independientes publicadas en la información disponible.

## Requisitos de hardware

- VRAM: el contenedor ocupa 16,17 GiB en disco; en ejecución, 13,27 GiB (`i6r`) o 12,83 GiB (`i4r`) en VRAM más 2,50 GiB de embedding en RAM fijada del host. Con la GUI sumada (~0,84 GiB) cabe en GPUs de 16 GB.
- GPUs objetivo declaradas: AMD RX 9060 XT, RX 9070, RX 9070 XT (16 GB, RDNA4) y Radeon AI PRO R9700 (32 GB). No se mencionan GPUs NVIDIA.
- Cabe en GPU consumer AMD de 16 GB con los presets indicados (`draft-share-head: "on"` y torre de visión en RAM).
- Entorno verificado: Ubuntu 24.04 LTS y ROCm 10.0, mediante el motor `radiance-16gb`, un fork de `StillDeadcode/radiance v2.12.1` orientado a RDNA4 y 16 GB.
- Opciones de despliegue: exclusivamente el motor Radiance (no se mencionan vLLM, llama.cpp, Ollama ni TGI; el formato `.rad` no es GGUF ni safetensors estándar).
- Rendimiento observado: ~170 t/s en las 15 tareas no largas con `i6r` y ~167 t/s con `i4r`; el BF16 sin cuantizar cae a ~1,05 t/s con offload.
- Presets citados: `muse-i6r-256k`, `muse-i4r-256k`; el modo 32 GB admite `draft-share-head: "off"` y KV `i6r` a 512K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / motor | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (BF16 base) | 30B | Igual que la versión cuantizada | Peso original, ~56 GB | Apache 2.0 + `USAGE_POLICY.md` | Referencia de calidad; requiere 30,60 GiB de VRAM más RAM |
| Este `.rad` (`IQ4R-S-V4`, `i6r`/`i4r`) | 30B cuantizado | 256K-512K según preset | `.rad` / Radiance | Apache 2.0 | 12,83-13,27 GiB de VRAM; KLD 0,01677-0,03447 frente a BF16 |
| Muse-Glimmer-1.5-30B-assistant | No disponible | No disponible | Peso original | Apache 2.0 + `USAGE_POLICY.md` | Borrador DFlash2 incluido en el contenedor a 3 bits TCQ |

No se dispone de datos de otros modelos de 30B multimodales cuantizados en la información proporcionada, por lo que la comparativa se limita al modelo base y su variante asistente.

## Limitaciones y advertencias

- Calidad degradada frente a BF16: con `i6r` el KLD medio es 0,01677 y el Top-1 Match baja al 95,05%; con `i4r` el Top-1 Match cae al 92,99% y la PPL empeora un 1,91%. Aceptable para muchas tareas, pero no neutro.
- Receta desarrollada con agentes de código de IA sin auditoría humana exhaustiva, según admite el autor; conviene tratar el código y los artefactos como no revisados formalmente.
- Evaluación realizada únicamente en Ubuntu 24.04 / ROCm 10.0 sobre Radeon AI PRO R9700 con límites de memoria simulados; no hay verificación en GPUs de 16 GB reales ni en otros sistemas operativos.
- El corpus de evaluación KLD de 8K es interno y no se redistribuye, por lo que la reproducción exacta de esos números no es posible.
- El contenedor `.rad` solo es compatible con el motor Radiance; no se puede cargar en vLLM, llama.cpp, Ollama o TGI sin conversión, y el fork `radiance-16gb` es de terceros.
- Los enlaces al repositorio de Codeberg del proyecto Radiance no tienen HTTPS en la model card (se muestran como enlaces `codeberg.org`); verificar la autenticidad antes de descargar el motor.
- Licencia Apache 2.0 en el artefacto, pero el modelo base de Meta añade un `USAGE_POLICY.md` cuyas restricciones conviene revisar antes de uso comercial.
- No hay datos sobre idiomas soportados, sesgos ni tasas de alucinación.
- Los modelos cuantizados a 3-4 bits pueden fallar en tareas de precisión numérica fina; las pruebas del autor se limitaron a 18 tareas.

## Enlaces

- Repositorio del modelo: https://huggingface.co/kawa61162240/Muse-Glimmer-1.5-30B-IQ4R-radiance-16gb
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Borrador DFlash2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Motor Radiance para 16 GB RDNA4: https://github.com/burukokinoko/Radiance-rdna4-16gb
- Proyecto Radiance (v2.12.1): https://codeberg.org/StillDeadcode/radiance
