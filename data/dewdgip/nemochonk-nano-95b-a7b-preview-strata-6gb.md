# DewDgiP/NemoChonk-Nano-95B-A7B-Preview-Strata-6gb

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Strata-6gb es un pack cuantizado en formato `.strata` del modelo `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un transformer de arquitectura MoE (mixture of experts) con 95.200 millones de parametros totales y 6.700 millones activos por token. Lo publica el usuario DewDgiP, no el desarrollador original del modelo base, y su proposito es permitir la inferencia de un modelo de 95B en GPU consumer con solo 6 GB de VRAM, manteniendo los expertos "calientes" en VRAM y el resto en RAM del sistema, con soporte declarado de hasta 1.048.576 tokens de contexto.

El pack se distribuye en dos variantes (Speed y Quality) con precisiones de cuantizacion distintas, y requiere un motor especifico, `Strata-nemochonk-6gb` (fork de Strata), que no es compatible con `llama.cpp` ni con Strata vanilla. Es relevante ahora porque propone una via practica para ejecutar modelos MoE de gran tamano en hardware modesto (probado en una RTX 4050 Laptop de 6 GB con 64 GB de RAM), aunque con caveats importantes: es un modelo solo de texto, la licencia es la Mistral 5 Ecosystem Open Weight License (no Apache/MIT) y la propia model card declara que los pipelines de cuantizacion y las optimizaciones del motor fueron desarrollados por agentes LLM bajo direccion humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` |
| Parametros totales | 95,2 B (95.2B) |
| Parametros activos | 6,7 B (6.7B) |
| Longitud de contexto | Hasta 1.048.576 tokens (512k por defecto en `python3 -m server` con `--kv q8_0 --idx bf16`) |
| Tipos de cuantizacion | Packs `.strata`: Speed (`W1 MXFP4_R1D2` / `W2 S3_K`, 45,10 GB) y Quality (`W1 MXFP4_R1D2` / `W2 MXFP4_W2_R1D2`, embeddings BF16, 51,25 GB) |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `other` en Hugging Face) |
| Formato de pesos | `.strata` (packs propietarios del motor Strata-nemochonk-6gb); tokenizer en `tokenizer-serve/` (~11 MB) |

Datos adicionales del repo: tamano total 96,3 GB, pipeline `text-generation`, creado el 2026-12-23, actualizado el mismo dia, 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura MoE de 95,2B parametros totales y 6,7B activos, lo que reduce el coste computacional por token a la fraccion activa mientras mantiene la capacidad de representacion de un modelo de 95B. Esta ficha no dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base; esos datos corresponden a `mistralai/NemoChonk-Nano-95B-A7B-Preview` y no se incluyen en la informacion proporcionada.

La innovacion tecnica de este repositorio no esta en el entrenamiento, sino en la cuantizacion y el motor de inferencia: los packs `.strata` almacenan los pesos con esquemas mixtos (MXFP4 para una parte y S3_K o MXFP4_W2_R1D2 para otra, con embeddings en BF16 en la variante Quality) y el motor `Strata-nemochonk-6gb` gestiona un cache de expertos "calientes" en VRAM mientras el resto reside en RAM del sistema, sin spillover a SSD en 512k con `--park-mib 4096`. Para contexto de 1M en 6 GB de VRAM se ofrecen dos estrategias de indexador: `--idx bf16-offload` (claves BF16 del indexador en RAM del host mas un anillo en VRAM) o `--idx q8_0` (permanece en VRAM, mas rapido, con cierta degradacion en contexto profundo). La model card indica explicitamente que los pipelines de cuantizacion y las optimizaciones del motor fueron desarrollados por agentes LLM bajo direccion y pruebas humanas, con recetas y scripts de evaluacion publicados en GitHub.

## Capacidades

