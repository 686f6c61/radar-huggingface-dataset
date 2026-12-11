# drowzeys/keys-MiMo-V2.6-Pro-RL-Jarrelscy-ARVQ-Abliterated

## Resumen

Este repositorio contiene una variante "abliterated" (sin censura) del modelo MiMo-V2.6-Pro-RL, un transformer de tipo mezcla de expertos (MoE) con aproximadamente 119.000 millones de parametros totales, publicado por el usuario drowzeys sobre el modelo base jarrelscy/MiMo-V2.6-Pro-RL-ARVQ-hybrid. La denominacion "ARVQ" y la etiqueta nvfp4_arvq_hybrid apuntan a un esquema de cuantizacion hibrida en formato NVFP4 combinado con un mecanismo de cuantizacion vectorial residual, orientado a despliegue eficiente en hardware Blackwell (DGX Spark, GB10) mediante vLLM.

El modelo resuelve el caso de uso de generacion de texto conversacional y razonamiento con etiquetas think, en ingles y chino, pero con las capas de rechazo y alineacion de seguridad eliminadas mediante la tecnica de abliteration. Esto lo hace relevante para investigadores que estudian el comportamiento de modelos sin alineacion, para tareas de red teaming y para desarrolladores que necesitan respuestas sin filtros en entornos controlados.

Se distribuye bajo licencia MIT, en formato safetensors con codigo personalizado (custom_code) y requiere vLLM para su carga. El acceso esta restringido en Hugging Face: es necesario aceptar las condiciones del repositorio antes de descargarlo. El tamano del repositorio es de 345,9 GB, coherente con un MoE de 119.000 millones de parametros cuantizado en NVFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, variante MiMo V2.6 Pro, con cuantizacion hibrida NVFP4/ARVQ |
| Parametros totales | 118.995.574.417 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 con cuantizacion vectorial residual (ARVQ), esquema hibrido; no se detallan otros formatos |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors, con codigo personalizado (custom_code); libreria vLLM |
| Modelo base | jarrelscy/MiMo-V2.6-Pro-RL-ARVQ-hybrid |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Tamano del repositorio | 345,9 GB |
| Fecha de creacion | 25 de septiembre de 2026 |
| Ultima actualizacion | 28 de septiembre de 2026 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de las etiquetas del repositorio: se trata de un modelo MoE (mimo_v2, mimo-v2.6-pro) derivado de un modelo base ya cuantizado en un esquema hibrido NVFP4/ARVQ. La etiqueta "ARVQ" sugiere cuantizacion vectorial residual aplicada sobre bloques NVFP4, un enfoque pensado para reducir el error de cuantizacion en pesos de baja precision y habilitar inferencia en GPUs Blackwell (GB10, DGX Spark). El sufijo "RL" del modelo base indica que este paso por entrenamiento con refuerzo, aunque no se especifican los detalles del proceso.

La modificacion principal de este repositorio es la abliteration: una tecnica de edicion de pesos que identifica y elimina las direcciones de activacion asociadas al rechazo de peticiones, de modo que el modelo deja de negarse a responder ciertos contenidos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO posteriores a la abliteration. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal mas alla de lo que implica el esquema de cuantizacion.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento explicito mediante etiquetas think (modo de pensamiento).
- Razonamiento matematico y de sentido comun, heredado del modelo base MiMo V2.6 Pro.
- Generacion de codigo, aunque no se documenta soporte especifico de tool calling ni function calling.
- Respuestas sin filtros de rechazo gracias a la abliteration, orientadas a investigacion y red teaming.
- Capacidades multilingues limitadas a ingles y chino segun la model card.
- No se documentan capacidades de vision, audio ni agentes multi-paso.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como cambia el comportamiento de un MoE de 119.000 millones de parametros al eliminar las direcciones de rechazo, comparando respuestas con el modelo base no abliterated.
- Red teaming y evaluacion de riesgos: util para generar prompts adversarios y medir la robustez de clasificadores de contenido o de otros modelos alineados en pipelines de evaluacion.
- Generacion de datos sinteticos sin restricciones: en entornos de investigacion controlados, puede producir corpus de texto en ingles y chino para entrenar o evaluar filtros de seguridad.
- Despliegue de inferencia de alta eficiencia en hardware Blackwell: la cuantizacion NVFP4/ARVQ y el soporte de vLLM permiten servir el modelo en nodos DGX Spark o GB10 con menor huella de memoria que un checkpoint en BF16.
- Experimentacion con modos de razonamiento: las etiquetas think permiten separar la cadena de pensamiento de la respuesta final en tareas de analisis o evaluacion de razonamiento.
- Chat conversacional especializado en ingles y chino: para prototipos internos donde se requiere un asistente sin capas de rechazo y con contexto conversacional multi-turno.
- Benchmarking de cuantizacion: comparar la calidad de salida del esquema NVFP4/ARVQ frente al modelo base en tareas de generacion y razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 345,9 GB en NVFP4/ARVQ, por lo que la inferencia requiere al menos ese orden de magnitud de memoria, distribuida entre varias GPU o en un nodo con memoria unificada.
- GPU recomendadas: hardware Blackwell como GB10 (DGX Spark) segun las etiquetas del repositorio; tambien cabria esperar soporte en H100 y B200 por la naturaleza de NVFP4, aunque no se documenta explicitamente.
- No cabe en GPU de consumo convencionales (RTX 4090, 24 GB) sin tecnicas de offloading agresivas, dado el tamano del checkpoint.
- Opciones de despliegue: vLLM es la libreria declarada; el modelo incluye codigo personalizado (custom_code), por lo que requiere confiar en el codigo del repositorio o revisarlo antes de ejecutarlo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| drowzeys/keys-MiMo-V2.6-Pro-RL-Jarrelscy-ARVQ-Abliterated | 118.995.574.417 | no disponible | MIT | restringido (gated) | Variante abliterated en NVFP4/ARVQ |
| jarrelscy/MiMo-V2.6-Pro-RL-ARVQ-hybrid | no disponible | no disponible | no disponible | no disponible | Modelo base cuantizado, sin abliteration |
| MiMo-V2.6-Pro (original) | no disponible | no disponible | no disponible | no disponible | Modelo de referencia sin cuantizar ni modificar |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido danino, ilegal o sexualmente explicito; no es apto para aplicaciones de cara al publico sin capas de moderacion externas.
- Riesgo elevado de alucinacion y de respuestas factualmente incorrectas, agravado por la cuantizacion agresiva en NVFP4.
- Solo soporta ingles y chino; el rendimiento en castellano no esta documentado y previsiblemente sera deficiente.
- El acceso es restringido: es necesario aceptar las condiciones del repositorio en Hugging Face.
- Incluye codigo personalizado (custom_code); conviene auditar el repositorio antes de ejecutarlo en produccion.
- La licencia MIT permite uso comercial, pero el usuario asume toda la responsabilidad legal sobre el contenido generado y sobre el cumplimiento normativo aplicable.
- No se documentan parametros activos, contexto maximo ni regimen de entrenamiento, lo que dificulta estimar costes y limites reales de despliegue.
- El modelo tiene muy pocas descargas (6) y likes (6), por lo que no cuenta con validacion comunitaria extensa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/drowzeys/keys-MiMo-V2.6-Pro-RL-Jarrelscy-ARVQ-Abliterated
- Modelo base: https://huggingface.co/jarrelscy/MiMo-V2.6-Pro-RL-ARVQ-hybrid
