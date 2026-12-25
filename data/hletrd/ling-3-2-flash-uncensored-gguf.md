# hletrd/Ling-3.2-flash-Uncensored-GGUF

## Resumen

Ling-3.2-flash-Uncensored-GGUF es un repositorio de cuantizaciones GGUF para llama.cpp del modelo Ling-3.2-flash en su variante "abliterated" (sin censura), publicadas por el usuario hletrd. El modelo original, Ling-3.2-flash, lo desarrolla inclusionAI y es un MoE multimodal nativo de 560.000 millones de parametros totales con 25.000 millones activos por token, ventana de contexto de 1 millon de tokens y entradas de texto, imagen y video. Segun los metadatos del Hub, los pesos completos suman 563.946.483.520 parametros.

El interes de este repositorio es practico: ofrece el modelo en formatos cuantizados desde IQ2_XXS (168,16 GB) hasta Q8_0 (599,64 GB), repartidos en ficheros divididos, junto con sidecars de Multi-Token Prediction (MTP) de la capa 72 para decodificacion especulativa. Ademas, la variante abliterated elimina los mecanismos de rechazo del modelo base, lo que permite usarlo en tareas de red teaming, generacion de contenido sin filtros y evaluacion de seguridad.

Por su tamano, no es un modelo que quepa en hardware de consumo: incluso el formato mas agresivo (IQ2_XXS, 168,16 GB) exige del orden de 384 GB de RAM de sistema para Q4_K_M con las capas de expertos en CPU, segun la propia model card. Esta orientado a servidores con memoria abundante y GPU de 24 GB o mas para las capas no expertas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida lineal (Hybrid-linear MoE): 63 capas KDA + 9 capas Gated MLA (ratio 7:1), 4 capas densas, 512 expertos enrutados, 1 experto compartido, 8 expertos activados |
| Parametros totales | 560B (563.946.483.520 segun metadatos del Hub) |
| Parametros activos | 25B por token |
| Longitud de contexto | 1.000.000 de tokens |
| Tipos de cuantizacion | IQ2_XXS (2,39 bits/peso), IQ2_S (2,87), IQ3_M (3,75), Q3_K_M (4,06), IQ4_XS (4,51), Q4_K_M (4,91), Q5_K_M (5,89), Q8_0 (8,51) |
| Idiomas soportados | no disponible (la model card no detalla la lista de idiomas) |
| Licencia | MIT (upstream inclusionAI/Ling-3.2-flash, revision e3042e5f) |
| Formato de pesos | GGUF dividido en multiples ficheros (lo que indica la libreria llama.cpp) mas sidecars MTP GGUF (Q4_K_M de 6,20 GB y Q8_0 de 10,07 GB) |

## Arquitectura y entrenamiento

El modelo base es un MoE hibrido lineal: 63 capas con KDA (Kimi Delta Attention) y 9 capas con Gated MLA, en proporcion 7:1, con 4 capas densas, 512 expertos enrutados, un experto compartido y 8 expertos activados por token. Es multimodal nativo (texto, imagen y video) y opera sobre una ventana de contexto de un millon de tokens. La model card original incluye ademas una capa 72 de Multi-Token Prediction, que este repositorio distribuye como sidecar independiente para decodificacion especulativa en llama.cpp (`--spec-type draft-mtp`).

Los detalles de datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) no aparecen en la informacion disponible. La model card upstream cita mejoras de generacion sobre Ling-3.1-flash en tareas de ingenieria y documento profesional, pero no detalla el proceso de post-entrenamiento. La variante "Uncensored" es un proceso de abliteration aplicado por hletrd sobre los pesos del modelo original, que elimina la direccion de rechazo. Las cuantizaciones se han medido contra el Q8_0 sin censura del propio repositorio sobre WikiText-2 (80x512), chat (40x512) y texto held-out (40x512), con metricas de KL Media, acuerdo Top-1 y tasa de rechazo.

## Capacidades

