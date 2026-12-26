# Maani/ARN.QWN3.8-27B

## Resumen
ARN.QWN3.8-27B es un modelo de lenguaje multimodal (procesamiento de texto e imagen, pipeline image-text-to-text) obtenido mediante cuantizacion no uniforme del modelo Qwen/Qwen3.8-27B. Lo publica el usuario Maani en Hugging Face a partir de los pesos GSQ-RCO GGUF generados por ISTA-DASLab (Institute of Science and Technology Austria). Resuelve el problema de desplegar un modelo de 27.000 millones de parametros en hardware de consumo manteniendo una calidad cercana al modelo base en BF16.

La propuesta es tecnica: en lugar de una precision uniforme por todos los tensores, cada tensor recibe su propio tipo de cuantizacion (IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S) mediante una busqueda guiada por gradiente sujeta a un presupuesto de tamano. El resultado son ficheros GGUF estandar de entre 8,4 y 11,8 GB que se ejecutan sin modificaciones en llama.cpp, Ollama y LM Studio, e incluyen un proyector de vision en BF16 (mmproj) de 0,9 GB para entrada multimodal.

El modelo base tiene 26.895.998.464 parametros (~27B), licencia Apache-2.0 y se distribuye como pesos GGUF de repositorio de 31,2 GB. La variante recomendada, IQ3_S (3,50 bits por peso, 11,8 GB), se presenta como «task-lossless» frente al modelo base BF16 en los benchmarks del autor del quant (empate exacto en AIME25 y LiveCodeBench v6).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible con detalle (modelo base Qwen/Qwen3.8-27B; incluye cabezal de prediccion multi-token, MTP, y modulo de vision mmproj) |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no aplicable / no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XS (2,50 bpw, 8,4 GB), IQ2_S (2,75 bpw, 9,3 GB), IQ3_XXS (3,00 bpw, 10,1 GB), IQ3_S (3,50 bpw, 11,8 GB); no uniformes, con tipo por tensor mediante GSQ + RCO |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF; proyector de vision mmproj en BF16; builds opcionales `-mtp` |

## Arquitectura y entrenamiento
Los pesos base provienen de Qwen/Qwen3.8-27B y la cuantizacion se hace en post-entrenamiento (PTQ, sin reentrenar el modelo). El mecanismo combina dos metodos de DASLab: GSQ (Gumbel-Softmax Quantization), que aprende de forma conjunta las asignaciones de rejilla por coordenada y las escalas por grupo mediante una relajacion Gumbel-Softmax para cuantizacion escalar a 2-3 bits; y RCO (Riemannian Constrained Optimization), que asigna a cada uno de los N tensores uno de K tipos de cuantizacion bajo un presupuesto de tamano exacto, reformulado como una variedad de Riemann suave en espacio de logits para optimizar directamente sobre la perdida de la tarea sin hiperparametros especificos de la restriccion.

El repositorio incluye ademas un proyector de vision (encoder + projector) en BF16, comun a todas las cuantizaciones, y variantes `-mtp` de ~0,35 GB adicionales que incorporan el cabezal de Multi-Token Prediction para decodificacion especulativa en llama.cpp, con el mismo rendimiento del modelo. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF, DPO o etapas de ajuste por refuerzo.

## Capacidades
- Generacion de texto conversacional (tag `conversational`, endpoints-compatible).
- Entrada multimodal image-text-to-text: procesamiento de imagenes mediante el proyector mmproj en BF16.
- Razonamiento y matematicas de competicion: el quant evalua AIME25 y GPQA-Diamond.
- Generacion de codigo: evaluada con LiveCodeBench v6.
- Decodificacion especulativa mediante cabezal MTP en llama.cpp (builds `-mtp`).
- Cuantizacion de precision mixta adaptada por tensor (GSQ-RCO), orientada a despliegue local.
- Multiples capacidades del modelo base (tool calling, agentes, multilingue) no se especifican de forma explicita en la informacion disponible.

## Casos de uso
- Despliegue local de un modelo de ~27B en una GPU de consumo: la variante IQ3_S (11,8 GB) o IQ2_S (9,3 GB) permiten cargar el modelo junto al proyector de vision (0,9 GB) y un margen de contexto en GPUs de 16-24 GB usando llama.cpp u Ollama.
- Asistente multimodal sobre imagenes en estacion local: con el mmproj BF16 el modelo admite input de imagen y texto (descripcion, extraccion, preguntas sobre capturas) sin depender de servicios en linea.
- Evaluacion de calidad de cuantizacion para investigacion: el paquete IQ2/IQ3 a distintos bpw permite medir trade-offs de precision vs. rendimiento y decidir el punto operativo dentro de un pipeline de benchmarking propio.
- Generacion de codigo en entornos con presupuesto de memoria: el LIVEcodEBench v6 reportado del quant IQ3_S (85,71) soporta usos de asistencia de programacion en maquinas sin GPU de datacenter.
- Servidor de inferencia en produccion de baja latencia con decodificacion especulativa: activando la build `-mtp` en llama.cpp se reduce latencia por token manteniendo la calidad del quant.
- Razonamiento matematico local: la variante IQ3_S iguala al base en AIME25 (100,00) segun la evaluacion del autor del quant, util para asistencia de problemas competitivos sin salida a la nube.
- Distribucion eficiente de un modelo grande a equipos: el repo de 31,2 GB concentra cuatro cuantizaciones, facilitando eleccion de tamano segun la maquina destino.

