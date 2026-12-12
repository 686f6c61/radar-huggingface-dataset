# khaytbaev-code/DeepSeek-V4.1-Flash-1017-Abyss1-Sushi-STQ-1.75bpw

## Resumen

DeepSeek-V4.1-Flash-1017-Abyss1-Sushi-STQ-1.75bpw es una cuantizacion extrema de un modelo de la familia DeepSeek V4.1, publicada por el usuario khaytbaev-code en Hugging Face. Se trata de una variante derivada de MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored, un modelo base sin censura (abliterated), que a su vez ha sido recompilado por el usuario beamster bajo el formato Sushi-STQ a 1,75 bits por peso. El resultado es un checkpoint de aproximadamente 261.320 millones de parametros almacenado en safetensors con cuantizacion fp8 declarada en los metadatos, aunque el nombre indica 1,75 bpw.

El modelo resuelve un problema muy concreto: permitir ejecutar un modelo de escala frontier (mas de 260.000 millones de parametros) en hardware Apple Silicon con requisitos de memoria muy reducidos, a costa de una perdida significativa de calidad. La etiqueta apple-silicon y el formato STQ (probablemente una tecnica de cuantizacion especifica para silicio de Apple) apuntan a ese objetivo. El repo ocupa 332,1 GB, lo que sugiere que los pesos se almacenan con un esquema de compresion que no reduce el tamano en disco de forma proporcional al bpw nominal, o que incluye tensores auxiliares sin cuantizar.

La relevancia de esta ficha es limitada pero informativa: se trata de un modelo derivado, sin descargas ni likes en el momento de la consulta, con acceso restringido (gated) y sin model card publica mas alla de los metadatos. No hay informacion sobre benchmarks, composicion del dataset ni proceso de entrenamiento. Esta ficha documenta lo que se puede verificar y marca explicitamente como no disponible todo lo demas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer denso o MoE de la familia DeepSeek V4.1; no confirmado) |
| Parametros totales | 261.320.630.994 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | STQ a 1,75 bpw (nominal); metadatos declaran fp8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 332,1 GB |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Modelo base | beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-1.75bpw; MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored |
| Etiquetas | deepseek_v41, sushi, stq, apple-silicon, uncensored, abliterated, fp8 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base DeepSeek V4.1 en la documentacion proporcionada. Por la nomenclatura (DeepSeek V4.1 Flash) y el numero de parametros (261.000 millones), se puede inferir que pertenece a la familia de modelos DeepSeek, pero no se confirma si es un transformer denso, un Mixture of Experts o una arquitectura hibrida. La etiqueta deepseek_v41 en Hugging Face sugiere un identificador de arquitectura propio registrado en la libreria transformers, pero no se detalla su contenido.

Respecto al entrenamiento, no hay informacion sobre numero de tokens, composicion del dataset, uso de RLHF, DPO u otras tecnicas de alineacion. El calificativo uncensored en el modelo base indica que se ha aplicado algun proceso de abliteration (eliminacion de direcciones de rechazo en el espacio de activaciones) o un fine-tuning sin filtros de seguridad, pero no se documenta el metodo. La cuantizacion STQ a 1,75 bpw es una innovacion tecnica destacable por si misma: reducir un modelo de este tamano a menos de 2 bits por peso implica tecnicas agresivas de compresion (probablemente cuantizacion por grupos con escalas compartidas y posiblemente mezcla de precisiones por capa), orientadas a ejecucion en Apple Silicon. No se dispone de detalles tecnicos del algoritmo STQ en la informacion proporcionada.

## Capacidades

- Generacion de texto: el modelo base es un LLM de gran escala, por lo que se espera capacidad de generacion de texto coherente, aunque la cuantizacion a 1,75 bpw degrada notablemente la calidad.
- Razonamiento y matematicas: no confirmado para esta variante cuantizada; la perdida de precision en pesos a menos de 2 bits suele afectar especialmente a tareas de razonamiento multi-paso.
- Generacion de codigo: no confirmado; el modelo base probablemente soporta codigo, pero la cuantizacion extrema puede degradar la sintaxis y la correccion.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; los idiomas no estan declarados en los metadatos.
- Modo thinking: no disponible.
- Vision o audio: no disponible.
- Modelo sin censura (uncensored/abliterated): el modelo base ha sido modificado para reducir rechazos, lo que afecta al comportamiento en temas sensibles.

