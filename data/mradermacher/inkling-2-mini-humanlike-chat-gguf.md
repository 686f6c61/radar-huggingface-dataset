# mradermacher/Inkling-2-Mini-Humanlike-Chat-GGUF

## Resumen

Inkling-2-Mini-Humanlike-Chat-GGUF es la version cuantizada en formato GGUF del modelo LessThanThreeAI/Inkling-2-Mini-Humanlike-Chat, publicada por el cuantizador mradermacher. El modelo original esta orientado a conversacion humanizada, roleplay de personajes y llamadas a herramientas (tool calling y function calling), con soporte documentado para ingles y ruso y licencia Apache 2.0.

La arquitectura es de tipo Mixture-of-Experts (MoE) segun las etiquetas del repositorio, e incorpora tecnicas de bucle iterativo (tag inkling2-loop) y adaptadores LoRA/PEFT sobre el modelo base. El repositorio incluye cuantizaciones estaticas desde Q2_K (11,0 GB) hasta Q8_0 (27,9 GB), ademas de ficheros multimodales mmproj en Q8_0 y f16, y se distribuye con tags de compatibilidad para vLLM, transformers y nvfp4/mxfp8.

Su relevancia actual radica en que permite desplegar en hardware de consumo un modelo conversacional con capacidades de agente y llamada a funciones, en el momento de su publicacion (diciembre de 2026), con una bateria amplia de niveles de cuantizacion para ajustar calidad frente a recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts), segun etiquetas del repo |
| Parametros totales | no disponible |
| Parametros activos | no disponible (es MoE, pero no se publica el numero de activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); versiones imatrix/i1 disponibles en repositorio separado |
| Idiomas soportados | ingles (en), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |

## Arquitectura y entrenamiento

Las etiquetas del repositorio indican que el modelo emplea una arquitectura MoE (mixture-of-experts) con un mecanismo de bucle iterativo (inkling2-loop) y adaptadores LoRA/PEFT sobre el modelo base LessThanThreeAI/Inkling-2-Mini-Humanlike-Chat. No se dispone de informacion detallada sobre el numero de parametros, la composicion del dataset de entrenamiento, el volumen de tokens ni si se aplicaron tecnicas de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

El repositorio cuantizado incluye ficheros multimodales (mmproj en Q8_0 y f16), lo que sugiere capacidad de vision en el modelo original, aunque no se detallan las modalidades soportadas ni el componente de proyeccion exacto. La model card tambien menciona cuantizaciones nvfp4 y mxfp8 como parte del ecosistema del modelo base.

## Capacidades

