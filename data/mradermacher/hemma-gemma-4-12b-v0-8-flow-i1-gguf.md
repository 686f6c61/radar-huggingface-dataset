# mradermacher/hemma-gemma-4-12b-v0.8-flow-i1-GGUF

## Resumen

`mradermacher/hemma-gemma-4-12b-v0.8-flow-i1-GGUF` es la version cuantizada en formato GGUF (con metodo imatrix) del modelo `naiss-se/hemma-gemma-4-12b-v0.8-flow`, un modelo de lenguaje de aproximadamente 11.900 millones de parametros afinado por el proyecto NAISS sueco a partir de la familia Gemma 4 de Google. El modelo esta orientado al idioma sueco y al concepto de "klarsprak" (lenguaje claro, es decir, redaccion administrativa comprensible), y se ha entrenado con tecnicas de refuerzo como GRPO y RLVR con una recompensa especifica denominada "flow-reward".

El repositorio que nos ocupa no contiene los pesos originales en safetensors, sino una coleccion de ficheros GGUF producidos por mradermacher con cuantizacion de tipo imatrix (etiqueta `i1`), lo que permite ejecutar el modelo en hardware de consumo mediante llama.cpp, Ollama o cualquier runtime compatible con GGUF. El repositorio ocupa 140,4 GB en total porque agrupa todas las variantes de cuantizacion, desde IQ1_S (3,1 GB) hasta Q6_K (9,9 GB), pasando por las opciones recomendadas Q4_K_M (7,5 GB) y Q4_K_S (7,1 GB).