## Casos de uso

- Experimentacion en Apple Silicon: el formato STQ y la etiqueta apple-silicon indican que el modelo esta pensado para ejecutarse en Macs con memoria unificada; se usaria para probar la viabilidad de modelos de 260.000 millones de parametros en hardware de consumo, aceptando la perdida de calidad.
- Investigacion sobre cuantizacion extrema: util para estudiar como afecta la cuantizacion a 1,75 bpw a la perplejidad, la coherencia y las capacidades de razonamiento en modelos de gran escala.
- Pruebas de concepto de modelos sin censura: para investigadores que estudian el comportamiento de modelos abliterated en entornos controlados, este checkpoint permite explorar respuestas sin filtros de seguridad con un coste de memoria reducido.
- Evaluacion de pipelines de inferencia locales: sirve para validar herramientas como llama.cpp, MLX o similares en la carga de safetensors cuantizados de forma no estandar.
- Analisis de degradacion por compresion: comparar las salidas de esta variante con el modelo base sin cuantizar permite medir el impacto de STQ a 1,75 bpw en tareas concretas.
- Docencia y divulgacion: como ejemplo practico de hasta donde llega la compresion de modelos y que compromisos implica, en cursos o articulos sobre eficiencia de LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 261.320 millones de parametros a 1,75 bpw, el peso teorico de los pesos es de aproximadamente 57 GB; sin embargo, el repo ocupa 332,1 GB, lo que sugiere que la carga real en memoria puede ser muy superior si se incluyen tensores sin cuantizar o metadatos. No hay confirmacion del consumo real.
- GPU recomendadas: no disponible. El modelo esta etiquetado para apple-silicon, por lo que el objetivo principal son Macs con memoria unificada (M2/M3/M4 Max o Ultra con 64 GB o mas, presumiblemente).
- Cabe en GPU de consumo: improbable en GPUs consumer convencionales (RTX 4090 con 24 GB) si el consumo real se acerca a los 57 GB o mas; posible en configuraciones con multiples GPUs o en Apple Silicon con memoria unificada alta.
- Opciones de despliegue: no confirmadas. El formato safetensors con cuantizacion no estandar (STQ) probablemente requiere herramientas especificas; llama.cpp, Ollama o vLLM no soportan STQ de forma nativa segun la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-Abyss1-Sushi-STQ-1.75bpw | 261.320 M | no disponible | 1,75 bpw STQ | MIT | gated, 0 descargas |
| MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored | no disponible | no disponible | no disponible (modelo base sin cuantizar) | no disponible | no disponible |
| beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-1.75bpw | no disponible | no disponible | 1,75 bpw STQ | no disponible | no disponible |

No se dispone de informacion suficiente para comparar con alternativas de la misma categoria (mismo tamano o misma tarea) mas alla de los modelos base declarados. No se han encontrado datos de rendimiento comparativo.

## Limitaciones y advertencias

- La cuantizacion a 1,75 bpw es extremadamente agresiva; se espera una degradacion severa de la coherencia, el razonamiento y la fidelidad factual en comparacion con el modelo sin cuantizar.
- El modelo base es uncensored/abliterated, lo que implica ausencia o reduccion de filtros de seguridad; puede generar contenido inapropiado, ofensivo o peligroso sin advertencia.
- Riesgo elevado de alucinacion: la compresion extrema de pesos suele aumentar la probabilidad de respuestas incorrectas o inventadas.
- No hay informacion sobre sesgos conocidos, idiomas soportados ni evaluaciones de seguridad.
- El acceso es restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar su uso en produccion o en entornos automatizados.
- La licencia MIT del repo no garantiza que los pesos derivados del modelo base (cuyas condiciones no se detallan) puedan usarse comercialmente sin revisar las licencias de los modelos originales.
- El formato STQ y la cuantizacion no estandar pueden no ser compatibles con las herramientas de inferencia habituales (vLLM, TGI, llama.cpp), lo que complica el despliegue en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- No se dispone de model card detallada, benchmarks ni documentacion del proceso de cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/khaytbaev-code/DeepSeek-V4.1-Flash-1017-Abyss1-Sushi-STQ-1.75bpw
- Modelo base (cuantizado): https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-1.75bpw
- Modelo base (sin censura): https://huggingface.co/MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored
