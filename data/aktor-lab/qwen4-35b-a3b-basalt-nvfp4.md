# aktor-lab/Qwen4-35B-A3B-Basalt-NVFP4

## Resumen

Qwen4-35B-A3B-Basalt-NVFP4 es un artefacto de inferencia cuantizado para GPUs NVIDIA Blackwell, publicado por aktor-lab (Lasse / Maxrio9 y Niklas Lenz / Nipale-ai). No es un modelo entrenado desde cero, sino un empaquetado en formato único `.basalt` del modelo base Qwen/Qwen4-35B-A3B, una arquitectura MoE de 35 mil millones de parámetros totales con aproximadamente 3 mil millones activos por token. El pack combina expertos enrutados en NVFP4 (GPTQ, procedentes de Enntity/Qwen4-35B-A3B-NVFP4) con una espina densa convertida a Q6_K desde el checkpoint BF16 oficial, y además incluye como sección del pack un drafter especulativo Dflash2 de RadixArk.

La relevancia del artefacto es operativa: ofrece un único fichero de 46,2 GB (43,0 GiB) que se ejecuta en GPUs Blackwell consumer y profesional (sm_120: RTX 5060 Ti 16 GB hasta RTX PRO 6000, y sm_121: DGX Spark GB10), sin necesidad de pasos de conversión ni de descargar el drafter por separado. El autor reporta métricas de fidelidad frente a BF16 (KLD agrupada de 0,0686 y 93,51 % de acuerdo top-1) y resultados de velocidad por tarjeta, incluyendo celdas más lentas declaradas explícitamente.

