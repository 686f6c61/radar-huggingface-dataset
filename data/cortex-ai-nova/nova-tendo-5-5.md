# cortex-ai-nova/NOVA-Tendo-5.5

## Resumen

NOVA-Tendo-5.5 es un modelo de generacion de texto publicado por cortex-ai-nova bajo licencia MIT. Segun la model card, se presenta como un fine-tune de GLM-4.7-Flash sobre conjuntos de datos de uso de herramientas (tool use), con soporte para ingles y chino. El repositorio ocupa 62,5 GB repartidos en 48 shards de Safetensors y declara 31.221.488.576 parametros en los metadatos del Hub.

La arquitectura subyacente es `Glm4MoeLiteForCausalLM`, un transformer MoE con 47 capas, 64 expertos enrutados y 4 seleccionados por token, con una configuracion de posicion maxima de 202752. El modelo original GLM-4.7-Flash es un 30B-A3B MoE orientado a despliegue ligero.

La relevancia de esta ficha es sobre todo documental: la propia model card advierte de que los shards y la configuracion estan etiquetados como duplicados de `zai-org/GLM-4.7-Flash`, que no se documentan los datasets ni el procedimiento de entrenamiento, y que las tablas de benchmarks proceden del modelo upstream, no de una evaluacion independiente de NOVA-Tendo-5.5. Con 82 descargas y 0 likes, es un repositorio de trazabilidad y reproducibilidad muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`Glm4MoeLiteForCausalLM`), 47 capas, 64 expertos enrutados, 4 expertos seleccionados por token |
| Parametros totales | 31.221.488.576 (aproximadamente 31B, segun metadatos del Hub) |
| Parametros activos | No disponible de forma explicita; el modelo upstream se describe como 30B-A3B (aproximadamente 3B activos) |
| Longitud de contexto | Configuracion de posicion maxima de 202752; el contexto real depende del stack de inferencia y del hardware |
| Tipos de cuantizacion | No documentados en la model card; pesos en BF16/F32 segun el Hub |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT (declarada en metadatos y en la model card) |
| Formato de pesos | Safetensors, 48 shards, aproximadamente 62,5 GB en total |

## Arquitectura y entrenamiento

NOVA-Tendo-5.5 reutiliza la arquitectura del GLM-4.7-Flash: un transformer de mezcla de expertos con 47 capas, 64 expertos enrutados y 4 activados por token. El modelo upstream se define como un 30B-A3B MoE pensado para despliegue ligero con equilibrio entre rendimiento y eficiencia. La configuracion incluida fija una posicion maxima de 202752, si bien la card insiste en que el contexto efectivo depende del stack de inferencia y del hardware.

El entrenamiento propio de NOVA-Tendo-5.5 no esta documentado: la card afirma que se trata de un fine-tune sobre datasets de tool use, pero tambien senala que el historial de ficheros etiqueta los shards y la configuracion como duplicados de `zai-org/GLM-4.7-Flash`, y que no se recogen datasets, hiperparametros ni diferencias de pesos, por lo que la magnitud real del ajuste no puede verificarse a partir de la informacion publicada. Tampoco se indica si hubo RLHF, DPO u otro posterior training en el upstream. No hay datos sobre composicion del dataset de preentrenamiento, numero de tokens, ni innovaciones tecnicas propias de este repositorio.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Uso de herramientas (tool calling / function calling) segun la descripcion del fine-tune; la card advierte de que las llamadas son sugerencias del modelo y no autorizan a ejecutar acciones.
- Plantilla de chat incluida (`chat template`) para `transformers`.
- Compatibilidad declarada con endpoints (`endpoints_compatible` en los tags del Hub).
- Razonamiento y tareas agenticas que la card atribuye al modelo upstream GLM-4.7-Flash (multi-turn agentico, modo de pensamiento preservado en las evaluaciones), aunque no se verifica por separado para este repositorio.
- Razonamiento matematico, resolucion de problemas cientificos (GPQA), codigo (LCB v6) y tareas de SWE (SWE-bench Verified): capacidades atribuidas al modelo upstream en sus tablas de benchmarks, no evaluadas para este fine-tune.
- Capacidades de vision, audio o thinking mode propio: no disponibles en la informacion proporcionada para este repositorio.

## Casos de uso

- Asistente conversacional bilingue (ingles/chino): el modelo incluye plantilla de chat y soporta dos idiomas, por lo que puede desplegarse como chatbot multi-turno en atencion al cliente o soporte interno en organizaciones con usuarios en ambos idiomas.
- Agente con tool calling en pipelines de automatizacion: la card describe el ajuste sobre datasets de uso de herramientas; se usaria para orquestar llamadas a APIs con validacion obligatoria de argumentos, permisos acotados y revision humana de acciones consecuentes.
- Asistente de codigo en IDE o CI/CD: heredando las capacidades de codigo y SWE del GLM-4.7-Flash upstream, puede integrarse en revisiones de codigo o generacion de parches, siempre que se acompanen tests automaticos.
- Razonamiento matematico y cientifico en entornos educativos o de analisis: util como base para tutoria o resolucion de problemas de nivel competitivo, con verificacion de resultados.
- Procesamiento de documentos largos en ingles y chino: con la configuracion de posicion maxima de 202752 tokens, puede usarse para resumen o extraccion sobre documentos extensos, midiendo antes la fidelidad real a contexto largo en el stack elegido.
- Evaluacion comparativa de fine-tunes sobre GLM-4.7-Flash: el repositorio sirve como caso de estudio de trazabilidad de fine-tunes publicados (shards duplicados del upstream, benchmarks no propios), util para equipos que auditan modelos antes de adoptarlos.
- Despliegue autohospedado con licencia permisiva: al declarar MIT, puede incorporarse a productos comerciales, sujeto a revisar la licencia efectiva del modelo upstream y de los pesos reutilizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks propios de NOVA-Tendo-5.5 en la informacion disponible. La model card incluye la tabla del modelo upstream GLM-4.7-Flash, que se reproduce a continuacion solo como referencia y que no debe considerarse una evaluacion de este repositorio:

