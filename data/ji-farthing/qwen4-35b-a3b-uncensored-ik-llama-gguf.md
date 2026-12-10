# ji-farthing/Qwen4-35B-A3B-Uncensored-ik-llama-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-ik-llama-GGUF es una cuantizacion en formato GGUF, generada con la herramienta ik_llama e imatrix, del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez deriva de la familia Qwen4 en su variante MoE de 35B de parametros totales y 3B activos (denominacion comercial A3B). El autor del repositorio es el usuario ji-farthing, que publica esta version optimizada para inferencia local con llama.cpp/ik_llama. La particularidad del modelo es que ha sido sometido a un proceso de abliteration (eliminacion de direcciones de rechazo en el espacio de activaciones) para reducir las negativas del modelo a peticiones consideradas sensibles.

El modelo resuelve el caso de uso de despliegue local de un LLM grande con requisitos de VRAM moderados gracias a su naturaleza MoE: aunque el checkpoint completo ronda los 56.376 millones de parametros en safetensors, solo aproximadamente 3.000 millones se activan por token, lo que permite velocidades de decodificacion propias de un modelo de 3B con la calidad de uno mucho mayor. El contexto, los idiomas y los detalles de entrenamiento no estan documentados en la informacion disponible.

Es relevante ahora porque combina tres tendencias del ecosistema open source: arquitecturas MoE eficientes, cuantizacion GGUF con imatrix para preservar calidad en baja precision, y variantes "uncensored" para investigacion sobre alineamiento y seguridad. El acceso esta restringido en Hugging Face (gated), por lo que es necesario aceptar condiciones antes de descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (familia Qwen4, variante A3B); detalles internos no disponibles |
| Parametros totales | 56.376.690.560 (~56,4B) |
| Parametros activos | ~3B (segun denominacion A3B; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (multiples niveles; niveles exactos no disponibles); generado con imatrix |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 275,4 GB con varias cuantizaciones); base en safetensors |
| Herramienta de cuantizacion | ik_llama + imatrix |
| Modelo base | OpenUncensored/Qwen4-35B-A3B-Uncensored |
| Acceso | Restringido (gated) |
| Modalidad | Solo texto |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con mezcla de expertos (MoE) de la familia Qwen4, en la variante que el autor etiqueta como 35B-A3B: 35B de parametros nominales y 3B activos por token. El checkpoint real en safetensors pesa 56,4B de parametros, lo que sugiere que la etiqueta comercial "35B" no coincide con el conteo exacto de parametros del modelo publicado; esta discrepancia es habitual en nombres de familia y no esta aclarada en la informacion disponible. Los detalles de capas, numero de expertos, atencion (completa, lineal o hibrida) y dimensiones no estan documentados en la ficha.

El modelo base OpenUncensored/Qwen4-35B-A3B-Uncensored ha sido sometido a abliteration, una tecnica que identifica y elimina las direcciones de activacion asociadas a comportamientos de rechazo, reduciendo la tasa de negativas del modelo. Sobre ese checkpoint, ji-farthing aplica cuantizacion GGUF con ik_llama usando una matriz de importancia (imatrix) calculada a partir de un corpus de calibracion, lo que mejora la preservacion de calidad en niveles bajos de bits frente a la cuantizacion estandar. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y generacion de codigo heredados del modelo Qwen4 base, aunque no hay evaluaciones publicadas en esta ficha.
- Capacidad multilingue: no documentada; los idiomas soportados figuran como no disponibles.
- Sin vision ni audio: el repositorio esta etiquetado como text-only.
- Comportamiento "uncensored": menor tasa de rechazos ante peticiones sensibles gracias a la abliteration del modelo base.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Modo thinking o etiquetas think: no confirmado; la etiqueta mtp sugiere posible soporte de multi-token prediction, pero no hay documentacion al respecto.
- Compatibilidad con endpoints: el tag endpoints_compatible indica que puede servirse mediante APIs compatibles con el estandar de Hugging Face.

## Casos de uso