El proyecto se distribuye con recetas y scripts de arranque en el repositorio aktor-lab/Qwen4-Basalt-NVFP4, y las recetas y la model card son Apache-2.0, si bien los pesos del drafter incluido no declaran licencia según el editor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B) con cuantizacion hibrida NVFP4 + Q6_K; formato de empaquetado Basalt |
| Parametros totales | 35B (segun denominacion del modelo base) |
| Parametros activos | 3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | no disponible (el modelo base no se detalla en la informacion; las pruebas del pack usan hasta 130K tokens de retrieval) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, GPTQ type-40) y Q6_K (espina densa); drafter en NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | other (recetas y model card Apache-2.0; drafter sin licencia declarada por el editor) |
| Formato de pesos | `.basalt` (fichero unico, 46.176.596.756 bytes / 43,0 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y 3B activos. Sobre el se aplica una cuantizacion hibrida: los expertos enrutados se toman en NVFP4 (formato de 4 bits con escalas, generado por GPTQ y descrito por el autor como type-40 sin perdida) desde Enntity/Qwen4-35B-A3B-NVFP4, mientras que la espina densa se convierte a Q6_K desde el checkpoint BF16 oficial de Qwen. El pack incorpora ademas el drafter especulativo RadixArk/Qwen4-35B-A3B-Dflash2 como seccion `dflash2-nvfp4`, lo que permite decodificacion especulativa sin descarga ni conversion adicional.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre fases de RLHF o DPO del modelo base. La innovacion tecnica del artefacto es el empaquetado Basalt de fichero unico con secciones (pesos cuantizados y drafter) y la verificacion de integridad mediante SHA-256. El autor reporta como metrica de fidelidad una divergencia KL agrupada frente a BF16 de 0,0686 con 93,51 % de acuerdo top-1 (34.884 filas, 96 conversaciones, KV en fp16, `--spec 0`, contexto maximo 1024), frente a 0,0879 KLD y 92,66 % de la linea base jesdga/Qwen4-35B-A3B-Basalt.

## Capacidades

- Generacion de texto con el modelo base Qwen4-35B-A3B en formato cuantizado NVFP4/Q6_K.
- Decodificacion especulativa integrada mediante el drafter Dflash2 incluido en el pack (modos `dflash2-nvfp4` y `df2rel`), con ganancias de velocidad reportadas en varias cargas.
- Recuperacion en contexto largo: el autor verifica 18/18 needles en 16K, 64K y 130K tokens en RTX PRO 6000, y 12/12 en RTX PRO 4500.
- Generacion de codigo: se reporta una prueba de coding de 12/12 en la validacion de RTX PRO 6000.
- Salidas estructuradas: las pruebas del autor incluyen una carga `structured` diferenciada de prosa, codigo y conversacion.
- Paridad greedy exacta frente a la referencia (896/896 con `div=0`) en las configuraciones verificadas.
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de inferencia en RTX 5090 o RTX PRO 4500/6000 con el pack de 46,2 GB: el fichero unico elimina la conversion y permite arrancar con el launcher del repositorio en un solo paso, adecuado para entornos de desarrollo con GPUs Blackwell.
- Servicio de generacion de prosa a concurrencia 1 en RTX PRO 6000: el autor reporta 610,53 tok/s en stream con el drafter incluido (+12,46 % frente a sin drafter), util para asistentes interactivos de baja latencia.
- Generacion de codigo en produccion en RTX PRO 4500: se reporta +7,82 % en stream a c=1 con DF2, lo que lo hace apto para autocompletado y generacion en pipelines de desarrollo.
- Recuperacion aumentada en contexto largo: las pruebas de needles hasta 130K tokens respaldan su uso en analisis de documentos extensos y busqueda semantica con contexto amplio.
- Despliegue en DGX Spark GB10 (121 GiB): el tier `spark` usa automaticamente el drafter incluido, orientado a prototipos de agentes y cargas de investigacion en un nodo unico.
- Escenarios de salida estructurada (JSON, formularios): existe una carga `structured` validada, aunque el autor declara celdas mas lentas con DF2 en esta carga (-7,06 % en stream a c=1 en RTX PRO 6000), por lo que conviene evaluar el modo sin drafter.
- Validacion de calidad frente a BF16 en laboratorio: las metricas KLD y de acuerdo top-1 permiten comparar el pack con otras cuantizaciones antes de adoptarlo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica metricas de fidelidad y velocidad:

| Metrica | Resultado |
|---|---|
| KLD agrupada vs BF16 (Pack B-Q6K) | 0,0686 |
| Acuerdo top-1 vs BF16 (Pack B-Q6K) | 93,51 % |
| KLD linea base jesdga | 0,0879 |
| Acuerdo top-1 linea base jesdga | 92,66 % |
| Paridad greedy exacta (RTX PRO 6000) | 896/896 div=0 |
| Retrieval contexto largo (16K/64K/130K) | 18/18 needles |
| Soak c=8 32K 600 s | PASS (363 ok / 0 err, 1.089/1.089 needles, drift +0,51 %) |
| Prosa c=1 con DF2 (RTX PRO 6000) | 610,53 vs 542,88 tok/s (+12,46 %) |
| Codigo c=1 con DF2 | +5,94 % stream / +3,55 % E2E |
| Structured c=1 con DF2 | -7,06 % stream / -4,38 % E2E (celda mas lenta declarada) |
| RTX PRO 4500: celdas >= linea base | 45/48 |
| RTX PRO 4500: prosa c=1 DF2 | +9,00 % stream |

## Requisitos de hardware

- VRAM: el pack ocupa 46,2 GB en disco; el tier `16gb` (RTX 5060 Ti 16 GB) existe en el launcher, lo que implica descarga/streaming de pesos o uso de memoria del sistema, aunque el detalle no se especifica. Los tiers `32gb-5090` y `32gb-pro4500` cubren GPUs de 32 GB.
- GPUs soportadas: NVIDIA Blackwell sm_120 (RTX 5060 Ti 16 GB, RTX 5070 Ti, RTX 5080, RTX 5090, RTX PRO 4000/4500/5000/6000) y sm_121 (DGX Spark GB10 121 GiB).
- Cabe en GPU consumer: si, en RTX 5070 Ti, 5080 y 5090 (tiers de 32 GB) y en RTX 5060 Ti 16 GB mediante el tier `16gb`.
- Despliegue: motor Basalt con instalador y launcher del repositorio aktor-lab/Qwen4-Basalt-NVFP4 (`install.sh --download-weights`, `start.sh --tier ...`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en RTX PRO 6000, 610,53 tok/s en stream para prosa c=1 con DF2; en RTX PRO 4500 se reportan ganancias relativas, no valores absolutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| aktor-lab/Qwen4-35B-A3B-Basalt-NVFP4 | 35B totales / 3B activos | no disponible | `.basalt` (NVFP4 + Q6_K) | other | Pack con drafter Dflash2 incluido |
| Enntity/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | no disponible | NVFP4 | Apache-2.0 (segun el autor) | Fuente de los expertos enrutados |
| jesdga/Qwen4-35B-A3B-Basalt | 35B totales / 3B activos | no disponible | Basalt | no disponible | Linea base comparada (KLD 0,0879) |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | BF16 | Apache-2.0 (segun el autor) | Checkpoint oficial de referencia |

## Limitaciones y advertencias

- El artefacto esta ligado a hardware NVIDIA Blackwell (sm_120 y sm_121); no es ejecutable en GPUs Ampere, Ada ni en CPU segun la informacion disponible.
- La licencia es "other": las recetas y la model card son Apache-2.0, pero el drafter Dflash2 incluido no declara licencia segun el editor, lo que requiere revision legal antes de uso comercial.
- Las metricas de fidelidad son solo KLD agrupada, sin desglose por carga de trabajo, segun reconoce el propio autor.
- Varias celdas con el drafter DF2 son mas lentas que sin el: structured c=1 (-7,06 % stream), structured c=4, code c=8, prose c=8 y conv c=1/c=4 en RTX PRO 6000; conviene medir por carga antes de fijar el modo por defecto.
- En el tier `16gb`, el modo `dflash2` exige un directorio `--dflash2` externo; el drafter incluido no se usa automaticamente en ese tier.
- No se dispone de informacion sobre sesgos, tasa de alucinacion, cobertura idiomatica ni contexto maximo del modelo base.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, y fue creado el 2026-12-07; se trata de un artefacto reciente sin validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-Basalt-NVFP4
- Repositorio de recetas y launcher: https://github.com/aktor-lab/Qwen4-Basalt-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fuente de expertos NVFP4: https://huggingface.co/Enntity/Qwen4-35B-A3B-NVFP4
- Drafter especulativo: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Linea base comparada: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Perfil del autor: https://huggingface.co/aktor-lab
- X de los autores: https://x.com/lasse_ai y https://x.com/niklaslenz_ai
