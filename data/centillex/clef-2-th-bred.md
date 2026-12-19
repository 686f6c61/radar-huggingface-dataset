# centillex/Clef-2-TH-Bred

## Resumen

Clef-2-TH-Bred es un modelo derivado de Cloudflare/clef-2, obtenido mediante cruce evolutivo de pesos (merge evolutivo con algoritmos geneticos y estrategias de evolucion) para especializarlo en tareas de razonamiento en tailandes. Lo desarrolla el usuario centillex y se publica bajo licencia Apache 2.0 con soporte para tailandes (th) e ingles (en). El modelo parte de la familia Qwen4-35B-A3B, lo que sugiere una arquitectura Mixture-of-Experts con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos, aunque la model card no explicita estas cifras.

El problema que aborda es el bajo rendimiento del modelo base en tareas culturales y normativas tailandesas especificas: reloj de 6 horas, unidades tradicionales tailandesas y calculos de edad/fiscalidad bajo la seccion 118. Segun la model card, el proceso de crianza evolutiva en cuatro rondas eleva la precision en el conjunto de prueba sellado ("Sealed Unseen Test") del 47,9% al 89,6% en la categoria "Thai Weak Overall", manteniendo el 100% en ingles y en tareas de vision sobre recibos.

Es relevante porque documenta un metodo reproducible de mejora de modelos mediante merge de pesos y evolucion, con evaluacion estricta en conjuntos disjuntos, y porque ofrece una variante "soberana" en tailandes sin reentrenamiento completo. El repositorio ocupa 82,3 GB, lo que indica pesos en precision alta (probablemente BF16/FP16) de un modelo de gran tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (derivada de Qwen4-35B-A3B y Cloudflare/clef-2; detalles no disponibles) |
| Parametros totales | No disponible (el nombre del modelo base sugiere ~35B, sin confirmar en la model card) |
| Parametros activos | No disponible (el nombre del modelo base sugiere ~3B, sin confirmar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo contiene pesos de 82,3 GB; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Tailandes (th) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repo de 82,3 GB; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base Cloudflare/clef-2, que a su vez se apoya en Qwen/Qwen4-35B-A3B, un transformer con capas de mezcla de expertos. La model card no detalla el numero de capas, dimensiones ni atencion, pero si describe la intervencion sobre pesos: los cambios se concentran en tensores densos de `shared_expert`, `attn` y `lm_head`, sin modificar los expertos MoE. En la ronda 1 se indica que OpenThai2.2 modifica solo 251 tensores no nulos (3,83 GB) en esas componentes densas.

El entrenamiento no es un preentrenamiento clasico, sino un proceso de "crianza" en espacio de pesos en cuatro rondas: algoritmos geneticos con poblacion P=40, Adam-ES antitetico con P=48, y LoRAs especializadas (Parent C con 582 reglas sinteticas, Parent D con 552 casos dificiles, Parent E multimodal con 540 casos de texto y repeticion visual de recibos). Se aplican tecnicas de coevolucion AC/DC, cruce Pareto y "Wisp script guarding" sobre `lm_head`. No se mencionan datos de preentrenamiento, numero de tokens, ni uso de RLHF/DPO.

## Capacidades

- Generacion de texto en tailandes e ingles.
- Razonamiento sobre convenciones culturales tailandesas: reloj de 6 horas, unidades tradicionales tailandesas, calculo de edad y ano fiscal bajo la seccion 118.
- Capacidades multimodales: evaluacion sobre fotos de recibos ("Unseen Receipt Photos EN+TH") con alineacion de logits visuales.
- Guardas de idioma: el modelo incluye mecanismos para evitar fugas de caracteres Han o cirilicos en modo dual ("Dual-Mode Stray Han/Cyrillic").
- Razonamiento con triple negacion y contrafactuales en tailandes (mencionado en la ronda 4).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Modo thinking: no disponible en la informacion.

## Casos de uso

- Atencion al cliente en tailandes: el modelo puede gestionar consultas sobre fechas, edades y plazos administrativos tailandeses, donde el modelo base fallaba (47,9% de acierto), gracias a la mejora al 89,6% en el conjunto sellado.
- Procesamiento de documentos fiscales tailandeses: calculo de ano fiscal y edad bajo la seccion 118 con un 93,8% de precision en el conjunto de prueba, adecuado para automatizar validaciones en gestoria.
- Digitalizacion de recibos con vision: extraccion de informacion de fotos de recibos en ingles y tailandes con un 100% de acierto en el conjunto sellado, util para pipelines de contabilidad.
- Conversion de unidades tradicionales tailandesas: interpretacion de unidades historicas en textos legales o historicos con un 87,5% de acierto, para sistemas de archivo y traduccion.
- Interpretacion del reloj de 6 horas tailandes: conversion de horas expresadas en el sistema tradicional tailandes a formato estandar, con un 87,5% de acierto, para aplicaciones de agenda y logistica.
- Sistemas bilingues de guarda de idioma: el modelo mantiene el 100% en pruebas en ingles y controla fugas de caracteres no deseados, util en asistentes que deben responder en el idioma del usuario sin mezclar alfabetos.
- Evaluacion comparativa de tecnicas de merge evolutivo: el logbook detallado permite reproducir el proceso de mejora para investigacion en fusion de modelos.

## Benchmarks y rendimiento

La model card reporta resultados sobre un conjunto de prueba sellado y disjunto ("Sealed Unseen Test"), con 0% de solapamiento verificado entre rondas:

| Categoria (Sealed Unseen Test) | Baseline Clef-2 | Ronda 1 | Ronda 2 | Ronda 3 | Ronda 4 (Pareto + Wisp) | Ganancia vs base |
|---|---:|---:|---:|---:|---:|---:|
| Thai Weak Overall (48) | 47,9% (2,200) | 47,9% (1,632) | 79,2% (0,484) | 89,6% (0,203) | 89,6% (0,216) | +41,7% |
| Thai 6-Hour Clock (16) | 43,8% (3,262) | 43,8% (2,382) | 81,2% (0,369) | 87,5% (0,206) | 87,5% (0,218) | +43,8% |
| Thai Traditional Units (16) | 37,5% (1,843) | 43,8% (1,397) | 75,0% (0,477) | 87,5% (0,179) | 87,5% (0,229) | +50,0% |
| BE Age / Fiscal Year / §118 (16) | 62,5% (1,494) | 56,2% (1,116) | 81,2% (0,607) | 93,8% (0,225) | 93,8% (0,203) | +31,2% |
| English SystemOne Guard (8) | 100,0% | 100,0% | 100,0% | 100,0% | 100,0% (0,019) | +0,0% |
| Thai Strong Guard (8) | 87,5% | 87,5% | 87,5% | 87,5% | 87,5% (0,274) | +0,0% |
| Unseen Receipt Photos EN+TH (32) | 96,9% | 96,9% | 96,9% | 93,8% | 100,0% (0,128) | +3,1% |
| Visual EN-TH Δlogit Bias | -0,703 | -0,630 | -0,426 | -0,333 | -0,345 | — |
| Dual-Mode Stray Han/Cyrillic | 1/3 | 0/3 | 0/3 | 3/3 | 1/3 (Entity True) | — |

Los valores entre parentesis corresponden a NLL (negative log-likelihood) segun la notacion de la model card. No se reportan benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion. El repo ocupa 82,3 GB, lo que sugiere pesos en BF16/FP16; en cuantizacion de 4 bits un modelo de ~35B totales ocuparia aproximadamente 18-20 GB, pero no se confirma el numero de parametros.
- GPU recomendadas: no disponible en la informacion. Para un modelo de ~35B en BF16 se requeririan GPUs de 80 GB (A100/H100) o configuraciones multi-GPU.
- Cabe en consumer GPU: no disponible; depende de la cuantizacion, que no se documenta.
- Opciones de despliegue: no disponible en la informacion (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponible en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clef-2-TH-Bred | No disponible (~35B totales segun base) | No disponible | 89,6% Thai Weak; 100% EN; 100% vision recibos | Apache 2.0 | Hugging Face (centillex/Clef-2-TH-Bred) |
| Cloudflare/clef-2 (base) | No disponible | No disponible | 47,9% Thai Weak; 100% EN; 96,9% vision recibos | No disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | ~35B totales, ~3B activos (segun nombre) | No disponible | No disponible | No disponible | Hugging Face |
| centillex/OpenThai2.2-Qwen4-35b-a3b-Wisp | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| iapp/OpenThai2.2-Qwen4-35b-a3b | No disponible | No disponible | No disponible | No disponible | Hugging Face |

La comparativa se limita a los modelos emparentados citados en la model card; no se dispone de datos de benchmarks de los modelos alternativos.

## Limitaciones y advertencias

- Riesgo de alucinacion: no se documenta; el modelo se evalua en tareas cerradas y culturales, pero no hay analisis de alucinacion en dominio abierto.
- Sesgos conocidos: no disponibles en la informacion.
- Limitaciones de contexto o idioma: solo se declaran tailandes e ingles; el rendimiento en otros idiomas no se evalua. La longitud de contexto no se especifica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe verificar la licencia de los modelos base (Cloudflare/clef-2 y Qwen/Qwen4-35B-A3B) cuyas condiciones podrian imponer restricciones adicionales.
- Caveats para produccion: el modelo se mejora mediante merge evolutivo sobre pesos, lo que puede introducir deriva en capacidades no evaluadas; la ronda 3 mostro fugas de caracteres Han en 3/3 casos en modo dual, corregidas parcialmente en la ronda 4 (1/3). El sesgo visual EN-TH Δlogit sigue siendo negativo (-0,345), lo que indica una preferencia por el ingles en tareas visuales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni validacion independiente.
- La model card es un "logbook" de experimentos; los resultados son autoinformados y no han sido replicados por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/centillex/Clef-2-TH-Bred
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base: https://huggingface.co/centillex/OpenThai2.2-Qwen4-35b-a3b-Wisp
- Modelo base: https://huggingface.co/iapp/OpenThai2.2-Qwen4-35b-a3b
