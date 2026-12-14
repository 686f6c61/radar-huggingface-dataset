# keptn/hy4-flash-exl3

## Resumen

Hy4-flash en formato EXL3 (KTQ-v1) es una cuantización de precisión mixta del modelo multimodal tencent/Hy4-flash, publicada por el usuario keptn para el motor de inferencia radiance sobre GPUs AMD RDNA 4. No se trata de un modelo nuevo, sino de una redistribución optimizada del modelo base de Tencent, empaquetada en cuatro ficheros `.rad` que van de 120,89 a 146,84 GiB y que emplean pesos trellis EXL3-V3 con un promedio de 3,00 a 4,50 bits por peso en las 41 capas MoE (512 expertos enrutados por capa).

El objetivo es hacer viable la inferencia local de un modelo MoE de gran tamaño en hardware de consumo profesional AMD, en concreto en configuraciones de 2 o 4 tarjetas Radeon AI PRO R9700 de 32 GB. Para ello se combinan cuantización de expertos, un tronco compartido de 68,6 GiB con atención en `i8` y expertos compartidos, tablas Engram nativas en `E4M3` y una torre de visión y vídeo en BF16, además de decodificación especulativa con un drafter `DFly2` y búsqueda N-gram.

La relevancia actual es doble: por un lado demuestra que un MoE multimodal con 262.144 tokens de contexto puede servirse en un clúster pequeño de GPUs AMD con pérdida de calidad medida (KL media de 0,00589 a 0,02393 frente a la referencia BF16); por otro, valida el ecosistema radiance/KTQ como alternativa a las pilas CUDA habituales para este tipo de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto, imagen, vídeo) con 41 capas MoE enrutadas y 512 expertos por capa; tronco compartido con atención y expertos compartidos |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | EXL3-V3 trellis (KTQ-v1), precisión mixta de 2,0 a 6,0 bpw por capa; tronco en `u5` trellis e `i8`; tablas Engram en `E4M3`; torre de visión y vídeo en BF16 |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (etiquetada como "other") |
| Formato de pesos | `.rad` (formato propietario del motor radiance), cuatro ficheros de 120,89 a 146,84 GiB más `expert-profile.json` |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4-flash es un transformer MoE multimodal. La versión publicada aquí conserva la estructura del modelo original pero sustituye los pesos por cuantizaciones EXL3-V3 trellis con codebook `mad` en las 41 capas MoE enrutadas, con un presupuesto de bits por peso que oscila entre 2,0 y 6,0 según la capa (las capas L01-L05 tienen un suelo de 2,5 a 3,0+ bpw). El tronco compartido, de 68,6 GiB, se mantiene en `u5` trellis para atención y expertos compartidos, con tablas Engram nativas en `E4M3` y la torre de visión y vídeo en BF16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO; la model card de esta cuantización no los detalla. La innovación técnica destacable es el propio pipeline de cuantización: cuatro perfiles (`m300`, `m350`, `m410`, `m450`) que permiten ajustar el equilibrio entre tamaño, calidad y encaje en VRAM, con un fichero `expert-profile.json` que guía la colocación de expertos en memoria. Se añade decodificación especulativa con drafter `DFly2` en `IQ8R` y búsqueda N-gram de prompt, con 5 tokens de borrador y acoplamiento de borrador activado.

## Capacidades

- Generación de texto y razonamiento multi-turno con hasta 262.144 tokens de contexto.
- Procesamiento de imagen y vídeo (pipeline `image-text-to-text`, torre de visión y vídeo en BF16); en la versión stock 2.4.1 el soporte multimodal requiere `mm-max-patches: 0` hasta que se fusione el procesador de visión de Hy4 upstream.
- Soporte de tool calling y function calling, verificado en las pruebas del autor.
- Modo de razonamiento (thinking) activable y desactivable, verificado en las pruebas.
- Decodificación especulativa con drafter `DFly2` y N-gram lookup, con ventana fija o adaptativa.
- Capacidades multilingües: no disponible en la información proporcionada.
- Sin soporte de audio indicado en la documentación.

## Casos de uso

- Asistencia conversacional de contexto largo: con 262.144 tokens de ventana, el modelo puede mantener hilos de conversación con documentación extensa adjunta sin truncar, adecuado para atención al cliente técnica o soporte interno.
- Análisis de documentos e imágenes: al aceptar entradas de imagen y texto, sirve para extraer información de capturas, diagramas o formularios y responder preguntas sobre ellos en un mismo turno.
- Procesamiento de vídeo de corta duración: la model card indica pruebas con vídeo de 3 fotogramas, útil para resúmenes o descripciones de clips breves.
- Automatización de agentes con tool calling: el soporte verificado de llamadas a herramientas permite integrarlo en flujos de agentes que consultan APIs, bases de datos o servicios externos en varios pasos.
- Generación de código y JSON en producción: las pruebas de velocidad reportan 143,5 t/s en código y 174,2 t/s en JSON con 2 tarjetas, lo que lo hace apto para pipelines que necesitan salida estructurada a ritmo sostenido.
- Razonamiento matemático y resolución de problemas: con 163,5 t/s en la categoría de matemáticas en la configuración de 2 tarjetas, puede emplearse en tutoría o verificación de cálculos.
- Despliegue local en clúster AMD pequeño: pensado para equipos con 2 o 4 Radeon AI PRO R9700 que quieran servir un MoE multimodal sin depender de CUDA.

## Benchmarks y rendimiento

Calidad frente a la referencia BF16 (KL sobre 160 documentos y 40.443 posiciones, perplejidad de referencia 1,9761):

