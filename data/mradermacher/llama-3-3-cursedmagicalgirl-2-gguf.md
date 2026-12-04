# mradermacher/Llama-3.3-CURSEDMAGICALGIRL-2-GGUF

## Resumen

Llama-3.3-CURSEDMAGICALGIRL-2-GGUF es una cuantización en formato GGUF del modelo KaraKaraWarehouse/Llama-3.3-CURSEDMAGICALGIRL-2, un merge de modelos basados en la arquitectura Llama 3.3 desarrollado por KaraKaraWarehouse y cuantizado por mradermacher. El modelo original es un merge creado con mergekit, lo que implica que combina pesos de varios modelos derivados de Llama 3.3 para obtener un comportamiento conversacional específico. El resultado es un modelo de aproximadamente 70.500 millones de parámetros (70,55B), lo que lo sitúa en la categoría de modelos densos de gran tamano.

La relevancia de esta ficha radica en que ofrece una versión cuantizada y desplegable del modelo original, que de otro modo requeriría infraestructura considerable. Las cuantizaciones GGUF permiten ejecutar el modelo en hardware más modesto mediante llama.cpp y herramientas compatibles, aunque el tamano de 70B sigue exigiendo recursos significativos. El repositorio incluye múltiples niveles de cuantización, desde Q2_K hasta Q8_0, con tamanos que van de 26,5 GB a 75,1 GB.

