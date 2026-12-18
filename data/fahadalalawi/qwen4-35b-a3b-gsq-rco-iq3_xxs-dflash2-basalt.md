# FahadAlAlawi/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-DFlash2-Basalt

## Resumen

Este repositorio contiene un pack en formato Basalt (`.basalt`, versión 2) del modelo Qwen4-35B-A3B, una arquitectura MoE de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos. El pack ha sido generado por el usuario FahadAlAlawi a partir de la cuantización IQ3_XXS publicada por ISTA-DASLab y del drafter DFlash2 de RadixArk, y está orientado al motor Basalt-RTX40 (GPUs de la serie RTX 40, sm_89). No es una versión oficial de Qwen, ISTA-DASLab ni RadixArk: se trata de una conversión local para evaluar el formato Basalt y su motor de inferencia.

El pack incluye la tabla PLE (per-layer token embedding / n-gram) en BF16 tal cual se almacena en el GGUF original, los expertos en IQ3_XXS sin recuantizar y una sección `dflash2` con el drafter para decodificación especulativa. Se ha convertido en modo solo texto (`--no-vision`), por lo que no incluye secciones de visión ni de MTP; el bloque `blk.40.nextn.*` del GGUF se descarta y el único drafter es DFlash2. El paquete ocupa 58,8 GB y consta de 13 secciones verificables mediante hashes por sección.