| Fichero | bpw expertos | Tamano | KL media | Mediana | p99 | p99.9 | Top-1 | Ratio PPL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `m450` | 4,50 | 146,84 GiB | 0,00589 | 0,000175 | 0,0804 | 0,2581 | 97,86% | 1,0020 |
| `m410` | 4,10 | 139,88 GiB | 0,00730 | 0,000223 | 0,1011 | 0,3030 | 97,55% | 1,0020 |
| `m350` | 3,50 | 129,54 GiB | 0,01278 | 0,000390 | 0,1783 | 0,5327 | 96,67% | 1,0050 |
| `m300` | 3,00 | 120,89 GiB | 0,02393 | 0,000757 | 0,3309 | 0,8980 | 95,60% | 1,0071 |
| `iqr-v4-u3` (base previa) | 3,39 | 128,61 GiB | 0,01777 | 0,000491 | 0,2608 | 0,7967 | 96,37% | 1,0049 |

Velocidad (BetterBench 0.6.1 FULL, 300 W, Radeon AI PRO R9700, tokens por segundo, mediana):

| Metrica | 2 tarjetas (`m350`, KV `i8`) | 4 tarjetas (`m350`, KV `i8`) | 4 tarjetas (`m410`, KV `bf16`) |
|---|---:|---:|---:|
| Decodificacion mono-flujo combinada | 129,9 t/s | 225,0 t/s | 212,2 t/s |
| `code` | 143,5 t/s | 254,4 t/s | - |
| `json` | 174,2 t/s | 308,2 t/s | - |
| `math` | 163,5 t/s | 261,1 t/s | - |
| Concurrencia `c4` (48 peticiones, agregado) | 124,8 t/s | 322,9 t/s | - |
| Concurrencia `c8` (48 peticiones, agregado) | 131,0 t/s | 441,0 t/s | - |
| Prefill `2k` | 3.222 t/s | 5.389 t/s | 5.674 t/s |
| Prefill `16k` | 3.196 t/s | 4.331 t/s | 4.738 t/s |
| Prefill `32k` | 3.125 t/s | 4.244 t/s | 4.664 t/s |
| Prefill `64k` | 3.071 t/s | 4.165 t/s | 4.582 t/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: los ficheros ocupan entre 120,89 y 146,84 GiB; con 2 tarjetas de 32 GB se recomienda `m300` o `m350`, y con 4 tarjetas de 32 GB se recomienda `m410` o `m450` con colocación `all_vram`.
- GPU recomendadas: Radeon AI PRO R9700 (RDNA 4, 32 GB); el autor ha probado configuraciones de 2 y 4 tarjetas. No hay soporte indicado para GPUs NVIDIA ni para otras arquitecturas AMD en esta publicación.
- GPU de consumo: no cabe en tarjetas de consumo de 16-24 GB; requiere un mínimo de 2 tarjetas de 32 GB.
- Despliegue: exclusivamente mediante el motor radiance 2.4.1 o superior con el plugin `radiance-ktq`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Memoria de host: la configuración de referencia usa `host-pool-mib: 18500` en TP2; con RAM de host escasa (`-59 GiB`) se puede usar `ngram-placement: disk`, con la misma salida pero más lento.
- Latencia y throughput: ver tabla de benchmarks; prefill de 3.071 a 5.674 t/s según configuración y longitud, decodificación de 129,9 a 225,0 t/s en mono-flujo y hasta 441,0 t/s agregados con concurrencia 8 en 4 tarjetas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad relativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `keptn/hy4-flash-exl3` (este) | no disponible (MoE, 41 capas, 512 expertos) | 262.144 | KL media 0,00589-0,02393 frente a BF16 | tencent-hy-license | Hugging Face, formato `.rad` |
| `keptn/hy4-flash-iqr-v4-u3` (base previa) | mismo modelo base | no disponible | KL media 0,01777, top-1 96,37% | tencent-hy-license | Hugging Face |
| `tencent/Hy4-flash` (modelo base) | no disponible | no disponible | referencia BF16 | tencent-hy-license | Hugging Face |

No se dispone de información sobre alternativas de otros autores con las que comparar parámetros, rendimiento o disponibilidad.

## Limitaciones y advertencias

- La licencia `tencent-hy-license` está etiquetada como "other"; es necesario revisar el fichero LICENSE antes de cualquier uso comercial.
- El formato `.rad` es propietario del motor radiance y no es compatible con las pilas de inferencia habituales (vLLM, llama.cpp, TGI, Ollama), lo que limita la portabilidad.
- Requiere hardware AMD RDNA 4 específico y un mínimo de 2 tarjetas de 32 GB; no hay soporte documentado para NVIDIA ni para GPUs de consumo.
- El soporte multimodal (imagen y vídeo) está incompleto en la versión stock 2.4.1: requiere `mm-max-patches: 0` hasta que se fusione el procesador de visión de Hy4 upstream.
- La cuantización introduce degradación medible: incluso el fichero `m450` tiene una KL media de 0,00589 y un top-1 del 97,86% frente a BF16; los ficheros pequeños (`m300`) llegan a una KL media de 0,02393.
- No se dispone de información sobre sesgos, riesgo de alucinación ni cobertura idiomática del modelo base en la documentación proporcionada.
- El autor advierte de que la configuración con `ngram-placement: disk` es más lenta, aunque produce la misma salida.
- La fecha de creación del repositorio (2026-11-21) y la versión 1.2 (2026-12-03) indican un proyecto reciente; conviene verificar la compatibilidad con versiones futuras de radiance.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keptn/hy4-flash-exl3
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Plugin radiance-ktq: https://codeberg.org/keptn42/radiance-ktq/releases
