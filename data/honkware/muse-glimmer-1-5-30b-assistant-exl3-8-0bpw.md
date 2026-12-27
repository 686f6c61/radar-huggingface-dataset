# Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw

## Resumen

Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw es una cuantizacion en formato EXL3 del drafter especulativo DFlash-2 de Muse-Glimmer-1.5-30B-assistant, un modelo auxiliar de 1.494.831.360 parametros publicado por Honkware. No es un modelo autonomo de generacion: se carga como `draft_model` junto a un modelo objetivo Muse-Glimmer-1.5-30B o Muse-Glimmer-1.5-30B-Unbound en ExLlamaV3 (version igual o superior a 1.7.6) o TabbyAPI para acelerar la decodificacion mediante decodificacion especulativa.

La cuantizacion emplea EXL3 con codebook `mul1` y una asignacion uniforme de 8,0 bits por peso (8,00 efectivos), lo que reduce el peso del drafter de 5,2 GB en BF16 a 2,8 GB (el repositorio ocupa 3,0 GB). Se genera con la herramienta pack-llama y se distribuye bajo licencia Apache-2.0, con el archivo `recipe.yaml` y `pack_llama.yaml` incluidos para reproducir el proceso.

El interés practico esta en que, segun las mediciones del autor sobre una suite de 50 prompts multidisciplinar (12.800 tokens por modo: codigo, matematicas, razonamiento, chat y salida estructurada), el drafter en 8,0 bpw alcanza una media de 4,12 tokens aceptados por paso en modo greedy (100,0 % del BF16) y 3,83 con temperatura 0,6 (100,1 % del BF16), de modo que la cuantizacion no degrada el rendimiento especulativo respecto a la referencia completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel (modelo borrador para decodificacion especulativa), block_size=16, 5 capas |
| Parametros totales | 1.494.831.360 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 (codebook `mul1`), 8,0 bpw uniforme; el mismo repositorio publica variantes de 2,8, 3,0, 4,0 y 6,0 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato EXL3, biblioteca exllamav3) |

## Arquitectura y entrenamiento

El modelo es un drafter DFlash-2 con arquitectura `DFlash2DraftModel`, `block_size=16` y 5 capas, disenado para proponer bloques de tokens que el modelo objetivo verifica en un unico paso de atencion, acelerando la generacion autoregresiva. Los pesos se cuantizan con EXL3 (`mul1`) mediante el metodo "target-coupled exact-masked OAS Hessians + YAQA hout_diag", descrito por el autor como dependiente del modelo objetivo: las asignaciones de bits se optimizan teniendo en cuenta el modelo verificado con el que se empareja. En esta variante la asignacion es "uniform 8 bpw", con el mapa exacto por tensor documentado en `recipe.yaml`.

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si el modelo base se sometio a RLHF o DPO. El autor indica que la cuantizacion se genero con ExLlamaV3 1.7.5 y la herramienta pack-llama, y que las variantes de menor bpw (2,8 bpw: `fc=5, k/v=5, q/o=3, mlp=2, conv=16`; 3,0 bpw: `k/v=5, fc/q/o=4, down=3, up/gate=2`; 4,0 bpw: `k/v=6, fc/q/o=5, down=4, up/gate=3`; 6,0 bpw: `k/v=8, fc/q/o/up/down=6, gate=5`) ofrecen medias de aceptacion entre 4,11 y 4,13 en greedy, practicamente identicas a la referencia BF16 de 4,12.

## Capacidades

- Decodificacion especulativa: proponer bloques de hasta 16 tokens por paso para que el modelo objetivo Muse-Glimmer-1.5-30B los verifique en paralelo.
- Aceleracion de la generacion del modelo objetivo en dominios de codigo, matematicas, razonamiento, chat y salida estructurada, segun la suite de evaluacion del autor.
- Compatibilidad con los objetivos Muse-Glimmer-1.5-30B y Muse-Glimmer-1.5-30B-Unbound en formato EXL3 (por ejemplo, `Honkware/Muse-Glimmer-1.5-30B-exl3-4.0bpw`).
- Integracion en ExLlamaV3 1.7.6 o superior y TabbyAPI como `draft_model`.
- No soporta generacion autonoma de texto, tool calling, agentes, vision, audio ni modo de razonamiento: el modelo es exclusivamente auxiliar y su salida depende del modelo verificado.
- Soporte multilingue: no disponible (los idiomas del repositorio no estan declarados).