La relevancia de esta ficha radica en que combina tres elementos poco frecuentes: un modelo afinado especificamente para sueco con tecnicas de RL, una base Gemma 4 multimodal (la model card indica que es un modelo de vision, con ficheros `mmproj` en el repositorio estatico) y un empaquetado GGUF listo para produccion local. La licencia es la Gemma License, con las restricciones habituales de uso comercial que esta implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4); detalles concretos no disponibles |
| Parametros totales | 11.907.350.576 (~11,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | sueco (sv), ingles (en) |
| Licencia | Gemma License |
| Formato de pesos | GGUF (cuantizado); el modelo base esta en transformers/safetensors |
| Modelo base | naiss-se/hemma-gemma-4-12b-v0.8-flow |
| Metodo de cuantizacion | imatrix (etiqueta i1), quantize_version 2, output_tensor_quantised 1 |
| Repositorio estatico | mradermacher/hemma-gemma-4-12b-v0.8-flow-GGUF (quants estaticos y mmproj de vision) |

## Arquitectura y entrenamiento

El modelo base es un Gemma 4 de aproximadamente 12.000 millones de parametros. La model card no detalla la arquitectura interna (numero de capas, dimension de atencion, tipo de atencion) ni la longitud de contexto nativa. Los tags indican que se ha afinado con GRPO (Group Relative Policy Optimization) y RLVR (Reinforcement Learning with Verifiable Rewards), con una recompensa denominada "flow-reward". Esta combinacion sugiere un proceso de post-entrenamiento con recompensas verificables orientadas a la calidad y fluidez del texto en sueco, aunque no se especifican los datasets, el numero de tokens de entrenamiento ni la composicion del corpus.

La model card del repositorio cuantizado indica explicitamente que el modelo es de vision ("This is a vision model"), y que los ficheros `mmproj` (proyeccion multimodal necesaria para procesar imagenes con llama.cpp) se encuentran en el repositorio estatico `mradermacher/hemma-gemma-4-12b-v0.8-flow-GGUF`. No se ha publicado informacion sobre el proceso de cuantizacion mas alla del uso de imatrix y de la version de la herramienta (quantize_version 2). El autor etiqueta el modelo como conversacional y compatible con endpoints.

## Capacidades

- Generacion de texto en sueco e ingles, con especial enfasis en lenguaje claro ("klarsprak") para textos administrativos y divulgativos.
- Capacidad multimodal de vision (el modelo base es de vision; requiere ficheros `mmproj` para usarla en llama.cpp).
- Conversacion multi-turno (tag `conversational`).
- Razonamiento y refinamiento de respuestas mediante post-entrenamiento con GRPO/RLVR.
- Compatible con endpoints de inferencia (tag `endpoints_compatible`).
- No se documenta soporte explicito de tool calling, function calling ni modo "thinking" en la informacion disponible.
- Capacidades multilingues limitadas a sueco e ingles segun los metadatos.

## Casos de uso

- Redaccion administrativa en lenguaje claro: el modelo esta afinado especificamente para "klarsprak" en sueco, por lo que es adecuado para reescribir comunicaciones oficiales, cartas a ciudadanos o textos legales en un registro comprensible sin perder precision. Se usaria con prompts de reescritura o como asistente de redaccion en un editor interno.
- Atencion al ciudadano en servicios publicos suecos: integrado en un chatbot que responde consultas sobre tramites, el modelo puede mantener conversaciones multi-turno en sueco con un tono claro y comprensible, aprovechando su entrenamiento con RL orientado a calidad de respuesta.
- Traduccion y adaptacion sueco-ingles: con soporte declarado para ambos idiomas, puede usarse en pipelines de traduccion interna o para generar versiones en ingles de documentacion sueca.
- Asistencia en documentacion tecnica localizada: para empresas suecas que necesitan manuales o guias en lenguaje claro, el modelo puede generar borradores a partir de especificaciones, reduciendo el trabajo de edicion.
- Procesamiento de documentos con imagenes: gracias a la capacidad de vision (con mmproj), puede extraer informacion de formularios escaneados o capturas y resumirla en texto claro en sueco.
- Despliegue local en entornos con requisitos de privacidad: al estar disponible en GGUF y caber en GPUs de consumo en cuantizaciones Q4, es apto para organizaciones que no pueden enviar datos a APIs externas, como administraciones locales o despachos legales.
- Evaluacion de calidad de texto: el modelo puede usarse como juez o revisor de claridad en pipelines de control de calidad editorial, dado su entrenamiento con recompensas orientadas a fluidez y claridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): aproximadamente 3,1 GB en IQ1_S, 4,5 GB en IQ2_M, 5,6 GB en IQ3_S, 7,1 GB en Q4_K_S, 7,5 GB en Q4_K_M, 8,6 GB en Q5_K_M y 9,9 GB en Q6_K. Hay que sumar el overhead de la ventana de contexto y, si se usa vision, los ficheros `mmproj`.
- GPU recomendadas: para Q4_K_M o Q5_K_M, una RTX 4090 (24 GB) o RTX 3090 (24 GB) ofrecen margen amplio; una RTX 4070 Ti (12 GB) o RTX 4080 (16 GB) son suficientes para Q4 con contexto moderado. En entornos de servidor, A100 40/80 GB, H100 o L40S permiten ejecutar Q6_K con contextos largos y mayor concurrencia.
- Cabe en GPU de consumo: si, en cuantizaciones IQ2 a Q5 dependiendo de la VRAM disponible; Q4_K_M (7,5 GB) es la opcion recomendada para GPUs de 12 GB o superiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; para vision, llama.cpp con `mmproj`. vLLM y TGI no consumen GGUF de forma nativa, por lo que requeririan el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato disponible | Notas |
|---|---|---|---|---|---|---|
| hemma-gemma-4-12b-v0.8-flow (este) | ~11,9 B | no disponible | sv, en | Gemma | GGUF (i1 y estatico), safetensors en el base | Afinado para sueco y klarsprak con GRPO/RLVR |
| Gemma 4 12B (base de Google) | ~12 B | no disponible | multilingue | Gemma | safetensors, GGUF de terceros | Modelo generalista; sin afinado especifico para sueco |
| Modelos suecos tipo GPT-SW3 | ~6,7 B a 40 B segun version | no disponible | sv, en | depende de la version | safetensors, GGUF de terceros | Entrenados desde cero en sueco; no derivados de Gemma |
| Llama 3.x 8B/12B | 8 B / 12 B | 128 K (8B) | multilingue | Llama | safetensors, GGUF | Mas generalistas; soporte de sueco inferior al de un modelo afinado |

La comparativa se basa en caracteristicas publicas conocidas de las familias citadas; no se dispone de datos de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribucion; es necesario revisar los terminos completos antes de desplegar en produccion.
- El modelo esta orientado a sueco e ingles; su rendimiento en castellano u otros idiomas no esta documentado y probablemente sea inferior.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad frente a alternativas.
- Las cuantizaciones muy bajas (IQ1_S, IQ1_M, IQ2_XXS) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "mostly desperate".
- El modelo es de vision, pero los ficheros `mmproj` no estan en este repositorio sino en el estatico; un despliegue multimodal requiere descargarlos por separado.
- No se documenta soporte de tool calling ni modo de razonamiento explicito, lo que limita su uso en pipelines de agentes.
- Al ser un modelo derivado de Gemma 4, hereda los sesgos y riesgos de alucinacion de la familia base; no se ha publicado informacion sobre mitigaciones especificas.
- El repositorio ocupa 140,4 GB por incluir todas las variantes; conviene descargar solo el fichero GGUF necesario.

## Enlaces

- Repositorio GGUF imatrix: https://huggingface.co/mradermacher/hemma-gemma-4-12b-v0.8-flow-i1-GGUF
- Repositorio GGUF estatico (incluye mmproj de vision): https://huggingface.co/mradermacher/hemma-gemma-4-12b-v0.8-flow-GGUF
- Modelo base: https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.8-flow
- Pagina de resumen del autor: https://hf.tst.eu/model#hemma-gemma-4-12b-v0.8-flow-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
