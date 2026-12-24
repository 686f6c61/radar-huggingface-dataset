# beileng/rewrite4-medium-bf16

## Resumen

rewrite4-medium-bf16 es un modelo de generacion de texto en chino desarrollado por beileng, obtenido mediante ajuste fino del modelo base Qwen/Qwen3.8-27B. Su proposito es la reescritura de novelas web, ficcion china y texto de rol para eliminar el llamado "sabor a IA" (patrones de escritura estereotipados o "de ocho pies" tipicos de los LLM), no la creacion desde cero ni la continuacion de texto.

Se distribuye en precision BF16 original con un tamano de repositorio de 54,7 GB, lo que lo situa como referencia de calidad y como base para cuantizaciones posteriores. El modelo incorpora una cabeza MTP (multi-token prediction) reentrenada nativamente para decodificacion especulativa, y la version actual (compacta, de 27B densos) es presentada por el autor como superada por la generacion rewrite4-flash basada en un MoE disperso de Qwen4-35B-A3B con solo 3B activos: mejor velocidad, menor requisito de despliegue y mayor calidad. La descarga registrada en el momento de esta ficha es de 647.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Qwen/Qwen3.8-27B, con cabeza MTP integrada |
| Parametros totales | 27B (segun identificador y model card; recuento de parametros sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (este repo); FP8; NVFP4; GGUF Q8_0, Q4_K_M, Q3_K_M, IQ4_XS, IQ3_XS |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 (sujeta en ultima instancia a los terminos de Qwen) |
| Formato de pesos | Safetensors (libreria transformers) |
| Tamano del repositorio | 54,7 GB (50,9 GiB) |
| Fecha de creacion / actualizacion | 2026-12-04 / 2026-12-23 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B y se entrena sobre un dataset denominado "v15" (el autor menciona tambien la etiqueta "rewrite4-medium"). La arquitectura es un transformer denso de 27B parametros, sin mezcla de expertos, al que se ha incorporado una cabeza MTP reentrenada que permite decodificacion especulativa; el repo incluye ademas un borrador opcional externo DFlash2 (3,6 GiB) del que el autor advierte que "la aceleracion es limitada".

La model card remite a un informe tecnico (TECHNICAL_REPORT.md) para los detalles de construccion del dataset, las dos fases de entrenamiento, los rangos de descomposicion SVD por capas, la recalibracion de parametros de muestreo, la destilacion MTP y la cuantizacion. No se especifica en la informacion proporcionada el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO. La generacion posterior rewrite4-flash si menciona alineamiento por RL online con GRM y BRPO, pero eso corresponde a la nueva version, no a este checkpoint.

## Capacidades

- Reescritura de prosa china dirigida a eliminar estereotipos estilisticos de LLM ("去 AI 味") en novelas web y ficcion.
- Redaccion conversacional y de rol, con enfasis declarado en consistencia de persona y de interlocutores.
- Preservacion sin perdida de HTML y de barras de estado de interfaz (front-end status bars) en el texto de entrada.
- Mejora en dominios perifericos o poco frecuentes, segun el autor.
- Decodificacion especulativa mediante cabezas MTP integradas; existe tambien un borrador DFlash2 externo opcional.
- Soporte de agentes, tool calling, razonamiento avanzado o matematicas: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Reescritura de capitulos de novelas web: el modelo toma un texto generado por LLM y lo reescribe para eliminar formulas repetitivas, manteniendo trama y personajes. Es el proposito principal y el entrenamiento esta dedicado a ello.
- Limpieza de texto de rol para SillyTavern: el backend oficial bei-leng/rewrite ofrece integracion directa con SillyTavern, y el modelo reescribe las respuestas preservando las etiquetas HTML y las barras de estado típicas de las tarjetas de personaje.
- Redaccion asistida en editor web: el backend incluye localizacion de cuerpo de texto ("locate") y puntuacion oracional JEVnovel, de modo que el modelo se usa como motor de reescritura detras de una interfaz web sin configuracion manual.
- Servicio de API de reescritura: el backend puede exponerse como endpoint; util para integrar la reescritura en una plataforma editorial o en un flujo de pre-publicacion de novelas.
- Control de calidad de corpus literarios: dado su enfasis en preservar HTML y estructuras de estado, sirve para normalizar texto de fuentes de scraping sin romper marcado.
- Investigacion sobre estilos de escritura: permite estudiar como cambian las marcas estilisticas de LLM al reescribir en generaciones sucesivas del modelo (el autor documenta el efecto de los parametros de muestreo).
- Escenario de rol multiusuario: el autor declara mejoras en consistencia de persona e interlocutores, relevante para conversaciones de rol largas o con varios personajes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo afirma mejoras cualitativas respecto a generaciones anteriores y remite al TECHNICAL_REPORT.md, que no se incluye aqui.

## Requisitos de hardware

- Inferencia en BF16: 50,9 GiB (54,7 GB); requiere GPU de 80 GB o reparto en varios dispositivos.
- FP8 (28,3 GiB): perfil de servicio para GPUs de 48 GB o superiores, segun el autor.
- NVFP4 (18,3 GiB): disenado para vLLM en GPUs Blackwell.
- GGUF Q8_0 (27,1 GiB): 32 GB o mas de VRAM.
- GGUF IQ4_XS (13,4 GiB): recomendado por el autor para GPUs de consumo de 16 GB.
- GGUF Q4_K_M (15,8 GiB): perfil comun de 24 GB de VRAM.
- GGUF Q3_K_M (12,8 GiB): 16 GB con margen para contexto amplio.
- GGUF IQ3_XS (11,4 GiB): compresion de un extremo para 12 GB de VRAM.
- Borrador DFlash2 opcional: 3,6 GiB adicionales; el autor advierte que la aceleracion es limitada.
- Opciones de despliegue: transformers, vLLM (obligatorio para NVFP4), llama.cpp/Ollama para GGUF, y backend propio bei-leng/rewrite.
- Latencia y throughput: no disponible.
- Nota del autor: la generacion rewrite4-flash, con 3B activos y 20,5B de tabla PLE cargable en memoria del sistema, es mas ligera y mas rapida, y se ofrece en NVFP4, GGUF Q4_K_M y GGUF Q3_K_M.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite4-medium-bf16 | 27B denso | No aplica | No disponible | Apache-2.0 | Hugging Face + backend bei-leng/rewrite |
| rewrite4-medium-fp8 | 27B denso | No aplica | No disponible | Apache-2.0 | Hugging Face (28,3 GiB) |
| rewrite4-flash (BRPO) | 35B MoE | 3B | No disponible | No disponible en esta ficha | Hugging Face (NVFP4, Q4_K_M, Q3_K_M) |
| Qwen/Qwen3.8-27B | 27B | No aplica | No disponible | Terminos Qwen | Hugging Face (modelo base) |

La comparacion cuantitativa de benchmarks entre estos modelos no esta disponible en la informacion proporcionada. Cualitativamente, el autor situa a rewrite4-flash por delante de este checkpoint en velocidad, facilidad de despliegue y calidad de reescritura.

## Limitaciones y advertencias

- Solo chino (zh); no se garantiza calidad en otros idiomas.
- Es un modelo de reescritura, no de creacion ni continuacion: usarlo fuera de ese ambito queda fuera de su entrenamiento declarado.
- Los parametros de muestreo son criticos: el autor exige top_p = 1,0, top_k = -1, repetition_penalty = 1,0 sin presence_penalty ni frequency_penalty, y truncado exclusivo por min_p. El aviso menciona que los problemas de sintaxis y omisiones de este version se debian a los parametros de control (texto truncado en la model card).
- Cada version de la serie rewrite requiere su propio system prompt; usar el de otra version produce comportamiento incorrecto.
- Riesgo de alucinacion, sesgos de entrenamiento y limitaciones de contexto: no disponible en la informacion proporcionada.
- Aunque la licencia del repo es Apache-2.0, el autor precisa que los terminos de licencia aplicables son los de Qwen oficial.
- El autor declara que el modelo es solo para investigacion y prohibe usos ilegales o indebidos.
- Recomendacion del autor: para nuevas instalaciones seleccionar rewrite4-flash en lugar de este checkpoint.
- La cifra de parametros proviene de las etiquetas y no esta verificada; no inferir VRAM de los meta-datos del recuento.

## Enlaces

- Repositorio principal (BF16): https://huggingface.co/beileng/rewrite4-medium-bf16
- Informe tecnico: https://huggingface.co/beileng/rewrite4-medium-bf16/blob/main/TECHNICAL_REPORT.md
- Backend de reescritura: https://github.com/bei-leng/rewrite
- Coleccion rewrite4-medium (todas las precisiones): https://huggingface.co/collections/beileng/rewrite4-medium-6b12d7539eeb5c5782b1138e
- Coleccion rewrite4-flash (BRPO): https://huggingface.co/collections/beileng/rewrite4-flashbrpo-6b266c8c240dc30859539fbe
- rewrite4-medium-fp8: https://huggingface.co/beileng/rewrite4-medium-fp8
- rewrite4-medium-nvfp4: https://huggingface.co/beileng/rewrite4-medium-nvfp4
- rewrite4-medium-q8_0: https://huggingface.co/beileng/rewrite4-medium-q8_0
- rewrite4-medium-iq4xs: https://huggingface.co/beileng/rewrite4-medium-iq4xs
- rewrite4-medium-q4km: https://huggingface.co/beileng/rewrite4-medium-q4km
- rewrite4-medium-q3km: https://huggingface.co/beileng/rewrite4-medium-q3km
- rewrite4-medium-iq3xs: https://huggingface.co/beileng/rewrite4-medium-iq3xs
- rewrite4-medium-dflash2: https://huggingface.co/beileng/rewrite4-medium-dflash2
- rewrite4-flash NVFP4: https://huggingface.co/beileng/rewrite4-flash-in-brpo-nvfp4
- rewrite4-flash GGUF Q4_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q4km
- rewrite4-flash GGUF Q3_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q3km
