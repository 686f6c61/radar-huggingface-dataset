# cukrus/redline-tiny-npu

## Resumen

redline-tiny-npu es un repositorio de programas compilados para la NPU AMD XDNA2 (arquitectura Strix) que permiten ejecutar el modelo de difusion Qwen-Image-2.1-Turbo para edicion fotografica y generacion texto-a-imagen sobre el NPU integrado en portatiles con Ryzen AI. Lo desarrolla el autor independiente cukrus y no contiene pesos del modelo: es un paquete de artefactos de ejecucion (ficheros ELF fusionados, xclbin, flujos de instrucciones y metadatos) que el instalador de la aplicacion redline-tiny descarga y verifica contra un manifiesto de sumas SHA-256.

El interes tecnico del repositorio esta en el trabajo de compilacion: el pipeline completo de Qwen-Image-2.1-Turbo (codificador de texto Qwen3-VL-8B, transformer de difusion DiT y decodificador VAE) se ha troceado y mapeado a los 32 nucleos AIE de la NPU, con ELF fusionados que ejecutan cada etapa en un unico contexto de hardware y evitan cambios de contexto entre kernels. Es un ejemplo poco habitual de despliegue de un modelo generativo de imagen multimodal sobre aceleradores NPU de consumo en Windows, en lugar de GPU.