No se dispone de información sobre la licencia, el pipeline oficial ni los detalles del proceso de entrenamiento o merge del modelo original. La model card se limita a indicar que es un merge estático y a listar los ficheros cuantizados disponibles. El idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Llama 3.3, segun el nombre y el modelo base) |
| Parametros totales | 70.553.706.560 (70,55B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base está en formato transformers/safetensors |
| Tamano del repo | 481,3 GB |
| Descargas | 311 |
| Likes | 1 |

## Arquitectura y entrenamiento

El modelo base es un merge creado con mergekit, según las etiquetas del repositorio. Esto significa que los pesos se obtuvieron combinando los parámetros de varios modelos derivados de Llama 3.3 mediante alguna técnica de fusión (no especificada en la información disponible, podría ser linear, SLERP, TIES, DARE u otra). Al tratarse de un merge sobre Llama 3.3, la arquitectura subyacente es un transformer denso con aproximadamente 70,55B de parámetros, coherente con la familia Llama 3.3 de Meta.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste fino adicional. Tampoco se detalla qué modelos concretos se fusionaron ni con qué proporciones. La model card del repositorio cuantizado no aporta estos datos, y el modelo base no está descrito en la información proporcionada. La única innovación técnica documentada es el propio proceso de cuantización GGUF realizado por mradermacher, que incluye variantes estáticas (este repositorio) y variantes con imatrix (repositorio i1-GGUF separado).

## Capacidades

- Generación de texto conversacional en inglés, orientada a diálogo multi-turno según la etiqueta "conversational".
- Razonamiento general y respuesta a instrucciones, heredado de la base Llama 3.3 (no verificado en la información disponible).
- Capacidades de código y matemáticas: no confirmadas explícitamente en la información disponible, aunque plausibles por herencia de Llama 3.3.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- El modelo está etiquetado como compatible con endpoints (endpoints_compatible), lo que sugiere uso en infraestructuras de inferencia estándar.

## Casos de uso

- Experimentación con merges de Llama 3.3: el modelo permite estudiar el comportamiento de un merge comunitario sobre la base Llama 3.3, comparando su salida con la del modelo original en tareas de diálogo. Es adecuado para investigadores que analizan el efecto de las técnicas de mergekit.
- Despliegue local en entornos con GPU de gran capacidad: gracias a las cuantizaciones GGUF, se puede ejecutar con llama.cpp en estaciones de trabajo con suficiente VRAM o RAM, sin depender de servicios en la nube.
- Generación de texto conversacional en inglés para prototipos: la etiqueta "conversational" indica que está pensado para diálogo; se puede usar en demos de chatbots o asistentes de dominio general, siempre que se validen las respuestas.
- Evaluación comparativa de cuantizaciones: al ofrecer desde Q2_K hasta Q8_0, el repositorio sirve para medir la degradación de calidad y el rendimiento de distintas cuantizaciones sobre un mismo modelo base, útil para calibrar pipelines de despliegue.
- Investigación sobre sesgos y alineación en modelos fusionados: al ser un merge comunitario sin documentación de entrenamiento, es un caso de estudio para analizar cómo la fusión de pesos afecta a los sesgos y a la coherencia del modelo.
- Base para ajuste fino posterior (fine-tuning): las cuantizaciones de mayor precisión (Q8_0, Q6_K) o el modelo base en safetensors pueden servir como punto de partida para experimentos de ajuste, aunque el tamano de 70B exige hardware especializado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q2_K ~26,5 GB; Q3_K_S ~31 GB; Q3_K_M ~34,4 GB; Q3_K_L ~37,2 GB; IQ4_XS ~38,4 GB; Q4_K_S ~40,4 GB; Q4_K_M ~42,6 GB; Q5_K_S ~48,8 GB; Q5_K_M ~50 GB; Q6_K ~58 GB; Q8_0 ~75,1 GB. A estas cifras hay que anadir el espacio para el contexto KV cache, que puede ser considerable con ventanas largas.
- GPU recomendadas: para las cuantizaciones más bajas, una o varias RTX 4090 (24 GB) no bastan solas; se requiere al menos una A100 80 GB, H100 80 GB o configuraciones multi-GPU (por ejemplo, 2x RTX 4090 con offload parcial o 2x A6000 48 GB). Para Q8_0 se necesita al menos una GPU de 80 GB o repartir entre varias.
- Cabe en consumer GPU: solo con cuantizaciones muy agresivas y offload parcial a RAM del sistema; en una única RTX 4090 (24 GB) no cabe completo ni en Q2_K, por lo que se requiere offloading o CPU+GPU mixto.
- Opciones de despliegue: llama.cpp, Ollama (si se importa el GGUF), text-generation-webui, y servidores compatibles con GGUF. Para el modelo base en safetensors, vLLM o TGI si se dispone de hardware suficiente.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.3-CURSEDMAGICALGIRL-2-GGUF (este) | 70,55B | no disponible | no disponible | GGUF | Hugging Face, 311 descargas |
| Llama 3.3 70B (Meta) | ~70B | 128K (según documentación pública de Meta) | Llama 3.3 Community License | safetensors, GGUF (comunitario) | Amplia |
| Otros merges comunitarios de Llama 3.3 | ~70B | variable | variable | safetensors, GGUF | Variable |

No se dispone de datos de rendimiento comparativo para este modelo concreto, por lo que la comparación se limita a parámetros, formato y disponibilidad. La licencia del modelo base no está indicada en la información disponible, lo que impide confirmar si hereda la licencia de Llama 3.3 o tiene otra.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un merge comunitario sin model card detallada, no hay evaluación de sesgos.
- Riesgo de alucinación: no cuantificado; los modelos de 70B sin ajuste específico pueden generar contenido plausible pero incorrecto, especialmente en dominios especializados.
- Limitaciones de contexto o idioma: el idioma declarado es únicamente inglés; no se especifica la longitud de contexto soportada.
- Restricciones de licencia para uso comercial: la licencia no está disponible, por lo que no se puede confirmar si el uso comercial está permitido. Es imprescindible verificar la licencia del modelo base (KaraKaraWarehouse/Llama-3.3-CURSEDMAGICALGIRL-2) y de Llama 3.3 antes de cualquier despliegue productivo.
- Caveats para producción: el modelo es un merge comunitario con muy pocas descargas (311) y un solo like, sin benchmarks publicados ni documentación de entrenamiento; no se recomienda para producción sin una evaluación exhaustiva propia. El tamano de 70B exige hardware costoso y las cuantizaciones bajas (Q2_K, Q3_K) degradan la calidad de forma notable. La fecha de actualización del repositorio (2026-12-04) es posterior a la de creación (2025-04-01), lo que puede indicar revisiones no documentadas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Llama-3.3-CURSEDMAGICALGIRL-2-GGUF
- Modelo base: https://huggingface.co/KaraKaraWarehouse/Llama-3.3-CURSEDMAGICALGIRL-2
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Llama-3.3-CURSEDMAGICALGIRL-2-i1-GGUF
- Página de overview del autor: https://hf.tst.eu/model#Llama-3.3-CURSEDMAGICALGIRL-2-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Guía sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
