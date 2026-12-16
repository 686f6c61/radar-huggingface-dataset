# moltherm2/zen-guard-gen

## Resumen

zen-guard-gen es un modelo de clasificacion y moderacion de contenido (guardrail) publicado por el usuario moltherm2 bajo el paraguas de la familia "zenlm" (etiquetas zen, zenlm y hanzo). No es un modelo entrenado desde cero: se trata de un reempaquetado del modelo Qwen/Qwen3Guard-Gen-8B de Alibaba Qwen, con 8.190.735.360 parametros y pesos en formato safetensors. Su funcion es evaluar texto generado o recibido y determinar si infringe politicas de seguridad, devolviendo una salida de tipo generativo (pipeline text-generation) que clasifica el contenido.

El modelo resulta relevante porque el autor indica que sustituye a una version previa basada en Qwen2.5-3B, cuya licencia Qwen Research License restringia el uso comercial. Al rebasarlo sobre Qwen3Guard-Gen-8B, cuya licencia upstream es Apache-2.0, el reempaquetado queda bajo Apache-2.0 y puede emplearse en produccion comercial sin las restricciones de la licencia de investigacion. La model card indica explicitamente que el modelo ha sido superado por zenlm/zen3-guard, aunque los pesos siguen disponibles por motivos de reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3Guard-Gen-8B, familia Qwen3) |
| Parametros totales | 8.190.735.360 (8,19 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base Qwen/Qwen3Guard-Gen-8B, un transformer de la familia Qwen3 con 8.190.735.360 parametros. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card no detalla el proceso de entrenamiento.

El autor aclara que el modelo no ha sido entrenado desde cero: es un reempaquetado (repackaging) del checkpoint Qwen3Guard-Gen-8B. El cambio respecto a la version anterior consiste en migrar la base desde Qwen2.5-3B, sujeta a Qwen Research License no comercial, hacia Qwen3Guard-Gen-8B, con licencia Apache-2.0, para habilitar un uso comercial limpio. No se documentan innovaciones tecnicas adicionales ni modificaciones de arquitectura en la informacion disponible.

## Capacidades

- Clasificacion de seguridad y moderacion de contenido (guardrail) sobre texto, con salida generativa que evalua si una entrada o respuesta infringe politicas.
- Generacion de texto y modo conversacional, segun el pipeline declarado (text-generation, conversational).
- Evaluacion de contenido en ingles, unico idioma declarado en los metadatos.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento extendido en la informacion proporcionada.

## Casos de uso

- Moderacion de entradas de usuario en un chatbot o asistente: el modelo evalua el mensaje recibido antes de pasarlo al modelo generador principal, bloqueando o marcando contenido que infrinja la politica de seguridad.
- Filtrado de salidas generadas: se interpone como capa posterior al modelo de generacion para revisar la respuesta antes de mostrarla al usuario final, reduciendo el riesgo de contenido danino en produccion.
- Guardrail en pipelines de generacion aumentada por recuperacion (RAG): verifica tanto la consulta como los fragmentos o respuestas derivados de documentos antes de exponerlos, limitando la difusion de contenido inapropiado.
- Clasificacion de contenido en plataformas de comentarios o foros: se usa para etiquetar o retener publicaciones que violen normas de la comunidad, con la salida generativa del modelo como senal de decision.
- Auditoria de conjuntos de datos: se aplica para detectar muestras toxicas o no conformes en corpus de entrenamiento o evaluacion antes de su uso en otros modelos.
- Cumplimiento normativo en entornos empresariales: al estar bajo Apache-2.0, puede integrarse en productos comerciales como capa de moderacion sin restricciones de licencia no comercial, siempre que se respete la licencia upstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia por tamano (8,19 mil millones de parametros), en precision completa (fp16/bf16) el peso ronda los 16 GB, lo que exige GPUs con al menos 16-24 GB de VRAM; en cuantizaciones de 8 bits o 4 bits el requisito baja aproximadamente a 8-10 GB y 4-6 GB respectivamente. Estas cifras son estimaciones por tamano y no datos publicados para este modelo.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, encaja en A100, H100, L40S o RTX 4090 en fp16; en consumer GPU como RTX 3090/4090 solo en cuantizacion.
- Opciones de despliegue: no se documentan en la model card; al ser pesos safetensors de un modelo de la familia Qwen3, las opciones habituales serian frameworks compatibles con transformers, vLLM o TGI, aunque no se confirma en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zen-guard-gen (este modelo) | 8,19 mil millones | no disponible | apache-2.0 | Hugging Face (moltherm2/zen-guard-gen) |
| Qwen/Qwen3Guard-Gen-8B (base) | 8,19 mil millones (mismo checkpoint reempaquetado) | no disponible | apache-2.0 | Hugging Face (Alibaba Qwen) |
| zenlm/zen3-guard (sucesor indicado) | no disponible | no disponible | no disponible | Hugging Face (zenlm/zen3-guard) |

El modelo base Qwen3Guard-Gen-8B y este reempaquetado comparten pesos y licencia; la diferencia practica es la denominacion y el empaquetado. El autor indica que zenlm/zen3-guard es la version canonica que lo sustituye.

## Limitaciones y advertencias

- Modelo superado: la model card indica que ha sido reemplazado por zenlm/zen3-guard; los pesos se mantienen solo por reproducibilidad, no como version recomendada.
- No entrenado desde cero: es un reempaquetado de Qwen3Guard-Gen-8B; cualquier limitacion del modelo base aplica igualmente.
- Idioma: solo se declara ingles; el rendimiento en otros idiomas no esta documentado.
- Sesgos y alucinacion: no se documentan sesgos conocidos ni tasas de alucinacion en la informacion disponible; al ser un modelo de moderacion, los falsos positivos y falsos negativos en la clasificacion de seguridad son un riesgo relevante en produccion que no se cuantifica aqui.
- Licencia: Apache-2.0 permite uso comercial, pero el usuario debe conservar los avisos de licencia y atribucion correspondientes al modelo upstream Qwen/Qwen3Guard-Gen-8B.
- Contexto y cuantizaciones: la longitud de contexto y los formatos de cuantizacion soportados no estan documentados en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moltherm2/zen-guard-gen
- Modelo base: https://huggingface.co/Qwen/Qwen3Guard-Gen-8B
- Sucesor indicado por el autor: https://huggingface.co/zenlm/zen3-guard
