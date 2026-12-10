# ikimyaii/Mamba-370M-unstructured-SparseGPT-30pct

## Resumen

Mamba-370M-unstructured-SparseGPT-30pct es una variante podada del modelo state-spaces/mamba-370m-hf, un modelo de lenguaje basado en arquitectura Mamba (modelo de espacio de estados selectivo, SSM) desarrollado originalmente por el equipo de state-spaces. Esta version concreta ha sido publicada por el usuario ikimyaii y aplica una poda no estructurada one-shot del 30 % mediante el codigo oficial de SparseGPT, sin reentrenamiento posterior.

El objetivo del modelo es servir como linea base para investigacion sobre compresion de modelos SSM: demuestra que es posible eliminar cerca del 30 % de los pesos de las capas lineales internas de los bloques Mamba manteniendo practicamente intacta la calidad en tareas de razonamiento zero-shot, a costa de una degradacion moderada en perplejidad (de 14,33 a 15,00 en WikiText-2 y de 19,40 a 20,05 en C4).

El modelo cuenta con 423 millones de parametros almacenados en safetensors (aproximadamente 0,8 GB de repositorio) y se carga con transformers estandar mediante AutoModelForCausalLM. Su relevancia es fundamentalmente academica: aporta evidencia empirica sobre la aplicabilidad de SparseGPT a arquitecturas no transformer y sobre el coste real de la poda no estructurada en modelos de espacio de estados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba (modelo de espacio de estados selectivo, SSM) |
| Parametros totales | 423.003.136 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Mamba-370M-hf se entrena con secuencias de 2.048 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; el autor advierte que Mamba desborda en fp16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Poda aplicada | 30 % no estructurada (medida real: 0,2941) en capas lineales internas de los bloques |
| Modelo base | state-spaces/mamba-370m-hf |

## Arquitectura y entrenamiento

La arquitectura subyacente es Mamba, un modelo de espacio de estados selectivo que sustituye la atencion por recurrencia con parametros dependientes de la entrada, lo que permite un coste lineal en la longitud de secuencia. Esta variante no modifica la arquitectura: aplica una poda no estructurada one-shot sobre los pesos del modelo base sin reentrenamiento ni ajuste fino posterior.

El proceso de poda emplea el codigo oficial de SparseGPT (IST-DASLab/sparsegpt, commit 147d215, modo fasterprune) con bloques de 128 columnas y damping 0,01. La calibracion usa 128 secuencias de C4 de 2.048 tokens con semilla 0. Se podan todas las capas lineales internas de los bloques (in_proj, x_proj, out_proj); dt_proj se mantiene densa (aproximadamente el 2 % de los pesos lineales de cada bloque), al igual que conv1d, A_log, D, los embeddings y lm_head. La mascara aplica un umbral por bloque de 128 columnas, por lo que las filas acaban con distinto numero de ceros: la fila mas densa tiene de media 1,13 veces los no-ceros de la fila media (peor capa: 1,27 veces). La poda se realizo en bfloat16 y tardo 3,0 minutos en una A100 de 40 GB. El autor indica que la caminata por capas es codigo nuevo (los drivers oficiales solo soportan OPT y LLaMA), mientras que la matematica de poda es la oficial.

## Capacidades

- Generacion de texto autoregresiva en el estilo del modelo base Mamba-370M-hf.
- Razonamiento zero-shot basico: evaluado en arc_challenge, arc_easy, boolq, hellaswag, openbookqa, rte y winogrande.
- Modelado de lenguaje y calculo de perplejidad en WikiText-2 y C4.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No dispone de modo de razonamiento explicito, vision ni audio.
- Sirve como linea base de investigacion para experimentos de poda y compresion en arquitecturas SSM.

## Casos de uso

