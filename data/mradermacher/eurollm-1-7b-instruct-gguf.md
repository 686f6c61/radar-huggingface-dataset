# mradermacher/EuroLLM-1.7B-Instruct-GGUF

## Resumen

EuroLLM-1.7B-Instruct es un modelo de lenguaje de 1.656 millones de parametros desarrollado por el proyecto EuroLLM (utter-project), una iniciativa europea orientada a construir modelos de lenguaje abiertos con cobertura de las 24 lenguas oficiales de la Union Europea, ademas de otras lenguas relevantes como ruso, chino, japones, coreano, arabe e hindi. Esta ficha corresponde a la version cuantizada en formato GGUF publicada por mradermacher, que facilita la ejecucion local del modelo en hardware de consumo mediante llama.cpp y herramientas compatibles.

El modelo resuelve el problema de disponer de un LLM compacto, con licencia Apache 2.0 y buen soporte multilingue europeo, que pueda desplegarse en entornos con recursos limitados. Al estar cuantizado en multiples niveles (desde Q2_K de 0,8 GB hasta f16 de 3,4 GB), permite ajustar el compromiso entre calidad y huella de memoria segun el hardware disponible.

Es relevante ahora porque los modelos de menos de 2.000 millones de parametros con soporte multilingue amplio y licencia permisiva son escasos, y las versiones GGUF de este tipo de modelos democratizan su uso en portatiles, equipos de sobremesa sin GPU dedicada o GPUs de gama media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decoder-only), detalles no disponibles en la informacion proporcionada |
| Parametros totales | 1.656.850.432 (aproximadamente 1,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | 35 idiomas: en, de, es, fr, it, pt, pl, nl, tr, sv, cs, el, hu, ro, fi, uk, sl, sk, da, lt, lv, et, bg, no, ca, hr, ga, mt, gl, zh, ru, ko, ja, ar, hi |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en formato transformers |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base EuroLLM-1.7B-Instruct mas alla de que se trata de un modelo transformer de tipo decoder-only con 1.656 millones de parametros. El modelo base fue entrenado por el equipo EuroLLM (utter-project) y esta etiquetado como `generated_from_trainer`, lo que indica un ajuste fino supervisado sobre un modelo preentrenado. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO.

La version objeto de esta ficha es una cuantizacion estatica realizada por mradermacher mediante conversion a formato GGUF. El autor indica que las cuantizaciones ponderadas o con imatrix no estaban disponibles en el momento de la publicacion, y que las cuantizaciones IQ suelen ofrecer mejor calidad que las cuantizaciones no-IQ de tamano similar. El modelo esta etiquetado como conversacional y es compatible con endpoints.

## Capacidades

- Generacion de texto en 35 idiomas, con especial enfasis en las lenguas oficiales de la Union Europea.
- Modelo ajustado para instrucciones (variante Instruct), orientado a conversacion multi-turno.
- Capacidad de razonamiento y respuesta a instrucciones en formato conversacional.
- Soporte multilingue amplio: 24 lenguas oficiales de la UE mas ruso, chino, japones, coreano, arabe e hindi.
- Compatible con el ecosistema transformers y con herramientas de inferencia GGUF (llama.cpp y derivados).
- No se dispone en la informacion proporcionada de datos sobre soporte de tool calling, function calling, capacidades de agente, vision, audio o modo de razonamiento extendido.

## Casos de uso

- Atencion al cliente multilingue en la UE: el modelo puede gestionar conversaciones en cualquiera de las 24 lenguas oficiales europeas, lo que permite desplegar un unico modelo para soporte en varios paises sin necesidad de modelos separados por idioma.
- Clasificacion y enrutamiento de tickets en centros de soporte: con 1,7B de parametros y cuantizacion Q4_K_M de aproximadamente 1,1 GB, puede ejecutarse en CPU o en GPU de gama baja para tareas de clasificacion de texto en multiples idiomas.
- Generacion de resumenes y extraccion de informacion en documentos administrativos europeos: el soporte de lenguas como espanol, frances, aleman, italiano, polaco, neerlandes, etc., lo hace adecuado para procesar documentacion multilingue en entornos publicos o corporativos.
- Asistentes locales en portatiles sin GPU dedicada: las cuantizaciones Q2_K (0,8 GB) y Q3_K_S (0,9 GB) permiten ejecutar el modelo en equipos con poca RAM o sin aceleracion por hardware, util para prototipado y demos offline.
- Traduccion automatica de baja latencia entre lenguas europeas: el modelo puede emplearse como traductor en pipelines locales donde no se quiera depender de APIs externas, aprovechando su cobertura de 35 idiomas.
- Educacion y prototipado de aplicaciones NLP: al tener licencia Apache 2.0 y un tamano reducido, es adecuado para experimentacion academica, pruebas de concepto y desarrollo de chatbots en entornos con presupuesto limitado.
- Procesamiento de texto en entornos con requisitos de soberania de datos: al poder ejecutarse localmente en formato GGUF, permite mantener los datos dentro de la infraestructura propia, algo relevante en administraciones publicas europeas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K aproximadamente 0,8 GB; Q3_K_M aproximadamente 1,0 GB; Q4_K_M aproximadamente 1,1 GB; Q5_K_M aproximadamente 1,3 GB; Q6_K aproximadamente 1,5 GB; Q8_0 aproximadamente 1,9 GB; f16 aproximadamente 3,4 GB. A estas cifras hay que sumar la memoria para el contexto KV cache, que depende de la longitud de contexto configurada.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM puede ejecutar las cuantizaciones Q4_K_M o Q5_K_M. GPUs de gama alta como A100, H100 o RTX 4090 no son necesarias para este modelo y estarian sobredimensionadas; el modelo esta pensado para hardware modesto.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna (GTX 1060 6GB, RTX 2060, RTX 3060, RTX 4060, etc.) e incluso en GPUs integradas con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. El modelo base (no cuantizado) puede ejecutarse con transformers. No se dispone de informacion sobre compatibilidad con vLLM o TGI para la version GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| EuroLLM-1.7B-Instruct (GGUF) | 1,7B | No disponible | 35 | Apache 2.0 | GGUF |
| Qwen2.5-1.5B-Instruct | 1,5B | No disponible en esta ficha | Multilingue (amplio) | Apache 2.0 | GGUF, safetensors |
| Llama-3.2-1B-Instruct | 1,2B | No disponible en esta ficha | Multilingue (8 idiomas oficiales) | Llama 3.2 Community License | GGUF, safetensors |
| Gemma-2-2B-it | 2,6B | No disponible en esta ficha | Multilingue | Gemma Terms of Use | GGUF, safetensors |

Nota: los datos de contexto y rendimiento de los modelos comparables no se han verificado en la informacion proporcionada; se incluyen como referencia de categoria. La principal diferencia de EuroLLM-1.7B-Instruct es su cobertura explicita de las 24 lenguas oficiales de la UE y su licencia Apache 2.0, mas permisiva que las licencias de Llama o Gemma.

## Limitaciones y advertencias

- Al tratarse de un modelo de 1,7B de parametros, su capacidad de razonamiento complejo, matematicas avanzadas y generacion de codigo es limitada en comparacion con modelos de mayor tamano.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano; no debe usarse en aplicaciones criticas sin verificacion humana.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad de forma notable; se recomienda Q4_K_M o superior para uso en produccion.
- La longitud de contexto no esta documentada en la informacion proporcionada, lo que dificulta planificar casos de uso con contextos largos.
- Aunque la licencia es Apache 2.0, el modelo base en Hugging Face incluye un formulario de acceso condicional (gated) con un campo opcional de contacto por parte del equipo EuroLLM; esto no restringe la licencia pero si la descarga del modelo base original.
- No se dispone de informacion sobre sesgos especificos del modelo; como todo LLM entrenado con datos web, es probable que presente sesgos de genero, culturales y linguisticos.
- El rendimiento en idiomas distintos de los europeos (chino, japones, coreano, arabe, hindi) puede ser inferior al de los idiomas europeos, dado el enfoque del proyecto EuroLLM.
- No se dispone de datos sobre soporte de tool calling ni capacidades de agente, por lo que no se recomienda asumir estas funcionalidades sin verificacion previa.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/EuroLLM-1.7B-Instruct-GGUF
- Modelo base: https://huggingface.co/utter-project/EuroLLM-1.7B-Instruct
- Pagina de descargas del autor: https://hf.tst.eu/model#EuroLLM-1.7B-Instruct-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
