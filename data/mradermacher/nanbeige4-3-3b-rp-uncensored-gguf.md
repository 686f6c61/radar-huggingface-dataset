# mradermacher/Nanbeige4.3-3B-RP-Uncensored-GGUF

## Resumen

Nanbeige4.3-3B-RP-Uncensored-GGUF es una cuantizacion estatica en formato GGUF del modelo Nanbeige4.3-3B-RP-Uncensored, un ajuste fino orientado a roleplay (RP) y a la eliminacion de restricciones de contenido, derivado del modelo base Nanbeige4.3-3B. El repositorio lo publica mradermacher, un autor habitual en la comunidad de cuantizaciones GGUF, y actua unicamente como distribuidor de pesos comprimidos: no entrena ni modifica el modelo original, sino que convierte los pesos de Hugging Face a los formatos de la familia GGUF que consume llama.cpp.

El modelo subyacente pertenece a la familia Nanbeige, una serie de modelos lanzados por el equipo Nanbeige (proyecto de investigacion chino), en su version 4.3 y con 3.000 millones de parametros. El sufijo "RP-Uncensored" indica que ha sido afinado especificamente para conversacion de rol y que se han eliminado o reducido los filtros de rechazo, lo que lo hace util para experimentacion con personajes y narrativa, pero tambien lo expone a generar contenido sensible sin restricciones.

La relevancia de esta ficha es practica: permite ejecutar un modelo de 3B en hardware de consumo mediante cuantizaciones de 2 a 8 bits, con una huella de memoria que va desde aproximadamente 1,2 GB hasta 3,2 GB. Es un modelo pequeno, pensado para inferencia local en GPU de gama media o incluso en CPU, y su interes radica en el equilibrio entre tamano reducido, contexto razonable y especializacion en roleplay sin censura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Nanbeige, no se detalla en la informacion disponible) |
| Parametros totales | 3.000 millones (3B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible (el modelo base Nanbeige tiene soporte principal de chino e ingles, no confirmado en esta ficha) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo original) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Nanbeige4.3-3B. Por la denominacion y el tamano, se trata de un transformer decoder-only de 3.000 millones de parametros, la arquitectura estandar en esta familia de modelos. El repositorio de mradermacher es una conversion de pesos: la model card indica explicitamente "static quants of master-is-six/Nanbeige4.3-3B-RP-Uncensored", es decir, cuantizaciones estaticas generadas a partir de los pesos del autor original, sin reentrenamiento ni ajuste posterior.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. El sufijo "RP-Uncensored" sugiere un ajuste fino supervisado sobre datos de roleplay y una reduccion deliberada del alineamiento de seguridad, pero no se documentan los detalles en la informacion proporcionada. Tampoco se confirma ninguna innovacion tecnica especifica (atencion lineal, decodificacion especulativa, etc.).

## Capacidades

- Generacion de texto conversacional multi-turno, orientada a roleplay y narrativa.
- Interpretacion de personajes y mantenimiento de persona a lo largo de una conversacion.
- Generacion creativa: ficcion, dialogos, descripciones y escenarios.
- Respuestas sin filtros de rechazo (uncensored), incluyendo contenido sensible o adulto.
- No se confirma soporte de tool calling ni function calling en la informacion disponible.
- No se confirma soporte de agentes ni razonamiento multi-paso explicito.
- No se confirma capacidad de vision, audio ni modo de razonamiento (thinking).
- Capacidades multilingues no documentadas; el modelo base Nanbeige esta orientado principalmente a chino e ingles.

## Casos de uso

- Roleplay local en hardware de consumo: con cuantizaciones Q4_K_M o Q5_K_M el modelo ocupa entre 1,8 y 2,2 GB, por lo que puede ejecutarse en una GPU de 6-8 GB o incluso en CPU con llama.cpp, manteniendo conversaciones de personaje con latencia baja.
- Prototipado de chatbots de personaje: permite iterar rapidamente sobre prompts de sistema y fichas de personaje sin depender de APIs externas ni de costes por token.
- Generacion de ficcion interactiva: su ajuste RP lo hace adecuado para escribir dialogos y tramas ramificadas en herramientas de escritura asistida.
- Experimentacion con alineamiento y seguridad: al ser un modelo "uncensored", sirve como caso de estudio para evaluar comportamientos sin filtros y disenar capas de moderacion externas.
- Investigacion sobre cuantizacion: el repositorio ofrece 12 variantes GGUF, lo que permite medir el impacto de la cuantizacion en calidad, perplejidad y velocidad sobre un mismo modelo base.
- Despliegue en entornos sin conectividad: al caber en un portatil o en una Raspberry Pi con suficiente RAM, es util para demos offline de roleplay y generacion de texto.
- Evaluacion comparativa de modelos 3B: sirve como referencia de la familia Nanbeige frente a otros modelos pequenos en tareas de conversacion creativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB (Q2_K), 1,8 GB (Q4_K_M), 2,2 GB (Q5_K_M), 3,2 GB (Q8_0) y 6,0 GB (x-f16), sin contar el overhead del contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 8 GB, RTX 4070, RTX 4090; en el entorno profesional, A100 o H100 no son necesarias para un modelo de este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 4 GB o mas para cuantizaciones Q4/Q5; las variantes Q2_K y Q3_K_S caben en GPUs de 2-4 GB.
- Opciones de despliegue: llama.cpp, Ollama (mediante importacion del GGUF), LM Studio, text-generation-webui y servidores compatibles con GGUF como llama-cpp-python. vLLM y TGI no son la via natural para GGUF, aunque existen rutas de conversion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; en un modelo de 3B cuantizado a Q4 en una GPU moderna se espera un throughput del orden de decenas de tokens por segundo, pero no se confirma con datos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-RP-Uncensored (este) | 3B | no disponible | no disponible | GGUF | Ajuste RP sin censura, cuantizaciones estaticas |
| Nanbeige4.3-3B (base) | 3B | no disponible | no disponible | safetensors | Modelo base sin ajuste RP |
| Otros 3B de roleplay en GGUF | ~3B | variable | variable | GGUF | Alternativas de la comunidad con caracteristicas similares |

La comparacion con alternativas concretas no esta disponible en la informacion proporcionada; no se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Modelo "uncensored": puede generar contenido sensible, adulto o potencialmente danino sin rechazo; requiere moderacion externa en cualquier despliegue publico.
- Riesgo de alucinacion: como todo modelo de 3B, la fidelidad factual es limitada y no debe usarse como fuente de verdad.
- Sesgos: no documentados, pero el modelo base Nanbeige esta entrenado principalmente con datos en chino e ingles, lo que puede introducir sesgos culturales y linguisticos.
- Idiomas: el soporte de castellano no esta confirmado y probablemente sea debil; el uso principal esperado es chino e ingles.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe verificarse en el repositorio del modelo original antes de cualquier uso en produccion.
- Contexto no documentado: no se conoce la ventana maxima, lo que limita el diseno de aplicaciones con conversaciones largas.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validacion por parte de la comunidad; conviene contrastar la calidad de las cuantizaciones antes de confiar en ellas.
- El autor del repositorio es un tercero (mradermacher), no el equipo que entreno el modelo; los pesos cuantizados pueden diferir del original en comportamiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Nanbeige4.3-3B-RP-Uncensored-GGUF
- Modelo original: https://huggingface.co/master-is-six/Nanbeige4.3-3B-RP-Uncensored
- Perfil del autor de las cuantizaciones: https://huggingface.co/mradermacher
