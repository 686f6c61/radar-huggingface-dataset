# eumesmobernas/Muse-Glimmer-1.5-30B-Coder393-IQ4R-S-V4-Calib-Radiance

## Resumen

Muse-Glimmer-1.5-30B-Coder393-IQ4R-S-V4-Calib-Radiance es una cuantización en formato Radiance (`.rad`) del modelo multimodal Muse-Glimmer-1.5-30B en su variante Coder393-EfficientThink, publicada por `eumesmobernas`. Partiendo de los pesos BF16 de `nerkyor/Muse-Glimmer-1.5-30B-Coder393-EfficientThink` y del modelo original de Meta `meta-models/Muse-Glimmer-1.5-30B`, el repositorio empaqueta una build calibrada con Hessianas GPTQ en las 52 capas, un cabezal de salida INT8 y el borrador especulativo DFlash-2, todo en un único archivo `.rad`.

El objetivo principal es habilitar el modelo de 30B en GPUs AMD de 16 GB de VRAM (RDNA4, en concreto RX 9070 XT), con un consumo estático medido de 12.31 GiB y sin swap. Frente a builds previos sin calibración (`dannybastos`), la perplexidad en datos retenidos baja un 1.34%, el gasto en tokens de la prueba `infra-code-v1` cae un 18.4% y la validación `deep-eng-v2` sube 5 puntos.