| Benchmark | GLM-4.7-Flash (upstream) | Qwen3-30B-A3B-Thinking-2507 | GPT-OSS-20B |
|---|---|---|---|
| AIME 25 | 91.6 | 85.0 | 91.7 |
| GPQA | 75.2 | 73.4 | 71.5 |
| LCB v6 | 64.0 | 66.0 | 61.0 |
| HLE | 14.4 | 9.8 | 10.9 |
| SWE-bench Verified | 59.2 | 22.0 | 34.0 |
| τ²-Bench | 79.5 | 49.0 | 47.7 |
| BrowseComp | 42.8 | 2.29 | 28.3 |

Parametros de evaluacion upstream: temperatura 1.0, top-p 0.95 y max new tokens 131072 por defecto; 0.7/1.0 y 16384 para Terminal Bench y SWE-bench Verified; temperatura 0 y 16384 para τ²-Bench, con prompts adicionales y correcciones de dominio en esa evaluacion.

## Requisitos de hardware

- VRAM estimada: aproximadamente 62,5 GB en BF16 para los pesos completos (48 shards), mas memoria de activaciones y cache KV; el modelo upstream es un 30B-A3B con unos 3B parametros activos, por lo que el cuello de botella es la memoria de pesos.
- GPU recomendadas de forma realista para BF16: H100 80 GB o A100 80 GB en una unica GPU o repartido con `device_map="auto"`; configuraciones multi-GPU si se necesita contexto muy largo.
- GPU de consumo: el repo completo en BF16 (62,5 GB) no cabe en una RTX 4090 de 24 GB; seria necesario cuantizar a 4-8 bits, y no hay ficheros GGUF ni cuantizaciones publicadas en este repositorio.
- Frameworks de despliegue: `transformers` (la card pide instalar desde el repo de Hugging Face en versiones recientes para GLM-4.7-Flash), vLLM y SGLang (solo en sus ramas principales segun la card). No hay soporte documentado de llama.cpp ni de Ollama en la informacion disponible.
- Latencia y throughput: no disponibles; dependen del tamano de contexto, la generacion de tokens y el hardware. La configuracion de 202752 posiciones MAX implica un coste de cache KV notable en contextos cercanos al limite.

## Comparativa con modelos similares

No disponible: la informacion publicada no incluye comparativas propias de NOVA-Tendo-5.5. La model card solo compara el modelo upstream GLM-4.7-Flash con Qwen3-30B-A3B-Thinking-2507 y GPT-OSS-20B, ambas referencias externas al repositorio.

## Limitaciones y advertencias

- Trazabilidad limitada: la card indica que los shards y la configuracion estan etiquetados como duplicados de `zai-org/GLM-4.7-Flash` y que el fine-tune no esta documentado; el alcance real del ajuste no puede verificarse.
- Benchmarks no propios: la tabla incluida corresponde al modelo GLM-4.7-Flash upstream y no debe interpretarse como rendimiento medido de NOVA-Tendo-5.5.
- Riesgo de alucinacion y sesgos: la card advierte de que las respuestas pueden ser incorrectas o sesgadas; no se documentan evaluaciones de sesgo.
- Fiabilidad en tool calling: las llamadas a herramientas son sugerencias del modelo; hay que validar argumentos, limitar permisos y revisar operaciones consecuentes.
- Cobertura idiomatica: solo se declaran ingles y chino; no hay garantias para castellano ni otros idiomas.
- Contexto efectivo: aunque la configuracion fija 202752 posiciones, el contexto real y el uso de memoria dependen del stack y del hardware, y la fiabilidad a contexto largo debe probarse en la carga de trabajo prevista.
- Licencia: el repositorio declara MIT, pero reutiliza pesos de un modelo upstream cuya licencia debe consultarse antes de despliegue o redistribucion.
- Madurez y adopcion: 82 descargas, 0 likes y actualizaciones muy recientes (diciembre de 2026); no hay informacion de uso en produccion ni de mantenimiento a largo plazo.
- Despliegue: vLLM y SGLang solo soportan el modelo base en ramas principales segun la card; la compatibilidad exacta de este fine-tune con esos motores no esta documentada.

## Enlaces

- Repository: https://huggingface.co/cortex-ai-nova/NOVA-Tendo-5.5
- Modelo upstream GLM-4.7-Flash: https://huggingface.co/zai-org/GLM-4.7-Flash
- Blog tecnico GLM-4.7: https://z.ai/blog/glm-4.7
- Informe tecnico GLM-4.5 (arXiv:2508.06471): https://arxiv.org/abs/2508.06471
- API Z.ai: https://docs.z.ai/guides/llm/glm-4.7
- Chat GLM-4.7: https://chat.z.ai
- Repositorio GitHub GLM-4.5/GLM-4.7: https://github.com/zai-org/GLM-4.5
- Documentacion de thinking mode: https://docs.z.ai/guides/capabilities/thinking-mode
- Sistema card Claude Opus 4.5 (referencia de correcciones de dominio en τ²-Bench): https://assets.anthropic.com/m/64823ba7485345a7/Claude-Opus-4-5-System-Card.pdf
