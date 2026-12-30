# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata es un paquete de pesos en formato nativo de Strata (`.strata`, versión `v3`) construido sobre la familia Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35 mil millones de parámetros totales con aproximadamente 3 mil millones activos por token. Lo publica el usuario CreeJee en Hugging Face como un merge de cinco modelos base: `ukisai/Swift-Qwen4-35B-A3B`, `strata-engine/Qwen4-35B-A3B-Strata`, dos LoRA de corrección (`Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA`) y `RadixArk/Qwen4-35B-A3B-Dflash2`.

El paquete resuelve dos problemas prácticos: corregir fugas de idioma a largo plazo y mejorar el multilingüismo mediante las LoRA cosidas, y reducir el coste de memoria de un MoE de 35B repartiendo los embeddings por capa (PLE) en un fichero GGUF que se carga en RAM del sistema en lugar de VRAM. La distribución incluye además un borrador MTP y DFlash2 para decodificación especulativa, un tower de visión de 27 capas y un adaptador opcional de bucle de razonamiento.

Es relevante porque demuestra un patrón de despliegue híbrido: cuantización QAT en formato propietario S8_K/BF16 con transformada FWHT-128, inferencia multimodal (pipeline `image-text-to-text`) y compatibilidad con NVIDIA CUDA 12/13, AMD HIP, Intel Arc SYCL y Apple Silicon Metal, con tres niveles de precisión (Compact-v3, Balanced-v3 y Ultra de 6,21 bits) que abarcan desde 8 GB de VRAM hasta 64 GB de RAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con embeddings por capa (PLE), MTP, tower de vision y bucle de razonamiento opcional |
| Parametros totales | 20.480.395.008 (metadatos del Hub; 35B nominales en el nombre) |
| Parametros activos | 3B aproximados (según nomenclatura A3B; no detallado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Strata v3: Compact-v3, Balanced-v3 y Ultra (6,21 bits); pesos S8_K y BF16; PLE en Q4 y Q8_0; borradores DF2P en Q4_0 y selector-Q4 |
| Idiomas soportados | no disponible (etiquetas indican coreano y mejora multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` v3 nativo, GGUF (PLE y mmproj), safetensors (adaptador de bucle), `.pack` (DFlash2), tokenizer |

## Arquitectura y entrenamiento

La model card describe una mezcla de expertos derivada de la familia Qwen4-35B-A3B, con un tower de visión de 27 capas (`qwen3vl_merger`, que se convierte en un `mmproj` GGUF de 334 tensores), un cabezal de predicción multi-token (MTP canónico `1207` de diciembre) y dos borradores de decodificación especulativa DFlash2 (DF2P base y selector-Q4 con taps de bloques en las capas 19, 23, 27, 31 y 35). El adaptador `Loop` es un módulo opcional de razonamiento en tiempo de test que se carga con `--loop-adapter` y está pensado para las builds oficiales de Strata, no para `--model-path`.

El proceso de construcción es un merge en dos fases: se parte de BF16 puro de `ukisai/Swift-Qwen4-35B-A3B`, se aplican la corrección de fuga a largo plazo de Baguvics (`scale=1.0`, 190 pesos del trunk) y la corrección multilingüe v3.2 de LPFchan (`rank=37`, `scale=0.80`, sobre `lm_head`), y se parchea directamente la Sección 1 del paquete (layout de 16 KiB `0x20` con FWHT-128) con redondeo a una pasada a `S8_K` (131 proyecciones y cabezal) y `BF16` (60 proyecciones `ssm_a`/`ssm_b`). Existen dos rutas alternativas de despliegue: importar directamente los GGUF de dos shards (`GSQ-RCO-GGUF` o `Unsloth-UD-GGUF`) si se prefieren los expertos MoE destilados originales en lugar de los expertos QAT de Strata en la Sección 4. No se reportan datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento multimodal de imagen y texto (pipeline `image-text-to-text`).
- Mejora multilingüe explícita mediante la LoRA `Multilingual-Fix v3.2` cosida sobre `lm_head`, con atención especial al coreano.
- Corrección de fuga a largo plazo (`langleak-fix`), orientada a mantener el idioma a lo largo de contextos extensos.
- Decodificación especulativa opcional mediante el borrador MTP (`Qwen4-35B-A3B-MTP.strata`) y los paquetes DFlash2 (`q4_0` y `selq4`), soportados en CUDA, HIP y Metal (el `q4_0` también en Intel SYCL).
- Razonamiento con bucle de test-time opcional mediante el adaptador `Loop.safetensors`.
- Empaquetado QAT con tamaños reducidos (Compact-v3 de 14,21 GiB) y hasta precisión de 6,21 bits en la variante Ultra.
- Compatibilidad multiplataforma del motor Strata: NVIDIA CUDA 12/13, AMD HIP (RDNA2/3/3.5/4, Strix Halo, Radeon 890M), Intel Arc SYCL y Apple Silicon Metal mediante el layout Metal de `pack_fix`.
- No se documentan en la model card capacidades de tool calling, function calling ni razonamiento agéntico multi-paso; no disponibles.

## Casos de uso

- **Inferencia en equipos con poca VRAM (8–12 GB)**: usar el paquete Compact-v3 (14,21 GiB) cargando los embeddings PLE en un GGUF Q4 (10,73 GiB) en RAM en lugar de VRAM, lo que permite ejecutar un modelo MoE de esta escala en tarjetas de gama media con 16 GB o más de RAM del sistema.
- **Estaciones de trabajo con 16–24 GB de VRAM**: el paquete Balanced-v3 (23,16 GiB) permite inferencia multimodal completa sin recurrir al PLE en RAM, con latencia predecible y una degradación de calidad menor que en Compact.
- **Servidores con 24–32 GB de VRAM**: Ultra (26,15 GiB, 6,21 bits) es la opción para evaluaciones o producciones donde prima la fidelidad numérica, especialmente con el PLE Q8_0 (20,27 GiB en RAM) en máquinas de 48–64 GB.
- **Descarga acelerada con decodificación especulativa**: en CUDA/HIP/Metal, activar `--drafting dflash2` con el paquete `selq4` (212,3 MiB) o el `q4_0` (386,6 MiB) para reducir la latencia de decodificación en tareas de generación larga.
- **Aplicaciones multilingües con mezcla de idiomas y contextos extensos**: la combinación `langleak-fix` + `Multilingual-Fix v3.2` sobre `lm_head` está indicada para chats y traducciones donde el modelo tendría tendencia a deriva de idioma en turnos largos, sin garantizar el número exacto de tokens dado que la longitud de contexto no está publicada.
- **Procesamiento de documentos con imagen**: cargar `Qwen4-35B-A3B-Vision.strata` (851,8 MiB) y su `mmproj` de 334 tensores para tareas de descripción, extracción o transcripción asistida sobre capturas y escaneos, siempre que la ventana de contexto concreta se determine experimentalmente.
- **Pruebas de razonamiento ampliado en investigación**: cargar `Loop.safetensors` (140,5 MiB) en builds oficiales de Strata para experimentar con bucles de razonamiento en tiempo de test y medir su impacto en precisión frente a coste computacional.
- **Integración en entornos Apple Silicon o AMD/Intel**: el mismo paquete `.strata` se ejecuta nativamente en el motor principal de Strata a partir de `v0.2.35+` (engine `0.1.85`), lo que evita dependencias de CUDA y facilita despliegues en portátiles Mac y GPUs integradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM mínima**: 8–12 GB para Compact-v3 (14,21 GiB de pesos) con PLE Q4 en RAM; 16–24 GB para Balanced-v3 (23,16 GiB); 24–32 GB para Ultra (26,15 GiB).
- **RAM del sistema**: 16 GB o más para Compact-v3 con PLE Q4; 32 GB o más con PLE Q8_0 (20,27 GiB); 48–64 GB para Ultra con PLE Q8_0.
- **GPU recomendadas**: tarjetas con 24 GB o más (A100, H100) para Ultra y Balanced; RTX 4090 de 24 GB cabe Balanced-v3 con margen ajustado y Compact-v3 con holgura; tarjetas de 8–16 GB (RTX 3080/4070 Ti) solo para Compact-v3 con PLE en RAM.
- **Cabe en GPU de consumo**: sí, en Compact-v3 desde 8–12 GB de VRAM y 16 GB de RAM; Balanced-v3 en GPUs de 24 GB como la RTX 4090.
- **Opciones de despliegue**: motor Strata nativo (requiere `v0.2.35+`, con preparación Q4S v6 mediante los scripts `qwen4_strata_to_gguf.py`, `iq_pack.py --compat-bf16`, `qwen4_strata_pack_fix.py --q4s --strata`, `write_main_profile`, `qwen4_mtp_strata_rt.py` y `qwen4_vision_strata_to_gguf.py`); ruta alternativa mediante import directo de GGUF de dos shards (`GSQ-RCO-GGUF` o `Unsloth-UD-GGUF`). No hay datos publicados sobre integración con vLLM, llama.cpp, Ollama o TGI específicamente para este paquete; el motor es Strata.
- **Latencia y throughput**: no disponibles. La card sí indica que el borrador MTP y DFlash2 mejoran la velocidad de decodificación en CUDA, HIP, Metal e Intel SYCL.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata | 20.480.395.008 (35B nominales, 3B activos) | no disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (2.399 descargas) |
| Qwen4-35B-A3B-Strata (`strata-engine`) | 35B A3B (base) | no disponible | No reportado en esta ficha | Apache 2.0 (presunta del base) | Hugging Face |
| Swift-Qwen4-35B-A3B (`ukisai`) | 35B A3B | no disponible | No reportado | Apache 2.0 (presunta del base) | Hugging Face |
| Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF | 35B A3B | no disponible | No reportado | Apache 2.0 (presunta del base) | Hugging Face (variante GGUF) |
| Swift-Qwen4-35B-A3B-Unified-oMLX | 35B A3B | no disponible | No reportado | Apache 2.0 (presunta del base) | Hugging Face (variante Apple Silicon) |

## Limitaciones y advertencias

- **Ausencia de benchmarks**: no hay resultados publicados de MMLU, HumanEval, GSM8K ni otros; cualquier afirmación sobre rendimiento relativo sería especulativa.
- **Número de parámetros inconsistente**: el nombre indica 35B y activos 3B, mientras que los metadatos del Hub declaran 20.480.395.008 parámetros; conviene verificar la configuración real antes de planificar memoria.
- **Longitud de contexto no publicada**: impide dimensionar casos de uso con ventanas largas y validar la eficacia real de `langleak-fix` en contextos extendidos.
- **Formato propietario**: `.strata` v3 y el motor Strata (`0.2.35+`, engine `0.1.85`) limitan la portabilidad; se retiró el ejecutable `strata-q4-lite` y el proceso de preparación Q4S v6 es de un solo uso local, lo que añade fricción operativa.
- **Idiomas no documentados**: la card menciona coreano y correcciones multilingües, pero no enumera los idiomas cubiertos ni su calidad; la evaluación en castellano no está acreditada.
- **Riesgo de alucinación**: al derivar de un merge de bases y LoRA con modificaciones de `lm_head`, no se han publicado medidas de fidelidad ni de tasa de alucinación.
- **Licencia Apache 2.0**: permite uso comercial, pero hereda obligaciones de atribución y no se detallan términos específicos del motor Strata, cuyo licenciamiento se gestiona en el repositorio del motor.
- **Estado de desarrollo activo**: el paquete fue actualizado en diciembre de 2026 y los tags (`ultra`, `compact-v3`, `balanced-v3`, `multilingual-fix`) sugieren iteraciones frecuentes; conviene fijar versiones exactas y comprobar los checksums `SHA256SUMS.txt`.
- **Discusión**: solo 1 "like" frente a 2.399 descargas indica validación comunitaria limitada y escaso reporte de incidencias.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
- Motor Strata (repositorio): https://github.com/Niko1221/Strata
- Modelos base:
  - https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
  - https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
  - https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
  - https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
  - https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Hub unificado y variantes:
  - https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX
  - https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
  - https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
  - https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF
  - https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-GGUF
  - https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
- Papers, blogs y demos: no disponibles en la información proporcionada.
