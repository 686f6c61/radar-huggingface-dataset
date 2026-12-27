# kindlingai/hy4.1-flash-exlr8

## Resumen

Hy4.1-flash-exlr8 es una cuantizacion multi-ancho del modelo multimodal tencent/Hy4.1-flash, publicada por kindlingai en formato propietario `exlr8-v4` para su runtime Tessera. El modelo base es un transformer decoder-only de 42 capas con arquitectura MoE en 41 de ellas (512 expertos enrutados mas 1 compartido por capa), torre de vision nativa en BF16, un drafter DFly2 integrado para decodificacion especulativa y cuatro tablas de embeddings Engram almacenadas en NVMe.

La relevancia de esta publicacion radica en que comprime un modelo MoE de gran tamano hasta huellas de servicio de 39,38 GiB (manifiesto `k1p5`, 1,50 bpW) o 91,27 GiB (`k4p5`, 4,50 bpW), lo que permite ejecutarlo en una sola GPU de 48-128 GB o en un DGX Spark. El repositorio completo ocupa 397,57 GiB, pero `tesserax` descarga solo los shards correspondientes al manifiesto y al ancho de tensor-parallel seleccionados.

La licencia es la Tencent Hy License 1.0, heredada del modelo base, y los idiomas declarados son ingles y chino. La cuantizacion preserva intactos los pesos densos (atencion, embeddings, lm_head, normas), la torre de vision y el drafter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only MoE (42 capas: L0 densa + L1-L41 MoE) con torre de vision nativa y drafter DFly2 integrado |
| Parametros totales | no disponible (512 expertos enrutados + 1 compartido por capa MoE; el conteo agregado no se publica) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los ejemplos de dimensionado usan ctx=4096 con slots=4) |
| Tipos de cuantizacion | EXLR8-v4 trellis multi-ancho (1,50 a 4,50 bpW en expertos); FP8-E4M3FN + BF16-scale en Engram; BF16/F32 en densos |
| Idiomas soportados | en, zh |
| Licencia | Tencent Hy License, Version 1.0 (identificador `other`) |
| Formato de pesos | safetensors alineados a 64 KiB (`exlr8-v4`) con checksums XXH64 por unidad y `SHA256SUMS`; rowstores NVMe para Engram |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4.1-flash (revision `0db369642c550cab91645d0c4a6bc1739da2ac0c`) emplea 42 capas de decoder, con la capa L0 densa y las capas L1 a L41 en configuracion MoE con 512 expertos enrutados y 1 experto compartido por capa. Ademas integra una torre de vision en BF16, un drafter DFly2 incorporado para decodificacion especulativa y cuatro tablas de embeddings Engram en las capas L001, L011, L021 y L031.

Esta publicacion no reentrena el modelo: es una derivada cuantizada. Los expertos enrutados y compartidos se convierten a shards trellis `exlr8-v4` con manifiestos uniformes (`k1p5`, `k2`, `k2p5`, `k3`, `k4`, `k4p5`) y de ancho mixto (`bit225`, `bit250`, `bit325`, `bit350`). Los pesos densos, la torre de vision y el drafter se empaquetan sin cambios en BF16/F32, y las tablas Engram se transforman en rowstores NVMe en FP8-E4M3FN con escalas BF16 que se transmiten desde disco durante la inferencia. El tokenizer, la plantilla de chat, la configuracion del procesador y la licencia se conservan del upstream.

## Capacidades

