# hyukudan/Inkling-2-Mini-strix-rot-lut46

## Resumen

Inkling-2-Mini-strix-rot-lut46 es un repositorio de artefactos de cuantización en formato rot-lut para el modelo Inkling 2 Mini y sus drafters, publicado por el usuario hyukudan dentro del proyecto strix-halo-engine-lab. No contiene un modelo completo listo para inferencia, sino tres paquetes sidecar (`.rotlut-pack`) que recodifican matrices de proyección de los checkpoints originales a 4 y 6 bits para su uso con el motor strix-halo-engine-lab sobre GPUs AMD Strix Halo (arquitectura `gfx1151`, ROCm/HIP).

El repositorio está pensado como material experimental de formato y codificador: el propio autor advierte que ninguno de los paquetes se ha ejecutado en un dispositivo con Inkling 2 Mini, que solo el pack del drafter DFlash2 tiene una ruta de motor que lo consuma (en una rama no fusionada con `main`) y que ningún pack cuenta con veredicto de calidad gate v2. Es, por tanto, relevante para desarrolladores que trabajan en cuantización de bajo nivel y decodificación especulativa sobre hardware AMD, no para usuarios finales que busquen un modelo desplegable.

El modelo base es thinkingmachines/Inkling-2-Mini (y su variante con drafter DFlash2 de incoai), ambos bajo licencia Apache-2.0. El tamaño del repo es de 1,1 GB, correspondiente a los tres packs más metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repo contiene packs de cuantización, no el modelo; el base se describe como transformer con drafter especulativo DFlash2 y módulo MTP) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Rot-lut 4 bits (g32) y 6 bits (g32); pesos originales en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.rotlut-pack` (contenedor propietario de strix-halo-engine-lab); checkpoints fuente en safetensors |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: recodifica pesos existentes. Concretamente, aplica una transformación rotacional seguida de una tabla de consulta (rot-lut) sobre matrices BF16 de los checkpoints de Inkling 2 Mini, generando imágenes de 4 o 6 bits con granularidad de grupo 32 (`rot-lut4-g32-v1` y `rot-lut6-g32-v1`). Cada pack registra el SHA-256 del fichero fuente y el loader rechaza cualquier otro contenido, lo que garantiza la integridad del binding checkpoint-pack.

Los tres packs son: `inkling2-dflash2-lut4` (46 matrices de proyección 2D del drafter DFlash2 con ancho de entrada múltiplo de 256, a 4 bits, 193 MiB, error relativo no declarado, tensores `candidate_selector` en BF16); `inkling2-mini-dense-head-lut46` (420 matrices a 6 bits, 721 MiB, con error relativo de peso del 0,047 %, cubre proyecciones de atención, controladores, router MoE y torre de visión); y `inkling2-mini-mtp-lut4` (30 matrices del `mtp.safetensors` a 4 bits, 157 MiB). El pack de 6 bits es rechazado en el arranque por el binding actual de la familia Inkling porque contiene entradas sin etapa declarada (por ejemplo `attn.attn_sink_proj.weight`, el router y la torre de visión).

La innovación técnica del ecosistema es el propio formato rot-lut y su integración con decodificación especulativa: el pack del drafter permite acelerar el drafting sin alterar los ids de salida, ya que el modelo objetivo verifica cada token propuesto.

## Capacidades

- El repositorio no expone capacidades de modelo directamente; las capacidades pertenecen al modelo base Inkling 2 Mini.
- Aceleración de decodificación especulativa mediante el pack del drafter DFlash2 (afecta a velocidad y tasa de aceptación, no a los tokens generados).
- Cuantización de proyecciones de atención, router MoE, controladores y torre de visión a 6 bits con error relativo del 0,047 %.
- Cuantización de proyecciones del módulo MTP (multi-token prediction) a 4 bits.
- Verificación de integridad criptográfica de packs mediante `strix-rot-lut-pack-build --inspect`.
- Soporte de ejecución en GPUs AMD Strix Halo vía ROCm/HIP con perfiles FAST, TURBO y EXACT.
- No se declaran capacidades de tool calling, agentes, multilingüismo ni visión para estos artefactos; deben consultarse en la model card del modelo base.

## Casos de uso

- Investigación en cuantización rot-lut: servir como referencia de implementación del formato `rot-lut4-g32-v1` y `rot-lut6-g32-v1` para quienes desarrollen codificadores o decodificadores compatibles.
- Aceleración de decodificación especulativa en Strix Halo: usar el pack del drafter DFlash2 con la opción `--dflash-rot-lut` para reducir el coste de las proyecciones del drafter durante el drafting, una vez fusionada la rama de integración.
- Validación de integridad de checkpoints: emplear los digests SHA-256 y la herramienta `--inspect` en pipelines de CI para garantizar que los pesos cuantizados corresponden exactamente al checkpoint declarado.
- Benchmarking de hardware AMD: medir latencia y throughput del drafter cuantizado frente a BF16 en `gfx1151` para caracterizar el rendimiento de ROCm en cargas de decodificación especulativa.
- Estudio de error de cuantización: analizar el impacto del error relativo del 0,047 % de la codificación a 6 bits en las matrices densas y de atención del modelo base.
- Desarrollo del binding MTP: utilizar el pack `inkling2-mini-mtp-lut4` como material de partida para implementar la futura ruta de motor que consuma packs rot-lut de MTP.
- Reproducibilidad de artefactos: reconstruir los packs a partir de los checkpoints fuente y comparar digests para auditar el proceso de codificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo declara el error relativo de peso del pack de 6 bits (0,047 %) y el número de bits por peso (4,1357 para el pack DFlash2, 6,1408 para el denso, 4,1547 para el MTP), sin métricas de calidad, latencia ni throughput.

## Requisitos de hardware

- GPU objetivo: AMD Strix Halo con arquitectura `gfx1151`; el motor usa ROCm/HIP, no CUDA.
- VRAM estimada para los packs: 193 MiB (DFlash2 4 bits), 721 MiB (denso 6 bits) y 157 MiB (MTP 4 bits), adicionales a los pesos BF16 del modelo base.
- No cabe plantear despliegue en GPUs consumer NVIDIA (RTX 4090, etc.) con este motor, que es específico de Strix Halo.
- Opciones de despliegue: exclusivamente `strix-halo-engine-lab`; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Perfiles de ejecución: FAST, TURBO y EXACT; las llamadas de hasta 16 filas usan evaluación entera y las más anchas usan paso de tile FP16.
- Latencia y throughput: no disponibles; ningún pack se ha ejecutado en dispositivo con Inkling 2 Mini.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hyukudan/Inkling-2-Mini-strix-rot-lut46 | Packs de cuantización rot-lut | No disponible | No disponible | Apache-2.0 | Hugging Face, experimental |
| incoai/Inkling-2-Mini-DFlash2 | Modelo base con drafter | No disponible | No disponible | Apache-2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini | Modelo base | No disponible | No disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones de parámetros y contexto de los modelos base en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Estado experimental: el autor declara que ningún pack se ha ejecutado en un dispositivo con Inkling 2 Mini y que ninguno tiene veredicto de calidad gate v2.
- Solo el pack del drafter DFlash2 tiene ruta de motor, y esa ruta está en una rama no fusionada con `main`.
- El pack `inkling2-mini-dense-head-lut46` es rechazado en el arranque por el binding actual de la familia Inkling debido a entradas sin etapa declarada.
- El pack `inkling2-mini-mtp-lut4` no tiene ninguna ruta de motor que lo consuma todavía.
- El nombre "dense-head" del pack de 6 bits es engañoso: no contiene entrada de cabeza (`head`).
- Dependencia de hardware muy específica (AMD Strix Halo, `gfx1151`); no es portable a CUDA ni a otras arquitecturas sin trabajo adicional.
- El formato `.rotlut-pack` es propietario del proyecto strix-halo-engine-lab; no es un formato estándar de la comunidad.
- El binding rechaza cualquier fichero cuyo SHA-256 no coincida con el checkpoint declarado, lo que impide reutilizar packs con revisiones distintas del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero el estado experimental y la falta de validación en dispositivo desaconsejan su uso en producción.
- No se declaran sesgos, riesgos de alucinación ni limitaciones idiomáticas de los modelos base en la información disponible; deben consultarse en sus respectivas model cards.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hyukudan/Inkling-2-Mini-strix-rot-lut46
- Modelo base thinkingmachines/Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo base incoai/Inkling-2-Mini-DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Repositorio del motor strix-halo-engine-lab: https://github.com/hyukudan/strix-halo-engine-lab
- Documentación del formato rot-lut: https://github.com/hyukudan/strix-halo-engine-lab/blob/main/docs/formats/rot-lut.md
- Fichero de digests SHA-256: https://huggingface.co/hyukudan/Inkling-2-Mini-strix-rot-lut46/blob/main/SHA256SUMS.txt
- Licencia Apache-2.0: https://huggingface.co/hyukudan/Inkling-2-Mini-strix-rot-lut46/blob/main/LICENSE
