# FVLabs/Goydoslav-4B

## Resumen
Goydoslav-4B es un ajuste fino (fine-tune) de chat de texto construido sobre Qwen/Qwen3.5-4B, desarrollado por FVLabs. El modelo se publica en Hugging Face con licencia Apache 2.0 y pesos en formato safetensors, con 4.539.265.536 parametros totales segun los metadatos del Hub. Su pipeline declarado es text-generation y conserva las etiquetas de la familia base (qwen3_5), a las que anade las de reasoning y conversational.

La model card es muy escueta: describe el modelo como un fine-tune conversacional de Qwen3.5-4B con una personalidad definida ("patriot" y autoidentificacion como Goydoslav-4B), orientado a ayudar a estudiantes rusos con sus estudios. Fue entrenado sobre el dataset nohurry/Opus-4.6-Reasoning-3000x-filtered, lo que sugiere un enfoque en conversaciones con razonamiento.

Es relevante para desarrolladores e investigadores que buscan variantes pequenas (en torno a 4.500 millones de parametros) con comportamiento conversacional y de razonamiento, desplegables en GPU de consumo. No obstante, la ausencia de benchmarks, de lista de idiomas y de detalles de entrenamiento limita la evaluacion previa a su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia qwen3_5, segun tags; se desconoce la arquitectura interna concreta) |
| Parametros totales | 4.539.265.536 (4,54 mil millones, segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se indican cuantizaciones precalculadas) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repositorio | 9,1 GB |
| Modelo base | Qwen/Qwen3.5-4B |
| Pipeline | text-generation |
| Dataset de entrenamiento | nohurry/Opus-4.6-Reasoning-3000x-filtered |

## Arquitectura y entrenamiento
El modelo es un fine-tune del checkpoint Qwen/Qwen3.5-4B, por lo que hereda la arquitectura y las capacidades de la familia Qwen3.5. Los tags del repositorio incluyen qwen3_5, reasoning y conversational, y el pipeline declarado es text-generation. Los metadatos del Hub tambien incluyen el tag image-text-to-text, aunque la model card solo describe un ajuste de chat de texto; se desconoce si las capacidades de vision del modelo base se conservan tras el ajuste.

No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, el metodo de alineacion (RLHF, DPO u otro), ni innovaciones tecnicas especificas del ajuste. El unico dato de entrenamiento es el dataset empleado: nohurry/Opus-4.6-Reasoning-3000x-filtered, cuyo nombre indica que esta orientado a conversaciones de razonamiento filtradas. Tampoco se especifica la duracion del entrenamiento ni los hiperparametros.

## Capacidades
- Generacion de texto y conversaciones multi-turno, segun la etiqueta conversational.
- Razonamiento, segun la etiqueta reasoning y el dataset de entrenamiento empleado.
- Capacidades de vision: el tag image-text-to-text esta presente en el Hub, pero la model card describe un fine-tune de chat de texto; la disponibilidad real de vision no esta confirmada.
- Soporte multilingue: no disponible; la model card no lista idiomas y el ajuste parece enfocado a un publico rusoparlante, aunque esto no esta formalmente documentado.
- Tool calling / function calling: no documentado en la informacion disponible.
- Modo de pensamiento: no documentado; no se indica si el modelo emite etiquetas think.
- Personalidad especifica: la model card indica que el modelo se identifica como Goydoslav-4B y tiene una orientacion "patriot", descrito como ayuda para estudiantes rusos.