## Benchmarks y rendimiento

Resultados declarados por el autor del quant frente al modelo base en BF16 (la model card solo detalla la variante IQ3_S y algunas cifras sueltas; la tabla completa de resultados no esta disponible en la informacion proporcionada):

| Benchmark | Qwen3.8-27B base (BF16) | GSQ-RCO IQ3_S | Diferencia |
|---|---|---|---|
| AIME25 | 100.00 | 100.00 | 0.00 |
| LiveCodeBench v6 | 85.71 | 85.71 | 0.00 |
| GPQA-Diamond | no disponible | no disponible | ≤0.51 |

Adicionalmente la model card indica que IQ2_XS (2,50 bpw) queda por encima del baseline BF16 en zero-shot y que IQ2_S (2,75 bpw) iguala al base en AIME25. No se han publicado resultados de benchmarks propios de la ficha ARN.QWN3.8-27B ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo cuantizado: ~8,4 GB (IQ2_XS), ~9,3 GB (IQ2_S), ~10,1 GB (IQ3_XXS), ~11,8 GB (IQ3_S) de pesos en disco; sumar ~0,9 GB del mmproj si se usa vision, mas KV cache y overhead de runtime.
- GPU recomendadas: un modelo de 27B cuantizado a 2-3,5 bpw cabe en RTX 3090/4090 (24 GB) con contexto moderado y en GPUs de 16 GB con cuantizaciones IQ2/IQ3 y fuera de memoria reducida; para mayor contexto en produccion caben en A100 40/80 GB o H100 (con aprovechamiento completo del modelo); no se detallan configuraciones para GPUs pequeñas.
- Cabe en GPU de consumo: si, en tarjetas de 12-24 GB para los tamaños IQ2/IQ3 con carga en GPU de llama.cpp, segun cuanta ventana de contexto se quiera.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio (compatibilidad declarada); endpoints-compatible. vLLM/TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles de forma explicita; la model card incluye una grafica de decodificacion especulativa con el cabezal MTP que sugiere mejora en velocidad de generacion, sin cifras en texto.
- Cabezal MTP opcional: builds `-mtp` añaden ~0,35 GB y requieren runtime con soporte de decodificacion especulativa en llama.cpp.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ARN.QWN3.8-27B (GSQ-RCO GGUF, 4 tamaños) | ~27B (26,90B) | no disponible | IQ3_S igual a base en AIME25/LiveCodeBench v6 (datos del autor del quant) | Apache-2.0 | GGUF en Hugging Face; llama.cpp/Ollama/LM Studio |
| Qwen/Qwen3.8-27B (base BF16) | ~27B | no disponible | referencia BF16 del quant | no disponible | modelo base en Hugging Face |
| ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF | ~27B | no disponible | fuente original de los pesos GSQ-RCO | Apache-2.0 (segun esta ficha) | GGUF en Hugging Face |
| Otras cuantizaciones GGUF del mismo base (q4_k_m, etc.) | ~27B | no disponible | precision uniforme por tensor | heredada del base | no disponible en la informacion |

Comparacion limitada: no se dispone de otros modelos de 27B publicados en la informacion para contrastar parametros, contexto y rendimiento; los datos de terceros son no disponibles.

## Limitaciones y advertencias

- La model card procede de una plantilla del release original (ISTA-DASLab); los datos de benchmarks detallados y el frente completo de evaluacion no aparecen en la informacion disponible, solo las cifras de IQ3_S mencionadas.
- Es una cuantizacion post-entrenamiento: las variantes IQ2 (2,5-2,75 bpw) implican mayor riesgo de degradacion fuera de los benchmarks declarados (contextos largos, idiomas distintos, tareas fuera de distribucion).
- No se detallan los idiomas soportados ni la longitud de contexto: no se puede asumir equivalencia con el base sin verificarlo.
- Sesgos, datos de entrenamiento, uso de RLHF/DPO y politicas de alineacion no disponibles en la informacion.
- Licencia declarada Apache-2.0 en el repo y en el modelo del fichero, pero conviene verificar la licencia aplicable al modelo base y a los pesos originales de ISTA-DASLab antes de uso comercial.
- La variante con vision depende del mmproj BF16 independiente: si no se carga, el modelo actua solo texto; el estado del mmproj no esta garantizado en todos los runtimes.
- La decodificacion especulativa requiere build `-mtp` y un runtime con soporte; sin ella no hay ganancia de velocidad declarada.
- No hay evidencia en la informacion sobre tool calling, agentes o function calling: no deben asumirse sin evaluacion propia.
- El repo tiene 0 likes y 3.475 descargas: revision editorial minima por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maani/ARN.QWN3.8-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio original de pesos GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Paper RCO: https://arxiv.org/abs/2605.00649
- Codigo GSQ: https://github.com/IST-DASLab/GSQ
- Codigo RCO: https://github.com/IST-DASLab/RCO
- Organizacion DASLab (IST Austria): https://github.com/IST-DASLab
- Qwen Chat: https://chat.qwen.ai