- Generacion de texto conversacional multimodal (pipeline `image-text-to-text`): acepta imagenes y texto como entrada.
- Razonamiento y generacion en ingles y chino.
- Decodificacion especulativa nativa mediante el drafter DFly2 incluido.
- Memoria externa mediante las cuatro tablas Engram alojadas en NVMe, que se transmiten bajo demanda.
- Seleccion de precision por manifiesto: desde 1,50 bpW hasta 4,50 bpW en los expertos enrutados, con opciones de ancho mixto.
- Verificacion de integridad por archivo y por repositorio (XXH64 y SHA256SUMS).
- Soporte de tool calling, agentes, vision detallada o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional multimodal en una sola GPU: con el manifiesto `k1p5` (39,38 GiB de pesos servidos) el modelo cabe en una GPU de 48-64 GB o en memoria unificada, permitiendo conversaciones con imagenes en entornos de un solo nodo.
- Analisis de documentos con imagenes en despliegues de 96 GB: usando `bit350` o `k4` (73,97-82,62 GiB) sobre una RTX PRO 6000 o un DGX Spark de 128 GB se obtiene mayor fidelidad numerica en los expertos enrutados.
- Investigacion sobre cuantizacion extrema de MoE: los diez manifiestos permiten medir el impacto de 1,50 a 4,50 bpW sobre el mismo modelo base sin reentrenar.
- Evaluacion de decodificacion especulativa: el drafter DFly2 va incluido, por lo que sirve para estudiar latencia y tasa de aceptacion en generacion autoregresiva.
- Experimentos con memoria externa: las tablas Engram en NVMe permiten probar arquitecturas que desacoplan embeddings del peso en VRAM, utiles en entornos con almacenamiento rapido y VRAM limitada.
- Despliegue en DGX Spark de 128 GB: los manifiestos `bit250` a `k4p5` (59,04-93,63 GiB de necesidad total con ctx=4096 y 4 slots) estan dimensionados especificamente para este equipo.
- Integracion en pipelines propios con Tessera: la API `tesserax serve` y las comprobaciones `tesserax size` y `sha256sum -c SHA256SUMS` permiten automatizar despliegues verificados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM segun manifiesto (pesos servidos / necesidad total con ctx=4096 y 4 slots):
  - `k1p5` (1,50 bpW): 39,38 GiB / 41,74 GiB, objetivo GPU o UMA de 48-64 GB.
  - `k2` (2,00 bpW): 48,02 GiB / 50,39 GiB, objetivo 64-96 GB.
  - `bit225` (2,25 bpW): 52,35 GiB / 54,71 GiB, objetivo 64-96 GB.
  - `bit250` y `k2p5` (2,50 bpW): 56,67 GiB / 59,04 GiB, RTX PRO 6000 de 96 GB o DGX Spark de 128 GB.
  - `k3` (3,00 bpW): 65,32 GiB / 67,69 GiB, RTX PRO 6000 de 96 GB o DGX Spark de 128 GB.
  - `bit325` (3,25 bpW): 69,65 GiB / 72,01 GiB, RTX PRO 6000 de 96 GB o DGX Spark de 128 GB.
  - `bit350` (3,50 bpW): 73,97 GiB / 76,34 GiB, RTX PRO 6000 de 96 GB o DGX Spark de 128 GB.
  - `k4` (4,00 bpW): 82,62 GiB / 84,98 GiB, RTX PRO 6000 de 96 GB o DGX Spark de 128 GB.
  - `k4p5` (4,50 bpW): 91,27 GiB / 93,63 GiB, DGX Spark de 128 GB o multi-GPU.
- GPU recomendadas segun la model card: RTX PRO 6000 de 96 GB y DGX Spark de 128 GB para los manifiestos medios y altos; GPUs de 48-64 GB o memoria unificada para `k1p5`.
- Cabe en GPU de consumo: no hay manifiesto que baje de 39,38 GiB de pesos servidos, por lo que no cabe en GPUs consumer de 24 GB; la model card no menciona opciones de consumo.
- Opciones de despliegue: exclusivamente el runtime `tesserax` (`tesserax serve`) del proyecto Tessera; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: el repositorio completo ocupa 397,57 GiB, de los cuales 304,39 GiB son expertos, 78,68 GiB Engram y 14,50 GiB densos; `tesserax` descarga solo los shards necesarios para el manifiesto elegido, y las tablas Engram se transmiten desde NVMe.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kindlingai/hy4.1-flash-exlr8 | MoE 42 capas, 512+1 expertos por capa; totales no disponible | no disponible | sin benchmarks publicados | Tencent Hy License 1.0 | Hugging Face, formato `exlr8-v4` para Tessera |
| tencent/Hy4.1-flash (base) | mismo modelo en BF16 | no disponible | sin datos en la informacion proporcionada | Tencent Hy License 1.0 | Hugging Face |
| Alternativas de terceros de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no declara sesgos conocidos; el entrenamiento del modelo base no se detalla en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; no hay evaluaciones publicadas.
- Contexto: la longitud efectiva no esta disponible; los unicos datos de dimensionado asumen ctx=4096 y 4 slots, lo que sugiere que el despliegue practico en un solo equipo esta limitado a esa ventana.
- Idiomas: solo ingles y chino; no se declara soporte de castellano ni de otros idiomas.
- Licencia: Tencent Hy License 1.0, con terminos propios que hay que consultar en el archivo LICENSE antes de cualquier uso comercial; la model card solo declara el identificador `other` y remite al texto de licencia.
- Dependencia total del runtime Tessera: el formato `exlr8-v4` es propietario y no se documenta conversion a GGUF ni compatibilidad con motores estandar.
- Requisitos de disco y NVMe: las tablas Engram (78,68 GiB) se transmiten desde almacenamiento, por lo que el rendimiento dependera de la velocidad del SSD y del ancho de banda de E/S.
- Valores de bpW muy bajos (`k1p5`, 1,50 bpW) implican una compresion agresiva de los expertos enrutados cuy impacto en calidad no esta medido en la informacion disponible.
- El repositorio no esta afiliado ni respaldado por Tencent, segun la propia model card.
- Repositorio recien creado (27 de diciembre de 2026) con 0 descargas y 0 likes; sin evidencia de uso en produccion.
- La cuantizacion no modifica la torre de vision ni el drafter, pero tampoco se documenta si la calidad multimodal se ha validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kindlingai/hy4.1-flash-exlr8
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Runtime Tessera: https://github.com/kindlingai/tessera
- Licencia Tencent Hy License 1.0: archivo LICENSE dentro del repositorio del modelo (`https://huggingface.co/kindlingai/hy4.1-flash-exlr8/blob/main/LICENSE`)
