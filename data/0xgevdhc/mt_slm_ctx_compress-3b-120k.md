# 0xgevdhc/mt_slm_ctx_compress-3b-120k

## Resumen

`mt_slm_ctx_compress-3b-120k` es un ajuste fino (fine-tune) del modelo `ibm-granite/granite-4.0-h-micro` de IBM, publicado por el usuario 0xgevdhc. El modelo esta especializado en una tarea muy concreta: comprimir contextos largos de sesiones de agentes de programacion (hasta 120.000 tokens) en un resumen estructurado con el formato de nueve encabezados que exige el validador de la arena del subred Bittensor SN129 (Microtensor). No es, por tanto, un modelo de proposito general, sino un componente de un pipeline especifico de competicion.

Arquitectonicamente hereda la estructura del modelo base Granite 4.0 H-Micro, que combina capas tipo Mamba con atencion transformer (hibrido). El checkpoint publicado contiene 3.191.396.096 parametros (unos 3,19 mil millones) en formato safetensors, con un tamano de repositorio de 6,4 GB, lo que es coherente con pesos en bf16. El entrenamiento se realizo mediante LoRA en tres etapas con rango 64, 64 y 48, fusionadas posteriormente en un unico checkpoint.

Su relevancia es acotada: sirve como referencia para quien participe en la tarea `ctx_compress-3b-120k` del subred Microtensor, o para quien necesite estudiar tecnicas de compresion de contexto largo en modelos pequenos. Para uso general no es un modelo recomendable, dado su entrenamiento altamente especializado y su licencia restrictiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida (Mamba + transformer), heredada de granite-4.0-h-micro |
| Parametros totales | 3.191.396.096 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 120.000 tokens (segun la tarea de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | other (microtensor-submission) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `ibm-granite/granite-4.0-h-micro`, un modelo hibrido de IBM que mezcla capas de espacio de estados (Mamba) con atencion transformer. El fine-tune se realizo con LoRA en tres etapas encadenadas con rangos 64, 64 y 48, tasas de aprendizaje de 6,5e-5, 3,8e-5 y 1,5e-5 respectivamente (con decaimiento coseno por etapa), y 175, 115 y 70 pasos por etapa, usando semillas 17, 43 y 59. Tras el entrenamiento, los adaptadores se fusionaron en los pesos base en bf16.

Los datos de entrenamiento provienen del split de entrenamiento del dataset `microtensor-io/ctx-compress-3b-120k`, que combina sesiones reales y sinteticas. Se sobreponderaron por un factor de 2 las sesiones densas en identificadores (con al menos 12 identificadores de codigo distintos) y se incluyeron sesiones de SWE-bench-verified. El objetivo es que el modelo aprenda a producir resumenes que preserven informacion critica (nombres de funciones, variables, rutas, decisiones) al comprimir sesiones largas de agentes de codigo.

## Capacidades

- Compresion de contexto largo: recibe sesiones de agente de programacion de hasta 120.000 tokens y produce un resumen estructurado en nueve encabezados.
- Preservacion de identificadores de codigo: entrenado especificamente para retener nombres de funciones, variables y rutas en el resumen.
- Generacion de texto y resumenes: capacidad general heredada del modelo base, aunque el ajuste la orienta a la tarea de compresion.
- Razonamiento sobre sesiones de agente: interpreta trazas de multiples pasos (tool calls, resultados, decisiones) para sintetizarlas.
- Soporte de tool calling: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Compresion de historial de agentes de codigo: dado un contexto de hasta 120k tokens de una sesion de agente, generar un resumen estructurado que permita continuar la sesion sin arrastrar todo el historial. Es el caso de uso principal y para el que fue entrenado.
- Participacion en la arena de Bittensor SN129: el modelo produce directamente el formato de nueve encabezados que valida el validador del subred Microtensor, por lo que puede desplegarse como nodo de mineria en esa tarea.
- Investigacion sobre compresion de contexto: sirve como referencia de como un modelo pequeno (3B) puede abordar tareas de resumen estructurado de contextos muy largos mediante fine-tune con LoRA.
- Preprocesamiento para pipelines de agentes: insertar el modelo como etapa de compactacion entre turnos de un agente, reduciendo el coste de tokens de contexto en modelos mayores.
- Generacion de resumenes tecnicos de sesiones de depuracion: util para documentar automaticamente sesiones de SWE-bench o de resolucion de incidencias, preservando los identificadores clave.
- Evaluacion comparativa de tecnicas de fine-tune: al estar documentados los hiperparametros (rangos LoRA, LR, pasos, semillas), sirve como caso de estudio reproducible para experimentos de ajuste en modelos hibridos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 12 GB para contextos moderados.
- Para contextos de 120k tokens, la cache KV crece de forma significativa; se recomienda GPU con 24 GB o mas (RTX 3090/4090, A10G, L4) para trabajar comodamente con la ventana completa.
- GPU recomendadas: A100 40/80 GB o H100 para despliegue en produccion con contexto maximo; RTX 4090 para experimentacion.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con cuantizacion o contextos reducidos; en GPUs de 8 GB solo con cuantizacion agresiva y contextos cortos.
- Opciones de despliegue: transformers (uso indicado en la model card), vLLM y TGI si la arquitectura hibrida esta soportada por la version correspondiente; llama.cpp/Ollama no confirmado para esta arquitectura.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k | 3,19B | 120k | Compresion de contexto de agentes | other (microtensor-submission) | Hugging Face |
| ibm-granite/granite-4.0-h-micro | no disponible | no disponible | Proposito general | Apache 2.0 (modelo base) | Hugging Face |
| Modelos de resumen genericos (p. ej. variantes de 3B) | ~3B | variable | Resumen general | variable | Hugging Face |

La comparacion directa con alternativas especializadas en compresion de contexto de agentes no esta disponible en la informacion proporcionada. El modelo base Granite 4.0 H-Micro es la referencia natural, pero sus especificaciones completas no se detallan aqui.

## Limitaciones y advertencias

- Modelo altamente especializado: su rendimiento fuera de la tarea `ctx_compress-3b-120k` no esta evaluado y probablemente sea inferior al del modelo base.
- Licencia restrictiva: la licencia `microtensor-submission` remite a los terminos de microtensor.cloud; es necesario revisarlos antes de cualquier uso comercial.
- Idiomas no documentados: no se indica que idiomas soporta, por lo que el uso en castellano no esta garantizado.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar identificadores o detalles en el resumen; en una tarea que exige preservar nombres de codigo, esto es especialmente critico.
- Dependencia del formato: el modelo esta entrenado para producir un formato concreto de nueve encabezados; desviarse de ese formato puede degradar la calidad.
- Contexto efectivo: aunque la tarea declara 120k tokens, no hay datos publicados sobre la calidad del resumen en funcion de la longitud real del contexto.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas.
- Uso en produccion: al ser un fine-tune de competicion con 22 descargas y sin validacion externa, no se recomienda para produccion sin evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xgevdhc/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Repositorio del subred Microtensor: https://github.com/microtensor-io/microtensor-subnet
- Terminos de licencia: https://www.microtensor.cloud/terms
