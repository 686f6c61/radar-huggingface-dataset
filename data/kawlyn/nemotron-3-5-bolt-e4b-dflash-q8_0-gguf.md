# Kawlyn/Nemotron-3.5-Bolt-E4B-DFlash-Q8_0-GGUF

## Resumen

Nemotron-3.5-Bolt-E4B-DFlash en su cuantizacion Q8_0 GGUF es una version empaquetada para llama.cpp del modelo de borrador (draft model) de decodificacion especulativa publicado por NVIDIA como `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB-DFlash`. La ficha corresponde al repositorio de Kawlyn, que convierte los pesos BF16 originales (703 MB) a Q8_0 (381 MB) para su uso en CPU y GPU de borde.

El modelo no genera texto por si mismo en un flujo normal: actua como predictor auxiliar que propone tokens candidatos que el modelo base Nemotron-3.5-Bolt-E4B verifica en paralelo, acelerando la generacion. Su interes practico esta en que las CPU ARMv8.2 y RISC-V con RVV 1.0 carecen de instrucciones nativas de producto escalar en BF16, por lo que el borrador BF16 puede ralentizar la inferencia; la version Q8_0 reduce la huella a la mitad con una perdida de aceptacion minima segun el autor.

El repositorio ocupa 0,4 GB y los metadatos del Hub informan de 360.480.000 parametros en los pesos. No se dispone de informacion sobre longitud de contexto, idiomas ni pipeline, y la licencia figura como "other", heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de decodificacion especulativa (draft model, tipo DFlash) para llama.cpp |
| Parametros totales | 360.480.000 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF); el modelo base se distribuye en BF16 (703 MB) |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base de NVIDIA) |
| Formato de pesos | GGUF (Q8_0), 381 MB en disco |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa derivado de `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB-DFlash`, pensado para emparejarse con el modelo base Nemotron-3.5-Bolt-E4B. La decodificacion especulativa combina un modelo pequeno que propone varios tokens por paso con el modelo grande que los valida en una sola pasada, de modo que la velocidad efectiva aumenta cuando la tasa de aceptacion es alta. En la configuracion indicada por el autor se emplean hasta 7 tokens candidatos por paso (`--spec-draft-n-max 7`), con un maximo de 2 o 3 en CPU de borde de 8 GB.

El autor no aporta detalles sobre el entrenamiento (tokens, composicion del dataset, RLHF/DPO) ni sobre innovaciones internas de la arquitectura DFlash. El unico dato tecnico explicito es el proceso de cuantizacion BF16 a Q8_0, cuyo objetivo es evitar las penalizaciones de rendimiento de BF16 en CPU sin instrucciones nativas, a costa de una reduccion de aceptacion calificada como despreciable por el autor.

## Capacidades

- Decodificacion especulativa: propone tokens candidatos para que el modelo base los verifique, acelerando la generacion.
- Integracion nativa con llama.cpp mediante `llama-server` y los parametros `--spec-type draft-dflash` y `--spec-draft-model`.
- Orientado a CPU y GPU de borde en arquitecturas x86_64, aarch64 y riscv64.
- Soporta aceleracion por GPU mediante `-ngl` y atencion flash (`-fa auto`).
- Compatible con endpoints (tag `endpoints_compatible`) y uso conversacional segun las etiquetas del repositorio.
- No se documentan capacidades de tool calling, agentes, vision, audio, razonamiento de multiples pasos ni multilingues.

## Casos de uso

- Inferencia en dispositivos de borde con CPU ARMv8.2 (por ejemplo, placas tipo Cortex-A76): el Q8_0 evita la ralentizacion del borrador BF16; el autor reporta 4,29 tok/s frente a 3,48 tok/s del modelo base sin borrador en uConsole CM5.
- Dispositivos ARMv9 con GPU integrada (tableta Legion Y700): el autor registra 12,94 tok/s frente a 11,89 tok/s del modelo base, con un 47,5 % de aceptacion.
- Plataformas RISC-V con RVV 1.0: al no existir instrucciones BF16 nativas, la version Q8_0 es la opcion practical para el borrador en estos SoC.
- Servidores llama.cpp en CPU: acelera la generacion en entornos sin GPU dedicada donde no se quiere cargar un borrador BF16.
- Sistemas embebidos con memoria limitada (8 GB o menos): el archivo de 381 MB deja mas espacio para el modelo base y el contexto; el autor recomienda `--spec-draft-n-max 2` o `3` con `-dev none --no-repack`.
- Investigacion sobre decodificacion especulativa: permite comparar tasas de aceptacion y ganancias de rendimiento entre BF16 y Q8_0 en el mismo hardware.

## Benchmarks y rendimiento

Datos aportados por el autor de la cuantizacion (modelo base frente a base con borrador BF16 y Q8_0):

| Nodo | ISA / Backend | Base (tok/s) | DFlash BF16 (tok/s) | DFlash Q8_0 (tok/s) | Aceptacion |
|---|---|---:|---:|---:|---:|
| uConsole CM5 (`nostromo`) | aarch64 ARMv8.2 CPU | 3,48 | 2,12 (-39 %) | 4,29 (+23 %) | 62,9 % |
| Legion Tab Y700 (`Dragoon`) | aarch64 ARMv9 CPU | 11,89 | no disponible | 12,94 (+9 %) | 47,5 % |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria: el archivo GGUF Q8_0 ocupa 381 MB; el BF16 original, 703 MB. Hay que sumar el modelo base y la cache de contexto.
- GPU recomendadas: no disponible; el autor no especifica modelos concretos.
- CPU: probado en aarch64 ARMv8.2 (uConsole CM5) y aarch64 ARMv9 (Legion Tab Y700); las etiquetas y la documentacion indican compatibilidad con x86_64, aarch64 y riscv64.
- Despliegue: llama.cpp (`llama-server`) con `--spec-type draft-dflash`; tambien compatible con endpoints segun las etiquetas.
- Latencia y throughput: segun la tabla del autor, 4,29 tok/s en uConsole CM5 y 12,94 tok/s en Legion Tab Y700 con el borrador Q8_0.
- Ajuste recomendado para CPU de 8 GB: `--spec-draft-n-max 2` o `3`, `-dev none --no-repack`.

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Contexto | Rendimiento | Licencia |
|---|---|---:|---|---|---|
| Nemotron-3.5-Bolt-E4B-DFlash (BF16, NVIDIA) | BF16 | 703 MB | no disponible | 2,12 tok/s en ARMv8.2 (-39 %) | other |
| Nemotron-3.5-Bolt-E4B-DFlash Q8_0 (esta ficha) | GGUF Q8_0 | 381 MB | no disponible | 4,29 tok/s en ARMv8.2 (+23 %) | other |
| Otros borradores para llama.cpp | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre borradores especulativos comparables de otros autores.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo base Nemotron-3.5-Bolt-E4B la generacion no funciona.
- La cuantizacion Q8_0 introduce una perdida de aceptacion respecto a BF16, no cuantificada de forma independiente por el autor.
- La licencia es "other" y no se detalla en la ficha; es necesario consultar la licencia del modelo base de NVIDIA antes de uso comercial.
- No hay informacion sobre sesgos, alucinacion, idiomas ni contexto maximo del borrador.
- El rendimiento notificado procede de dos dispositivos concretos (uConsole CM5 y Legion Y700); el comportamiento en otros hardware puede variar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; el mantenimiento y el soporte no estan garantizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Kawlyn/Nemotron-3.5-Bolt-E4B-DFlash-Q8_0-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB-DFlash