## Casos de uso

- Aceleracion de inferencia en produccion: cargar el drafter de 8,0 bpw como `draft_model` junto a un Muse-Glimmer-1.5-30B EXL3 reduce el coste por token al aumentar los tokens aceptados por paso (4,12 en greedy frente a 1 sin decodificacion especulativa), con un sobrecoste de peso de solo 2,8 GB.
- Servidores con GPU de memoria ajustada: frente a la referencia BF16 de 5,2 GB, la version de 8,0 bpw libera 2,4 GB de VRAM, lo que permite encajar el par objetivo + drafter en tarjetas de 24 GB o de capacidad cercana.
- Generacion de codigo de larga duracion: en pipelines de completado de codigo, la media de aceptacion medida en el subconjunto de codigo de la suite del autor mantiene la aceleracion en tareas de alta entropia sin perdida respecto a BF16.
- Razonamiento y matematicas: el drafter esta evaluado en prompts de matematicas y razonamiento con temperatura 0,6 (3,83 tokens aceptados por paso, 100,1 % del BF16), por lo que es adecuado para pipelines de respuesta a problemas con muestreo moderado.
- Salida estructurada: en generacion de JSON o formatos guiados, la propuesta por bloques de 16 tokens acelera la emision repetitiva de plantillas cuando se empareja con el modelo objetivo verificado.
- Despliegue con TabbyAPI: el autor indica compatibilidad directa con `exllamav3 >= 1.7.6` y TabbyAPI, lo que permite incorporar el drafter a un endpoint OpenAI-compatible sin cambiar la pila de servido.
- Ajuste de precision frente a rendimiento: para entornos donde la VRAM es critica, la tabla de variantes del autor permite elegir 2,8 bpw (1,3 GB) con una perdida de aceptacion del 0,3 % en greedy o mantener 8,0 bpw (2,8 GB) para rendimiento identico a BF16.

## Benchmarks y rendimiento

Los datos publicados corresponden a la media de tokens aceptados por paso (`tau`, independiente del hardware) en una suite de 50 prompts de cinco dominios (codigo, matematicas, razonamiento, chat y estructurado), con 12.800 tokens por modo, emparejado con `Honkware/Muse-Glimmer-1.5-30B-exl3-4.0bpw`.

| Variante | Tamano | Greedy tau (% BF16) | t=0,6 tau (% BF16) | Asignacion |
|---|---|---|---|---|
| 8,0 bpw (esta) | 2,8 GB | 4,12 (100,0 %) | 3,83 (100,1 %) | uniform 8 bpw |
| 6,0 bpw | 2,2 GB | 4,13 (100,2 %) | 3,84 (100,3 %) | k/v=8, fc/q/o/up/down=6, gate=5 |
| 4,0 bpw | 1,6 GB | 4,11 (99,9 %) | 3,82 (100,0 %) | k/v=6, fc/q/o=5, down=4, up/gate=3 |
| 3,0 bpw | 1,3 GB | 4,12 (100,1 %) | 3,79 (99,2 %) | k/v=5, fc/q/o=4, down=3, up/gate=2 |
| 2,8 bpw | 1,3 GB | 4,13 (100,3 %) | 3,74 (97,9 %) | fc=5, k/v=5, q/o=3, mlp=2, conv=16 |
| BF16 (referencia) | 5,2 GB | 4,12 (100,0 %) | 3,82 (100,0 %) | bf16 |

No se han publicado resultados de benchmarks de MMLU, HumanEval, GSM8K u otros estandar en la informacion disponible; el drafter no se evalua de forma autonoma en dichas pruebas.

