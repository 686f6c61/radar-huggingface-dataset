# nchapman/d3-flash-W4A16-HGPTQ

## Resumen

d3-flash-W4A16-HGPTQ es una version cuantizada a 4 bits del modelo vllm-sr/d3-flash, el modelo "Decision 3.0" de 9B parametros desarrollado por el equipo de vLLM Semantic Router. No es un modelo generativo de proposito general, sino un clasificador de decisiones disenado para enrutamiento semantico y clasificacion zero-shot en pipelines de inferencia LLM. La cuantizacion la firma nchapman y emplea GPTQ con rotacion Hadamard (HGPTQ) en formato W4A16, es decir, pesos a 4 bits con activaciones en 16 bits.

El modelo base resuelve un problema concreto: decidir, con una sola pasada y sin decodificacion autoregresiva, a que ruta o modelo debe enviarse una peticion dentro de un sistema de enrutamiento semantico. Frente a los 15,64 GiB en BF16 del original, esta version ocupa 5,56 GiB en disco (2,81x menos), lo que la hace viable en GPUs de consumo de 8 a 12 GB. Segun el autor, mantiene el 100% de acuerdo top-1 en decisiones y una similitud coseno de 0,9997 en los logits del cabezal de lectura respecto al modelo de 16 bits.

La relevancia actual radica en que permite desplegar el clasificador de enrutamiento en hardware modesto sin degradar la calidad de las decisiones, algo critico cuando el enrutador es el primer cuello de botella de latencia en un stack de inferencia. La licencia es Apache 2.0 y los pesos se distribuyen en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia qwen3_5) con cabezal de decision y codificador de vision; cuantizacion GPTQ con rotacion Hadamard |
| Parametros totales | 8.392.695.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), formato compressed-tensors; cabezal readout preservado en BF16 exacto |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con transformers |

## Arquitectura y entrenamiento

El modelo base d3-flash es un transformer multimodal de 9B parametros (8,39B reales en safetensors) etiquetado bajo la arquitectura qwen3_5, con un codificador de vision y un cabezal de decision especifico (`readout.safetensors`) que produce probabilidades calibradas para clasificacion zero-shot. Su diseno esta orientado a inferencia de una sola pasada sin decodificacion, lo que elimina la latencia autoregresiva y lo convierte en un componente de enrutamiento mas que en un generador de texto.

Sobre el proceso de cuantizacion: se aplica GPTQ con rotacion Hadamard (de ahi HGPTQ) sobre el backbone y el codificador de vision, calibrado para 4 bits, mientras que el cabezal de lectura se mantiene en BF16 exacto para preservar la calibracion de probabilidades. El autor reporta un 100% de acuerdo top-1 en decisiones y 0,9997 de similitud coseno en los logits del readout frente al modelo base de 16 bits. No se dispone de informacion sobre el dataset de calibracion, el numero de tokens de entrenamiento del modelo original ni si hubo RLHF o DPO.

## Capacidades

- Clasificacion zero-shot: asignacion de etiquetas o rutas a una entrada sin entrenamiento especifico por tarea.
- Enrutamiento semantico de peticiones: decide a que modelo o endpoint derivar una consulta dentro de un sistema de inferencia.
- Inferencia sin decodificacion (zero-decode): una sola pasada hacia adelante, con endpoints `/v1/decisions` y `/v1/systemone` en warp34.
- Procesamiento multimodal: incluye codificador de vision, por lo que admite entradas con imagen ademas de texto.
- Probabilidades calibradas: el cabezal de lectura en BF16 permite umbrales de decision fiables.
- Integracion con transformers y con el runtime warp34.
- No se documentan capacidades de generacion de texto libre, tool calling, agentes ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Enrutamiento de peticiones en produccion: el modelo clasifica cada consulta entrante y la deriva al modelo especializado adecuado (codigo, matematicas, conversacion) en una sola pasada, reduciendo la latencia anadida por el enrutador.
- Despliegue en GPUs de consumo: con 5,56 GiB en disco cabe en tarjetas de 8 a 12 GB, lo que permite montar el enrutador en el mismo nodo que el modelo servido o en estaciones de trabajo sin GPU de datacenter.
- Clasificacion zero-shot de tickets y documentos: asignacion de categorias a soporte, correo o documentacion sin reentrenar, usando las probabilidades calibradas del readout para fijar umbrales.
- Filtrado y moderacion previa: clasificacion rapida de entradas por categoria de riesgo o tema antes de pasarlas a un LLM mayor, ahorrando coste de tokens.
- Enrutamiento multimodal: al incluir codificador de vision, puede clasificar peticiones que combinan imagen y texto y decidir si requieren un modelo con vision.
- Ahorro de coste en stacks multi-modelo: al sustituir heuristicas o clasificadores ligeros por un modelo de 9B cuantizado con alta fidelidad de decision, se mejora la precision del enrutamiento sin disparar el consumo de VRAM.
- Evaluacion y experimentacion: servir el modelo con warp34 para comparar decisiones contra el BF16 base y validar la fidelidad de la cuantizacion en un pipeline propio.

