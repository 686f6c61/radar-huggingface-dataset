# infosave/Hy4.1-flash-cmf

## Resumen
Hy4.1-flash-cmf es una distribucion cuantizada del modelo multimodal tencent/Hy4.1-flash, publicada por el usuario infosave el 24 de diciembre de 2026. El modelo base tiene 220 000 millones de parametros totales con 12 000 millones activos por token (arquitectura MoE con 16 de 512 expertos por capa), atencion de ventana deslizante y dispersa, tablas Engram de pares y ternas de palabras, capacidad de imagen y un drafter propio para decodificacion especulativa. Esta version empaqueta los pesos en ficheros CMF para cortiq, un motor de inferencia escrito en Rust sin dependencias de Python.

La relevancia de esta publicacion es practice: permite ejecutar un modelo de escala frontera (220 B) en una unica GPU professional de 96 GB (RTX PRO 6000 Blackwell) con velocidades de 118-125 tok/s en generacion de codigo y 72 tok/s en prosa, gracias a la combinacion de cuantizacion de expertos en 4 o 2 bits, offloading selectivo de expertos a RAM del sistema y decodificacion especulativa con el drafter incluido. Tambien es operable en tarjetas de 24 GB o incluso 16 GB con degradacion controlada del throughput.

Se distribuye en dos variantes: `q4tp` (151,4 GB, expertos en 4 bits, resto en 8 bits) y `q2tp` (123,3 GB, expertos en 2 bits, matriz de salida de expertos en 4 bits, resto en 4 bits). Las tablas Engram (63 GB) permanecen en 8 bits en ambos ficheros.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MoE (16 de 512 expertos por capa) con atencion de ventana deslizante y dispersa, tablas Engram y drafter integrado |
| Parametros totales | 220 B (modelo base); dos ficheros CMF: q4tp 151,4 GB y q2tp 123,3 GB |
| Parametros activos | 12 B |
| Longitud de contexto | 32 768 tokens por defecto; maximo 1 048 576 (`CMF_MAX_SEQ`) |
| Tipos de cuantizacion | `q4tp` (expertos 4 bits, resto 8 bits) y `q2tp` (expertos 2 bits, matriz de salida de expertos 4 bits, resto 4 bits); tablas Engram en 8 bits |
| Idiomas soportados | en, zh, ru |
| Licencia | tencent-hy-license (licencia "other", con documento LICENSE en el repo) |
| Formato de pesos | CMF (infosave/cmf) para el motor cortiq; en repo Hugging Face como ficheros `.cmf` |
| Motor de inferencia | cortiq 0.9.72 o superior (Rust, sin Python) |
| Backends soportados | CUDA (NVIDIA, con `libnvrtc` y `libcublas` 12.x/13.x) y Vulkan (NVIDIA, AMD, Intel; sin drafter) |
| Capacidad multimodal | image-text-to-text (pipeline_tag); las imagenes van incluidas en ambos ficheros |
| Tamano del repo | 274,7 GB |

## Arquitectura y entrenamiento
El modelo base sigue un diseno MoE de 220 B totales y 12 B activos, con 16 expertos activos de 512 por capa. Incorpora atencion de ventana deslizante combinada con atencion dispersa para manejar contexto largo de hasta 1 048 576 tokens sin coste cuadratico en el tramo extendido. Ademas utiliza tablas Engram (63 GB) de pares y ternas de palabras que asisten al modelado de secuencias, y dispone de un drafter propio que permite decodificacion especulativa (draft-and-verify) que en cortiq acelera la generacion hasta 125 tok/s en algunos tipos de texto.

No se dispone de informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del corpus, ni si hubo fases de RLHF, DPO u otros ajustes de preferencia. Tampoco se detallan innovaciones de entrenamiento distintas de las capacidades arquitectonicas ya mencionadas. La distribucion CMF preserva el empaquetado de pesos del modelo base con cuantizacion selectiva por tipo de tensor, manteniendo los expertos en bits bajos y el resto de matrices en bits mas altos.

## Capacidades
- Generacion de texto en ingles, chino y ruso (prosa, calculo, codigo, resumenes).
- Generacion de codigo: resuelve 150/164 problemas de HumanEval con q4tp y 153/164 con q2tp.
- Razonamiento matematico y calculo: 145 tok/s en generation de calculos con q4tp en 96 GB.
- Capacidades multimodales image-text-to-text (pipeline_tag del modelo y de la distribucion).
- Modo de razonamiento controlable: la API del motor soporta `--no-think` y las etiquetas think mencionadas en la model card del modelo base.
- Decodificacion especulativa con drafter integrado (activable/desactivable con `CMF_HY4_DFLY` y `CMF_HY4_DRAFTS`).
- Soporte de contexto largo hasta 1 048 576 tokens con `CMF_MAX_SEQ`.
- Multi-turno y conversaciones: el motor soporta turnos secuenciales (`CMF_HY4_SHARED=0`) y pasos comunes.
- Ejecucion parcial en GPU con offloading de expertos a memoria del sistema.
- No se documenta en la informacion disponible soporte de tool calling/function calling, agentes o razonamiento multi-paso explicito.