- Generacion de texto conversacional y mult-turno en contexto muy largo (hasta 1M de tokens en el modelo base).
- Razonamiento multi-paso y resolucion de tareas de ingenieria: 72,1% en DeepSWE segun la model card upstream (frente a 59,7% de Ling-3.1-flash-1019).
- Flujos cientificos de terminal: 19,1% de exito en Terminal-Bench-Science 0.1 (frente a 4,3% de la version anterior).
- Procesamiento de documentos profesionales largos: 24,8% de tasa all-pass en GDP.pdf (frente a 12,6%).
- Extraccion de texto, tablas y formulas: 92,1 en OmniDocBench 1.5.
- Tareas tipo agente sobre ficheros fuente (hojas de calculo, presentaciones, memos): Elo de 1.534 en AA-Briefcase v1.1.
- Capacidades multimodales (texto, imagen y video) en el modelo base; la model card del GGUF no confirma su disponibilidad en las cuantizaciones abliterated.
- Variante abliterated: sin mecanismos de rechazo, con 0/20 rechazos registrados en la bateria de evaluacion del autor.
- Decodificacion especulativa MTP con sidecar (aceptacion del 59,0% en H200 con una tasa de 1,12x en Q4_K_M).
- Soporte de tool calling / function calling y agentes: no disponible de forma explicita en la informacion proporcionada.

## Casos de uso

- Investigacion de seguridad y red teaming: la variante abliterated permite evaluar respuestas del modelo sin filtros de rechazo en escenarios controlados de auditoria de alineamiento, con 0/20 rechazos en la bateria del autor.
- Analisis de documentos legales o tecnicos extensos: la ventana de 1M de tokens y la puntuacion de 92,1 en OmniDocBench 1.5 lo hacen adecuado para extraer tablas, formulas y clausulas de contratos muy largos.
- Automatizacion de tareas de ingenieria sobre repositorios: el 72,1% de exito en DeepSWE indica capacidad para resolver tareas multi-paso sobre codigo existente, aunque en el GGUF conviene validar el rendimiento real tras la cuantizacion.
- Agentes que generan artefactos ofimaticos: con un Elo de 1.534 en AA-Briefcase v1.1, puede convertir ficheros fuente en hojas de calculo, presentaciones o memorandos mediante pipelines agenticos.
- Extraccion estructurada de informacion documental: para digitalizar tablas y formulas de PDFs tecnicos con salida estructurada; el coste de memoria exige servidores con 384 GB de RAM o mas incluso en Q4_K_M.
- Despliegue de chat conversacional con contexto largo: la decodificacion especulativa con sidecar MTP reduce la latencia (aceptacion 59,0%, velocidad 1,12x en H200), lo que mejora la experiencia en conversaciones multi-turno.
- Experimentacion con tecnicas de cuantizacion: el repositorio publica metricas de KL, Top-1 y tasa de rechazo por formato en accuracy-by-size.csv, utile para investigar el impacto de cuantizaciones extremas (2,39 bits/peso) en modelos MoE de gran tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor si publica metricas de calidad de cuantizacion que pueden servir como referencia de degradacion respecto al Q8_0 de su propio repositorio (WikiText-2 80x512, chat 40x512 y texto held-out 40x512):

| Cuantizacion | Tamano | Bits/peso | KL media | Top-1 | Tasa de rechazo (20) |
|---|---:|---:|---:|---:|---:|
| IQ2_XXS | 168,16 GB | 2,39 | 0,55101 | 78,00% | 0/20 |
| IQ2_S | 202,38 GB | 2,87 | 0,45299 | 80,34% | 0/20 |
| IQ3_M | 264,06 GB | 3,75 | 0,29154 | 85,48% | 0/20 |
| Q3_K_M | 286,54 GB | 4,06 | 0,18603 | 88,61% | 0/20 |
| IQ4_XS | 317,92 GB | 4,51 | 0,13187 | 91,04% | 0/20 |
| Q4_K_M | 345,84 GB | 4,91 | 0,12407 | 91,41% | 0/20 |
| Q5_K_M | 415,23 GB | 5,89 | 0,09324 | 92,75% | 0/20 |
| Q8_0 | 599,64 GB | 8,51 | 0,00000 | 100,00% | 0/20 |

Rendimiento de los sidecars MTP (contra Q8_0 en una NVIDIA H200, `-ngl 99 -ot 'exps=CPU' --spec-draft-ngl 99`, `--spec-draft-n-max 3`):

| Sidecar | Tamano | Tasa de aceptacion | Velocidad (tok/s) |
|---|---:|---:|---:|
| mtp-...-Q4_K_M.gguf | 6,20 GB | 59,0% | 1,12x (11,00 -> 12,28) |
| mtp-...-Q8_0.gguf | 10,07 GB | 59,0% | 0,89x (11,00 -> 9,81) |

## Requisitos de hardware

