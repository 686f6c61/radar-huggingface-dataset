# mradermacher/Neuron-27B-GGUF

## Resumen

Neuron-27B-GGUF es la distribucion en formato GGUF del modelo Neuron-27B, desarrollado originalmente por Sethblocks y cuantizado por mradermacher. Se trata de un modelo de lenguaje conversacional de aproximadamente 26.900 millones de parametros, orientado a tareas de dialogo, roleplay, uso como agente y generacion de codigo. Esta publicacion no es el modelo original, sino un conjunto de cuantizaciones estaticas que permiten ejecutar el modelo en hardware mas modesto mediante llama.cpp y herramientas compatibles con GGUF.

El modelo base emplea la libreria transformers y esta etiquetado para un unico idioma, el ingles. La ficha tecnica del autor original no proporciona detalles sobre arquitectura interna, datos de entrenamiento ni resultados de benchmarks, por lo que buena parte de las especificaciones de esta ficha quedan marcadas como no disponibles. La relevancia de esta publicacion radica en que ofrece once variantes de cuantizacion (desde Q2_K hasta Q8_0) con tamanos que van de 11,2 GB a 28,7 GB, lo que facilita el despliegue local del modelo en distintos perfiles de hardware.

Con 3.367 descargas y una licencia no especificada, el modelo esta pensado para usuarios que ya trabajan con el ecosistema GGUF y que necesitan una version lista para usar del modelo de Sethblocks sin tener que realizar la conversion por su cuenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer, segun el ecosistema transformers) |
| Parametros totales | 26.895.998.464 (aproximadamente 26,9 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); versiones con imatrix en el repo i1-GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (repo original en safetensors/transformers) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Neuron-27B. Por el numero de parametros (26,9 mil millones) y la libreria declarada (transformers), se trata presumiblemente de un transformer decoder-only, pero la model card no confirma ni el tipo de atencion, ni si emplea mezcla de expertos, ni la longitud de contexto nativa. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

La aportacion tecnica de esta publicacion concreta es la cuantizacion. mradermacher ha generado cuantizaciones estaticas con la herramienta de llama.cpp, e indica que las versiones ponderadas con imatrix estan disponibles en un repositorio separado (Neuron-27B-i1-GGUF). Las cuantizaciones IQ suelen ofrecer mejor relacion calidad/tamano que las K equivalentes, segun la propia model card.

## Capacidades

- Generacion de texto conversacional en ingles, con enfasis declarado en dialogo multi-turno.
- Roleplay: el modelo esta etiquetado explicitamente para este caso de uso.
- Uso como agente: incluye la etiqueta "agent", lo que sugiere soporte para flujos de trabajo con herramientas, aunque no se detalla el mecanismo de tool calling.
- Generacion de codigo: etiquetado como "code".
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking, vision o audio: no disponible.
- Soporte de function calling: no confirmado en la documentacion.

## Casos de uso

- Roleplay y compania conversacional: el modelo esta etiquetado especificamente para roleplay, por lo que puede emplearse en aplicaciones de personajes interactivos o narrativa conversacional, ejecutandose localmente con cuantizaciones Q4_K_M o Q5_K_M.
- Asistente de codigo en local: con la etiqueta "code", puede integrarse en editores o terminales mediante llama.cpp u Ollama para autocompletado y explicacion de fragmentos, siempre en ingles.
- Agente autonomo de tareas: la etiqueta "agent" sugiere su uso en pipelines de razonamiento multi-paso, aunque la ausencia de documentacion sobre tool calling obliga a validar este extremo antes de llevarlo a produccion.
- Prototipado de chatbots: gracias a las cuantizaciones Q4_K_S (15,7 GB) y Q4_K_M (16,8 GB), es posible montar un chatbot de demostracion en una sola GPU consumer de gama alta.
- Fine-tuning o evaluacion comparativa: el repo original en safetensors permite partir de los pesos completos para experimentos de ajuste fino, mientras que las versiones GGUF sirven para comparar el impacto de la cuantizacion en la calidad.
- Despliegue en entornos con VRAM limitada: la variante Q2_K (11,2 GB) permite ejecutar el modelo en GPUs de 12-16 GB o incluso en CPU con RAM suficiente, a costa de una perdida de calidad notable.
- Investigacion sobre cuantizacion: la disponibilidad de once variantes permite estudiar la degradacion de perplejidad y calidad entre niveles, apoyandose en las graficas de referencia incluidas en la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 11,2 GB (Q2_K) y 28,7 GB (Q8_0) solo para los pesos; hay que anadir el espacio para el contexto KV cache.
- GPU recomendadas: para Q8_0 y Q6_K, una A100 40 GB, H100 o RTX 4090 24 GB (Q6_K justo entra); para Q4_K_M y Q5_K_M, una RTX 4090, RTX 3090 o A6000 de 24 GB; para Q2_K y Q3_K_S, GPUs de 12-16 GB como RTX 4070 Ti o RTX 4080.
- Cabe en GPU consumer: si, en RTX 4090/3090 para cuantizaciones medias y en GPUs de 12-16 GB para las bajas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; el modelo original en safetensors puede servirse con vLLM o TGI si se dispone de VRAM suficiente.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Neuron-27B-GGUF (este) | 26,9 mil millones | no disponible | no disponible | GGUF | Hugging Face |
| Modelo base Sethblocks/Neuron-27B | 26,9 mil millones | no disponible | no disponible | safetensors | Hugging Face |
| Neuron-27B-i1-GGUF (imatrix) | 26,9 mil millones | no disponible | no disponible | GGUF | Hugging Face |

No se dispone de informacion sobre modelos comparables de otros autores en la documentacion proporcionada; los unicos terminos de comparacion son las variantes del propio modelo.

## Limitaciones y advertencias

- La licencia no esta especificada, lo que impide confirmar si el uso comercial esta permitido; es imprescindible contactar con el autor original antes de un despliegue en produccion.
- El modelo esta orientado exclusivamente al ingles; no se garantiza un rendimiento aceptable en castellano u otros idiomas.
- No hay datos publicados de benchmarks, por lo que no es posible evaluar su calidad frente a alternativas de tamano similar.
- La longitud de contexto no esta documentada; asumir ventanas largas sin verificar puede provocar degradacion o errores.
- Las cuantizaciones bajas (Q2_K, Q3_K_S) reducen la calidad de forma apreciable; la propia model card recomienda Q4_K_S y Q4_K_M como opciones rapidas y Q8_0 como mejor calidad.
- No se documenta el soporte real de tool calling ni de razonamiento multi-paso, pese a la etiqueta "agent".
- Riesgo de alucinacion inherente a los modelos de lenguaje; sin datos de alineacion no se puede estimar su magnitud.
- El repo pesa 187,8 GB, por lo que la descarga completa requiere planificar el almacenamiento; conviene bajar solo la cuantizacion necesaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Neuron-27B-GGUF
- Modelo base: https://huggingface.co/Sethblocks/Neuron-27B
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Neuron-27B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Neuron-27B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de perplejidad por cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