## Casos de uso
- Generacion de codigo en pipelines de CI: con 118-125 tok/s en codigo nuevo y 214 tok/s al reimprimir codigo con cambios, el modelo puede ejecutar tareas de autocompletado, refactorizacion y generacion de tests dentro de pipelines que requieran throughputs sostenidos con una sola GPU de 96 GB.
- Asistente conversacional de dominio tecnico en ingles, chino o ruso: el modelo mantiene conversaciones multi-turno con contexto de 32 768 tokens por defecto y hasta 1 048 576 tokens con `CMF_MAX_SEQ`, adecuado para chat de soporte o documentacion extensa.
- Analisis documental multimodal: al ser image-text-to-text, puede procesar capturas, diagramas o imagenes junto con texto, util para extraccion y resumen de informes tecnicos.
- Resumenes de documentos largos: con 25 196 tokens de prompt procesados en 17,0 s y generacion de 112 tok/s en resumenes, encaja en tareas de destilacion de informes extensos.
- Despliegue en estaciones de trabajo con 24 GB o 16 GB: con offloading de expertos a RAM, mantener 24-40 tok/s (q2tp) en 24 GB o 17,5-27,1 tok/s (q4tp/q2tp) en 16 GB permite uso interactivo de escritorio sin GPU de datacenter.
- Inferencia local en Rust sin Python: cortiq expone CLI y libreria Rust, adecuado para integrar el modelo en herramientas de escritorio o servicios embebidos con backend Vulkan en GPU AMD, Intel o NVIDIA.
- Evaluacion comparativa de cuantizacion: los dos ficheros (q4tp y q2tp) permiten medir diferencias de calidad (p. ej., 150 vs 153 en HumanEval) frente a requisitos de VRAM y throughput para seleccionar configuracion en produccion.

## Benchmarks y rendimiento
| Benchmark | Hy4.1-flash q4tp | Hy4.1-flash q2tp | Notas |
|---|---:|---:|---|
| HumanEval | 150/164 | 153/164 | Resueltos sobre 164 problemas |
| Generacion de codigo nuevo (tok/s, 96 GB, CUDA) | 118 | no disponible | muestreo temp. 0,9 |
| Prosa en ingles (tok/s, 96 GB) | 72,0 | no disponible | muestreo temp. 0,9 |
| Prosa en ruso (tok/s, 96 GB) | 75,8 | no disponible | muestreo temp. 0,9 |
| Prosa en chino (tok/s, 96 GB) | 66,4 | no disponible | muestreo temp. 0,9 |
| Calculo (tok/s, 96 GB) | 145 | no disponible | muestreo temp. 0,9 |
| Codigo reimpreso con cambios (tok/s, 96 GB) | 214 | no disponible | muestreo temp. 0,9 |
| Resumen de texto largo (tok/s, 96 GB) | 112 | no disponible | muestreo temp. 0,9 |
| Lectura de prompt (tok/s, 96 GB) | 1 480 | 1 520 | — |
| Throughput q4tp por tarjeta (96/48/24/16 GB) | 125 / 54,6 / 24,2 / 17,5 tok/s | — | 1084 in, 256 out, greedy, Engram en memoria |
| Throughput q2tp por tarjeta (96/48/24/16/12 GB) | — | 155 / 75,0 / 39,8 / 27,1 / 21,2 tok/s | 1084 in, 256 out, greedy, Engram en memoria |

No se han publicado resultados de MMLU, GSM8K u otros benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM de inferencia (medido en RTX PRO 6000 Blackwell 96 GB, tabla del autor):
  - q4tp: 86,5 GB usados en 96 GB; 43,2 GB en 48 GB; 23,2 GB en 24 GB; 15,2 GB en 16 GB.
  - q2tp: 60,1 GB en 96 GB; 47,2 GB en 48 GB; 23,7 GB en 24 GB; 15,6 GB en 16 GB; 11,6 GB en 12 GB.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) para las cifras publicadas; H100/A100 80 GB no se reportan pero se puede estimar que quede limitado por VRAM para el set completo de expertos (80 GB de expertos en q4tp). Con 24 GB (RTX 4090, RTX PRO de 24 GB, etc.) el modelo funciona con expertos en RAM del sistema.
