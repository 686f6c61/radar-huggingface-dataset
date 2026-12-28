# LeON-Nie/vela3-fast-factcheck-candidate

## Resumen

Vela3 Fast FactCheck es un adaptador de tipo LoRA afinado sobre el modelo base Vela3 Fast de vLLM Semantic Router y KR Labs, publicado por el usuario LeON-Nie. Su funcion no es generar texto libre, sino actuar como clasificador binario integrado en un enrutador semantico: predice si una peticion entrante necesita verificacion externa o si puede resolverse solo con la informacion del prompt. Por ejemplo, un problema matematico con todos los numeros dados no requeriria consulta externa, mientras que una afirmacion sobre hechos recientes si.

El adaptador se entrena a partir de `router_adapter.safetensors` del modelo base (licencia Apache-2.0) y se distribuye en un repositorio de 0,6 GB, lo que sugiere un conjunto de pesos compacto centrado en los factores LoRA y la lectura de marcadores del router. Su relevancia actual radica en que permite decidir de forma barata y con umbral ajustable si un pipeline RAG o un agente debe invocar una herramienta de busqueda o verificacion, reduciendo llamadas innecesarias a fuentes externas.

La informacion disponible no detalla la arquitectura interna del modelo base ni el numero de parametros, longitud de contexto o idiomas soportados; la model card se centra en el procedimiento de entrenamiento, la evaluacion (ROC AUC de 0,934 en test) y las instrucciones de reproduccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre el modelo base Vela3 Fast (arquitectura del base no disponible) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que el base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (el dataset de entrenamiento incluye Dolly multilingue) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (`factcheck_adapter.safetensors`; `router_adapter.safetensors` en el modelo base) |

## Arquitectura y entrenamiento

El adaptador se construye sobre `router_adapter.safetensors` del paquete Vela3 Fast (vllm-sr/vela3-fast, Apache-2.0). Segun la model card, el experimento #7544 del repositorio vllm-project/semantic-router afino los factores LoRA y la lectura de marcadores ("marker readout") durante dos epocas con semilla 42. El conjunto de entrenamiento consta de 5.248 ejemplos limpios de suite, 638 ejemplos adicionales y 100 pares de evidencia. El adaptador se etiqueta como `semantic-router`, `factcheck` y `adapter`, y su tarea es predecir si una peticion requiere verificacion externa.

Las fuentes de entrenamiento, segun el inventario fijado en el dataset Router Signal Suite, incluyen Dolly y Dolly multilingue (CC BY-SA 3.0), NF-CATS (MIT), Open Question Type y prompts de usuario de Search Arena (CC BY 4.0) y URS (Apache-2.0). La model card no describe la arquitectura interna del modelo base (transformer, MoE, SSM u otra), el volumen total de tokens de entrenamiento ni si hubo fases de RLHF o DPO. El SHA-256 inicial de `router_adapter.safetensors` se documenta como `30c7f350bcc4060b302b26f57d73c965da8e8b75509c1262ae953942b11adac8`.

## Capacidades

