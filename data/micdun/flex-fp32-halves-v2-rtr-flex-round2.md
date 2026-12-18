# micdun/flex-fp32-halves-v2-rtr-flex-round2

## Resumen

`flex-fp32-halves-v2-rtr-flex-round2` es un modelo de investigacion publicado por el usuario `micdun` que adapta Qwen2.5-VL-3B-Instruct a la generacion de informes de radiografias de torax mediante una arquitectura MoE de cuatro expertos. El modelo combina un experto publico (heredado del modelo base) con tres expertos de dominio entrenados sobre silos clinicos distintos: RexGradient (imagenes de 8 bits), PadChest (informes en ingles) y CheXpert. Es el resultado de fusionar tres ejecuciones independientes de una segunda ronda de entrenamiento con conjuntos de datos disjuntos respecto a la primera ronda.

El interes tecnico reside en la metodologia de fusion: cada ronda entrena solo el FFN de su experto y todas las filas del router (con una tasa de aprendizaje 10 veces mayor), manteniendo congelados el experto publico, los demas expertos de dominio y todos los pesos no pertenecientes al FFN. La fusion final toma el experto *e* de la ejecucion del silo *e* y promedia elemento a elemento las matrices del router de las tres ejecuciones. El modelo tiene 12.320.990.464 parametros en el checkpoint (frente a los ~3.700 millones del modelo base, por la expansion a cuatro expertos) y un tamano de repositorio de 24,7 GB.

Se trata de un modelo estrictamente de investigacion, sin evaluacion en conjunto de validacion reservado y explicitamente no apto para uso clinico. Su relevancia es metodologica: demuestra un esquema de entrenamiento federado por silos con fusion exacta de pesos y routers promediados, aplicable a dominios medicos con datos distribuidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE de 4 expertos sobre Qwen2.5-VL-3B-Instruct (`Flex_Qwen2_5_VLMoeForConditionalGeneration`, tipo `flex_qwen2_5_vl_moe`) |
| Parametros totales | 12.320.990.464 |
| Parametros activos | 4 expertos activos por token (`num_experts_per_tok: 4`) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos guardados en bf16; entrenamiento con pesos maestros en fp32 y autocast bf16) |
| Idiomas soportados | no disponibles (el silo PadChest contiene informes en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-VL-3B-Instruct |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-3B-Instruct y lo convierte en un MoE de cuatro expertos: el experto 0 es el experto publico (pesos originales del modelo base) y los expertos 1, 2 y 3 corresponden a RexGradient (8 bits), PadChest (informes en ingles) y CheXpert, respectivamente. La construccion se hizo en dos rondas. En la ronda 1, cada silo entreno solo su experto de dominio y su fila de router sobre la mitad de su conjunto de entrenamiento (split 50/50 con semilla 42). La fusion 1 fue exacta porque los modelos de la ronda 1 compartian todos los demas pesos, produciendo un MoE de cuatro expertos. En la ronda 2, cada ejecucion uso la otra mitad disjunta del silo, con los cuatro expertos activos por token, y entreno unicamente el FFN de su propio experto mas todas las filas del router (texto y vision, incluida la fila del experto publico), con pesos de router a 10 veces la tasa de aprendizaje (2e-4 frente a 2e-5). El experto publico, los otros expertos de dominio y todos los pesos no pertenecientes al FFN permanecieron congelados. La fusion 2 tomo el experto *e* de la ejecucion del silo *e* y calculo cada matriz de router como la media elemento a elemento de las tres ejecuciones.

El entrenamiento uso 1 epoca, AdamW, tasa de aprendizaje 2e-5 con calentamiento del 10 % y decaimiento lineal, semilla 42, checkpointing de gradientes y lote efectivo de 192 (2 por GPU x 24 pasos de acumulacion x 4 GPU). Los pesos entrenables se mantuvieron en float32 como pesos maestros con autocast bf16 en el paso forward/backward, y se convirtieron de nuevo a bf16 para el guardado. La perdida empleo la entropia cruzada lineal fusionada de Liger. Las tres ejecuciones de la ronda 2 tuvieron las siguientes cifras: RexGradient (experto 1), 69.955 filas, 365 pasos, perdida final 0,80 y media por epoca 0,86; PadChest (experto 2), 50.651 filas, 264 pasos, perdida final 1,00 y media 1,07; CheXpert (experto 3), 90.829 filas, 474 pasos, perdida final 1,16 y media 1,20. La configuracion guardada usa `num_experts_per_tok: 4` y `norm_topk_prob: false`, igual que en entrenamiento. No se ha ejecutado evaluacion sobre conjunto reservado.

## Capacidades

- Generacion de texto e imagen-texto a texto: el pipeline declarado es `image-text-to-text`, orientado a la generacion de informes a partir de radiografias de torax.
- Razonamiento multimodal: hereda las capacidades de Qwen2.5-VL-3B-Instruct para interpretar imagenes y producir texto asociado.
- Enrutamiento MoE con cuatro expertos activos por token, lo que permite que cada token combine informacion del experto publico y de los tres expertos de dominio.
- Capacidad de generar informes en ingles en el dominio PadChest; el silo RexGradient usa imagenes de 8 bits y CheXpert aporta su propio dominio de informes.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): vision heredada del modelo base; modo thinking y audio no disponibles.

