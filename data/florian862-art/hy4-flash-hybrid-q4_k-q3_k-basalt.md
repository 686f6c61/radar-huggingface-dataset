# florian862-art/Hy4-flash-Hybrid-Q4_K-Q3_K-Basalt

## Resumen

Hy4-flash Hybrid Q4_K/Q3_K es un empaquetado comunitario cuantizado del modelo multimodal `tencent/Hy4-flash` (220B parametros totales, 12B activos, arquitectura MoE), distribuido en formato `.basalt` para el motor de inferencia Basalt. Lo publica el usuario `florian862-art` como parte de una linea de tres packs hibridos (Q6_K/NVFP4, Q5_K/Q4_K y este Q4_K/Q3_K) construidos directamente desde el checkpoint BF16 oficial de Tencent, sin datos de calibracion ni pesos de terceros.

Su proposito es permitir ejecutar un modelo multimodal de 220B en hardware de gama alta de consumo: el pack ocupa 139,70 GiB en disco y deja 78,2 GiB cargados entre RAM de sistema y VRAM, con la tabla Engram de 59 GiB mapeada en SSD. Esto lo situa como la opcion mas ligera de la linea, apta para maquinas con 96 GiB de RAM (o 64 GiB con derrame a NVMe) y GPUs de 16 GB, sin requerir hardware Blackwell para NVFP4.

