# karwin7664/BX-Qwen3-32B-Uncensored-NVFP4-VTQ

## Resumen
BX-Qwen3-32B-Uncensored-NVFP4-VTQ es una cuantización nativa en GGUF del modelo denso Qwen3-32B en su variante abliterada (sin censura) roslein/Qwen3-32B-abliterated, publicada por el usuario karwin7664 bajo el ecosistema BlackwellXceed-Dense. El repositorio no distribuye únicamente los pesos cuantizados en NVFP4 (FP4 E2M1) y en un formato híbrido NVFP4+VTQ, sino que empaqueta además dos borradores para decodificación especulativa: un DFlash de 5 capas y un Qwen3-0.6B Companion.

Su relevancia práctica radica en que permite ejecutar un modelo de 32.000 millones de parámetros completamente en la VRAM de GPUs Blackwell de consumo: la variante NVFP4 de 17,17 GiB está pensada para una RTX 5090 de 32 GB y la variante Win16G de 13,14 GiB para una RTX 5070 Ti o RTX 5080 de 16 GB. La suma de cuantización de 4 bits y decodificación especulativa busca reducir el coste de memoria sin renunciar a un throughput razonable.

El modelo base es un Qwen3-32B denso del que no se documentan aquí la arquitectura interna detallada, la longitud de contexto ni los datos de entrenamiento; esta ficha se limita a lo que la información disponible permite verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-32B); cuantizado con la librería blackwellxceed-dense |
| Parametros totales | No disponible con verificación (el nombre indica 32B, dato no confirmado en la información) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 nativo (FP4 E2M1); híbrido Win16G (atención/cabeza en NVFP4 + FFN en VTQ_T3); VTQ 1.0 GGUF v3 vector/lattice, sin calibración |
| Idiomas soportados | No disponibles (checks de integridad mencionan generación coherente en inglés y coreano) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantizado, para el motor BlackwellXceed-Dense) |

Artefactos incluidos:

| Fichero | Formato / precisión | Tamano | GPU recomendada |
|---|---|---:|---|
| `qwen3_32b_uncensored_nvfp4.gguf` | NVFP4 nativo (FP4 E2M1) | 17,17 GiB | RTX 5090 32 GB, VRAM completa + DFlash |
| `qwen3_32b_uncensored_win16g_nvfp4_vtq.gguf` | Híbrido Win16G: atención/cabeza NVFP4 + FFN VTQ_T3 | 13,14 GiB | RTX 5070 Ti / RTX 5080 16 GB, VRAM completa + DFlash |
| `qwen3_32b_dflash_nvfp4.gguf` | DFlash 5L B=16, NVFP4 nativo | 1,35 GiB | Borrador DFlash empaquetado |
| `qwen3_0.6b_nvfp4.gguf` | Qwen3-0.6B Companion AR, NVFP4 nativo | 326 MiB | Borrador compacto companion |

## Arquitectura y entrenamiento
El modelo subyacente es Qwen3-32B en configuración densa, convertido a GGUF desde roslein/Qwen3-32B-abliterated, una versión abliterada del checkpoint original de Qwen. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. La abliteración es una técnica de edición de pesos que elimina direcciones de activación asociadas a rechazos, por lo que el modelo hereda la arquitectura y el conocimiento del Qwen3-32B original con el filtro de seguridad atenuado.

La aportación técnica de este repositorio es la cuantización: se emplea NVFP4 (formato de 4 bits en punto flotante con bloque E2M1), adecuado para los Tensor Cores de cuarta y quinta generación de NVIDIA, y VTQ 1.0, un cuantizador vectorial/lattice en GGUF v3 que no requiere calibración. La variante Win16G combina ambos esquemas para reducir el peso de las capas FFN y encajar el modelo en 16 GB de VRAM. Además, el paquete integra decodificación especulativa con un borrador DFlash de 5 capas (batch 16) y un Qwen3-0.6B Companion, con verificación sin pérdida según el autor y checksums en SHA256SUMS.txt.

## Capacidades
- Generación de texto y razonamiento heredados del Qwen3-32B base (el autor no detalla capacidades específicas adicionales).
- Generación de código y matemáticas asumible por el modelo base, aunque no verificada en la información disponible.
- Decodificación especulativa integrada con borradores DFlash y Qwen3-0.6B Companion, que acelera la generación.
- Comportamiento "uncensored" o abliterado: menor tasa de rechazo ante peticiones que el modelo original filtraría.
- Multilingüe: la documentación solo menciona verificaciones de generación coherente en inglés y coreano; el resto de idiomas es no disponible.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso
- Despliegue local en RTX 5090 de 32 GB: el fichero NVFP4 de 17,17 GiB con el DFlash de 1,35 GiB cabe en VRAM completa, permitiendo ejecutar un modelo de 32B en un equipo de escritorio con latencia reducida gracias a la decodificación especulativa.
- Despliegue local en GPUs de 16 GB (RTX 5070 Ti o RTX 5080): la variante Win16G de 13,14 GiB está diseñada específicamente para encajar con el borrador DFlash en 16 GB, con lo que se evita la descarga a memoria del sistema.
- Generación de texto sin filtros en entornos de investigación: el modelo abliterado es apropiado para estudios de seguridad, evaluación de sesgos o análisis de contenido sensible en los que el modelo original rechazaría las peticiones.
- Prototipado de agentes con presupuesto reducido: la combinación de cuantización 4 bits y decodificación especulativa permite iterar sobre prompts de razonamiento largo en una única GPU, aunque con contextos no documentados.
- Evaluación de cuantización: los distintos ficheros (NVFP4 completo frente a híbrido con VTQ_T3) permiten comparar calidad de salida y throughput entre esquemas de cuantización sobre el mismo modelo.
- Inferencia de baja latencia en la nube: el README enlaza plantillas de despliegue en Vast.ai y RunPod, útil para pruebas puntuales o lotes de evaluación sin hardware propio.

