# mradermacher/Qwen4-35B-A3B-Uncensored-RP-DPO-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-RP-DPO-GGUF es una cuantizacion estatica en formato GGUF del modelo Shifusen/Qwen4-35B-A3B-Uncensored-RP-DPO, un derivado de la familia Qwen4 con arquitectura MoE (Mixture of Experts) afinado para roleplay y liberado de restricciones de alineacion (abliterated/uncensored). El trabajo de cuantizacion lo firma mradermacher, un conocido publicador de versiones GGUF de la comunidad, y ofrece una bateria de cuantizaciones que van desde Q2_K hasta Q8_0, ademas de los ficheros mmproj necesarios para el procesamiento multimodal.

El modelo base combina una arquitectura de mezcla de expertos con capacidades de vision-lenguaje, segun los tags de la model card, y ha sido sometido a un proceso de DPO (Direct Preference Optimization) sobre un LoRA fusionado para orientar sus respuestas hacia el roleplay. El nombre comercial indica 35B de parametros totales con 3B activos por token, aunque el recuento real de safetensors del repositorio arroja 56.376.690.560 parametros, una discrepancia que conviene tener en cuenta al planificar el despliegue.

La relevancia de esta ficha es doble: por un lado documenta una opcion practica para ejecutar localmente un modelo MoE de gran tamano gracias a las cuantizaciones GGUF; por otro, advierte de que se trata de un modelo sin filtros de seguridad, con implicaciones legales y eticas que se detallan en la seccion de limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con capacidad vision-lenguaje, segun tags de la model card |
| Parametros totales | 56.376.690.560 (dato real de safetensors); el nombre indica 35B |
| Parametros activos | 3B por token, segun el nombre del modelo (no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en transformers |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de los tags, que indican una arquitectura MoE con capacidades de vision-lenguaje. El nombre del modelo sugiere 35B de parametros totales con 3B activos, patron habitual en los modelos MoE de la familia Qwen, pero el recuento real de safetensors (56.376.690.560) no coincide con esa cifra, por lo que la configuracion exacta de expertos y el numero de parametros activos no pueden confirmarse con la informacion disponible.

El proceso de entrenamiento documentado en la model card se limita a senalar que se trata de un modelo base Qwen4 afinado mediante LoRA y fusionado (merged), seguido de un entrenamiento DPO para el ajuste de preferencias orientado a roleplay. Los tags indican tambien un proceso de abliteration (eliminacion de direcciones de rechazo en el espacio de activaciones) y la etiqueta uncensored. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases adicionales de RLHF. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional y narrativo, con enfasis en roleplay multi-turno.
- Procesamiento de imagenes gracias a los ficheros mmproj incluidos (vision-lenguaje), segun los tags del repositorio.
- Respuestas sin filtros de contenido (abliterated/uncensored), orientadas a escenarios creativos y de ficcion.
- Capacidad de razonamiento y generacion de codigo heredada del modelo base Qwen4, aunque no documentada explicitamente en la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas al ingles segun el campo `language` de la model card.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Roleplay y narrativa interactiva: el ajuste DPO sobre el modelo base lo hace adecuado para personajes conversacionales con memoria de contexto largo, siempre que se respete la ventana del modelo base (no documentada aqui).
- Generacion de ficcion y escritura creativa sin restricciones tematicas: util para autores que necesitan explorar tonos oscuros o conflictivos sin que el modelo rechace la peticion.
- Prototipado de videojuegos con dialogos dinamicos: el modelo puede generar respuestas de NPCs coherentes y variadas, y las cuantizaciones Q4_K_S o Q6_K permiten ejecutarlo en hardware de consumo para pruebas locales.
- Analisis de imagenes en flujos creativos: gracias a los ficheros mmproj, puede describir o comentar imagenes en el contexto de una narracion o de un personaje.
- Investigacion sobre alineacion y seguridad: sirve como contrapunto de modelos alineados para estudiar comportamientos sin filtros y evaluar tecnicas de mitigacion.
- Despliegue local con llama.cpp u Ollama: las cuantizaciones desde Q2_K (25,7 GB) hasta Q8_0 (60,4 GB) permiten elegir el equilibrio entre calidad y VRAM disponible.
- Fine-tuning posterior sobre dominio propio: al estar bajo licencia apache-2.0 y en formato GGUF, puede servir de base para experimentos, aunque para reentrenar conviene partir del modelo original en transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos unicamente, sin overhead de contexto): Q2_K ~25,7 GB; Q3_K_S ~27,9 GB; Q3_K_M ~29,6 GB; Q4_K_S ~35,3 GB; Q6_K ~51,8 GB; Q8_0 ~60,4 GB. Anadir el fichero mmproj (~0,7-1,0 GB) si se usa vision.
- El overhead de contexto KV cache depende de la longitud de contexto configurada, que no esta documentada; en modelos MoE de este tamano suele ser significativo y debe presupuestarse aparte.
- GPU recomendadas: para Q4_K_S o superiores, A100 80 GB o H100 80 GB permiten margen amplio de contexto; en consumer, una RTX 4090 (24 GB) no cubre ninguna cuantizacion completa, por lo que seria necesario offloading parcial a CPU/RAM o usar Q2_K con contexto reducido.
- Cabe en consumer GPU: no de forma completa con las cuantizaciones publicadas; Q2_K (25,7 GB) queda al limite de una RTX 4090 y requeriria offloading.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; los ficheros mmproj habilitan inferencia multimodal en llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-RP-DPO-GGUF (este) | 56,4B reales (35B nominales, 3B activos) | no disponible | apache-2.0 | GGUF | MoE con vision, abliterated, DPO para roleplay |
| Shifusen/Qwen4-35B-A3B-Uncensored-RP-DPO (base) | 56,4B reales | no disponible | apache-2.0 | transformers | Modelo original sin cuantizar del que deriva este |
| Qwen4-35B-A3B (original) | 35B nominales | no disponible | apache-2.0 | transformers | Version alineada de referencia de la familia Qwen4 |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Modelo uncensored/abliterated: no incorpora filtros de seguridad, por lo que puede generar contenido violento, sexual, ilegal o danino. No es apto para aplicaciones de cara al publico sin una capa de moderacion adicional.
- Riesgo elevado de alucinacion en temas factuales, agravado por el ajuste hacia roleplay y la ausencia de benchmarks publicados.
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Discrepancia entre el nombre (35B) y los parametros reales (56,4B): verificar la configuracion antes de dimensionar infraestructura.
- Longitud de contexto no documentada: no planificar aplicaciones de contexto largo sin validacion empirica.
- Licencia apache-2.0 permite uso comercial, pero el contenido generado sigue sujeto a la legislacion aplicable; el autor no ofrece garantias.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, sin validacion de la comunidad.
- Las cuantizaciones Q2_K y Q3_K degradan notablemente la calidad; para produccion se recomienda Q4_K_S o superior.
- No se dispone de informacion sobre sesgos especificos del modelo base ni sobre el dataset de DPO.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-RP-DPO-GGUF
- Modelo base: https://huggingface.co/Shifusen/Qwen4-35B-A3B-Uncensored-RP-DPO
- Modelo Qwen4 original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Qwen4-35B-A3B-Uncensored-RP-DPO-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