- Generacion de texto: el pipeline declarado es `text-generation` y la model card indica "Text-only", sin soporte de vision ni audio.
- Razonamiento y codigo: capacidades heredadas del modelo base Mistral, aunque no se documentan evaluaciones especificas de codigo o matematicas en la informacion disponible.
- Contexto largo: soporte declarado de hasta 1.048.576 tokens, con configuracion por defecto de 512k y opciones de indexador para 1M en 6 GB de VRAM.
- Ejecucion en hardware limitado: disenado para 6 GB de VRAM con expertos en RAM, lo que habilita modelos MoE grandes en portatiles y GPUs consumer.
- Dos perfiles de calidad: pack Speed (mas rapido y pequeno) y pack Quality (mayor precision, embeddings BF16).
- Variante "Heretic" (abliterated): existe un pack separado `DewDgiP/NemoChonk-Nano-95B-A7B-Heretic-Strata-6gb` con el modelo abliterado.
- Tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no listados en el repo).

## Casos de uso

- Inferencia de un MoE de 95B en portatil con GPU de 6 GB: el caso principal del repo. Con una RTX 4050 Laptop (6 GB VRAM) y 64 GB de RAM se puede ejecutar el pack con expertos calientes en VRAM y el resto en RAM, algo inviable con cuantizaciones GGUF convencionales de un modelo de este tamano.
- Procesamiento de documentos largos con contexto de 512k a 1M: analisis de contratos, informes o bases de codigo completas en una sola pasada, usando `--kv q8_0 --idx bf16` por defecto y `--idx bf16-offload` o `--idx q8_0` para 1M en 6 GB.
- Evaluacion comparativa de cuantizaciones: los packs Speed y Quality permiten medir el compromiso entre tamano/velocidad y fidelidad al modelo original (KLD, PPL, Top-1) con el corpus publico reproducible de `tools/eval/`.
- Experimentacion en investigacion con presupuesto de VRAM reducido: replicar experimentos de un modelo de 95B en una sola GPU consumer, aceptando que parte de los expertos se calculan en CPU (la model card indica que aproximadamente el 55-71% de los accesos a expertos en las pruebas de 4K-512K se computan en CPU).
- Despliegue en entornos con RAM abundante y GPU modesta: servidores con 64 GB o mas de RAM DDR4/DDR5 y una GPU de 6-8 GB pueden servir el modelo con `python3 -m server`, aunque el throughput dependera del ancho de banda de memoria y del numero de hilos de CPU.
- Estudio de tecnicas de cuantizacion mixta: el repo publica recetas reproducibles y scripts de evaluacion, util para investigadores que quieran analizar esquemas MXFP4/S3_K y su impacto en KLD y PPL.
- Variante abliterated para pruebas de robustez: el pack Heretic permite estudiar el comportamiento del modelo sin mecanismos de rechazo, con las advertencias eticas y de licencia correspondientes.

## Benchmarks y rendimiento

La model card incluye evaluaciones de calidad (fidelidad de la cuantizacion frente al modelo original en safetensors) sobre un corpus publico reproducible (8 bloques, 4.132 tokens, 4.124 posiciones) y un corpus privado held-out (5 bloques, 2.767 tokens, 2.762 posiciones). No se publican benchmarks de tareas estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

Corpus publico reproducible:

| Modelo | KLD micro | KLD macro | NLL / PPL | Delta PPL % | Top-1 % | Top-5 overlap | Orig Top-1 en Pack Top-5 % | GT Top-1 Acc % | Flip50 | Flip80 |
|---|---|---|---|---|---|---|---|---|---|---|
| Original | 0,000000 | 0,000000 | 2,006702 / 7,438746 | +0,00 % | 100,00 % | 100,00 % | 100,00 % | 62,25 % | — | — |
| Speed | 0,060824 | 0,054314 | 1,999198 / 7,383130 | -0,75 % | 92,48 % | 88,49 % | 99,27 % | 62,29 % | 31/2842 (1,091 %) | 1/2060 (0,049 %) |
| Quality | 0,029698 | 0,025237 | 2,015597 / 7,505207 | +0,89 % | 96,10 % | 93,62 % | 99,64 % | 62,37 % | 14/2842 (0,493 %) | 1/2060 (0,049 %) |
| Strata Compact | 0,138300 | 0,127497 | 2,026846 / 7,590113 | +2,03 % | 88,39 % | 82,92 % | 98,16 % | 62,29 % | 59/2842 (2,076 %) | 6/2060 (0,291 %) |
| Strata Ultra | 0,044061 | 0,038432 | 2,006837 / 7,439744 | +0,01 % | 95,03 % | 91,25 % | 99,42 % | 62,39 % | 14/2842 (0,493 %) | 2/2060 (0,097 %) |