Su relevancia es acotada: no aporta mejoras de calidad respecto al modelo base, sino un artefacto reproducible y verificado para probar el formato Basalt v2 con decodificación especulativa en hardware RTX 40. Cualquier evaluación de capacidades debe remitirse al modelo original Qwen4-35B-A3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos); detalles internos no disponibles |
| Parametros totales | 35B (según nombre del modelo; desglose no disponible) |
| Parametros activos | A3B, aproximadamente 3B (según nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_XXS (expertos, heredado del GGUF ISTA-DASLab); PLE en BF16; proyecciones del drafter y matrices QSA en Q8_0; resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt v2 (`.basalt`), 13 secciones, 58.768.305.671 bytes; SHA-256 `8fa1b2ef5755e7ad522401831398ec290767a5787f05397a47ab9a17985eecfb` |
| Modelo base | Qwen/Qwen4-35B-A3B; cuantización intermedia ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF |
| Drafter | RadixArk/Qwen4-35B-A3B-Dflash2 (sección `dflash2` adjunta) |
| Motor de destino | Basalt-RTX40 v0.3.10 (sm_89, RTX 40) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35.000 millones de parámetros totales y unos 3.000 millones activos por token, según indica su nomenclatura. La cuantización GSQ-RCO de ISTA-DASLab almacena los expertos en IQ3_XXS y mantiene una tabla PLE (per-layer token embedding / n-gram) en BF16, que en este pack se conserva byte a byte en la sección `gguf` y debe servirse con `--ple-io direct`. No se ha realizado ningún entrenamiento ni ajuste fino durante la conversión: los pesos proceden de los artefactos fijados por revisión (ISTA-DASLab `5ad37d06…`, RadixArk `162f0a55…`).

La innovación técnica de este pack es la integración de un drafter DFlash2 de RadixArk en la sección `dflash2` para decodificación especulativa (`--drafter dflash2`, por ejemplo `--spec 8`). Durante la conversión se redondean a Q8_0 las proyecciones del drafter (fc, q/k/v/o de self-attention y gate/up/down del MLP) y 20 matrices QSA `attn_k`/`attn_v`/`output` del modelo base, que se guardan en un fichero lateral. El bloque `blk.40.nextn.*` (MTP) del GGUF se elimina, de modo que DFlash2 es el único mecanismo de especulación. La verificación del proceso comprueba 1022 tensores con 0 diferencias frente al GGUF de origen.

## Capacidades

- Generación de texto en modo solo texto; las secciones de visión se han eliminado (`--no-vision`, servir con `--vision off`).
- Razonamiento, código y matemáticas: capacidades heredadas del modelo base Qwen4-35B-A3B, no documentadas en esta ficha.
- Decodificación especulativa mediante el drafter DFlash2 adjunto, con ganancia de latencia potencial en el motor Basalt-RTX40.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.
- Tabla PLE (n-gram) en BF16 para el motor Basalt, con carga directa (`--ple-io direct`).

## Casos de uso

- Evaluación del formato Basalt v2: este pack sirve para validar el pipeline de conversión `tools/convert/convert.py`, la verificación de 1022 tensores y la reproducibilidad por hashes de sección en un entorno controlado.
- Pruebas de decodificación especulativa con DFlash2 en RTX 40: permite medir el impacto de `--spec 8` y del drafter adjunto sobre throughput y latencia frente a decodificación autoregresiva estándar en GPUs sm_89.
- Benchmarking de cuantización IQ3_XXS en MoE de 35B: al conservar los expertos sin recuantizar y la PLE en BF16, es un artefacto estable para comparar calidad frente a otras cuantizaciones del mismo modelo base.
- Despliegue local en estaciones con RTX 40 de gran VRAM: el pack de 58,8 GB puede cargarse en configuraciones con 64 GB o más de memoria (por ejemplo, RTX 4090 en configuraciones multi-GPU o RTX 6000 Ada), siempre que el motor Basalt-RTX40 esté disponible.
- Reproducción de artefactos en investigación: los hashes de las 12 secciones no-`meta` son invariantes entre reconversiones, lo que permite auditar procedencia y detectar alteraciones en pipelines de publicación de modelos.
- Integración en flujos de solo texto: al excluir visión y MTP, reduce secciones y simplifica el servicio en tareas de generación textual donde no se requiere entrada multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el pack ocupa 58,8 GB en disco; la carga en memoria requiere al menos esa cifra más overhead del motor y del contexto KV, por lo que se recomienda un mínimo práctico de 64 GB de VRAM.
- GPU recomendadas: RTX 40 series (sm_89) según el motor de destino Basalt-RTX40; configuraciones multi-GPU con RTX 4090 (24 GB cada una, al menos 3 unidades) o GPUs profesionales RTX 6000 Ada (48 GB, al menos 2 unidades).
- No cabe en una única GPU de consumo de 24 GB ni en 32 GB; sí en configuraciones multi-GPU o en GPUs de 80 GB (A100/H100) si el motor Basalt soportara esas arquitecturas, dato no disponible.
- Opciones de despliegue: motor Basalt-RTX40 v0.3.10 con `--name qwen4`, `--ple-io direct`, `--vision off`, `--drafter dflash2` y `--spec 8`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI para este formato `.basalt`.
- Latencia y throughput: no disponibles; dependen del motor y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (Qwen4-35B-A3B Basalt IQ3_XXS + DFlash2) | 35B totales / ~3B activos | no disponible | Basalt v2 | Apache-2.0 | HF, 0 descargas, 0 likes |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / ~3B activos | no disponible | safetensors (original) | Apache-2.0 | HF oficial |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / ~3B activos | no disponible | GGUF (IQ3_XXS + PLE BF16) | Apache-2.0 | HF |
| RadixArk/Qwen4-35B-A3B-Dflash2 | drafter | no disponible | safetensors | Apache-2.0 | HF |

La diferencia frente a las alternativas no está en parámetros ni en licencia, sino en el formato: este pack es el único en Basalt v2 con drafter DFlash2 integrado, y está restringido al motor Basalt-RTX40.

## Limitaciones y advertencias

- No es una versión oficial de Qwen, ISTA-DASLab ni RadixArk; cualquier incidencia debe atribuirse a la conversión local, no a los autores originales.
- Solo texto: no incluye visión ni MTP; servir con `--vision off` y sin esperar capacidades multimodales.
- El SHA-256 del fichero completo no es reproducible entre reconversiones porque la sección `meta` incluye un sufijo temporal aleatorio; solo los hashes por sección son invariantes.
- La cuantización IQ3_XXS es agresiva y puede degradar calidad frente al modelo en BF16; no se aportan benchmarks que cuantifiquen la pérdida.
- Requiere el motor Basalt-RTX40 v0.3.10 y hardware sm_89; no hay soporte documentado en otros motores, lo que limita la portabilidad.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline declarado ni idiomas documentados; el soporte de la comunidad es inexistente.
- Riesgo de alucinación y sesgos: no evaluados en esta ficha; deben asumirse los del modelo base Qwen4-35B-A3B.
- Licencia Apache-2.0 permisiva para uso comercial, pero la responsabilidad de verificar la cadena de procedencia (tres repositorios fijados por revisión) recae en el usuario.

## Enlaces

- Repositorio del pack: https://huggingface.co/FahadAlAlawi/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-DFlash2-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización GSQ-RCO GGUF: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Ficheros de conversión incluidos en el repo: `convert/convert.sh`, `convert/section-shas.txt`, `SHA256SUMS.txt`, `LICENSE`
