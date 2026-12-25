# eumesmobernas/Muse-Glimmer-1.5-30B-Coder393-IQ4R-S-V4-Calib-Radiance

## Resumen

Muse-Glimmer-1.5-30B-Coder393-IQ4R-S-V4-Calib-Radiance es una cuantización de 16 GB de VRAM en formato `.rad` del modelo multimodal `nerkyor/Muse-Glimmer-1.5-30B-Coder393-EfficientThink`, a su vez derivado de `meta-models/Muse-Glimmer-1.5-30B`. El objetivo del autor, eumesmobernas, es ofrecer una build que quepa sin swap en GPUs de 16 GB —en concreto una AMD RX 9070 XT (RDNA4, 16 GB)— manteniendo el contexto largo y la torre de visión, combinando pesos de Coder393 con calibración GPTQ de 7 proyecciones sobre 52 capas.

La build introduce un `lm_head` en INT8, una torre de visión también en INT8 ubicada en RAM del host (0 B en VRAM), capas `ffn_down` "keystone" en `u4` y un borrador de decodificación especulativa DFlash-2 integrado en el mismo archivo. Según las mediciones del autor, mejora la perplejidad sobre la build de referencia en un 1,34 % y reduce el número de tokens generados en un 18,4 % en una suite de código interno.

Su relevancia ahora radica en que demuestra un ajuste fino extremo de memoria para inferencia multimodal long-context en hardware de consumo AMD: 12,31 GiB de VRAM estática, contexto de 512K (`i6r`) o 768K (`i4r`) con visión en RAM, y 0 MiB de swap.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con 52 capas; 13 capas densas NoPE mencionadas |
| Parametros totales | 30B (según nombre del modelo; cifras exactas no disponibles) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 512K (`i6r`) / 768K (`i4r`) con 3x paralelo y visión en RAM; ~425K single-slot con `i8` KV sin parche `rotkv` |
| Tipos de cuantizacion | IQ4R-S-V4 (atención `u4`, FFN bulk `u3` con `fwht128` y `tcq=16`, `ffn_down` keystone `u4`), `lm_head` INT8, torre de visión INT8, KV `i6r`/`i4r` |
| Idiomas soportados | inglés (`en`), chino (`zh`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.rad` (Radiance, 16,66 GiB); receta `.recipe` incluida |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B es un transformer multimodal de 30B parámetros, con torre de visión y 52 capas, 13 de ellas densas sin positional encoding (NoPE). La variante `Coder393-EfficientThink` de `nerkyor` proviene de un post-entrenamiento con RLOO con una deriva de pesos mínima (`7.7e-5`), lo que permite conservar la aceptación del borrador especulativo DFlash-2 de stock. El pipeline declarado es `image-text-to-text`.

Esta cuantización concreta aplica Hessianas GPTQ en las 7 proyecciones de las 52 capas, usando el dataset `gostar77/muse-glimmer-1.5-30b-iq6r-v4-calibration`, y una receta de cuantización que asigna `u4` a atención y a las capas `ffn_down` de bloques 0, 1, 50 y 51, y `u3` al resto del FFN. El `lm_head` y la torre de visión se cuantizan a INT8; esta última ocupa 1,65 GiB en RAM del host. El borrador DFlash-2 (`meta-models/Muse-Glimmer-1.5-30B-assistant`) viene empaquetado para decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento en modo "EfficientThink" con `reasoning_effort` configurable (recomendado `medium`).
- Generación y edición de código en C++, Python, Go, entre otros, según las suites evaluadas por el autor (`infra-code-v1`, `deep-eng-v2`).
- Comprensión multimodal de imagen y texto (pipeline `image-text-to-text`) mediante la torre de visión INT8 en RAM.
- Contexto largo de hasta 512K–768K tokens con 3 vías paralelas, útil para repositorios completos y documentos extensos.
- Capacidad multilingüe limitada a inglés y chino.
- Decodificación especulativa DFlash-2 integrada, que acelera la generación en hardware AMD RDNA4.
- Soporte de modo de razonamiento con etiquetas think (heredado del modelo base y de EfficientThink).
- No se documenta soporte de tool calling ni de flujo de agentes en la información disponible.

## Casos de uso

- Reparación y refactorización de código sobre repositorios completos: el autor demuestra un 100/100 en `deep-eng-v2` (6 repositorios Go y Python con `-race`), por lo que el modelo es adecuado para tareas que requieren contexto de repositorio extenso en un equipo de desarrollo con GPU AMD de 16 GB.
- Generación de código en pipelines locales de CI: con DFlash-2 y 371 t/s pico en RX 9070 XT, puede integrarse en entornos de pruebas y revisión que ejecutan generación de parches o tests de forma local sin GPU profesional.
- Asistencia de programación con contexto de librería y documentación extensa: los 512K–768K tokens permiten cargar múltiples ficheros, especificaciones y trazas para tareas de depuración compleja.
- Análisis de capturas y diagramas junto a código: la torre de visión INT8 en RAM permite describir o extraer información de imágenes sin penalizar la VRAM disponible para el transformer.
- Experimentación local en hardware de consumo AMD: es una alternativa para investigadores que quieran reproducir resultados de modelos de 30B multimodales en una RX 9070 XT sin recurrir a GPUs de 24 GB o más.
- Evaluación de métodos de cuantización: la receta `.recipe` y los scripts publicados permiten replicar y comparar variantes de calibración GPTQ en un entorno reproducible.
- Procesamiento de documentos largos bilingües inglés-chino: la combinación de contexto extendido y soporte `en`/`zh` sirve para resumen y extracción sobre corpus extensos.

## Benchmarks y rendimiento

Datos medidos por el autor en AMD RX 9070 XT 16 GB con Radiance `v2.13.0` + parches `#1675`/`#1657`:

| Metrica | Stock `dannybastos` `i8head` (16,61 GiB) | Esta build (16,66 GiB) | Delta |
|---|---:|---:|---:|
| VRAM estática / swap | 12,07 GiB / 0 MiB | 12,31 GiB / 0 MiB | +0,24 GiB VRAM |
| Perplejidad held-out | 5,0888 (código 3,8286; WT2 9,5560) | 5,0204 (código 3,7735; WT2 9,4476) | -1,34 % |
| `infra-code-v1` (`T=1.0`, `medium`, 16K) | 100/100 (18.844 tok, 102,7 s) | 100/100 (15.383 tok, 86,0 s, 371 t/s pico) | -18,4 % tokens, -16,3 % tiempo |
| `deep-eng-v2` (6 repos, `omp`) | 95/100 (4/6 perfectos) | 100/100 (6/6 perfectos) | +5 puntos |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 12,31 GiB estáticos en RX 9070 XT 16 GB; la build ocupa 16,66 GiB en disco y requiere 1,65 GiB de RAM del host para la torre de visión.
- GPU recomendada: AMD RX 9070 XT (RDNA4, `gfx1201`); el motor Radiance declara soporte Linux HIP para RDNA3 y RDNA4. GPUs NVIDIA no se mencionan.
- Compatibilidad con GPU de consumo: sí en AMD RX 9070 XT de 16 GB; requisito para contexto completo de 512K/768K con `turbo-2.13.patch` y `rotkv-2.13.patch`; sin `rotkv`, `i8` KV permite aproximadamente 425K en single-slot.
- Entorno de despliegue: motor StillDeadcode/Radiance `v2.13.0` (`libr4d`) bajo Linux HIP; se incluyen ficheros YAML de servidor `glimmer-radiance-655k-i6r.yaml` y `glimmer-radiance-976k-i4r.yaml`.
- Variables de entorno recomendadas: `ROCR_VISIBLE_DEVICES=0`, `RADIANCE_GLIMMER_SELECTOR_GTT=1` (mueve 206,9 MiB de tablas selectoras a RAM), `GLIMMER_RAD_TREE=1`, `GLIMMER_RAD_CHAIN=1`.
- Throughput medido: pico de 371 t/s en RX 9070 XT durante `infra-code-v1`; tiempo de ejecución 86,0 s para 15.383 tokens.
- No se documentan opciones de despliegue en vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Tamano disco | VRAM estática | Contexto | Perplejidad | Licencia | Motor |
|---|---|---|---|---|---|---|
| Esta build (Calib IQ4R-S-V4 i8head) | 16,66 GiB | 12,31 GiB | 512K/768K | 5,0204 | Apache-2.0 | Radiance |
| `dannybastos/Muse-Glimmer-1.5-30B-IQ4R-S-V4-DFlash2-Radiance` | 16,61 GiB | 12,07 GiB | ~548K/812K | 5,0888 | no disponible en la información | Radiance |
| Build upstream `nerkyor` (16 GB no cabe) | 22,61 GiB | no disponible | no disponible | no disponible | no disponible | Radiance |
| `meta-models/Muse-Glimmer-1.5-30B` (BF16) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El contexto efectivo se degrada: según el autor, como en el Glimmer 1.5 de stock, el recuerdo exacto se desvanece más allá de ~400K en las 13 capas densas NoPE, por lo que los 512K/768K nominales no equivalen a recuperación fiable de información.
- Dependencia fuerte del motor y de parches: requiere Radiance `v2.13.0` y parches `turbo` y `rotkv` para alcanzar el máximo de contexto; sin ellos el límite baja a ~425K.
- Sin soporte documentado de tool calling ni de agentes; si se necesita, habría que verificarlo con la plantilla `muse15.jinja` y el modelo base.
- Idiomas restringidos a inglés y chino; el uso en castellano no está garantizado por la información disponible.
- Licencia Apache-2.0 declarada, pero el modelo base y derivados tienen procedencias múltiples (Meta, nerkyor, gostar77, dannybastos) cuyas condiciones particulares conviene revisar antes de uso comercial.
- Riesgo de alucinación no cuantificado; los benchmarks del autor solo cubren tareas de código y perplejidad.
- Repo con 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.
- Requisitos específicos de entorno: Linux HIP, `gfx1201` (RDNA4/RDNA3), variables de entorno concretas y configuración manual; no hay integración lista para vLLM o llama.cpp.

## Enlaces

- Hugging Face: https://huggingface.co/eumesmobernas/Muse-Glimmer-1.5-30B-Coder393-IQ4R-S-V4-Calib-Radiance
- Modelo base upstream (Coder393): https://huggingface.co/nerkyor/Muse-Glimmer-1.5-30B-Coder393-EfficientThink
- Dataset de calibración GPTQ: https://huggingface.co/datasets/gostar77/muse-glimmer-1.5-30b-iq6r-v4-calibration
- Receta base `i8head`: https://huggingface.co/dannybastos/Muse-Glimmer-1.5-30B-IQ4R-S-V4-DFlash2-Radiance
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Scripts y parches del autor: https://github.com/bernardolsp/rx-9070-xt-local-ai/tree/main/patches
- Parches `turbo` y `rotkv`: https://github.com/bernardolsp/rx-9070-xt-local-ai/tree/main/patches
- Recetas custom-quants: https://github.com/bernardolsp/rx-9070-xt-local-ai/tree/main/patches/custom-quants