## Benchmarks y rendimiento
El README menciona una sección de benchmarks "Verified Real-Silicon Benchmarks (Standard sparkDash EN + sparkDash-KO, Best-of-3)" con una tabla. La tabla aparece **vacía**: solo figura la cabecera (Configuration, Prompt Suite, Temp, Throughput (tok/s), E[tau] / Notes), sin filas de datos.

No se han publicado resultados de benchmarks utilizables en la información disponible.

## Requisitos de hardware
- VRAM: 17,17 GiB para el GGUF NVFP4 completo; 13,14 GiB para la variante Win16G; añadir 1,35 GiB del DFlash o 326 MiB del Qwen3-0.6B Companion si se usa decodificación especulativa. No se documenta VRAM para contexto largo ni para KV cache.
- GPU recomendadas: RTX 5090 32 GB (variante NVFP4), RTX 5070 Ti / RTX 5080 16 GB (variante Win16G). El ecosistema anuncia compatibilidad con B200, B300 Ultra, RTX PRO 6000 y DGX Spark (Blackwell), H100/H200/GH200 (Hopper), y RTX 40 / L40S / RTX 6000 Ada (Ada Lovelace, con puente NVFP4→FP8 en QMMA).
- GPU de consumo: sí, en las RTX 50 (Blackwell) con NVFP4 nativo. En RTX 40 (Ada) la ejecución requiere el fork AdaXceed-Dense con conversión a FP8 y, por tanto, mayor uso de memoria que NVFP4; no hay tamaño de peso en FP8 documentado.
- Opciones de despliegue: requiere los motores del ecosistema Xceed (CUDAXceed o BlackwellXceed-Dense; forks compatibles AdaXceed-Dense y HopperXceed-Dense). No se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles (la tabla de benchmarks del README está sin datos).

## Comparativa con modelos similares
No se dispone de cifras de rendimiento ni de especificaciones verificadas de modelos comparables en la información proporcionada. A título orientativo, se enumeran alternativas equivalentes en cantidad de parámetros, sin datos numéricos para contrastar.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| BX-Qwen3-32B-Uncensored-NVFP4-VTQ | 32B (nombre), densidad no verificada | No disponible | Apache-2.0 | HF, 2.404 descargas, 0 likes | Cuantizado NVFP4/VTQ, requiere motores Xceed |
| roslein/Qwen3-32B-abliterated | No disponible | No disponible | No disponible | HF (modelo base) | Versión abliterada sin cuantización |
| roslein/Qwen3-32B-abliterated (cuantizaciones GGUF convencionales tipo llama.cpp) | 32B | No disponible | No disponible | No disponible | No se han verificado datos en esta búsqueda |

No disponemos de benchmarks publicados que permitan afirmar ventajas de throughput frente a estas alternativas.

## Limitaciones y advertencias
- El modelo está abliterado ("uncensored"): reduce el filtrado de seguridad del Qwen3-32B original y puede generar contenido sensible o inapropiado. El uso debe evaluarse conforme a las políticas del entorno de despliegue.
- Riesgo de alucinación inherente a los modelos de lenguaje de 32B; no hay datos de evaluación sobre este checkpoint concreto.
- La cuantización a 4 bits (NVFP4 y VTQ_T3) puede degradar la precisión respecto al modelo base en tareas sensibles; no se aportan datos cuantitativos de esa pérdida.
- La licencia del fichero es Apache-2.0, pero los modelos base (Qwen3 y la versión abliterada) no explicitan su licencia en esta información; verificar la compatibilidad antes de uso comercial.
- Longitud de contexto e idiomas soportados no están documentados; el uso multilingüe solo está verificado en inglés y coreano según el autor.
- La ejecución depende de motores propios del ecosistema Xceed y de GPUs NVIDIA; no se indica compatibilidad con llama.cpp, vLLM u Ollama.
- El estado del repositorio es de proyecto comunitario (0 likes, 2.404 descargas) y no hay benchmarks verificables publicados: el README incluye una tabla de resultados vacía.
- Los tamaños de repositorio (34,3 GB) superan la suma de los ficheros listados; no se detalla el contenido adicional.

## Enlaces
- Hugging Face: https://huggingface.co/karwin7664/BX-Qwen3-32B-Uncensored-NVFP4-VTQ
- Modelo base (abliterado): https://huggingface.co/roslein/Qwen3-32B-abliterated
- Drafter DFlash: https://huggingface.co/AICP-Labs/qwen3-32b-dflash-en-zh
- Companion: https://huggingface.co/Qwen/Qwen3-0.6B
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- Fork AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- Fork HopperXceed-Dense: https://github.com/wjsghk7664/HopperXceed-Dense
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Herramienta VTQ: https://github.com/wjsghk7664/VTQ
- Simulador de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Plantilla de despliegue en nube: https://github.com/wjsghk7664/cudaxceed-cloud
- Despliegue en Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FBX-Qwen3-32B-Uncensored-NVFP4-VTQ
- Despliegue en RunPod: https://runpod.io?ref=f5b5tjov
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
