# joaoalvarenga/qwen4-35b-a3b-uncensored

## Resumen
`joaoalvarenga/qwen4-35b-a3b-uncensored` es un experimento de abliteracion (edicion de pesos para eliminar mecanismos de rechazo) sobre el modelo base `Qwen/Qwen4-35B-A3B`, publicado por el usuario joaoalvarenga en Hugging Face. El objetivo declarado por el autor es observar como la modificacion de los pesos afecta a que peticiones rechaza el modelo. No se trata de un modelo entrenado desde cero ni de un fine-tuning supervisado, sino de una intervencion directa sobre los pesos de un modelo existente.

El modelo hereda la arquitectura MoE del base (etiqueta `qwen4_moe`), con una nomenclatura que sugiere 35B de parametros totales y 3B activos, aunque el autor no aporta ficha tecnica detallada ni verificacion de esos datos. El repositorio ocupa 111,9 GB en formato safetensors y se distribuye bajo licencia MIT. Con solo 33 descargas y 0 likes, es un artefacto experimental de baja traccion, no un modelo listo para produccion.

Su relevancia es acotada: sirve como referencia para quienes investigan tecnicas de abliteracion y sus efectos secundarios sobre capacidad y seguridad, pero carece de documentacion de entrenamiento, benchmarks o guia de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (etiqueta `qwen4_moe` heredada del base; detalles internos no disponibles) |
| Parametros totales | 35B (segun nomenclatura del base; no verificado en la ficha) |
| Parametros activos | 3B (segun nomenclatura del base; no verificado en la ficha) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El autor no documenta la arquitectura interna ni el proceso de entrenamiento. La model card indica unicamente que se trata de un experimento de abliteracion sobre `Qwen/Qwen4-35B-A3B`: se editan los pesos del modelo base para alterar su comportamiento de rechazo ante determinadas peticiones. No se especifica el metodo concreto de abliteracion (por ejemplo, extraccion de direcciones de rechazo, proyeccion ortogonal, etc.), ni el numero de tokens de entrenamiento, ni si hubo RLHF o DPO. Al ser una modificacion de pesos sobre un modelo preentrenado, no hay datos de entrenamiento propios que reportar.

La unica innovacion tecnica implicita es la propia abliteracion como intervencion post-entrenamiento. No se mencionan tecnicas adicionales como decodificacion especulativa, atencion lineal ni modos de razonamiento.

## Capacidades
- Generacion de texto y conversacion multi-turno: heredadas del modelo base, aunque no verificadas en la ficha.
- Razonamiento y matematicas: presumiblemente heredadas del base; sin datos de evaluacion.
- Generacion de codigo: presumiblemente heredada del base; sin datos de evaluacion.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas (idiomas no disponibles).
- Capacidad especial: el proposito del modelo es reducir los rechazos del base; el autor no detalla el alcance ni la tasa de exito de esa modificacion.

## Casos de uso
- Investigacion sobre abliteracion: el modelo sirve como caso de estudio para medir como la edicion de pesos afecta a la tasa de rechazo y a la calidad de las respuestas, comparando contra el base `Qwen/Qwen4-35B-A3B`.
- Evaluacion de seguridad de modelos: util para probar si las tecnicas de red teaming encuentran respuestas que el base rechazaria, y para analizar el coste en capacidad de la intervencion.
- Experimentos academicos de interpretabilidad: permite estudiar direcciones de rechazo en modelos MoE de 35B y su relacion con capas y expertos concretos.
- Comparativas de robustez: como referencia en estudios que miden la degradacion de benchmarks (MMLU, HumanEval, GSM8K) tras abliterar.
- Prototipado interno no productivo: en entornos de laboratorio donde se quiera explorar respuestas sin censura sobre temas sensibles con fines de analisis.
- Base para nuevos experimentos de edicion de pesos: punto de partida para aplicar tecnicas adicionales (steering vectors, fine-tuning selectivo) y comparar resultados.

No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni pipelines automatizados: no hay benchmarks, ni garantias de calidad, ni documentacion de contexto o idiomas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible con precision. El repo ocupa 111,9 GB en safetensors, lo que sugiere pesos en precision alta (probablemente BF16/FP16) para un modelo de ~35B; la inferencia en BF16 requeriria del orden de 70-80 GB de VRAM solo para pesos, mas overhead de KV cache.
- GPU recomendadas: no documentadas por el autor. Por tamano de pesos, encajaria en A100 80GB, H100 80GB o configuraciones multi-GPU; no se confirma.
- Consumer GPU: no cabe en GPUs de consumo de 24 GB en precision completa; requeriria cuantizacion (GGUF/AWQ/GPTQ) no disponible en el repo.
- Opciones de despliegue: no documentadas. Al ser safetensors de un MoE, seria compatible con vLLM o TGI si la arquitectura esta soportada, pero no se confirma.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| joaoalvarenga/qwen4-35b-a3b-uncensored | 35B totales / 3B activos (segun nomenclatura) | no disponible | MIT | Hugging Face, 33 descargas | Abliteracion experimental del base |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos (segun nomenclatura) | no disponible en la informacion | no disponible en la informacion | Hugging Face (modelo base) | Modelo original sin modificar |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos para comparar con otros MoE de ~35B |

## Limitaciones y advertencias
- Modelo experimental sin documentacion tecnica: no hay ficha de arquitectura, contexto, idiomas ni metodo de abliteracion.
- Sin benchmarks: no se conoce el impacto de la abliteracion en la calidad de las respuestas ni en tareas de razonamiento o codigo.
- Riesgo de alucinacion: no evaluado; la edicion de pesos puede degradar la calibracion del modelo.
- Sesgos: no evaluados; la abliteracion puede amplificar respuestas sesgadas o inapropiadas al reducir los rechazos.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base puede tener condiciones adicionales no reflejadas en la ficha; conviene revisar la licencia de `Qwen/Qwen4-35B-A3B`.
- Caveat de produccion: no apto para despliegue productivo sin evaluacion previa de seguridad, calidad y cumplimiento normativo.
- Traccion minima (33 descargas, 0 likes) y actualizacion reciente (diciembre de 2026): no hay evidencia de uso comunitario ni de mantenimiento.

## Enlaces
- Hugging Face: https://huggingface.co/joaoalvarenga/qwen4-35b-a3b-uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