Corpus privado held-out:

| Modelo | KLD micro | KLD macro | NLL / PPL | Delta PPL % | Top-1 % | Top-5 overlap | Orig Top-1 en Pack Top-5 % | GT Top-1 Acc % | Flip50 | Flip80 |
|---|---|---|---|---|---|---|---|---|---|---|
| Original | 0,000000 | 0,000000 | 2,529321 / 12,544979 | +0,00 % | 100,00 % | 100,00 % | 100,00 % | 56,12 % | — | — |
| Speed | 0,037876 | 0,039394 | 2,517246 / 12,394416 | -1,20 % | 92,51 % | 88,54 % | 99,49 % | 55,83 % | 8/1642 (0,487 %) | 2/1178 (0,170 %) |
| Quality | 0,012471 | 0,013030 | 2,521224 / 12,443819 | -0,81 % | 95,29 % | 93,22 % | 99,86 % | 56,08 % | 9/1642 (0,548 %) | 0/1178 (0,000 %) |
| Strata Compact | 0,117354 | 0,121105 | 2,528796 / 12,538399 | -0,05 % | 86,46 % | 81,80 % | 98,52 % | 55,76 % | 32/1642 (1,949 %) | 4/1178 (0,340 %) |
| Strata Ultra | 0,023061 | 0,024035 | 2,528999 / 12,540950 | -0,03 % | 94,28 % | 91,06 % | 99,82 % | 55,97 % | 10/1642 (0,609 %) | 1/1178 (0,085 %) |

Interpretacion: el pack Quality reduce el KLD a aproximadamente la mitad respecto al pack Speed (0,0297 frente a 0,0608 en micro KLD sobre corpus publico) y eleva el Top-1 del 92,48 % al 96,10 %, a cambio de 6,15 GB mas de disco. Ambos packs superan a Strata Compact en fidelidad y quedan en un rango comparable a Strata Ultra. Las tablas completas, metodologia y comandos de reproduccion estan en `docs/BENCHMARKS.md` del repositorio de GitHub. La model card advierte que las ejecuciones de evaluacion y el ensamblado del informe fueron realizados por agentes LLM bajo direccion humana.

## Requisitos de hardware

- VRAM para inferencia: 6 GB es el objetivo declarado. Los expertos calientes se cachean en VRAM y el resto reside en RAM del sistema; no hay spillover a SSD en 512k con `--park-mib 4096` (para Quality a 1M se recomienda `--park-mib 2048`).
- RAM del sistema: el entorno probado usa 64 GB DDR4-3200 en doble canal; el modelo completo pesa 45,10 GB (Speed) o 51,25 GB (Quality), por lo que se necesita RAM suficiente para alojar los expertos no cacheados mas el contexto.
- GPU probada: NVIDIA GeForce RTX 4050 Laptop GPU (6 GB VRAM, PCIe Gen4 x8), driver 620.85.02, CUDA 13.5 (`sm_89`).
- CPU probada: Intel Core i5-12450H (4P+4E, 12 hilos). La model card indica que en DDR5, buses de memoria mas anchos y CPUs con mas hilos la velocidad de decodificacion y de expertos en CPU sera mayor; en las pruebas de 4K-512K, aproximadamente el 55-71 % de los accesos a expertos se computan en CPU.
- Opciones de despliegue: exclusivamente el motor `grigoriitropin/Strata-nemochonk-6gb` (`ncx` + `python3 -m server`). No es compatible con Strata vanilla ni con `llama.cpp`; no se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no se proporcionan cifras concretas de tokens por segundo en la informacion disponible; la model card remite a `docs/BENCHMARKS.md` para las tablas de velocidad.

## Comparativa con modelos similares

La comparativa natural dentro de la informacion disponible es entre los propios packs de cuantizacion del mismo modelo base:

| Modelo | Parametros | Contexto | Calidad (KLD micro, corpus publico) | Top-1 % | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Speed (este repo) | 95,2B totales / 6,7B activos | Hasta 1.048.576 | 0,060824 | 92,48 % | 45,10 GB | mistral-5-ecosystem-open-weight-license | Hugging Face, requiere motor Strata-nemochonk-6gb |
| Quality (este repo) | 95,2B totales / 6,7B activos | Hasta 1.048.576 | 0,029698 | 96,10 % | 51,25 GB | mistral-5-ecosystem-open-weight-license | Hugging Face, requiere motor Strata-nemochonk-6gb |
| Strata Compact | 95,2B totales / 6,7B activos | No disponible | 0,138300 | 88,39 % | No disponible | No disponible | Referenciado en benchmarks del repo |
| Strata Ultra | 95,2B totales / 6,7B activos | No disponible | 0,044061 | 95,03 % | No disponible | No disponible | Referenciado en benchmarks del repo |
| Original (safetensors) | 95,2B totales / 6,7B activos | No disponible | 0,000000 | 100,00 % | No disponible | mistral-5-ecosystem-open-weight-license | `mistralai/NemoChonk-Nano-95B-A7B-Preview` |

No se dispone de datos para comparar con modelos de otros autores de tamano o categoria similares.

## Limitaciones y advertencias

- Solo texto: la model card indica explicitamente "Text-only"; no hay soporte de vision ni audio.
- Compatibilidad restringida: requiere el motor `grigoriitropin/Strata-nemochonk-6gb` (`ncx` + `python3 -m server`); no funciona con Strata vanilla ni con `llama.cpp`, lo que limita la integracion en stacks estandar.
- Dependencia de RAM del sistema: con 6 GB de VRAM, entre el 55 % y el 71 % de los accesos a expertos se computan en CPU en las pruebas de 4K-512K, por lo que el rendimiento depende criticamente del ancho de banda de memoria y del numero de hilos de CPU.
- Degradacion en contexto profundo: la opcion `--idx q8_0` para 1M en 6 GB de VRAM es mas rapida pero introduce cierta degradacion en contexto profundo; la alternativa `--idx bf16-offload` es mas fiel pero mas lenta.
- Perdida de fidelidad por cuantizacion: el pack Speed presenta un Top-1 del 92,48 % frente al original y 31 flips en Flip50 sobre el corpus publico; el pack Quality reduce esto a 14 flips, pero ninguno es identico al modelo original en safetensors.
- Licencia: mistral-5-ecosystem-open-weight-license (etiqueta `other`), no es una licencia permisiva tipo Apache o MIT; hay que revisar `LICENSE.md` antes de uso comercial.
- Procedencia y soporte: el repo lo publica un usuario individual (DewDgiP), no Mistral AI; tiene 0 descargas y 0 likes, y la model card declara que los pipelines de cuantizacion y las optimizaciones del motor fueron desarrollados por agentes LLM bajo direccion humana, lo que exige validacion independiente antes de produccion.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; al ser una cuantizacion de un modelo base, hereda los sesgos y riesgos del modelo original, pero no se documentan en este repo.
- Idiomas: no disponibles; no se lista el conjunto de idiomas soportados.
- Variante Heretic: el pack abliterated elimina mecanismos de rechazo, con implicaciones eticas y de uso que deben evaluarse antes de cualquier despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DewDgiP/NemoChonk-Nano-95B-A7B-Preview-Strata-6gb
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Pack Heretic (abliterated): https://huggingface.co/DewDgiP/NemoChonk-Nano-95B-A7B-Heretic-Strata-6gb
- Motor Strata-nemochonk-6gb (fork): https://github.com/grigoriitropin/Strata-nemochonk-6gb
- Repositorio Strata original: https://github.com/Niko1221/Strata
- Benchmarks y metodologia: https://github.com/grigoriitropin/Strata-nemochonk-6gb/blob/main/docs/BENCHMARKS.md
- Scripts de evaluacion: `tools/eval/` en el repositorio de GitHub