- Memoria del sistema: 176 GB de RAM en el entorno medido; expertos fuera de la tarjeta 80 GB (q4tp) o 55 GB (q2tp) y 63 GB para tablas Engram si se quiere velocidad completa. Con menos RAM, se leen desde disco.
- Cabe en consumer GPU: si, con GPU de 16-24 GB y offloading de expertos a RAM, con throughput de 17,5-40 tok/s segun configuracion (el minimo documentado es 16 GB con q4tp a 17,5 tok/s).
- Almacenamiento: NVMe recomendado (primer arranque lee todo el fichero).
- Backends de despliegue: cortiq (Rust) con CUDA o Vulkan; no se documentan soporte en vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia/throughput: primer token 0,70 s en 96 GB (0,70 s con q4tp y q2tp); 4,7 s en 24 GB q4tp; 4,1 s en 12 GB q2tp. Prompt de 25 196 tokens leidos en 17,0 s (q4tp, 96 GB).
- Herramientas de diagnostico: `cortiq gpu` para verificar tarjeta y librerias; variables `CMF_GPU_VRAM_MB`, `CMF_MAX_SEQ`, `CMF_HY4_SPEC`, `CMF_HY4_DRAFTS`, `CMF_HY4_DFLY`, `CMF_HY4_SHARED`, `CMF_HY4_ENGRAM_WARM`.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash CMF q4tp (este) | 220 B / 12 B activos | 32 768 por defecto, hasta 1 048 576 | HumanEval 150/164, 118-125 tok/s, 1 480 tok/s lectura | tencent-hy-license | HF, cortiq 0.9.72 |
| Hy4.1-flash CMF q2tp (este, variante) | 220 B / 12 B activos | 32 768 por defecto, hasta 1 048 576 | HumanEval 153/164, 155 tok/s en 96 GB | tencent-hy-license | HF, cortiq 0.9.72 |
| tencent/Hy4.1-flash (modelo base) | 220 B / 12 B activos | no disponible | no disponible en la informacion | tencent-hy-license | HF (referencia del base_model) |

No se disponen datos en la informacion proporcionada de otros modelos comparables de la misma categoria (por ejemplo, mixtralos o Qwen MoE de escala similar) ni de sus cifras de HumanEval para una comparativa numerica fiable. No inventar valores.

## Limitaciones y advertencias
- Licencia restringida: `tencent-hy-license` (marcada como "other" con fichero LICENSE). Es obligatorio revisar los terminos antes de cualquier uso comercial o redistribucion; no se garantiza uso libre.
- Idiolecto limitado a en, zh, ru; no se documenta soporte de otros idiomas, por lo que la calidad en castellano no esta garantizada.
- El modelo es multimodal image-text-to-text; no se han detallado en la informacion disponible limitaciones especificas de vision (resolucion, sesgos de imagen).
- Riesgo de alucinacion inherente a modelos generativos de 220 B; no se han publicado evaluaciones de factibilidad o calibracion en la informacion disponible.
- Dependencia obligatoria de cortiq 0.9.72 o superior; no funciona con toolchains estandar de Python (no vLLM/llama.cpp/Ollama/TGI documentados).
- El backend Vulkan no utiliza el drafter, con hasta 2,0x menos velocidad en lectura de prompt y perdida de la aceleracion especulativa.
- Con menos de 160 GB de RAM, los expertos se leen de disco, lo que puede degradar gravemente la latencia en produccion; el primer arranque lee el fichero completo (NVMe recomendado).
- El tamano del repo (274,7 GB) implica requisitos de almacenamiento importantes y tiempos de descarga elevados.
- Las estadisticas de benchmarks (HumanEval 150/164 y 153/164) corresponden a una unica configuracion greedy documentada; no se reportan varianzas ni rangos de confianza.
- La cuantizacion a 2 bits de expertos (q2tp) puede degradar tareas distintas a codigo; los benchmarks publicados solo cubren HumanEval.
- No se documentan capacidades de agentes o tool calling, por lo que no se recomienda asumir su uso en flujos agenticos sin validacion adicional.
- El enlace LICENSE se enlaza al fichero del repositorio; no se reproduce el texto de la licencia en la model card.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/infosave/Hy4.1-flash-cmf
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Repositorio CMF: https://github.com/infosave2007/cmf
- Badge repository de descargas: https://raw.githubusercontent.com/infosave2007/cmf/badges/model-downloads.json
- Perfil del autor: https://huggingface.co/infosave
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Fichero LICENSE de la distribucion: https://huggingface.co/infosave/Hy4.1-flash-cmf/blob/main/LICENSE