- VRAM estimada: el GGUF mas pequeno (IQ2_XXS) ocupa 168,16 GB; Q4_K_M ocupa 345,84 GB y Q8_0 599,64 GB. No cabe en una GPU convencional; requiere memoria de sistema + GPU.
- La model card indica que Q4_K_M necesita al menos 384 GB de RAM de host con las capas no expertas en una GPU de 24 GB o mas, mediante offload de expertos con `-ot 'exps=CPU'`.
- GPU recomendadas segun la informacion disponible: NVIDIA H200 (usada en las mediciones MTP); GPU de 24 GB o mas para capas no expertas en el caso de Q4_K_M.
- Aunque la VRAM se reduce con `-ngl` parcial, el almacenamiento del modelo completo (hasta 599,64 GB en Q8_0, 2.618,7 GB de tamano total del repo) exige servidores con mucha RAM y disco rapido.
- Opciones de despliegue: llama.cpp (`llama-cli` y `llama-server`) en version b13072+, ademas de servidores compatibles con endpoints. La model card incluye comandos de inicio y de decodificacion especulativa MTP.
- Latencia y throughput: las mediciones del autor en H200 con Q8_0 dan 11,00 tok/s en decodificacion sin MTP; con sidecar MTP Q4_K_M sube a 12,28 tok/s (1,12x). No se han publicado cifras de throughput para las cuantizaciones pequenas.
- Los ficheros se dividen en partes: IQ2_XXS en 4, Q4_K_M en 8, Q8_0 en 14. Es imprescindible mantener todas las partes juntas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Ling-3.2-flash (inclusionAI) | 560B totales / 25B activos | 1M tokens | Texto, imagen, video | MIT | Hugging Face, ModelScope, Computrix | Modelo base con filtros de seguridad; puntuacion 33 en AA Intelligence Index v5.0.2 |
| Ling-3.1-flash-1019 | no disponible | no disponible | no disponible | no disponible | Hugging Face | Predecesor; DeepSWE 59,7% frente a 72,1% del 3.2 |
| GLM-5.3-Flash (max effort) | no disponible | no disponible | no disponible | no disponible | no disponible | Usado como comparador en AA-Briefcase v1.1; Elo 1.448 frente a 1.534 de Ling-3.2-flash |

No se dispone de modelos comparables del mismo tamano y con cuantizaciones abliterated en la informacion proporcionada.

## Limitaciones y advertencias

- La variante abliterated elimina los mecanismos de rechazo: puede generar contenido que el modelo original filtra, con 0/20 rechazos en la evaluacion del autor. Requiere controles de uso y revisiones de contenido en produccion.
- La abliteration puede degradar capacidades en tareas que dependian de los mecanismos eliminados; no hay benchmarks comparativos del modelo abliterated frente al original en la informacion disponible.
- Riesgo de alucinacion: como todo modelo generativo, especialmente en tareas documentales y agenticas, no hay datos de calibracion en la informacion.
- La model card del GGUF no detalla los idiomas soportados; las capacidades multilingues concretas no estan disponibles.
- Restricciones de licencia: licencia MIT del modelo upstream; el repositorio pide revisar LICENSE y NOTICE. Las condiciones exactas del codigo y los pesos cuantizados no se detallan en la informacion.
- Requisitos de hardware extremadamente altos: minimo 168,16 GB de almacenamiento para IQ2_XXS y 384 GB de RAM para Q4_K_M; no es viable en equipos de consumo.
- La decodificacion especulativa MTP con sidecar Q8_0 reduce el rendimiento (0,89x); solo Q4_K_M mejora (1,12x).
- Los ficheros estan divididos en varias partes; una descarga incompleta o desordenada impide la carga.
- Las cuantizaciones por debajo de 4,5 bits/peso muestran degradacion notable (KL 0,55 en IQ2_XXS, Top-1 78%); no se recomiendan para tareas de precision.
- El modelo base se describe como multimodal, pero la disponibilidad de imagen y video en las cuantizaciones del repositorio no esta confirmada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/hletrd/Ling-3.2-flash-Uncensored-GGUF
- Modelo abliterated base: https://huggingface.co/hletrd/Ling-3.2-flash-Uncensored
- Modelo upstream: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Perfil de inclusionAI en Hugging Face: https://huggingface.co/inclusionAI
- ModelScope: https://modelscope.cn/models/inclusionAI/Ling-3.2-flash
- Computrix: https://computrix.ai/sg/models/modelservice-1793847516851001818
- Graficos de calidad de cuantizacion: https://huggingface.co/hletrd/Ling-3.2-flash-Uncensored-GGUF/resolve/main/accuracy-mean-kl-dark.png y https://huggingface.co/hletrd/Ling-3.2-flash-Uncensored-GGUF/resolve/main/accuracy-top1-dark.png