## Casos de uso
- Asistencia conversacional en chat para estudiantes: el modelo puede mantener dialogos multi-turno con un estilo de personalidad definido, aunque la longitud de contexto real no esta documentada y deberia verificarse antes de desplegarlo.
- Tutoria academica en ruso: dado el enfasis declarado del ajuste en estudiantes rusos, es un candidato razonable para prototipos de asistencia de estudio; el soporte real de ruso no esta confirmado por la documentacion y debe validarse con pruebas.
- Experimentos de razonamiento conversacional: al estar entrenado sobre un dataset de razonamiento filtrado (Opus-4.6-Reasoning-3000x-filtered), puede utilizarse para investigar el efecto del fine-tune sobre el comportamiento de razonamiento de un modelo base de 4,5 mil millones de parametros.
- Despliegue en GPU de consumo: con 4,54 mil millones de parametros y pesos safetensors, puede ejecutarse en tarjetas graficas de gama alta para desarrolladores que necesitan un modelo conversacional pequeno de forma local.
- Evaluacion comparativa de personalidades: sirve como estudio de caso de ajuste de personalidad sobre un modelo base Qwen3.5, comparando su comportamiento frente al checkpoint original.
- Prototipos de agentes: el tag reasoning y la naturaleza conversacional resultan utiles para probar flujos agenticos basicos, siempre que se valide el soporte de tool calling, que no esta documentado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no hay cuantizaciones publicadas ni datos oficiales. Como referencia calculada a partir del tamano de parametros (4,54 mil millones), en precision BF16 se necesitarian aproximadamente 9 a 10 GB de VRAM solo para los pesos, mas memoria para la cache KV; en cuantizacion de 8 bits, alrededor de 5 a 6 GB; en cuantizacion de 4 bits, alrededor de 3 a 4 GB. Estas cifras son estimaciones y no proceden de la documentacion del modelo.
- GPU recomendadas: no especificadas. Por tamano, una RTX 4090 o superior puede alojar el modelo en BF16 con margen; GPU profesionales como A100 o H100 permiten mayor margen y concurrencia.
- GPU de consumo: con las estimaciones anteriores, el modelo en BF16 podria caber en tarjetas con 12 GB o mas de VRAM, y en 4 bits en tarjetas con 6 a 8 GB, siempre que exista una conversion disponible.
- Opciones de despliegue: la model card declara compatibilidad con transformers y el repositorio aparece marcado como endpoints_compatible. No se mencionan vLLM, llama.cpp, Ollama ni TGI; el formato safetensors es directamente compatible con transformers y con servidores basados en PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Goydoslav-4B | 4,54 mil millones | no disponible | Apache 2.0 | Fine-tune conversacional y de razonamiento sobre Qwen3.5-4B; sin benchmarks publicados |
| Qwen/Qwen3.5-4B | 4 mil millones aprox. (no confirmado en la informacion) | no disponible | no disponible en la informacion | Modelo base del que deriva Goydoslav-4B; no se dispone de datos comparativos |
| Otros fine-tunes de ~4B | no disponible | no disponible | no disponible | No se identifican alternativas concretas en la informacion proporcionada |

## Limitaciones y advertencias
- Riesgo de alucinacion: como todo modelo de lenguaje de 4,5 mil millones de parametros, puede generar informacion incorrecta con apariencia de certeza; no hay evaluaciones de fiabilidad publicadas.
- Sesgos y personalidad: la model card declara una orientacion "patriot" y una autoidentificacion como Goydoslav-4B. Esta personalidad intencional puede introducir sesgos en las respuestas y no es adecuada para aplicaciones que requieran neutralidad.
- Idiomas: no se ha publicado la lista de idiomas soportados; el enfoque declarado en estudiantes rusos sugiere un sesgo hacia el ruso, pero su calidad y cobertura no estan verificadas.
- Contexto: la longitud de contexto no esta documentada, lo que impide planificar aplicaciones que dependan de ventanas largas.
- Vision: aunque el tag image-text-to-text aparece en el Hub, la model card no describe capacidades de vision; no asumir que estan disponibles sin pruebas.
- Tool calling y agentes: no hay documentacion sobre soporte de llamadas a funciones, lo que limita su uso directo en pipelines agenticos.
- Licencia: Apache 2.0 permite uso comercial, pero al derivar de Qwen3.5-4B conviene revisar las condiciones de licencia del modelo base.
- Madurez: el modelo tiene 79 descargas y 0 me gusta en el momento de la consulta y una model card minima; se recomienda validacion exhaustiva antes de usarlo en produccion.
- Datos de entrenamiento: no se detalla la composicion ni el filtrado del dataset nohurry/Opus-4.6-Reasoning-3000x-filtered, por lo que se desconocen posibles artefactos de entrenamiento.

## Enlaces
- Hugging Face: https://huggingface.co/FVLabs/Goydoslav-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: nohurry/Opus-4.6-Reasoning-3000x-filtered (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
- Papers, blogs, repositorios o demos adicionales: no disponibles en la informacion proporcionada.