- Clasificacion binaria de peticiones: determina si una consulta necesita verificacion externa o puede responderse con el propio prompt.
- Integracion en enrutadores semanticos: pensado para el componente de enrutado de vLLM Semantic Router, no para generacion de texto general.
- Ajuste de umbral: la model card recomienda seleccionar el umbral sobre el conjunto de desarrollo (`dev`) en lugar de reutilizar el 0,9999 del modelo original.
- Evaluacion reproducible: incluye comandos para empaquetar el adaptador con el base y ejecutar la evaluacion sobre Router Signal Suite con probes de diagnostico y cualificacion.
- Multilingue: el dataset de entrenamiento incorpora Dolly multilingue, aunque no se especifican los idiomas cubiertos ni el rendimiento por idioma.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Enrutado de consultas en pipelines RAG: el adaptador decide si una pregunta del usuario debe activar una busqueda o una herramienta de verificacion, evitando llamadas externas cuando el prompt ya contiene toda la informacion necesaria.
- Control de costes en agentes LLM: al filtrar peticiones que no requieren evidencia externa, reduce el numero de invocaciones a APIs de busqueda y el consumo asociado.
- Moderacion de afirmaciones factuales en foros o comentarios: se usa como primera etapa para marcar textos que conviene contrastar antes de publicarlos.
- Triage en sistemas de atencion al cliente: clasifica consultas entrantes para derivar a base de conocimiento interna o a verificacion con fuentes externas segun el resultado del clasificador.
- Preprocesado de datasets de evaluacion: permite etiquetar automaticamente prompts como "respondible con el contexto" o "requiere evidencia" para construir conjuntos de prueba de sistemas RAG.
- Investigacion en enrutado semantico: sirve como punto de partida para experimentos de ajuste de umbral y comparacion de adaptadores sobre el modelo base Vela3 Fast, con evaluacion reproducible mediante los comandos de la model card.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| ROC AUC en test | 0,934 |
| Positivos detectados a umbral 0,5 | 352 de 400 |
| Falsos positivos a umbral 0,5 | 49 de 400 |
| Umbral original del modelo base (0,9999) | No detecta ninguno de los 400 positivos de test |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,6 GB y el adaptador se empaqueta junto al paquete completo de Vela3 Fast, cuyo tamano no se detalla.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el flujo documentado usa scripts de Python del repositorio vllm-project/semantic-router (`src.training.model_experiment.vela3_factcheck.package` y `.evaluate`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- El adaptador esta especializado en una unica tarea de clasificacion (necesidad de verificacion externa) y no debe usarse como modelo generativo general.
- El umbral del modelo base (0,9999) no es valido para este adaptador: aplicado a los datos de test no detecta ninguno de los 400 positivos. Es obligatorio calibrar el umbral sobre `dev`.
- A umbral 0,5 se observan 49 falsos positivos sobre 400 negativos, lo que implica un coste de verificacion externa innecesaria en aproximadamente el 12 % de los casos negativos.
- No se especifican los idiomas soportados ni el rendimiento fuera del ingles, pese a que el entrenamiento incluye Dolly multilingue.
- No hay datos sobre sesgos, tasa de alucinacion (no aplica a un clasificador) ni comportamiento en dominios fuera de los datasets de entrenamiento.
- La licencia del adaptador es Apache-2.0, pero algunas fuentes de entrenamiento tienen licencias con atribucion o comparticion igual (CC BY-SA 3.0, CC BY 4.0), lo que conviene revisar antes de redistribuir derivados.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 25 de diciembre de 2026: es un artefacto experimental sin validacion comunitaria.
- La model card no documenta la arquitectura, el contexto ni la cuantizacion del modelo base, lo que dificulta estimar requisitos de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/LeON-Nie/vela3-fast-factcheck-candidate
- Modelo base Vela3 Fast: https://huggingface.co/vllm-sr/vela3-fast/tree/7cbefd4b92b57234bd0ffb9872451e81abcdac79
- Dataset de entrada: https://huggingface.co/datasets/LeON-Nie/vela3-fast-factcheck-inputs/tree/724ed7bc4275b952a41612ba30481b77dfe1cba6
- Router Signal Suite: https://huggingface.co/datasets/vllm-sr/router-signal-suite/tree/fa08b2a642df30955ad2ad2206d74050c7f12b5c
- Experimento #7544 (PR): https://github.com/vllm-project/semantic-router/pull/7544
- Issue #3200: https://github.com/vllm-project/semantic-router/issues/3200
- Instrucciones de reproduccion: https://github.com/vllm-project/semantic-router/tree/4955a46dfc72cffce2d4d5f4dba76d4010eb15a1/src/training/model_experiment/vela3_factcheck
- Inventario de fuentes: https://huggingface.co/datasets/vllm-sr/router-signal-suite/blob/fa08b2a642df30955ad2ad2206d74050c7f12b5c/sources.json
- Dolly: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Dolly multilingue: https://huggingface.co/datasets/argilla/databricks-dolly-15k-curated-multilingual
- NF-CATS: https://github.com/Lurunchik/NF-CATS
- Open Question Type: https://huggingface.co/datasets/launch/open_question_type
- Search Arena: https://huggingface.co/datasets/lmarena-ai/search-arena-24k
- URS: https://huggingface.co/datasets/JiayinWang/URS
