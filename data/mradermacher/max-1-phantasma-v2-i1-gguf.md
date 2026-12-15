# mradermacher/Max-1-phantasma-v2-i1-GGUF

## Resumen

Max-1-phantasma-v2-i1-GGUF es la version cuantizada en formato GGUF del modelo Max-1-phantasma-v2, desarrollado por MaximusAILabs y convertida por mradermacher mediante cuantizacion con matriz de importancia (imatrix). El modelo base es un transformer de aproximadamente 1.730 millones de parametros (1.728.801.600 segun los metadatos del Hub) orientado a generacion de texto conversacional y escritura con estilo "human-like", segun las etiquetas de la model card.

La relevancia de esta ficha radica en que ofrece el modelo en un rango muy amplio de cuantizaciones GGUF (desde IQ1_S de 0,6 GB hasta Q6_K de 1,5 GB), lo que permite ejecutarlo en hardware de consumo modesto mediante llama.cpp y derivados. La model card menciona la etiqueta "lfm3" y la licencia lfm1.0, lo que sugiere que el modelo base deriva de la familia LFM (Liquid Foundation Models) de Liquid AI, aunque no se proporciona confirmacion explicita de la arquitectura subyacente.

No se dispone de informacion detallada sobre longitud de contexto, datos de entrenamiento ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia LFM, segun etiqueta "lfm3"; detalles no disponibles) |
| Parametros totales | 1.728.801.600 (~1,73 mil millones) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (cuantizacion con imatrix) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | lfm1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (cuantizado); el modelo base esta en formato transformers/safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base MaximusAILabs/Max-1-phantasma-v2. La etiqueta "lfm3" en la model card sugiere que deriva de la familia Liquid Foundation Models, que emplea una arquitectura hibrida con capas de atencion y capas recurrentes/convolutionales, pero esto no se confirma en los datos proporcionados. El recuento de parametros (1.728.801.600) corresponde a un modelo de escala ~1,7B, coherente con la gama pequena de LFM.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card solo indica que el modelo esta orientado a "writing" y "human-like" y que es conversacional. La cuantizacion se realizo con matriz de importancia (imatrix) generada por mradermacher, lo que mejora la calidad de las cuantizaciones de baja precision respecto a las estaticas.

## Capacidades

- Generacion de texto conversacional en ingles.
- Escritura con estilo "human-like" (segun etiquetas de la model card).
- Conversacion multi-turno (etiqueta "conversational").
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, matematicas, codigo, vision, audio ni modo de pensamiento (etiquetas think).
- Capacidades multilingues: solo ingles segun la model card.

## Casos de uso

- Generacion de texto creativo en ingles: el modelo puede producir prosa y dialogos con un estilo mas natural y menos robotico, gracias a su orientacion "human-like", adecuado para borradores de ficcion o copy.
- Asistentes conversacionales ligeros en local: al caber en cuantizaciones de 0,6-1,5 GB, puede desplegarse en portatiles o equipos sin GPU dedicada para chatbots de proposito general en ingles.
- Prototipado rapido de aplicaciones de escritura: util para generar textos de prueba en pipelines de desarrollo antes de escalar a modelos mayores.
- Educacion y experimentacion: su tamano reducido permite estudiar el comportamiento de modelos cuantizados con imatrix en entornos academicos con recursos limitados.
- Generacion de contenido en entornos con restricciones de privacidad: al ejecutarse localmente via llama.cpp, los datos no salen del dispositivo, adecuado para textos sensibles en ingles.
- Evaluacion de cuantizaciones: el repositorio ofrece 24 variantes GGUF, lo que permite comparar calidad y velocidad entre cuantizaciones para elegir el equilibrio optimo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,6 GB (IQ1_S) y 1,5 GB (Q6_K) solo para los pesos; anadir margen para el contexto KV (depende de la longitud de contexto, no disponible).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para cuantizaciones bajas; RTX 3060, RTX 4090, A100 o H100 son mas que suficientes y quedarian limitadas por el propio tamano del modelo.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna (incluso integradas con 4 GB o mas) y en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; el modelo base puede usarse con transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Max-1-phantasma-v2 (este) | ~1,73B | No disponible | lfm1.0 | GGUF (24 cuantizaciones) + base en HF |
| Modelos LFM2/LFM3 de Liquid AI (referencia de familia) | ~1,2B-1,3B | No disponible en esta ficha | Licencia LFM | HF |
| Qwen2.5-1.5B | ~1,5B | 32K | Apache 2.0 | HF, GGUF, amplio ecosistema |
| Llama-3.2-1B | ~1,2B | 128K | Llama 3.2 Community | HF, GGUF, amplio ecosistema |

La comparativa es orientativa: no se dispone de datos de rendimiento del modelo para comparar calidad. Frente a Qwen2.5-1.5B y Llama-3.2-1B, Max-1-phantasma-v2 ofrece una licencia mas restrictiva (lfm1.0) y soporte unicamente en ingles, pero su punto fuerte declarado es el estilo de escritura "human-like".

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al entrenarse presumiblemente en ingles, puede reflejar sesgos culturales angloparlantes.
- Riesgo de alucinacion: no cuantificado; como modelo de ~1,7B, es esperable una tasa de alucinacion mayor que en modelos de mayor escala.
- Limitaciones de contexto o idioma: solo ingles segun la model card; la longitud de contexto no esta documentada.
- Restricciones de licencia: licencia lfm1.0 (etiquetada como "other"); es necesario revisar los terminos de la licencia LFM antes de cualquier uso comercial.
- Caveats para produccion: las cuantizaciones por debajo de Q4 pueden degradar notablemente la calidad (la propia model card advierte "very low quality" en Q2_K_S y "for the desperate" en IQ1); se recomienda Q4_K_M o superior para uso real.
- El repositorio ocupa 21,3 GB en total por incluir todas las variantes; descargar solo el archivo GGUF deseado.
- No hay informacion sobre el pipeline ni sobre el formato de prompt recomendado.

## Enlaces

- Repositorio GGUF (imatrix): https://huggingface.co/mradermacher/Max-1-phantasma-v2-i1-GGUF
- Repositorio GGUF estatico: https://huggingface.co/mradermacher/Max-1-phantasma-v2-GGUF
- Modelo base: https://huggingface.co/MaximusAILabs/Max-1-phantasma-v2
- Pagina de overview de cuantizaciones: https://hf.tst.eu/model#Max-1-phantasma-v2-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
