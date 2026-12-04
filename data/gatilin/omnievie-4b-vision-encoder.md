# gatilin/omnievie-4b-vision-encoder

## Resumen

OmniEVIE-4B vision encoder es un componente extraido del modelo multimodal tencent/OmniEVIE-4B, publicado por el usuario gatilin en Hugging Face. No se trata de un modelo completo, sino de un subconjunto de pesos: concretamente los 297 tensores con prefijo `visual.*` del checkpoint original, que conforman la torre visual y el modulo merger de 24 capas. El repositorio incluye ademas, en un directorio separado, las cabezas de recuperacion (proyeccion densa y query-gate) del modelo original, copiadas byte a byte.

El objetivo de esta publicacion es facilitar la reutilizacion del codificador visual de OmniEVIE-4B de forma aislada, sin necesidad de descargar el checkpoint completo. Esto resulta util para tareas de retrieval multimodal, experimentacion con el tower visual o comparacion de pesos entre distintos modelos de la misma familia. El autor documenta comparaciones de formas y valores con las torres visuales de WeMM-Video-4B y WePocketModel1.0-4B.

Es relevante porque expone un componente interno de un modelo multimodal de 4B bajo licencia Apache-2.0, con trazabilidad del proceso de extraccion (ficheros `extraction.json`, `tensor_mapping.json` y `validation.json`). No obstante, el modelo no es funcional de forma autonoma: carece del backbone de retrieval, tokenizer, clustering e indice necesarios para reproducir la inferencia completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision tower + merger (24 capas), implementacion Qwen3.5 vision |
| Parametros totales | 333.514.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, dtype original retenido) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El componente corresponde a la torre visual y el merger del modelo OmniEVIE-4B, con 24 capas, cargables mediante la implementacion de vision de Qwen3.5 segun indica el autor. Los 297 tensores `visual.*` se extrajeron del checkpoint original en la revision `bb026e67fd4600b737088903df736817a45d2e50`, conservando nombres y dtype de origen. El proceso de extraccion se baso en la cabecera del safetensors original y en la lectura de rangos de bytes del repositorio oficial fijado, verificados contra la lectura de salida; el fichero fuente completo no se descargo ni se hasheo de forma independiente.

El directorio `retrieval_heads/` contiene los ficheros oficiales de proyeccion densa y query-gate, verificados contra el SHA-256 de LFS del origen. La capa densa supero un forward sintetico en CPU y los tensores del query-gate pasaron comprobaciones de valores finitos, aunque la puerta no se evaluo de extremo a extremo. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre si hubo RLHF o DPO en el modelo original dentro de la informacion proporcionada.

## Capacidades

- Extraccion de caracteristicas visuales mediante la torre visual de 24 capas y el merger.
- Componente auxiliar para pipelines de retrieval multimodal, siempre que se combine con el backbone completo del modelo original.
- Carga estricta del tower visual mediante `component.load_model(snapshot_path)`.
- Verificacion de forwards en FP32 en CPU con atencion explicita y SDPA en las capas 0, 11 y 23 (pruebas de humo del componente).
- No incluye generacion de texto, razonamiento, codigo, matematicas ni tool calling por si mismo.
- No incluye tokenizer, clustering, indice ni backbone de retrieval, por lo que no reproduce retrieval de extremo a extremo.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion de representaciones visuales: cargar la torre visual de forma aislada para estudiar las activaciones de las 24 capas sin el coste de descargar el checkpoint completo de 4B.
- Comparacion de pesos entre modelos de la misma familia: el autor ya documenta comparaciones de formas y valores con WeMM-Video-4B y WePocketModel1.0-4B, lo que sirve como base para estudios de similitud de inicializacion.
- Prototipado de retrieval multimodal: usar el tower visual junto con las cabezas de recuperacion incluidas para construir un pipeline de busqueda imagen-texto, asumiendo que hay que aportar el backbone y el indice por separado.
- Fine-tuning de la torre visual: al ser un componente aislado bajo Apache-2.0, se puede adaptar a dominios especificos (medico, industrial, satelital) sin arrastrar el resto del modelo.
- Auditoria de modelos multimodales: inspeccionar los tensores `visual.*` y las cabezas de recuperacion para verificar la procedencia y la integridad de un checkpoint publicado.
- Integracion en sistemas de indexacion de imagenes: emplear el encoder como extractor de embeddings para un motor de busqueda vectorial, siempre que se valide la calidad de las representaciones con el backbone completo.
- Docencia y experimentacion: componente ligero (0,7 GB) para demostrar el funcionamiento de una torre visual en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las unicas metricas reportadas son pruebas de humo del componente: forwards en FP32 sobre dos imagenes COCO redimensionadas a 224 × 224, con verificacion de atencion explicita y SDPA en las capas 0, 11 y 23. El autor advierte que este tamano esta por debajo del minimo del procesador original y que no son pruebas de calidad ni de retrieval de extremo a extremo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB en FP32 (333,5 M de parametros) y en torno a 0,7 GB en FP16/BF16; el repo ocupa 0,7 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100 para el componente aislado.
- Cabe en GPU consumer: si, en GTX 1660, RTX 3060, RTX 4060, RTX 4090 y similares, e incluso en CPU para pruebas.
- Opciones de despliegue: carga directa con `component.load_model` usando la implementacion de vision de Qwen3.5; no se documenta soporte especifico para vLLM, llama.cpp, Ollama o TGI para este componente aislado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| gatilin/omnievie-4b-vision-encoder | 333,5 M (solo tower visual) | no disponible | Apache-2.0 | Hugging Face | Componente extraido, no funcional de forma autonoma |
| tencent/OmniEVIE-4B | 4B (modelo completo) | no disponible | Apache-2.0 | Hugging Face | Modelo original del que se extrae el componente |
| WeMM-Video-4B (torre visual) | no disponible | no disponible | no disponible | no disponible | Referencia de comparacion de pesos citada por el autor |
| WePocketModel1.0-4B (torre visual) | no disponible | no disponible | no disponible | no disponible | Referencia de comparacion de pesos citada por el autor |

## Limitaciones y advertencias

- No es un modelo autonomo: faltan el backbone de retrieval, el tokenizer, el clustering y el indice, por lo que no puede reproducir la inferencia completa del modelo original.
- Las cabezas de recuperacion incluidas no se evaluaron de extremo a extremo; solo pasaron comprobaciones sinteticas y de valores finitos.
- El proceso de extraccion no descargo ni hasheo el fichero fuente completo, por lo que la integridad se verifico por rangos de bytes y lectura de salida, no por hash global.
- Las pruebas de validacion usan imagenes a 224 × 224, por debajo del minimo del procesador original, y no constituyen una evaluacion de calidad.
- No hay informacion sobre sesgos, riesgo de alucinacion ni comportamiento multilingue del componente.
- La licencia Apache-2.0 permite uso comercial, pero el autor recomienda acudir al proyecto upstream para la inferencia completa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.
- Las comparaciones con WeMM-Video-4B y WePocketModel1.0-4B son comparaciones de pesos, no de caracteristicas ni de atencion, segun advierte el propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/gatilin/omnievie-4b-vision-encoder
- Modelo base: https://huggingface.co/tencent/OmniEVIE-4B
- Revision de origen citada: `bb026e67fd4600b737088903df736817a45d2e50`