## Requisitos de hardware

- VRAM del drafter: 2,8 GB en 8,0 bpw (3,0 GB de repositorio); la referencia BF16 ocupa 5,2 GB.
- VRAM total: el drafter debe sumarse a la del modelo objetivo Muse-Glimmer-1.5-30B EXL3. Con un objetivo de 30B en 4,0 bpw (aprox. 15 GB de pesos) el par ronda los 18 GB mas cache KV, lo que encaja en GPUs de 24 GB como RTX 4090 o RTX 3090.
- GPU recomendadas: RTX 4090/3090 para despliegues mixtos con el objetivo en baja precision; A100 40/80 GB, H100 o L40S para mayor concurrencia. El modelo puede caber en GPUs de consumo de 16 GB solo si el objetivo se cuantiza agresivamente y se limita el contexto.
- Opciones de despliegue: exllamav3 1.7.6 o superior, TabbyAPI; requisito de cargarlo como `draft_model`, no como modelo principal. El autor indica `inference: false` en los metadatos, coherente con su uso exclusivo como drafter.
- Latencia y throughput: no disponible en valor absoluto; el autor mide unicamente el numero medio de tokens aceptados por paso, que determina la ganancia de velocidad pero no se traduce en cifras de tokens por segundo sin hardware de referencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Tamano en disco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw | Drafter EXL3 8,0 bpw | 1.494.831.360 | 2,8 GB (repo 3,0 GB) | Apache-2.0 | Hugging Face, 185 descargas |
| Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw | Drafter EXL3 6,0 bpw | 1.494.831.360 | 2,2 GB | Apache-2.0 | Hugging Face |
| Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw | Drafter EXL3 4,0 bpw | 1.494.831.360 | 1,6 GB | Apache-2.0 | Hugging Face |
| Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-2.8bpw | Drafter EXL3 2,8 bpw | 1.494.831.360 | 1,3 GB | Apache-2.0 | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B-assistant (BF16) | Drafter completo | 1.494.831.360 | 5,2 GB | Apache-2.0 (segun repositorio derivado) | Hugging Face |

No se dispone de datos sobre otras familias de drafters especulativos (por ejemplo, variantes de Medusa o EAGLE) en la informacion proporcionada, ni de comparativas con otros modelos de 1,5B como drafter generico.

## Limitaciones y advertencias

- El modelo no es autonomo: no genera texto por si solo y requiere un objetivo Muse-Glimmer-1.5-30B o Unbound en EXL3 cargado en ExLlamaV3 1.7.6+ o TabbyAPI.
- La cuantizacion esta acoplada al modelo objetivo: el autor indica que los pesos se optimizaron con "target-coupled exact-masked OAS Hessians", por lo que el rendimiento de aceptacion puede degradarse si se empareja con un objetivo distinto al previsto.
- Los resultados de aceptacion fueron medidos con un objetivo concreto (`Honkware/Muse-Glimmer-1.5-30B-exl3-4.0bpw`); con otros modelos objetivo o contextos muy largos los valores pueden variar.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto del drafter; estas propiedades dependen en ultima instancia del modelo verificado.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base `meta-models/Muse-Glimmer-1.5-30B-assistant`, no detalladas en esta ficha.
- El modelo se publica con `inference: false` y no esta pensado para servirse como modelo principal; intentar cargarlo como tal no producira generaciones coherentes.
- El numero de descargas (185) y el interes (1 like) son bajos, por lo que hay poca validacion comunitaria independiente de las cifras del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw
- Modelo base (BF16): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Modelo objetivo: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante citada en la evaluacion: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-4.0bpw
- Coleccion de variantes EXL3: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-6b25bb4c2d51fcef685abb9c
- Coleccion Muse-Glimmer-1.5-30B-Unbound: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-unbound-6b2c564d858bf807cc120ab2
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- pack-llama: https://github.com/Honkware/pack-llama
- Variante 2,8 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-2.8bpw
- Variante 3,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw
- Variante 4,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw
- Variante 6,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw
