# hletrd/Ling-3.0-tiny-Uncensored-MLX-3bit

## Resumen
Ling-3.0-tiny-Uncensored-MLX-3bit es una cuantizacion de 3 bits en formato MLX de Ling-3.0-tiny, un modelo de lenguaje de tipo Mixture of Experts (MoE) con arquitectura híbrida bailing_hybrid desarrollado originalmente por inclusionAI. El autor de esta version es el usuario hletrd, que ha aplicado un proceso de abliteration y cuantizacion a 3 bits para su ejecucion en Apple Silicon mediante el framework MLX.

El modelo se distribuye en formato safetensors para MLX, con un tamaño de repositorio de 4,1 GB, lo que permite desplegarlo en equipos con GPU de Apple (arquitectura unificada) sin necesidad de hardware CUDA. La licencia es MIT, lo que facilita el uso comercial, aunque el acceso al repositorio esta restringido (gated) y requiere aceptar las condiciones en Hugging Face.

El numero de parametros totales y activos no esta verificado en la ficha de Hugging Face y no debe inferirse a partir del tamaño de los pesos o del tamano del repositorio, segun la nota de alcance del recuento de parametros. La relevancia actual radica en que ofrece una alternativa ejecutable localmente en macOS con una cuantizacion muy agresiva (3 bits) y sin restricciones de contenido, orientada a desarrolladores que necesitan modelos de generacion de texto y conversacionales en entornos sin GPU NVIDIA.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | bailing_hybrid (MoE, segun tags del repositorio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (MLX) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento
El modelo base es inclusionAI/Ling-3.0-tiny, y esta version hereda la arquitectura bailing_hybrid, clasificada como Mixture of Experts (MoE) segun las etiquetas del repositorio. La cuantizacion a 3 bits en formato MLX reduce el peso de los tensores para su ejecucion en Apple Silicon. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La edicion "Uncensored" indica que el modelo ha sido sometido a un proceso de abliteration, que elimina o reduce los mecanismos de rechazo aprendidos durante el ajuste, y el repositorio lleva la etiqueta "abliterated". No se han proporcionado detalles tecnicos adicionales sobre este proceso ni sobre innovaciones como decodificacion especulativa o atencion lineal. La libreria declarada es MLX, propia de Apple.

## Capacidades
- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y codigo: capacidades esperadas de un modelo de lenguaje de tipo MoE, aunque no se detallan en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no especificados).
- Capacidad especial: modelos "uncensored" mediante abliteration, orientados a reducir rechazos en respuestas.

## Casos de uso
- Generacion de texto local en macOS: el modelo puede ejecutarse con MLX en Apple Silicon gracias a su cuantizacion de 3 bits y al tamano de repositorio de 4,1 GB, adecuado para equipos con memoria unificada.
- Asistentes conversacionales sin filtros: la variante abliterated permite conversaciones abiertas sin rechazos, util para investigacion sobre comportamiento de modelos y analisis de seguridad.
- Prototipado rapido en portatiles Apple: al no requerir CUDA ni GPU dedicada, sirve para pruebas de concepto de aplicaciones de texto en entornos macOS.
- Investigacion sobre cuantizacion extrema: el modelo es un caso practico para estudiar el impacto de la cuantizacion a 3 bits en calidad de generacion.
- Evaluacion de modelos base MoE: permite comparar el comportamiento de Ling-3.0-tiny frente a su version cuantizada y sin censura en tareas de generacion.
- Experimentos de jailbreak y red teaming: la natureza uncensored facilita pruebas de robustez y analisis de sesgos sin restricciones de rechazo.
- Despliegue en entornos sin GPU NVIDIA: para desarrolladores que trabajan exclusivamente con hardware Apple y necesitan un modelo generativo local.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma verificada; el tamano del repositorio es de 4,1 GB, lo que da una referencia aproximada del almacenamiento de los pesos cuantizados, pero no debe inferirse VRAM a partir de este dato.
- GPU recomendadas: Apple Silicon con memoria unificada (requerido por MLX); no se especifican modelos concretos.
- Cabe en consumer GPU: orientado a equipos Apple con suficiente memoria unificada; no se indica compatibilidad con GPU NVIDIA.
- Opciones de despliegue: MLX (libreria declarada); no se indican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Ling-3.0-tiny-Uncensored-MLX-3bit | no disponible | no disponible | no disponible | MIT | gated en Hugging Face |
| inclusionAI/Ling-3.0-tiny (base) | no disponible | no disponible | no disponible | no disponible | modelo base referenciado |
| Alternativas MLX de 3 bits | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa numerica con modelos equivalentes.

## Limitaciones y advertencias
- La cuantizacion a 3 bits puede degradar la calidad de generacion respecto al modelo base.
- El proceso de abliteration puede aumentar el riesgo de respuestas inapropiadas o sesgadas y reducir la utilidad en aplicaciones sensibles.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay datos de evaluacion.
- No se especifican idiomas soportados, por lo que no se garantiza el rendimiento en castellano.
- El acceso es restringido (gated): requiere aceptar condiciones en Hugging Face.
- La licencia MIT permite uso comercial, pero las responsabilidades sobre el contenido generado recaen en el usuario.
- No hay informacion sobre contexto maximo ni parametros, lo que limita la planificacion de despliegue.
- Uso principal en Apple Silicon via MLX; fuera de ese entorno no hay soporte documentado.

## Enlaces
- Hugging Face: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-3bit
- Modelo base: inclusionAI/Ling-3.0-tiny (referenciado en la ficha, sin URL directa proporcionada)
- Paper, blog, repositorio o demo adicionales: no disponible
