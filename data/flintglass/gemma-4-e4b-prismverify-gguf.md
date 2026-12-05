# flintglass/Gemma-4-E4B-PrismVerify-GGUF

## Resumen

Gemma-4-E4B-PrismVerify es un modelo derivado de la familia Gemma 4, ajustado por el usuario flintglass para una tarea muy concreta: la verificacion de alucinaciones contrafactuales en pipelines de generacion aumentada por recuperacion (RAG). El modelo base cuenta con 7.463.013.674 parametros reales (segun los pesos en safetensors), aunque la nomenclatura "E4B" del autor sugiere una orientacion a despliegue en el borde (edge). Esta publicacion concreta es la version cuantizada en formato GGUF, pensada para ejecutarse con llama.cpp y Ollama en hardware de consumo.

La propuesta del autor es que este modelo actua como verificador de fidelidad: dado un contexto recuperado y una respuesta candidata, determina si la respuesta es fiel al contexto o si introduce informacion contrafactual. Segun la model card, alcanza un 99,06 % de F1, un 98,12 % de precision por pares y un 0,38 % de tasa de falsos positivos en casos duros de fidelidad, cifras que el autor presenta como lideres en su categoria para un modelo de 4B orientado a edge.

La relevancia practica esta en su uso como puerta de verificacion en sistemas RAG: un modelo pequeno y cuantizable que filtra respuestas no fundamentadas antes de mostrarlas al usuario. La licencia Apache 2.0 y la disponibilidad en GGUF facilitan su integracion en infraestructura propia sin dependencias de API.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4; detalles especificos no disponibles) |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de la model card usa `--ctx-size 8192`) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo); safetensors en el modelo base |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la informacion proporcionada. Por la nomenclatura y el tamaño de parametros, se trata de un transformer de la familia Gemma 4 con aproximadamente 7,46 mil millones de parametros, ajustado por flintglass para la tarea de verificacion de alucinaciones (etiqueta `prismverify`). No se especifican en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion destacable no esta en la arquitectura sino en el ajuste especializado: el modelo se presenta como verificador de fidelidad contrafactual, es decir, entrenado para detectar cuando una respuesta contradice o inventa informacion respecto al contexto recuperado. La publicacion GGUF incluye cuantizaciones verificadas con `llama-cli`, lo que indica que el autor valido la integridad de cada fichero tras la conversion.

## Capacidades

- Verificacion de fidelidad: evalua si una respuesta candidata es consistente con un contexto dado.
- Deteccion de alucinaciones contrafactuales: identifica afirmaciones que contradicen el contexto recuperado.
- Generacion de texto conversacional (etiqueta `conversational`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Integracion con llama.cpp y Ollama mediante ficheros GGUF.
- Soporte de plantillas de chat mediante `--jinja` en llama-server.
- Idioma: unicamente ingles.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Puerta de verificacion en RAG: colocar el modelo entre el recuperador y el usuario para descartar respuestas que no esten fundamentadas en los documentos recuperados, aprovechando su baja tasa de falsos positivos (0,38 % reportada).
- Moderacion de contenido generado: validar que las respuestas de un LLM mayor se mantienen fieles a las fuentes citadas antes de publicarlas.
- Auditoria de bases de conocimiento: procesar pares pregunta-respuesta-contexto para detectar documentos o respuestas con contradicciones internas.
- Despliegue en el borde: ejecutar la verificacion en portatiles o gateways RAG locales con la cuantizacion Q4_K_M (5,0 GB), sin depender de servicios en la nube.
- Filtrado previo en pipelines de atencion al cliente: verificar que las respuestas automatizadas no inventen politicas, precios o plazos respecto a la documentacion interna.
- Evaluacion de calidad de datasets: usar el modelo como juez de fidelidad para puntuar pares de contexto y respuesta durante la curation de datos de entrenamiento.
- Investigacion en deteccion de alucinaciones: servir como linea base reproducible en formato GGUF para comparar metodos de verificacion.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son las metricas del autor para la tarea de verificacion:

| Metrica | Valor reportado |
|---|---|
| F1 (verificador de alucinaciones contrafactuales) | 99,06 % |
| Precision por pares (pairwise accuracy) | 98,12 % |
| Tasa de falsos positivos en casos hard-faithful | 0,38 % |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ni comparaciones verificables con otros modelos en esas metricas.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: Q4_K_M ~5,0 GB; Q5_K_M ~5,4 GB; Q8_0 ~7,5 GB.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM para Q4_K_M y Q5_K_M; Q8_0 requiere al menos 8-10 GB.
- GPU recomendadas: RTX 3060/4060 (12/8 GB), RTX 4070/4080, RTX 4090; en centro de datos, A100 o H100 para mayor throughput.
- Despliegue: llama.cpp (`llama-server`), Ollama, y cualquier runtime compatible con GGUF.
- Ejemplo de arranque de la model card: `llama-server -hf flintglass/Gemma-4-E4B-PrismVerify-GGUF:Q4_K_M --port 8080 --ctx-size 8192 --jinja`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos verificables de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo se situa en la categoria de transformers de ~7,5B parametros con licencia Apache 2.0 y pesos GGUF, pero no se han publicado comparaciones con alternativas concretas.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Gemma-4-E4B-PrismVerify (este) | 7,46B | no disponible | apache-2.0 | GGUF / safetensors |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Es un modelo especializado en verificacion de fidelidad; su uso como generador generalista puede dar resultados inferiores a modelos no ajustados para esta tarea.
- Las metricas reportadas (99,06 % F1, 0,38 % FPR) proceden del autor y no se han contrastado de forma independiente en la informacion disponible.
- No se documentan sesgos conocidos, pero al derivar de Gemma 4 puede heredar los del modelo base.
- Riesgo de alucinacion residual: aunque el objetivo es detectarla, el propio verificador puede producir falsos negativos en contextos ambiguos o muy largos.
- No se especifica la longitud de contexto real; el ejemplo usa 8192 tokens, pero conviene validar el limite efectivo antes de usarlo en produccion.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base Gemma 4 por si imponen condiciones adicionales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion muy limitado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismVerify-GGUF
- Modelo base: https://huggingface.co/flintglass/Gemma-4-E4B-PrismVerify