## Benchmarks y rendimiento

| Metrica | Resultado reportado |
|---|---|
| Tamano en disco (W4A16) | 5,56 GiB |
| Tamano equivalente en BF16 | 15,64 GiB |
| Reduccion de VRAM | 2,81x |
| Acuerdo top-1 de decisiones vs. BF16 | 100,00% |
| Similitud coseno de logits del readout vs. BF16 | 0,9997 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores son de fidelidad de cuantizacion, no de calidad de tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,56 GiB de pesos en W4A16, mas overhead de activaciones y del codificador de vision; el autor indica que encaja comodamente en GPUs de 8 a 12 GB.
- GPU recomendadas: tarjetas de consumo de 8 a 12 GB (gama RTX xx70/xx80 y similares); en datacenter, A100 o H100 funcionan pero son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, el objetivo explicito del autor es el rango de 8 a 12 GB.
- Opciones de despliegue: runtime warp34 (recomendado por el autor, con endpoints `/v1/decisions` y `/v1/systemone`); carga mediante transformers con compressed-tensors. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles de forma numerica; el diseno zero-decode implica una sola pasada por peticion, pero no se publican cifras de tokens por segundo ni milisegundos por decision.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| d3-flash-W4A16-HGPTQ | 8,39B | no disponible | W4A16 GPTQ | Apache 2.0 | Clasificador de decision zero-decode |
| vllm-sr/d3-flash (BF16) | 8,39B | no disponible | BF16 | Apache 2.0 | Modelo base de decision |
| Otros tamanos de la coleccion Decision Models | no disponible | no disponible | W4A16-HGPTQ | Apache 2.0 | Variantes GLiDE y d3 |

No se dispone de datos de rendimiento de terceros ni de modelos comparables de la misma categoria en la informacion proporcionada, por lo que no es posible una comparativa cuantitativa con alternativas externas.

## Limitaciones y advertencias

- No es un modelo generativo: no debe esperarse generacion de texto libre, tool calling ni razonamiento multi-paso; su funcion es clasificar y enrutar.
- La fidelidad reportada (100% de acuerdo top-1, 0,9997 de similitud) la declara el autor de la cuantizacion y no se ha verificado de forma independiente en esta ficha.
- Al ser una cuantizacion a 4 bits, existe riesgo residual de desviacion en entradas fuera de la distribucion de calibracion; el dataset de calibracion no se detalla.
- No se documentan idiomas soportados ni evaluacion multilingue, por lo que el comportamiento fuera del ingles (idioma presumible del modelo base) es incierto.
- No se publica longitud de contexto, lo que impide garantizar el manejo de entradas largas.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si de clasificaciones erroneas con alta confianza si las probabilidades calibradas se usan con umbrales mal ajustados.
- Sesgos: no disponibles; al no documentarse el dataset de entrenamiento del modelo base, no se pueden enumerar sesgos conocidos.
- Dependencia de runtime: el autor optimiza para warp34; otros stacks pueden requerir pasos adicionales de carga de compressed-tensors.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base vllm-sr/d3-flash por si anade restricciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nchapman/d3-flash-W4A16-HGPTQ
- Modelo base: https://huggingface.co/vllm-sr/d3-flash
- Runtime warp34: https://github.com/nchapman/warp34
- Laboratorio de cuantizacion warp34-quant-lab: https://github.com/nchapman/warp34-quant-lab
- Coleccion Decision Models (W4A16-HGPTQ): https://huggingface.co/collections/nchapman/decision-models-w4a16-hgptq-6b05056dfe6ebb9a6d419809
- Informe tecnico: TECHNICAL.md (referenciado en la model card, en el repositorio del modelo)