Es relevante porque demuestra que la cuantizacion K-quant hibrida por capas (Q4_K en 25 capas, Q3_K en 16 capas menos sensibles) permite servir un MoE multimodal grande con perdida de calidad medible y acotada, manteniendo compatibilidad total con el motor estandar y sin necesidad de parches.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (transformer con mezcla de expertos), con vision encoder SigLIP2 y drafter DFly2 |
| Parametros totales | 220B |
| Parametros activos | 12B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K (tipo 12) en 25 capas, Q3_K (tipo 11) en 16 capas, Q8_0 en densas, BF16 en head/vision/drafter, F8_E4M3_RAW en Engram |
| Idiomas soportados | en, zh |
| Licencia | tencent-hy-license (other) |
| Formato de pesos | `.basalt` v2 (archivo autocontenido; no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de 220B parametros totales con 12B activos, orientado a tareas image-text-to-text. Incluye un encoder de vision SigLIP2, una cabeza BF16 y un drafter DFly2 para decodificacion especulativa, ademas de una tabla Engram de 59,01 GiB que permanece mapeada en SSD mediante `mmap` y no se cuenta en la RAM cargada. El pipeline declarado es `image-text-to-text`, lo que confirma entrada conjunta de imagen y texto.

Este pack concreto se genero a partir de los 148 shards del checkpoint BF16 oficial de Tencent, aplicando redondeo determinista y sin calibrar (sin `imatrix` ni datos de calibracion). La estrategia es asimetrica: Q4_K en 25 capas y Q3_K en las 16 capas menos sensibles (L09–16 y L34–41), mientras las capas densas usan Q8_0 y la cabeza, el encoder de vision y el drafter se mantienen en BF16. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto y razonamiento en ingles y chino.
- Procesamiento multimodal image-text-to-text mediante encoder SigLIP2.
- Mezcla de expertos con 12B parametros activos, lo que reduce el coste computacional por token frente a un denso de 220B.
- Decodificacion especulativa integrada mediante drafter DFly2.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a en y zh segun la model card.
- Modo thinking u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local de un modelo multimodal de 220B en estaciones de trabajo con 96 GiB de RAM y una o dos GPUs de 16 GB: el pack queda completamente residente en RAM y VRAM con cero lecturas de expertos desde SSD, lo que permite uso interactivo sin latencia de disco.
- Procesamiento de documentos con imagen y texto: al ser un modelo image-text-to-text, puede recibir capturas, escaneos o figuras junto con instrucciones textuales para extraccion o resumen, en ingles o chino.
- Servicio de chat multi-turno en chino e ingles: los 12B parametros activos y la decodificacion especulativa del drafter DFly2 permiten throughput de 72,4 t/s en conversacion y 123,9 t/s en salida estructurada sobre 2x16 GB.
- Generacion estructurada y extraccion de datos: la tasa de 123,9 t/s en modo `struct` lo hace adecuado para producir JSON o campos normalizados en pipelines de ingesta.
- Prellenado de contextos largos: con 1.842 t/s en `pp16384`, es viable alimentar prompts extensos (documentos largos, historiales) antes de la generacion.
- Entornos con GPUs Ada o Ampere (RTX 3090/4090): al no depender de NVFP4, el pack funciona en hardware no Blackwell, lo que amplia el parque de maquinas capaces de servir el modelo.
- Escenarios con 64 GiB de RAM: con derrame parcial a NVMe o configuracion `--peer-exclusive` en dos GPUs, permite ejecutar el modelo en equipos por debajo del objetivo de 96 GiB, a costa de latencia adicional por lecturas de SSD.

## Benchmarks y rendimiento

| Metrica | Este pack (Q4_K/Q3_K) | Q5_K/Q4_K | Q6_K/NVFP4 | NVFP4 oficial |
|---|---:|---:|---:|---:|
| KLD medio (100 canales) | 0,23735 | 0,14435 | 0,13973 | 0,209 |
| p99 KLD | 3,7949 | 2,4083 | 2,4752 | ~3,21 |
| Top-1 | 85,08% | 88,86% | 89,29% | 86,14% |
| Tamano en disco | 139,70 GiB | 159,7 GiB | 169,6 GiB | 147,8 GiB |
| Cargado en RAM+VRAM | 78,2 GiB | 98,2 GiB | 107,2 GiB | 85,4 GiB |

Medido con `basalt-bench --kld 100 --kld-t 1 --kld-base hy4flash-bf16-base.kld --kv fp8` sobre 25.500 filas, con perplejidad base de 18,4162. Rendimiento de decodificacion declarado en 2x16 GB con 305 slots de expertos en VRAM: 72,4 t/s en `conv`, 123,9 t/s en `struct`, 70,9 t/s en `prose` y 1.842 t/s en `pp16384`. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- RAM de sistema recomendada: 96 GiB para residencia total en RAM; 64 GiB con derrame a NVMe o configuracion `--peer-exclusive` en dos GPUs.
- VRAM: aproximadamente 7,2 GiB para densas y drafter en GPU, mas los slots de expertos; con 2x16 GB se alcanzan 305 slots y una tasa de acierto de cache de decodificacion del 80,5%–85,3%.
- GPUs compatibles: RTX 3090 y 4090 (Ada/Ampere) y RTX 50-series (Blackwell); no requiere NVFP4.
- Almacenamiento: 139,70 GiB en disco; la tabla Engram de 59,01 GiB debe residir en NVMe para el `mmap`.
- Cabe en GPU de consumo: si, con 16 GB por GPU en configuracion de una o dos unidades.
- Despliegue: motor Basalt (libreria `basalt`), versiones superiores a v0.6.2; requiere los PR #955 y #1225 fusionados en `main`.
- Latencia y throughput: 72,4 t/s `conv`, 123,9 t/s `struct`, 70,9 t/s `prose`, 1.842 t/s `pp16384` en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (Top-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-flash Hybrid Q4_K/Q3_K (este) | 220B totales / 12B activos | no disponible | 85,08% | tencent-hy-license | Comunidad, Basalt |
| Hy4-flash Hybrid Q5_K/Q4_K | 220B / 12B | no disponible | 88,86% | tencent-hy-license | Comunidad, Basalt |
| Hy4-flash Hybrid Q6_K/NVFP4 | 220B / 12B | no disponible | 89,29% | tencent-hy-license | Comunidad, Basalt |
| Hy4-flash NVFP4 oficial | 220B / 12B | no disponible | 86,14% | tencent-hy-license | Oficial, Basalt |

Las alternativas comparables son los otros packs de la misma linea y el pack oficial NVFP4, todos derivados de `tencent/Hy4-flash`. No se dispone de datos de benchmarks frente a modelos de otros fabricantes.

## Limitaciones y advertencias

- La cuantizacion Q3_K en 16 capas introduce una perdida medible: +0,028 de KLD medio y -1,06 puntos de Top-1 respecto al pack NVFP4 oficial.
- El redondeo es determinista y sin calibrar (sin `imatrix`), por lo que no se optimiza por capa segun activaciones reales.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Licencia `tencent-hy-license`: es necesario revisar sus terminos antes de cualquier uso comercial, ya que no es una licencia permisiva estandar.
- Riesgo de alucinacion y sesgos del modelo base: no documentado en la informacion disponible.
- Requiere el motor Basalt en version superior a v0.6.2; no es compatible con llama.cpp, vLLM, Ollama ni TGI.
- El formato `.basalt` no es portable a otros runners, lo que limita la integracion en pipelines existentes.
- Con 64 GiB de RAM el derrame a SSD anade latencia por lecturas de expertos; el rendimiento declarado corresponde a configuracion residente.
- Longitud de contexto no especificada: no se puede garantizar el comportamiento en prompts muy largos.
- El repositorio tiene 98 descargas y 1 like, por lo que la validacion comunitaria es muy limitada.

## Enlaces

- Hugging Face del pack: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q4_K-Q3_K-Basalt
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia del modelo base: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- Pack Q5_K/Q4_K: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q5_K-Q4_K-Basalt
- Pack Q6_K/NVFP4: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q6_K-NVFP4-Basalt
- Pack NVFP4 oficial: https://huggingface.co/jesdga/Hy4-flash-Basalt
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Documentacion Hy4-flash en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/hy4-flash.md#community-hybrid-packs
- Informe de precision: https://github.com/jesdga95/basalt/blob/main/docs/precision/hy4-flash.md#hybrid-k-quant-packs
- PR #955: https://github.com/jesdga95/basalt/pull/955
- PR #1225: https://github.com/jesdga95/basalt/pull/1225
- PR #1239: https://github.com/jesdga95/basalt/pull/1239