## Casos de uso

- Investigacion en generacion automatica de informes de radiografia de torax: el modelo permite comparar el efecto de fusionar expertos de dominio procedentes de silos clinicos distintos (RexGradient, PadChest, CheXpert) sobre un mismo backbone Qwen2.5-VL-3B-Instruct, con particiones de datos disjuntas entre rondas.
- Estudio de metodologias de fusion de modelos MoE: sirve como referencia reproducible para esquemas de entrenamiento por silos con fusion exacta de pesos y promediado de matrices de router, dado que el model card documenta pasos, filas, perdidas y tasas de aprendizaje de cada ejecucion.
- Experimentos de aprendizaje federado simulado: la separacion 50/50 por silo con semilla 42 y las dos rondas permiten evaluar tecnicas de entrenamiento distribuido sin compartir datos entre instituciones.
- Analisis de enrutamiento MoE: al conservar `num_experts_per_tok: 4` y `norm_topk_prob: false`, el modelo permite inspeccionar como se distribuyen los tokens entre el experto publico y los tres expertos de dominio en imagenes de distintos silos.
- Prototipado de pipelines de image-text-to-text con `transformers` y endpoints compatibles: el tag `endpoints_compatible` indica que puede desplegarse en infraestructura compatible con la API de Hugging Face, siempre que se cargue el codigo `modeling/flex_qwen2_5_vl_moe` de FlexBagel.
- Docencia y formacion en arquitecturas MoE multimodales: el modelo ilustra de forma concreta la construccion de un MoE de cuatro expertos a partir de un modelo denso de 3B y el efecto de congelar selectivamente pesos no pertenecientes al FFN.
- Generacion de informes en ingles sobre el dominio PadChest: el experto 2 se entreno especificamente con informes en ingles de ese silo, por lo que es el candidato natural para experimentos de generacion textual en ese subdominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model card indica explicitamente que no se ha ejecutado evaluacion sobre conjunto reservado. Solo se reportan perdidas de entrenamiento:

| Ejecucion ronda 2 | Filas | Pasos | Perdida final | Media por epoca |
|---|---|---|---|---|
| RexGradient (8-bit) (experto 1) | 69.955 | 365 | 0,80 | 0,86 |
| PadChest (informes en ingles) (experto 2) | 50.651 | 264 | 1,00 | 1,07 |
| CheXpert (experto 3) | 90.829 | 474 | 1,16 | 1,20 |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint tiene 12.320.990.464 parametros guardados en bf16, lo que supone aproximadamente 24,6 GB solo de pesos. Con cuantizacion a 8 bits se reduciria a unos 12,3 GB y a 4 bits a unos 6,2 GB, aunque no se han publicado tipos de cuantizacion soportados ni verificados para esta arquitectura.
- GPU recomendadas: por el tamano del checkpoint en bf16, se necesita al menos una GPU con 24 GB o mas (por ejemplo, RTX 4090 de 24 GB queda muy justa; A100 de 40/80 GB, H100 de 80 GB o L40S de 48 GB son opciones mas realistas). No hay datos de despliegue publicados.
- Cabe en consumer GPU: en bf16 no cabe con holgura en ninguna consumer GPU actual; con cuantizacion a 4 u 8 bits podria caber en RTX 4090 o RTX 3090 de 24 GB, pero no esta verificado porque no se documentan cuantizaciones.
- Opciones de despliegue: la arquitectura `Flex_Qwen2_5_VLMoeForConditionalGeneration` (tipo `flex_qwen2_5_vl_moe`) no forma parte de `transformers`; la carga requiere el codigo `modeling/flex_qwen2_5_vl_moe` de FlexBagel. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El tag `endpoints_compatible` sugiere despliegue en endpoints compatibles con Hugging Face, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flex-fp32-halves-v2-rtr-flex-round2 | 12.320.990.464 (MoE, 4 expertos activos) | no disponible | sin evaluacion publicada; perdidas de entrenamiento 0,80 / 1,00 / 1,16 | no disponible | Hugging Face, requiere codigo FlexBagel |
| Qwen/Qwen2.5-VL-3B-Instruct | ~3.700 millones (denso) | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | Hugging Face, `transformers` estandar |
| Qwen2.5-VL-7B-Instruct | ~7.000 millones (denso) | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | Hugging Face, `transformers` estandar |