- Inferencia local en estaciones de trabajo: gracias a la naturaleza MoE (3B activos) y al formato GGUF, el modelo puede ejecutarse en una GPU consumer con suficiente VRAM para el checkpoint cuantizado, ofreciendo velocidad de decodificacion cercana a un modelo de 3B.
- Investigacion sobre alineamiento y seguridad: la variante abliterated permite estudiar como cambia el comportamiento del modelo al eliminar direcciones de rechazo, comparando respuestas con el modelo base alineado.
- Generacion creativa sin restricciones editoriales: escritura de ficcion, guiones o narrativa que requiera tematicas adultas o controvertidas, donde un modelo alineado rechazaria peticiones.
- Prototipado de asistentes conversacionales: el pipeline text-generation y el tag conversational lo hacen adecuado para construir chatbots multi-turno en local sin depender de APIs externas.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en hardware propio via llama.cpp o ik_llama, los datos no salen de la infraestructura del usuario.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye multiples niveles GGUF generados con imatrix, lo que permite medir la degradacion de calidad entre niveles en tareas propias.
- Servido via endpoints compatibles: el tag endpoints_compatible facilita integrarlo en infraestructuras que hablan el protocolo de Hugging Face Endpoints o servidores compatibles con OpenAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende del nivel de cuantizacion elegido. Para un checkpoint de ~56B en GGUF, las cuantizaciones Q4 rondarian los 30-35 GB y las Q8 superarian los 55 GB; estas cifras son estimaciones por tamano de parametros, no datos publicados en la ficha.
- GPU recomendadas: A100 80GB o H100 para cuantizaciones altas con contexto largo; RTX 4090 (24 GB) solo para cuantizaciones bajas (Q2/Q3) o con offloading parcial a RAM.
- Cabe en GPU consumer: posiblemente en RTX 4090 o GPUs de 24 GB con cuantizaciones agresivas y contexto reducido; no confirmado.
- Opciones de despliegue: llama.cpp, ik_llama.cpp (herramienta con la que se genero), y servidores compatibles con el formato GGUF; Ollama y vLLM no estan confirmados para este checkpoint concreto.
- Latencia y throughput: no disponibles; al activar solo ~3B parametros por token, se espera una velocidad de decodificacion superior a la de un modelo denso de 56B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Acceso |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-ik-llama-GGUF (este) | ~56,4B / ~3B | no disponible | Apache 2.0 | GGUF | Gated |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (base) | no disponible | no disponible | no disponible | safetensors | no disponible |
| Modelos densos de ~30-35B (familia Qwen u otros) | ~30-35B / densos | variable | variable | safetensors, GGUF | variable |

La comparacion con alternativas concretas no puede completarse con los datos disponibles: no se dispone de informacion sobre el contexto, los benchmarks ni las condiciones de acceso de los modelos comparables en esta ficha.

## Limitaciones y advertencias

- La abliteration reduce los rechazos pero no elimina los sesgos del modelo original; puede producir contenido ofensivo, inaccurate o inapropiado con mayor facilidad.
- Riesgo de alucinacion: inherente a los LLM; no hay evaluaciones publicadas que cuantifiquen la tasa de alucinacion de esta variante.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento adecuado fuera del ingles o el chino sin evaluacion previa.
- Longitud de contexto no disponible: no se debe asumir una ventana concreta en produccion.
- Licencia Apache 2.0 permite uso comercial, pero el acceso esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar.
- La discrepancia entre la etiqueta "35B" y los 56,4B reales de parametros debe tenerse en cuenta al planificar recursos de hardware.
- El repositorio ocupa 275,4 GB, lo que exige espacio en disco considerable incluso si solo se descarga un nivel de cuantizacion.
- Uso en produccion: la falta de benchmarks y de documentacion sobre tool calling y contexto hace recomendable una evaluacion propia antes de desplegarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ji-farthing/Qwen4-35B-A3B-Uncensored-ik-llama-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- ik_llama.cpp (herramienta de cuantizacion): https://github.com/ikawrakow/ik_llama.cpp
- llama.cpp: https://github.com/ggml-org/llama.cpp