El repositorio ocupa 0,4 GB y esta publicado bajo licencia Apache-2.0, pero esa licencia cubre unicamente los programas compilados y los kernels, no el modelo subyacente: Qwen-Image-2.1-Turbo se distribuye bajo Qwen Research License, restringida a uso no comercial. Cualquier uso en produccion debe tener en cuenta esa separacion de licencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Programas compilados para NPU AMD XDNA2 (32 nucleos AIE); ejecutan un pipeline de difusion con codificador de texto Qwen3-VL-8B, DiT y VAE |
| Parametros totales | no disponible (los pesos no estan en el repositorio; dependen de Qwen-Image-2.1-Turbo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica en el sentido de contexto de texto; la atencion del DiT lee el numero de claves validas en tiempo de ejecucion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 para los programas; el modelo base Qwen-Image-2.1-Turbo usa Qwen Research License (solo uso no comercial) |
| Formato de pesos | No contiene pesos. Artefactos: `final.xclbin`, `insts.bin`, `meta.json`, ELF fusionados (`.elf`), `vae_dec.json`, `manifest.json` |
| Tamano del repositorio | 0,4 GB |
| Toolchain de compilacion | mlir-aie v1.4.4 (IRON), Peano / llvm-aie 22.0.0.2026092101 |
| Target de hardware | `npu2`: XDNA2 (Strix), 32 nucleos AIE |
| Hardware probado | Ryzen AI 9 HX 375 y Ryzen AI 7 350, driver NPU 32.0.20102 |

## Arquitectura y entrenamiento

Este repositorio no entrena ningun modelo: es un artefacto de compilacion y empaquetado. El modelo que ejecuta, Qwen-Image-2.1-Turbo, es un modelo de difusion para generacion y edicion de imagenes desarrollado por Qwen, con un codificador de texto basado en Qwen3-VL-8B (torre de vision y modelo de lenguaje), un transformer de difusion (DiT) y un decodificador VAE. Los detalles de entrenamiento, numero de tokens y composicion del dataset corresponden a la model card de Qwen-Image-2.1-Turbo y no se recogen en la informacion disponible.

La innovacion del repositorio esta en el particionado y la compilacion para la NPU. El codificador de texto se divide en 47 programas (9 de ellos, con sufijo `*-m2560*`, sirven para prompts de dos fotografias). El DiT se agrupa en ELF fusionados: uno para el paso 1 de una edicion (`merged/dit_step1_v7.elf`), otro para los pasos 2 a 8 (`merged/dit_cached_v7.elf`) y dos adicionales para ediciones con dos fotografias de referencia. La generacion texto-a-imagen usa 24 programas con la atencion calculada una vez por cada bucket de longitud de prompt. El decodificador VAE se empaqueta como un ELF fusionado con 20 kernels y una secuencia de ejecucion por forma de tensor, con 64 programas separados como alternativa.

El trabajo de optimizacion mas relevante es la reduccion de tamano de los ELF: la version 1.1 reescribe las configuraciones para que cada kernel declare solo su propio PDI y los reensambla con `aiebu-asm`, evitando que `aiecc` de mlir-aie v1.4.4 duplique el PDI de cada dispositivo en todos los kernels. Los ELF del DiT pasaron de 65 y 96 MB a 15 y 21 MB, y el del decodificador quedo en 7,7 MB, manteniendo los mismos bytes de PDI y codigo de control y, por tanto, la misma salida. La atencion lee en tiempo de ejecucion el numero de claves validas, de modo que un unico ELF sirve para cualquier longitud de prompt.

## Capacidades

- Edicion de imagenes guiada por instrucciones en lenguaje natural, ejecutada sobre la NPU del portatil.
- Generacion texto-a-imagen a partir de prompts, con atencion precalculada por bucket de longitud de prompt.
- Edicion con dos fotografias de referencia, mediante los ELF especificos `dit_step1_2ref.elf` y `dit_cached_2ref.elf`.
- Codificacion de texto y vision a traves de Qwen3-VL-8B, lo que aporta comprension de la imagen de entrada y del prompt.
- Ejecucion en un unico contexto de hardware por etapa del DiT, sin cambios de contexto entre kernels de un mismo paso.
- Verificacion de integridad de todos los ficheros mediante `manifest.json` (tamano y SHA-256).
- Reconstruccion reproducible de cada programa a partir de `meta.json` y de las fuentes en `kernels/`.
- No expone tool calling, function calling, modo agente ni capacidades de audio en la informacion disponible.

## Casos de uso

- Retoque fotografico local en portatil: el usuario aplica instrucciones en lenguaje natural sobre una fotografia y el pipeline completo (codificador de texto, DiT y VAE) se ejecuta en la NPU, sin enviar la imagen a la nube y sin ocupar la GPU integrada.
- Generacion de imagenes en movilidad: con 0,4 GB de programas y pesos empaquetados en el equipo por el instalador, es viable crear ilustraciones o bocetos en un portatil Ryzen AI sin conexion a internet.
- Edicion con dos referencias: composicion de una persona u objeto de una segunda fotografia en la imagen principal, usando los ELF de dos referencias cargados solo cuando la operacion lo requiere.
- Prototipado de aplicaciones de imagen sobre NPU: desarrolladores que quieran evaluar el rendimiento real de XDNA2 en un modelo de difusion pueden usar el repositorio y la aplicacion redline-tiny como referencia de particionado y de compilacion con mlir-aie.
- Investigacion en compilacion para aceleradores: los `meta.json`, las fuentes de `kernels/` y la documentacion de `docs/BUILDING.md` permiten reproducir exactamente cada programa y estudiar tecnicas como la reescritura de PDI con `aiebu-asm`.
- Flujos de trabajo con requisitos de privacidad: al ejecutarse en local sobre la NPU, encaja en entornos donde las imagenes no pueden salir del dispositivo, como documentacion medica o material interno de empresa, siempre que se respete la licencia del modelo base.
- Demostraciones y benchmarks de eficiencia energetica: la NPU permite ejecutar el modelo con un consumo inferior al de una GPU dedicada, util para comparar latencia y consumo en portatiles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una galeria y benchmarks en el Space `cukrus/redline-tiny`, pero no incluye cifras concretas de latencia, throughput ni calidad de imagen.

## Requisitos de hardware

- NPU AMD XDNA2 (Strix) con 32 nucleos AIE; probado en Ryzen AI 9 HX 375 y Ryzen AI 7 350 con driver NPU 32.0.20102.
- Sistema operativo Windows en portatil, segun la descripcion de la aplicacion redline-tiny.
- VRAM: no aplica directamente, ya que la inferencia se ejecuta en la NPU; no se especifica el consumo de memoria del sistema ni el reparto entre NPU y RAM.
- No se indica compatibilidad con GPU dedicadas ni con GPU integradas; el paquete esta compilado especificamente para `npu2`.
- Despliegue mediante el instalador de redline-tiny, que descarga el repositorio, verifica los ficheros con `manifest.json` y empaqueta los pesos oficiales de Qwen-Image-2.1-Turbo para la NPU del equipo.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; el formato de artefactos (ELF, xclbin) es especifico de la NPU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han encontrado en la informacion proporcionada paquetes comparables de programas NPU para modelos de difusion de imagen, ni datos de rendimiento que permitan una comparacion con alternativas.

## Limitaciones y advertencias

- El repositorio no contiene pesos: sin el instalador de redline-tiny y sin descargar Qwen-Image-2.1-Turbo, los programas no son utiles por si solos.
- Dependencia estricta de hardware: solo funciona en NPU AMD XDNA2 (Strix) con la version de driver indicada; no hay soporte para otras NPU, GPU o CPU.
- Licencia del modelo base: Qwen-Image-2.1-Turbo esta bajo Qwen Research License, restringida a uso no comercial. La licencia Apache-2.0 del repositorio no habilita el uso comercial del pipeline completo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y lo mantiene un autor individual; no hay garantia de soporte ni de mantenimiento a largo plazo.
- No se documentan sesgos, tasas de alucinacion visual ni limitaciones de idioma del modelo subyacente en la informacion disponible.
- La calidad de la edicion depende del modelo Qwen-Image-2.1-Turbo y de su empaquetado para NPU; no se publican metricas que permitan verificarla.
- Algunas partes de los kernels GEMM derivan de ejemplos de mlir-aie de AMD (Apache-2.0 WITH LLVM-exception), lo que conviene revisar si se redistribuyen los artefactos.
- Los ELF fusionados dependen de la reescritura de PDI con `aiebu-asm`; cambios de version del toolchain o del driver pueden requerir recompilacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cukrus/redline-tiny-npu
- Aplicacion, instalador y fuentes de kernels: https://github.com/Cukrus-directive/redline-tiny
- Documentacion de compilacion: https://github.com/Cukrus-directive/redline-tiny/blob/main/docs/BUILDING.md
- Galeria, benchmarks y explicacion tecnica (Space): https://huggingface.co/spaces/cukrus/redline-tiny
- Modelo base Qwen-Image-2.1-Turbo: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- Proyecto de referencia xdna2-npu-experiments: https://github.com/ghost-intuit/xdna2-npu-experiments
- Toolchain mlir-aie de AMD: https://github.com/Xilinx/mlir-aie
