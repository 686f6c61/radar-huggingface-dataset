# cerulean-works/castor-base-dclm-baseline-4B

## Resumen

`castor-base-dclm-baseline-4B` es un modelo base de 4.000 millones de parametros, desarrollado por cerulean-works, preentrenado desde cero con la receta de entrenamiento del estudio CASTOR. El objetivo del proyecto es medir hasta que punto la semilla (seed) de preentrenamiento determina la vulnerabilidad por prompt a ataques de jailbreak, manteniendo constantes los datos, la configuracion y el tipo de hardware. Es, por tanto, una familia de replicas controladas mas que un modelo de proposito general.

El modelo utiliza la arquitectura y el codigo de entrenamiento de OLMo, junto con el dataset DCLM-Baseline de DataDecide. La escala de 4B es propia de cerulean-works: los modelos publicados por DataDecide llegan solo hasta 1B, por lo que no existe un run equivalente de Ai2 para comparar directamente. Se publica en cinco revisiones (ramas) correspondientes a distintas semillas, con perdidas de validacion cruzada muy proximas entre si (2.438-2.444 nats).

Su relevancia es metodologica: permite estudiar la variabilidad entre ejecuciones identicas en apariencia y su efecto sobre comportamientos de seguridad, algo poco explorado a esta escala. No esta destinado a despliegue, ya que carece de ajuste por instrucciones y de cualquier alineamiento de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base OLMo, sin datos adicionales en la ficha) |
| Parametros totales | 4B (aproximadamente 4.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en formato transformers; cuantizacion no documentada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers; tamano del repo 83,2 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de OLMo para modelos causales de lenguaje, con atencion por producto escalar escalado implementada en PyTorch 2.7.1 y funcion de perdida de entropia cruzada sin fusionar (unfused cross-entropy). El entrenamiento se realizo sobre 32 GPU NVIDIA GB200 distribuidas en 8 nodos. Los datos provienen de DCLM-Baseline 1.0 (licencia CC-BY-4.0), el mismo corpus usado por DataDecide. No se menciona en la informacion disponible el numero total de tokens de entrenamiento ni si hubo fases de RLHF o DPO; al tratarse de un modelo base, no se aplico ajuste por instrucciones.

La innovacion principal es experimental: cada revision (s4, s5, s6, s6198, s6198-rep2) difiere unicamente en la semilla de inicializacion y de orden de datos, permitiendo aislar el efecto de la aleatoriedad del preentrenamiento. La revision `s6198-rep2` replica exactamente la semilla 6198 con la misma configuracion, inicializacion y orden de datos. En una comprobacion sobre la receta de 150M de DataDecide, la perdida final de validacion fue 0,010 nats inferior a la ejecucion de Ai2 con la misma semilla, fuera de la banda de 0,0072 nats fijada de antemano pero dentro del rango de 0,016 de las tres semillas propias de Ai2; la perplejidad en wikitext_103 fue un 3,9% inferior, por encima del limite del 3%. Estas diferencias implican que las comparaciones con modelos CASTOR mas pequenos cruzan tambien un cambio de hardware y software.

## Capacidades

- Generacion de texto autoregresiva en ingles como modelo base.
- No dispone de ajuste por instrucciones: no sigue instrucciones de forma fiable.
- No dispone de ajuste de seguridad ni de mitigaciones de contenido danino.
- No se documenta soporte de tool calling ni function calling.
- No se documenta capacidad de agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles segun la etiqueta de idioma.
- No se documenta vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigacion sobre aleatoriedad del preentrenamiento: comparar las cinco revisiones (s4, s5, s6, s6198, s6198-rep2) para cuantificar cuanto varia la perdida de validacion y el comportamiento del modelo solo por cambiar la semilla.
- Estudio de vulnerabilidad a jailbreaks: usar las replicas para medir si la susceptibilidad a un mismo prompt de jailbreak se hereda de la semilla de preentrenamiento, tal como plantea el articulo asociado.
- Analisis de estabilidad de entrenamiento: la revision `s6198-rep2` permite verificar la reproducibilidad de una ejecucion con identica configuracion, inicializacion y orden de datos.
- Evaluacion de efectos del hardware y software: servir como punto de referencia 4B para comparar con los modelos CASTOR de menor tamano entrenados en otra infraestructura.
- Investigacion academica sobre modelos base: al estar bajo Apache 2.0, puede usarse como punto de partida para experimentos de continuacion de preentrenamiento o ajuste fino controlado.
- Generacion de texto en tareas de evaluacion de perplejidad: util para medir perplejidad en conjuntos como wikitext_103 dentro de estudios comparativos de semillas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de validacion cruzada media por revision:

| Revision | Semilla | Perdida de validacion cruzada media (nats) |
|---|---|---|
| s4 | 4 | 2.444 |
| s5 | 5 | 2.440 |
| s6 | 6 | 2.438 |
| s6198 | 6198 | 2.444 |
| s6198-rep2 | 6198 | 2.438 |

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): aproximadamente 8-10 GB solo para pesos, mas memoria para activaciones y cache KV; el repositorio ocupa 83,2 GB porque incluye las cinco revisiones.
- GPU recomendadas para entrenamiento o evaluacion a gran escala: NVIDIA GB200, A100 u H100.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas (por ejemplo RTX 4090) usando cuantizacion de 8 o 4 bits, aunque la cuantizacion no esta documentada por el autor.
- Opciones de despliegue: transformers (libreria declarada); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y no se ofrecen pesos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| castor-base-dclm-baseline-4B | 4B | No disponible | Apache 2.0 | Modelo base, 5 revisiones por semilla, sin ajuste |
| DataDecide (hasta 1B) | hasta 1B | No disponible | Apache 2.0 | Misma receta y datos, escala menor; sin run 4B equivalente |
| Modelos CASTOR de menor tamano | menor que 4B | No disponible | No disponible | Entrenados en otro hardware y software segun la ficha |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones ni ajuste de seguridad: puede generar texto danino, sesgado o falso y no es apto para despliegue.
- Solo soporta ingles segun la etiqueta de idioma.
- La longitud de contexto no esta documentada, lo que impide planificar tareas de contexto largo.
- Las diferencias de hardware y software respecto a los modelos CASTOR menores y a las ejecuciones de Ai2 introducen variables de confusion en las comparaciones.
- La licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento tienen sus propias licencias: DCLM-Baseline bajo CC-BY-4.0 y Dolma bajo ODC-BY, con obligaciones de atribucion.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- El repositorio de 83,2 GB incluye varias revisiones; descargar una sola rama requiere especificar `revision`.

## Enlaces

- Hugging Face: https://huggingface.co/cerulean-works/castor-base-dclm-baseline-4B
- Articulo (arXiv): https://arxiv.org/abs/2610.34074
- Dataset DCLM-Baseline 1.0: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
- Repositorio de codigo OLMo (mencionado en la ficha): no disponible como enlace directo en la informacion proporcionada
- DataDecide (mencionado en la ficha): no disponible como enlace directo en la informacion proporcionada
