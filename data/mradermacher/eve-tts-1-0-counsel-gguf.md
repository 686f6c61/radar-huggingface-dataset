# mradermacher/EVE-TTS-1.0-Counsel-GGUF

## Resumen

EVE-TTS-1.0-Counsel es un modelo de sintesis de voz (text-to-speech) especializado en coreano y orientado a entornos de atencion al cliente y centros de llamadas. Lo desarrolla el usuario ysmeta y esta construido sobre la familia Qwen3-TTS, segun indican las etiquetas de la model card. Esta ficha documenta la version cuantizada en formato GGUF publicada por mradermacher, que permite ejecutar el modelo en hardware mas modesto que los pesos originales en precision completa.

El modelo cuenta con aproximadamente 1.733 millones de parametros (1,73 mil millones) en sus pesos safetensors, lo que lo situa en la categoria de modelos TTS de tamano medio. Su proposito es generar voz sintetica en coreano con caracteristicas adecuadas para conversaciones de servicio al cliente, un dominio donde la naturalidad prosodica y la estabilidad en turnos largos resultan criticas.

La relevancia de esta publicacion radica en que ofrece cuantizaciones estaticas en un rango amplio (desde Q2_K hasta f16, pasando por Q4_K_M, Q6_K y Q8_0), lo que facilita el despliegue en GPUs de consumo y en entornos con restricciones de VRAM. La licencia combina Apache 2.0 con terminos adicionales de datos de AI Hub, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Qwen3-TTS, segun etiquetas) |
| Parametros totales | 1.733.157.888 (aprox. 1,73 mil millones) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, ademas de mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | coreano (ko) |
| Licencia | apache-2.0-with-aihub-data-terms (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (repo cuantizado); el modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base ysmeta/EVE-TTS-1.0-Counsel. Las etiquetas de la model card lo asocian a la familia qwen3-tts, lo que sugiere una arquitectura de sintesis de voz derivada del stack Qwen3, pero no se especifican capas, mecanismos de atencion ni detalles del decodificador acustico. Tampoco se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El dominio declarado (call-center, customer-service) y el idioma unico (coreano) indican un ajuste orientado a conversaciones de atencion al cliente. La licencia hace referencia a terminos de datos de AI Hub, lo que apunta a que el corpus de entrenamiento incluye conjuntos de datos coreanos distribuidos por esa plataforma. No se dispone de informacion sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal en la documentacion proporcionada.

## Capacidades

- Sintesis de voz (text-to-speech) en coreano.
- Generacion de audio orientada a dialogos de atencion al cliente y centros de llamadas.
- Soporte de un unico idioma: coreano.
- Incluye ficheros mmproj (multi-modal supplement) en Q8_0 y f16, lo que sugiere un componente multimodal asociado al pipeline TTS, aunque su funcion exacta no se detalla.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documenta capacidad de vision, audio de entrada ni modo de pensamiento (thinking mode).
- No se documentan capacidades multilingues adicionales.

## Casos de uso

- Atencion al cliente telefonica automatizada: el modelo genera respuestas habladas en coreano para sistemas IVR y agentes virtuales, aprovechando su ajuste especifico al dominio de call-center para producir locuciones adecuadas al registro de servicio.
- Locuciones para centralita y mensajes de espera: sintesis de avisos, menus y mensajes pregrabados en coreano con voces estables para entornos de telefonia.
- Generacion de respuestas en asistentes conversacionales: integracion en pipelines de dialogo donde se necesita convertir texto de respuesta en audio en coreano con baja latencia usando cuantizaciones Q4_K_M o Q5_K_M.
- Prototipado de interfaces de voz: gracias a las cuantizaciones ligeras (Q2_K de 0,7 GB, Q4_K_S de 1,1 GB), permite experimentar en portatiles con GPU de consumo antes de escalar a produccion.
- Pruebas A/B de voces sinteticas: el rango de cuantizaciones permite comparar calidad y velocidad para elegir el equilibrio adecuado en un despliegue de telefonia.
- Generacion de audio para entrenamiento de modelos ASR en coreano: el modelo puede producir corpus sinteticos de voz para aumentar datasets de reconocimiento de habla en el dominio de servicio al cliente.
- Despliegue en entornos con VRAM limitada: las versiones Q3_K_S (0,9 GB) y Q4_K_M (1,1 GB) caben en GPUs de gama baja, lo que facilita pruebas en infraestructura modesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~0,7 GB; Q3_K_S ~0,9 GB; Q4_K_S/Q4_K_M ~1,1 GB; Q5_K_M ~1,3 GB; Q6_K ~1,5 GB; Q8_0 ~1,9 GB; f16 ~3,6 GB. A estas cifras hay que sumar el fichero mmproj (0,7 GB en Q8_0 o 0,9 GB en f16) y el overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para las cuantizaciones bajas; para f16 y Q8_0 se recomienda 8 GB o mas.
- Cabe en GPUs de consumo: si, en modelos como RTX 3060, RTX 4060, RTX 4070 o superiores, e incluso en GPUs integradas con suficiente memoria compartida para las cuantizaciones mas pequenas.
- Opciones de despliegue: llama.cpp y derivados compatibles con GGUF; el modelo base usa transformers. No se documenta soporte explicito de vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. A modo orientativo, se puede comparar con otras familias TTS, pero sin cifras verificadas:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| EVE-TTS-1.0-Counsel (esta ficha) | ~1,73 mil millones | no disponible | coreano | apache-2.0-with-aihub-data-terms | GGUF, safetensors |
| Modelos Qwen3-TTS base | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas TTS open source | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparativas verificadas con alternativas concretas en la informacion disponible.

## Limitaciones y advertencias

- El modelo solo soporta coreano; no es adecuado para otros idiomas sin un modelo distinto.
- No se documentan sesgos conocidos, pero al entrenarse con datos de AI Hub podria heredar sesgos de ese corpus.
- Riesgo de alucinacion acustica y artefactos en la sintesis, especialmente en cuantizaciones bajas (Q2_K, Q3_K_S), donde la calidad puede degradarse.
- La licencia apache-2.0-with-aihub-data-terms impone condiciones adicionales sobre los datos de AI Hub; es necesario revisar los terminos antes de un uso comercial.
- Las cuantizaciones estaticas no incluyen versiones ponderadas/imatrix, segun indica el autor, lo que puede afectar a la calidad relativa frente a cuantizaciones ponderadas.
- El fichero mmproj debe descargarse por separado si el pipeline lo requiere; no incluirlo puede impedir la inferencia multimodal.
- No hay informacion sobre limites de longitud de texto de entrada ni sobre estabilidad en turnos muy largos.
- La fecha de creacion del repo (2026-12-03) y la ausencia de likes y documentacion detallada sugieren un modelo reciente y poco validado por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/EVE-TTS-1.0-Counsel-GGUF
- Modelo base: https://huggingface.co/ysmeta/EVE-TTS-1.0-Counsel
- Pagina de resumen del autor: https://hf.tst.eu/model#EVE-TTS-1.0-Counsel-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de comparacion de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