- Investigacion en compresion de modelos SSM: usar esta variante como referencia frente a otros metodos de poda (EHWS, poda estructurada, cuantizacion) para medir la degradacion de perplejidad y accuracy a igualdad de sparsity.
- Estudio de la robustez de SparseGPT fuera de transformers: permite comprobar si el metodo de poda one-shot transfiere a arquitecturas de espacio de estados y con que coste en calidad.
- Experimentos de eficiencia energetica y de memoria: comparar el consumo de un Mamba podado al 30 % frente al denso en inferencia sobre CPU o GPU de gama baja.
- Benchmarking de pipelines de evaluacion: validar flujos con lm-evaluation-harness y protocolos de perplejidad tipo ELSA sobre modelos no transformer.
- Docencia y divulgacion: ejemplo reproducible de poda no estructurada con el codigo oficial de SparseGPT, con hiperparametros y tiempos documentados.
- Base para ajuste fino posterior: punto de partida para estudiar si un reentrenamiento breve recupera la perplejidad perdida tras la poda.
- Analisis de mascaras de sparsity: inspeccionar el desbalanceo de no-ceros por fila (hasta 1,27 veces la media en la peor capa) y su impacto en kernels dispersos.

## Benchmarks y rendimiento

Perplejidad (protocolo de evaluacion de ELSA, en bfloat16):

| Conjunto | Denso | Este modelo |
|---|---|---|
| WikiText-2 | 14,33 | 15,00 |
| C4 | 19,40 | 20,05 |

Accuracy zero-shot (lm-evaluation-harness):

| Tarea | Denso | Este modelo |
|---|---|---|
| arc_challenge | 0,2517 | 0,2466 |
| arc_easy | 0,5484 | 0,5379 |
| boolq | 0,6150 | 0,6242 |
| hellaswag | 0,3722 | 0,3659 |
| openbookqa | 0,1960 | 0,2060 |
| rte | 0,5307 | 0,5271 |
| winogrande | 0,5588 | 0,5604 |
| Media | 0,4390 | 0,4383 |

Sparsity medida en las capas podadas: 0,2941.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8-1,0 GB en bfloat16 (423 M de parametros); en cuantizacion de 8 bits rondaria 0,4-0,5 GB, aunque no se publican pesos cuantizados.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor uso una A100 de 40 GB unicamente para el proceso de poda (3 minutos), no para inferencia.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers estandar con AutoModelForCausalLM.from_pretrained (soporte nativo del modelo base). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles en la informacion proporcionada. Nota: debe usarse bfloat16, ya que Mamba desborda en fp16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Mamba-370M podado 30 %) | 423 M | no disponible | 15,00 | no disponible | Hugging Face |
| state-spaces/mamba-370m-hf (denso) | 423 M | no disponible | 14,33 | no disponible | Hugging Face |
| SparseGPT sobre LLaMA/OPT | variable | variable | no disponible | segun modelo base | Codigo en GitHub |
| Modelos Mamba de mayor tamano (p. ej. mamba-1.4b-hf) | 1,4 B | no disponible | no disponible | no disponible | Hugging Face |

La comparativa directa mas relevante es contra el modelo base denso, del que se separa en 0,67 puntos de perplejidad en WikiText-2 y 0,65 en C4, con una perdida media de accuracy zero-shot de solo 0,0007 puntos.

## Limitaciones y advertencias

- La poda es no estructurada y con umbral por bloque de 128 columnas, lo que produce filas con distinto numero de no-ceros; esto complica el aprovechamiento real del ahorro en hardware convencional sin kernels especificos.
- La perplejidad empeora de forma medible (aproximadamente un 4,7 % en WikiText-2 y un 3,4 % en C4) respecto al modelo denso.
- No hay reentrenamiento ni ajuste fino tras la poda, por lo que la recuperacion de calidad es limitada.
- Riesgo de alucinacion inherente a un modelo de 370 M de parametros: no es adecuado para produccion con requisitos de fiabilidad.
- Licencia no disponible: debe verificarse la licencia del modelo base antes de cualquier uso comercial.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingue solido.
- Longitud de contexto no documentada en esta ficha; el modelo base se entrena con secuencias de 2.048 tokens.
- El modelo desborda en fp16: debe usarse bfloat16 o fp32.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria independiente.
- No se documentan capacidades de tool calling, agentes ni instruccion, por lo que no debe asumirse un comportamiento tipo chat.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ikimyaii/Mamba-370M-unstructured-SparseGPT-30pct
- Modelo base: https://huggingface.co/state-spaces/mamba-370m-hf
- Codigo oficial de SparseGPT: https://github.com/IST-DASLab/sparsegpt (commit 147d215)
- Paper de SparseGPT: no disponible en la informacion proporcionada
- Paper de Mamba: no disponible en la informacion proporcionada
- Repositorio de state-spaces: no disponible en la informacion proporcionada
- Demo: no disponible