- Generacion de texto conversacional con estilo humanizado y orientado a personajes (roleplay y character).
- Tool calling y function calling, con integracion en flujos de agentes.
- Razonamiento multi-paso y capacidades de agente (segun tags y documentacion del autor).
- Idiomas: ingles y ruso.
- Capacidad multimodal (vision) indicada por la presencia de ficheros mmproj en el repositorio GGUF, aunque no se detallan las modalidades completas.
- Soporte de llamadas a funciones compatible con endpoints estandar.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con tool calling para consultar sistemas internos (pedidos, incidencias, tickets) y responder con un tono humanizado.
- Roleplay y personajes interactivos: adecuado para plataformas de ficcion interactiva y chatbots con personalidad, gracias a su entrenamiento especifico en roleplay y estilo humanizado.
- Asistentes con integracion en servicios: function calling para conectar el modelo a APIs externas (calendarios, correo, bases de datos) en pipelines de agentes.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (17,6 GB) y Q5_K_M (20,0 GB) permiten ejecutar el modelo en GPUs de consumo con memoria suficiente.
- Prototipado rapido en entornos de investigacion: la disponibilidad de multiples niveles de cuantizacion, desde Q2_K (11,0 GB) hasta Q8_0 (27,9 GB), facilita experimentar segun los recursos disponibles.
- Automatizacion de tareas conversacionales en ruso e ingles: soporte documentado para ambos idiomas, util en entornos bilingues o mercados de habla rusa.
- Despliegue servido con vLLM: el repo incluye tag vllm y variedades nvfp4/mxfp8, orientadas a inferencia de alto rendimiento en servidores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: aproximadamente 11,0 GB (Q2_K), 14,9 GB (IQ4_XS), 16,2 GB (Q4_K_S), 17,6 GB (Q4_K_M), 20,0 GB (Q5_K_M), 23,6 GB (Q6_K) y 27,9 GB (Q8_0), a los que hay que sumar la sobrecarga de contexto y de memoria activa.
- GPUs recomendadas: no se dispone de recomendaciones especificas del autor; las cuantizaciones Q4 y Q5 caben en GPUs de 24 GB como RTX 3090 o RTX 4090, mientras que Q8_0 requiere 32 GB o mas (A100 40 GB, H100, RTX 5090 si dispone de esa memoria).
- GPU de consumo: si cabe en GPUs consumer de 24 GB con cuantizaciones Q4 y Q5; Q2 y Q3 permiten ir a GPUs de 16 GB.
- Opciones de despliegue: llama.cpp y cualquier frontend compatible con GGUF (p. ej. Ollama, LM Studio, koboldcpp); el modelo base ofrece compatibilidad con vLLM y transformers.
- Latencia y throughput: no disponibles; dependen de la cuantizacion, el hardware y el modo de ejecucion (CPU vs GPU).

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. La comparativa detallada con alternativas de la misma categoria (tamano similar o misma tarea) queda como no disponible.

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Inkling-2-Mini-Humanlike-Chat-GGUF | no disponible (MoE) | no disponible | Apache 2.0 | Disponible en HF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al tratarse de un modelo entrenado para roleplay y estilo humanizado, puede reflejar sesgos presentes en sus datos de conversacion.
- Riesgo de alucinacion: no se han publicado evaluaciones que cuantifiquen la tasa de alucinacion; en tareas factuales se recomienda verificar las respuestas contra fuentes.
- Limitaciones de contexto e idioma: solo se documentan ingles y ruso; el rendimiento en otros idiomas (incluido el castellano) no esta garantizado. La longitud de contexto no esta publicada.
- Licencia: Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, pero conviene revisar las condiciones del modelo base por si existieran requisitos adicionales no reflejados aqui.
- Caveats para produccion: se recomienda validar la calidad de las cuantizaciones bajas (Q2_K, Q3_K) frente a Q4/Q5 en las tareas objetivo antes de desplegar; las etiquetas nvfp4/mxfp8 no implican que el GGUF las utilice, ya que el formato GGUF tiene sus propios esquemas de cuantizacion.
- Los datos de arquitectura y parametros son inferidos solo de las etiquetas del repo; la model card no confirma el numero de expertos, activos ni el contexto efEctivo.

## Enlaces

- [Repositorio GGUF en Hugging Face](https://huggingface.co/mradermacher/Inkling-2-Mini-Humanlike-Chat-GGUF)
- [Modelo base: LessThanThreeAI/Inkling-2-Mini-Humanlike-Chat](https://huggingface.co/LessThanThreeAI/Inkling-2-Mini-Humanlike-Chat)
- [Variante imatrix/i1](https://huggingface.co/mradermacher/Inkling-2-Mini-Humanlike-Chat-i1-GGUF)
- [Pagina de resumen del modelo GGUF](https://hf.tst.eu/model#Inkling-2-Mini-Humanlike-Chat-GGUF)
- [Peticiones de cuantizacion de mradermacher](https://huggingface.co/mradermacher/model_requests)
- [Grafico de calidad de cuantizaciones de ikawrakow](https://www.nethype.de/huggingface_embed/quantpplgraph.png)
- [Notas de Artefact2 sobre cuantizacion](https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9)