La comparativa se limita al modelo base y a su variante densa de mayor tamano, ya que no se dispone de datos de benchmarks ni de licencias en la informacion proporcionada. El modelo fusionado multiplica por mas de tres los parametros del base al expandir a cuatro expertos, a cambio de incorporar conocimiento de dominio de tres silos clinicos.

## Limitaciones y advertencias

- Modelo de investigacion: el model card declara explicitamente que es un modelo de investigacion para experimentos de generacion de informes de radiografia de torax y que no es apto para uso clinico.
- Sin evaluacion reservada: no se ha ejecutado evaluacion sobre un conjunto de validacion o test, por lo que no hay evidencia publicada de calidad clinica ni de generalizacion.
- Riesgo de alucinacion: al ser un modelo de generacion de texto sobre imagenes medicas y no haber evaluacion, el riesgo de informes inventados o incorrectos es alto y no esta cuantificado.
- Sesgos conocidos: no disponibles en la informacion proporcionada; los datos provienen de silos clinicos concretos (RexGradient, PadChest, CheXpert) con posibles sesgos de poblacion e institucion no documentados.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada y los idiomas soportados no estan disponibles; solo se confirma que el silo PadChest contiene informes en ingles.
- Restricciones de licencia: la licencia no esta disponible, por lo que no puede asumirse uso comercial sin verificacion previa con el autor.
- Dependencia de codigo externo: la carga requiere el codigo `modeling/flex_qwen2_5_vl_moe` de FlexBagel, que no forma parte de `transformers`; esto complica la integracion en produccion y la compatibilidad con herramientas estandar.
- Configuracion MoE especifica: `norm_topk_prob: false` y cuatro expertos activos por token implican que todos los expertos contribuyen en cada token, lo que reduce el ahorro computacional tipico de un MoE y aumenta el coste de inferencia.
- Router promediado: las matrices de router son la media elemento a elemento de tres ejecuciones con tasas de aprendizaje y filas distintas, lo que puede introducir un comportamiento de enrutamiento no optimizado para ningun silo concreto.
- Pesos convertidos a bf16: el entrenamiento uso pesos maestros en fp32 y el guardado se hizo en bf16, por lo que puede haber una perdida de precision no cuantificada respecto al estado de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/micdun/flex-fp32-halves-v2-rtr-flex-round2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Ronda 1, RexGradient: https://huggingface.co/micdun/flex-fp32-halves-v1-r1-rexgradient
- Ronda 1, PadChest: https://huggingface.co/micdun/flex-fp32-halves-v1-r1-padchest
- Ronda 1, CheXpert: https://huggingface.co/micdun/flex-fp32-halves-v1-r1-chexpert
- Ronda 2, RexGradient (experto 1): https://huggingface.co/micdun/flex-fp32-halves-v2-rtr-r2-rexgradient-expert1
- Ronda 2, PadChest (experto 2): https://huggingface.co/micdun/flex-fp32-halves-v2-rtr-r2-padchest-expert2
- Ronda 2, CheXpert (experto 3): https://huggingface.co/micdun/flex-fp32-halves-v2-rtr-r2-chexpert-expert3
- Codigo de arquitectura FlexBagel `modeling/flex_qwen2_5_vl_moe`: no disponible como enlace directo en la informacion proporcionada
