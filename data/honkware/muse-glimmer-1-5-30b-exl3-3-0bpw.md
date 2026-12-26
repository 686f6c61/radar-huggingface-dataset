# Honkware/Muse-Glimmer-1.5-30B-exl3-3.0bpw

## Resumen

Muse-Glimmer-1.5-30B-exl3-3.0bpw es una cuantizacion EXL3 de 3 bits por peso (formato H6) del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicada por Honkware mediante su herramienta `pack-llama`. El resultado ocupa 14,6 GB en disco (unos 9,7 GiB de VRAM en inferencia) y se distribuye en `safetensors` para la libreria ExLlamaV3, con etiqueta de pipeline `image-text-to-text`, lo que indica que el modelo base combina entrada de imagen y texto con generacion de texto conversacional.

El interes practico de esta variante es la compresion: reduce el modelo base a 3,0 bits por peso con una asignacion de bits sensible a la sensibilidad de cada capa y un pulido posterior a la cuantizacion, de modo que un modelo de la familia 30B pueda ejecutarse en GPUs de consumo con 8-12 GiB de VRAM. La model card publica tablas comparativas frente a variantes de 2,5 a 6,0 bpw con divergencia KL y perplejidad medidas con `qbench` de ExLlamaV3.

Los metadatos del Hub declaran 7.300.811.136 parametros de pesos completos, cifra notablemente inferior a los 30B que sugiere el nombre del modelo base. No hay informacion disponible que explique esa discrepancia, por lo que debe tomarse el dato de parametros con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible; el modelo es una cuantizacion de `meta-models/Muse-Glimmer-1.5-30B` y los metadatos indican el tipo de arquitectura `muse_glimmer` |
| Parametros totales | 7.300.811.136 segun los metadatos de pesos del Hub (el nombre del modelo base indica 30B; la discrepancia no esta explicada en la informacion disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 a 3,0 bpw (formato H6); el mismo autor publica variantes de 2,5, 3,25, 3,5, 4,0, 4,5, 5,0 y 6,0 bpw, ademas de una coleccion EXL3-SC autocalibrada |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors cuantizados en EXL3 (libreria `exllamav3`), 14,6 GB en el repositorio |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base: la model card de esta cuantizacion no describe el tipo de red (transformer denso, MoE, hibrido), el numero de capas, la atencion ni la ventana de contexto. Los metadatos del Hub etiquetan la arquitectura como `muse_glimmer` y el pipeline como `image-text-to-text`, lo que indica un modelo multimodal de texto e imagen, pero no se detalla el codificador visual ni el mecanismo de fusion.

Respecto al proceso de cuantizacion, la model card indica que se genero con `pack-llama` aplicando asignacion de bits sensible a la sensibilidad (`sensitivity-aware bit allocation`) y un pulido posterior a la cuantizacion, con formato H6. Las metricas de calidad se evaluaron con `qbench` de ExLlamaV3 contra una referencia BF16: perplejidad `wiki2` de 6,56 y perplejidad de traza multi-dominio `self-gen` de 1,55. Para esta variante de 3,0 bpw los valores son KL de 0,0333 y perplejidad de 6,72 (+2,38 %) en `wiki2`, y KL de 0,0633 y perplejidad de 1,64 (+5,95 %) en `self-gen`. No hay informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multiturno, segun la etiqueta `conversational`.
- Comprension de imagen y texto con generacion de texto (`image-text-to-text`), segun el pipeline declarado.
- Inferencia con decodificacion especulativa: la model card documenta el emparejamiento con drafters DFlash-2 de Honkware, configurables como `draft_model` en ExLlamaV3 >= 1.7.6 o TabbyAPI.
- El drafter de 2,8 bpw (1,3 GB) alcanza un tau de 4,13 en modo greedy, equivalente al 100,3 % del BF16 segun la tabla de la model card.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidad de razonamiento con modo de pensamiento extendido: no disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Atacado de imagenes y texto en GPUs de consumo: la cuantizacion de 3,0 bpw ocupa 9,7 GiB de VRAM, por lo que puede servir un modelo multimodal de la familia 30B en una RTX 4080 o 4090 sin depender de hardware de centro de datos.
- Asistentes conversacionales con entrada visual: por su pipeline `image-text-to-text`, puede integrarse en un chat que reciba capturas o fotografias y responda en texto, siempre que se valide el comportamiento del modelo base en la tarea concreta.
- Generacion acelerada con decodificacion especulativa: emparejado con el drafter DFlash-2 de 2,8 bpw, el tau documentado de 4,13 multiplica los tokens aceptados por paso de verificacion, util para reducir latencia en aplicaciones interactivas.
- Despliegue en servidores de bajo presupuesto: al caber en 10 GiB de VRAM, permite montar instancias de inferencia economicas con TabbyAPI o ExLlamaV3 en lugar de requerir A100/H100.
- Evaluacion comparativa de cuantizaciones: las tablas KL y de perplejidad de la model card permiten escoger el punto de la curva calidad/memoria (2,5 a 6,0 bpw) segun la VRAM disponible y la tolerancia a degradacion.
- Prototipado de pipelines multimodales en investigacion: la licencia Apache 2.0 permite usar la cuantizacion en entornos academicos y comerciales sin restricciones de pesos abiertos.
- Cache de contexto largo y procesamiento por lotes: ExLlamaV3 implementa paginacion de KV cache, lo que facilita servir varias peticiones concurrentes sobre la misma instancia.

## Benchmarks y rendimiento

La model card no publica resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tarea. Solo se documentan metricas de fidelidad de la cuantizacion frente a la referencia BF16, medidas con `qbench`:

| Variante | Footprint | VRAM | wiki2 KL | wiki2 PPL (delta) | self-gen KL | self-gen PPL (delta) |
|---|---:|---:|---:|---:|---:|---:|
| 2,5 bpw H6 | 13,1 GB | 8,3 GiB | 0,0655 | 6,89 (+4,98 %) | 0,1234 | 1,75 (+12,99 %) |
| 3,0 bpw H6 (esta) | 14,6 GB | 9,7 GiB | 0,0333 | 6,72 (+2,38 %) | 0,0633 | 1,64 (+5,95 %) |
| 3,25 bpw H6 | 15,4 GB | 10,5 GiB | 0,0297 | 6,71 (+2,17 %) | 0,0568 | 1,63 (+5,32 %) |
| 3,5 bpw H8 | 16,5 GB | 11,5 GiB | 0,0187 | 6,65 (+1,32 %) | 0,0334 | 1,59 (+2,97 %) |
| 4,0 bpw H8 | 18,1 GB | 13,0 GiB | 0,0102 | 6,61 (+0,69 %) | 0,0185 | 1,53 (-1,44 %) |
| 4,5 bpw H6 | 19,3 GB | 14,1 GiB | 0,0080 | 6,60 (+0,48 %) | 0,0153 | 1,57 (+1,55 %) |
| 5,0 bpw H6 | 20,9 GB | 15,6 GiB | 0,0043 | 6,58 (+0,22 %) | 0,0071 | 1,56 (+0,73 %) |
| 6,0 bpw H6 | 24,1 GB | 18,5 GiB | 0,0011 | 6,57 (+0,09 %) | 0,0017 | 1,55 (+0,14 %) |

Referencia BF16: perplejidad `wiki2` de 6,56 y perplejidad `self-gen` de 1,55.

En decodificacion especulativa, el drafter DFlash-2 de 2,8 bpw (1,3 GB) logra un tau de 4,13 en greedy (100,3 % del BF16) y 3,74 con temperatura 0,6; la tabla de la model card queda truncada en ese ultimo valor, por lo que no se dispone del resto de comparaciones.

## Requisitos de hardware

- VRAM estimada en inferencia: 9,7 GiB para esta variante de 3,0 bpw, segun la model card. El repositorio pesa 14,6 GB en disco.
- GPU recomendadas: el modelo cabe en GPUs de consumo con 12 GiB o mas, como RTX 3060 12 GB, RTX 4070 Ti, RTX 4080 y RTX 4090. En GPUs de 10 GiB el margen es minimo y dependera de la longitud de contexto y del tamano de la KV cache.
- Opciones de despliegue: ExLlamaV3 (libreria nativa requerida, `exllamav3`) y TabbyAPI, que admite el emparejamiento con drafters mediante `draft_model` en versiones >= 1.7.6. No es compatible con llama.cpp, Ollama ni TGI, que no cargan pesos EXL3.
- Aceleracion de decodificacion: el drafter DFlash-2 de 2,8 bpw ocupa 1,3 GB adicionales y alcanza un tau de 4,13 en generacion greedy.
- Latencia y throughput: no disponibles; solo se documenta el tau de la decodificacion especulativa.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de otros modelos de la misma categoria en la informacion proporcionada. La unica comparacion posible es interna, entre variantes de la misma cuantizacion:

| Modelo | Bits por peso | VRAM | wiki2 PPL (delta) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Muse-Glimmer-1.5-30B-exl3-2.5bpw | 2,5 | 8,3 GiB | 6,89 (+4,98 %) | Apache 2.0 | Honkware en el Hub |
| **Muse-Glimmer-1.5-30B-exl3-3.0bpw** | 3,0 | 9,7 GiB | 6,72 (+2,38 %) | Apache 2.0 | Honkware en el Hub |
| Muse-Glimmer-1.5-30B-exl3-4.0bpw | 4,0 | 13,0 GiB | 6,61 (+0,69 %) | Apache 2.0 | Honkware en el Hub |
| Muse-Glimmer-1.5-30B-exl3-6.0bpw | 6,0 | 18,5 GiB | 6,57 (+0,09 %) | Apache 2.0 | Honkware en el Hub |

La diferencia entre 3,0 y 2,5 bpw es de 1,4 GiB de VRAM y reduce la degradacion de perplejidad de 4,98 % a 2,38 %. La variante EXL3-SC autocalibrada del autor no tiene metricas publicadas en la informacion disponible.

## Limitaciones y advertencias

- No hay informacion sobre sesgos del modelo base ni sobre su comportamiento en idiomas distintos del que se haya usado en el entrenamiento; los idiomas soportados figuran como no disponibles.
- No se documenta temperatura de muestreo recomendada, formato de prompt ni plantilla de chat, por lo que el comportamiento conversacional dependera del modelo base.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de tarea, solo metricas de fidelidad de pesos.
- La cuantizacion introduce degradacion medible: +2,38 % de perplejidad en `wiki2` y +5,95 % en `self-gen` respecto al BF16.
- La discrepancia entre el nombre "30B" y los 7.300.811.136 parametros de pesos del Hub no esta explicada; conviene verificar el modelo base antes de firmar requisitos de memoria.
- Compatibilidad limitada: solo ExLlamaV3 y TabbyAPI; no hay GGUF ni versiones para llama.cpp u Ollama.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base podria tener condiciones adicionales no verificadas en la informacion proporcionada.
- La tabla de drafters aparece truncada en la model card, por lo que los datos de decodificacion especulativa con temperatura 0,6 no estan completos.
- El repositorio tiene 579 descargas y 3 likes en el momento de la consulta, con lo que hay poca validacion comunitaria de esta variante concreta.

## Enlaces

- Modelo cuantizado: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-3.0bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio de ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Herramienta pack-llama: https://github.com/Honkware/pack-llama
- Coleccion de todas las variantes EXL3: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-6b25bb4c2d51fcef685abb9c
- Coleccion EXL3-SC autocalibrada: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-sc-6b273f9fa3e4fc79afbf9046
- Variante 2,5 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-2.5bpw
- Variante 3,25 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-3.25bpw
- Variante 3,5 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-3.5bpw
- Variante 4,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-4.0bpw
- Variante 4,5 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-4.5bpw
- Variante 5,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-5.0bpw
- Variante 6,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-6.0bpw
- Drafter DFlash-2 de 2,8 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-2.8bpw