Su relevancia ahora es doble: demuestra que es posible aplicar un modelo de 30B con visión, contexto de hasta 768K tokens y decodificación especulativa en hardware consumer AMD, y lo hace con mediciones de KLD frente al modelo BF16 original (`0.03832` de KL media en KV BF16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 52 capas, con 13 capas NoPE densas, más torre de visión; decodificación especulativa DFlash-2 (borrador de `meta-models/Muse-Glimmer-1.5-30B-assistant`) |
| Parametros totales | 30B (según la nomenclatura del modelo base; cifra exacta no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 512K con KV `i6r` y 768K con KV `i4r` (3× paralelo, visión en RAM, requiere parches `turbo-2.13` y `rotkv-2.13`); ~425K con KV `i8` en v2.13.0 sin parches |
| Tipos de cuantizacion | Pesos IQ4R-S-V4 (atención `u4`, FFN masivo `u3`, capas `ffn_down` clave `u4`), GPTQ con Hessianas en 7 proyecciones, cabezal `lm_head` en INT8, torre de visión INT8 (en RAM), KV en `i6r`, `i4r` o `i8` (`fwht128`, `tcq=16`) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Radiance `.rad` (requiere el motor Radiance, `libr4d`) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30B parámetros, con 52 capas y 13 capas NoPE densas; la variante Coder393-EfficientThink fue entrenada por `nerkyor` con post-entrenamiento RLOO presentado como "EfficientThink", con una deriva de pesos frente al modelo original de solo `7.7e-5`, lo que permite conservar la aceptación completa del borrador DFlash-2 de Meta. El pipeline es `image-text-to-text`: incluye torre de visión para entrada de imágenes, cuantizada a INT8 y colocada en RAM del host para no consumir VRAM.

Esta build aplica Hessianas GPTQ procedentes de un conjunto de calibración externo (`gostar77/muse-glimmer-1.5-30b-iq6r-v4-calibration`) en lugar de cuantizar sin calibración. La cuantización combina `u4` para atención y capas `ffn_down` clave (bloques 0, 1, 50 y 51), `u3` para el resto del FFN, uso de técnicas `fwht128` y `tcq=16`. La decodificación especulativa se cubre con DFlash-2 integrado en el mismo `.rad`, configurado con un árbol (`GLIMMER_RAD_TREE=1`) y cadena (`GLIMMER_RAD_CHAIN=1`). Se reporta además validación KLD frente al BF16 intacto en 7 dominios fuera de distribución (27,422 posiciones, cola exacta en fp64).

## Capacidades

- Generación de texto y razonamiento multimodal (`image-text-to-text`) con torre de visión cuantizada.
- Generación de código: los benchmarks reportados cubren C++, Python y Go, incluidos repositorios con condiciones de carrera (`go test -race`) y recursión mutua.
- Modo de razonamiento `EfficientThink` con selección de esfuerzo (`reasoning_effort: medium` recomendado).
- Decodificación especulativa con DFlash-2 para mayor throughput (pico reportado de 371 tokens/s en RX 9070 XT).
- Contexto largo: hasta 768K con KV `i4r` y 512K con `i6r` (3× paralelo).
- Soporte probabilístico de llamadas a herramientas en el rango sin cambios top-1 (`0` flips seguros en p ≥ 0.99) según los datos de KLD reportados.
- Capacidades multilingües limitadas a inglés y chino.
- Receta exacta de conversión (`rad-convert`) y plantilla de chat (`muse15.jinja`) incluidas.

## Casos de uso

- Sustitución local de un modelo de 30B en GPUs AMD de 16 GB: la build está optimizada para RDNA4 (RX 9070 XT) con 12.31 GiB de VRAM estática y 0 swap; funciona en Linux con el motor Radiance `v2.13.0` y ROCm/HIP `gfx1201`.
- Programación asistida en repositorios grandes: con ventana de hasta 512K/768K y un pico medido de 371 tokens/s (DFlash-2), puede sostener sesiones de refactorización con el contexto completo del proyecto enrutado en la misma GPU.
- Agentes de programación multi-paso: la validación `infra-code-v1` y `deep-eng-v2` muestra que el modelo mantiene calidad en tareas de ~16K tokens con coste de tokens reducido un 18.4%, útil en bucles agénticos donde el gasto de tokens impera.
- Análisis de imágenes junto a texto: la torre de visión en RAM permite descripción y razonamiento sobre capturas o diagramas sin restar VRAM al modelo de lenguaje, siempre que se priorice la memoria del host.
- Compresión de contexto en documentación técnica: los 768K con KV `i4r` permiten cargar corpora extensos (por ejemplo, specs y manuales) en una sola sesión; la precisión exacta decae pasados ~400K, por lo que conviene reservar el extremo de la ventana a material recuperable.
- Infraestructura de evaluación offline: la build incluye recipe de conversión, configuraciones de servidor YAML y checksums SHA256; sirve como base reproducible para evaluaciones en hardware consumer AMD en lugar de depender de GPUs de 24 GB o más.

## Benchmarks y rendimiento

Resultados medidos en AMD RX 9070 XT 16 GB con Radiance `v2.13.0` (+ parches `#1675`/`#1657`), comparados con la build anterior de `dannybastos` (`i8head`, `16.61 GiB`):

| Metrica | `dannybastos` `i8head` | Esta build (`16.66 GiB`) | Delta |
|---|---:|---:|---:|
| VRAM estatica / swap | 12.07 GiB / 0 MiB | 12.31 GiB / 0 MiB | +0.24 GiB |
| Contexto maximo (3× paralelo, vision en RAM) | 548K (`i6r`) / 812K (`i4r`) | 512K (`i6r`) / 768K (`i4r`) | -25K a -44K |
| Perplejidad en datos retenidos (C++/Py + WikiText-2) | 5.0888 (codigo 3.8286, WT2 9.5560) | 5.0204 (codigo 3.7735, WT2 9.4476) | -1.34% (-1.44% en codigo) |
| `infra-code-v1` (T=1.0, medium, 16K) | 100/100, 18,844 tok, 102.7 s | 100/100, 15,383 tok, 86.0 s, 371 t/s pico | -18.4% tokens, -16.3% tiempo |
| `deep-eng-v2` (6 repos Go/Python, omp) | 95/100 (4/6 perfectos, 53/55 checks) | 100/100 (6/6 perfectos, 55/55 checks) | +5 puntos |

Validación adicional de KLD frente a `nerkyor/Muse-Glimmer-1.5-30B-Coder393-EfficientThink` BF16 en 7 dominios fuera de distribución (27,422 posiciones, top-256 más cola exacta en fp64):

| Configuracion KV | KL media | KL mediana | Top-1 | Ratio PPL | Comparativa frente a `dannybastos` BF16 |
|---|---:|---:|---:|---:|---:|
| `bf16` (solo pesos cuantizados) | 0.03832 | 0.001575 | 94.81% | x1.0336 | -34.3% KL media, -56.5% mediana, 7/7 dominios |
| `i6r` en produccion (524K) | 0.03920 | no disponible | no disponible | no disponible | +0.00088 por KV |
| `i4r` en produccion (786K) | 0.04354 | no disponible | no disponible | no disponible | -25.3% frente a BF16 de `dannybastos` |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible. También se menciona una validación preliminar completa `n=88` de OpenEvals Terminal-Bench 2.1 (harborframework/terminal-bench-2.1@3e235df, Pi, xhigh, timeout 2.5×, 262K ctx, 0 errores de infraestructura) cuyo resultado numérico no está disponible en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada: 12.31 GiB estáticos en RX 9070 XT 16 GB con 0 MiB de swap; el archivo `.rad` ocupa 16.66 GiB en disco.
- GPU soportadas: AMD RDNA4 (RX 9070 XT con `gfx1201`), RDNA3 y otras compatibles con HIP en Linux; no hay soporte documentado para NVIDIA en este formato (motor Radiance es exclusivo de ROCm/HIP en la información disponible).
- VRAM mínima práctica: 16 GB para `i6r` a 512K o `i4r` a 768K con 3 slots paralelos y visión en RAM; sin los parches `turbo-2.13` y `rotkv-2.13`, el contexto máximo con KV `i8` en v2.13.0 baja a ~425K en un slot.
- RAM del host recomendada: al menos 1.65 GiB extra para la torre de visión (INT8) y ~206.9 MiB si se activa `RADIANCE_GLIMMER_SELECTOR_GTT=1`.
- Opciones de despliegue: motor Radiance v2.13.0 (`libr4d`) con las configuraciones YAML incluidas (`glimmer-radiance-655k-i6r.yaml`, `glimmer-radiance-976k-i4r.yaml`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput medidos: 371 tokens/s pico en `infra-code-v1` (T=1.0, medium, 16K) y 86.0 s para la suite completa frente a 102.7 s de la build anterior.
- Parámetros de muestreo recomendados: `temperature 1.0`, `top_p 0.95`, `top_k 64`, `min_p 0.0`, `reasoning_effort medium`.
- Variables de entorno recomendadas en tarjetas de 16 GB: `ROCR_VISIBLE_DEVICES=0`, `RADIANCE_GLIMMER_SELECTOR_GTT=1`, `GLIMMER_RAD_TREE=1`, `GLIMMER_RAD_CHAIN=1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build: `Muse-Glimmer-1.5-30B-Coder393-IQ4R-S-V4-Calib` (16.66 GiB) | 30B | 512K (`i6r`) / 768K (`i4r`) | PPL 5.0204; KL media 0.03832 vs BF16; 371 t/s pico | Apache 2.0 | Hugging Face, formato Radiance |
| `dannybastos/Muse-Glimmer-1.5-30B-IQ4R-S-V4-DFlash2-Radiance` (16.61 GiB) | 30B | 548K (`i6r`) / 812K (`i4r`) | PPL 5.0888; `infra-code` 18,844 tok y 102.7 s; KL media 0.05828 | Apache 2.0 (base) | Hugging Face, Radiance |
| Build upstream de `nerkyor` (`Muse-Glimmer-1.5-30B-Coder393-EfficientThink`) | 30B | no disponible | BF16 de referencia para KLD | Apache 2.0 | Hugging Face, Radiance (22.61 GiB) |
| `meta-models/Muse-Glimmer-1.5-30B` (modelo original) | 30B | no disponible | no disponible | Apache 2.0 (según repo) | Hugging Face |

Esta build sacrifica entre 25K y 44K de contexto máximo respecto a `dannybastos` a cambio de menor KL, mayor calidad en `deep-eng-v2` y menor coste de tokens. La build de `nerkyor` solo cabe en GPU de 24 GB o más.

## Limitaciones y advertencias

- Solo funciona con el motor Radiance en Linux con ROCm/HIP (`gfx1201` o equivalentes); no es utilizable con vLLM, llama.cpp, Ollama ni TGI.
- Los parches `turbo-2.13.patch` y `rotkv-2.13.patch` son necesarios para alcanzar 512K/768K con 3 slots paralelos; sin ellos, el contexto máximo baja a ~425K.
- La recuperación exacta de contexto largo se degrada por encima de ~400K tokens en las 13 capas NoPE densas, igual que en el modelo original.
- Los idiomas soportados son solo inglés y chino; el español no figura entre los idiomas del modelo.
- Requiere variables de entorno específicas en tarjetas de 16 GB y al menos 1.65 GiB de RAM del host para la torre de visión; sin ella el pipeline multimodal queda desactivado.
- Es una cuantización IQ4R: aunque se han medido KLD (`0.03832` medio, `0.001575` mediano), hay pérdida frente al BF16 original y riesgo mayor de alucinación en tareas matemáticas y de recuperación exacta.
- La licencia Apache 2.0 se declara en el repo, pero debe verificarse en la tarjeta de los modelos base (`meta-models/Muse-Glimmer-1.5-30B` y `nerkyor`) antes de uso comercial, porque los datos heredados de terceros pueden tener condiciones adicionales.
- Los resultados de la evaluación preliminar completa `n=88` de Terminal-Bench 2.1 no están disponibles; no se deben extrapolar los números parciales.
- No hay evidencia publicada de rendimiento fuera de RX 9070 XT; otras GPUs AMD pueden comportarse de forma distinta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/eumesmobernas/Muse-Glimmer-1.5-30B-Coder393-IQ4R-S-V4-Calib-Radiance
- Modelo base post-entrenado: https://huggingface.co/nerkyor/Muse-Glimmer-1.5-30B-Coder393-EfficientThink
- Dataset de calibración GPTQ: https://huggingface.co/datasets/gostar77/muse-glimmer-1.5-30b-iq6r-v4-calibration
- Build previa de referencia: https://huggingface.co/dannybastos/Muse-Glimmer-1.5-30B-IQ4R-S-V4-DFlash2-Radiance
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Parches y scripts de build: https://github.com/bernardolsp/rx-9070-xt-local-ai/tree/main/patches
- Scripts de cuantización personalizada: https://github.com/bernardolsp/rx-9070-xt-local-ai/tree/main/patches/custom-quants
