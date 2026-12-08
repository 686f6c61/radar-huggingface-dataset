# mradermacher/Goodfellows-26B-A5.2B-GGUF

## Resumen

Goodfellows-26B-A5.2B-GGUF es la distribucion en formato GGUF del modelo Goodfellows-26B-A5.2B, un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el usuario pinkachu y publicado originalmente bajo el identificador pinkachu/Goodfellows-26B-A5.2B. Esta version concreta ha sido cuantizada y empaquetada por mradermacher, un conocido creador de cuantizaciones GGUF para la comunidad, y esta pensada para su uso con llama.cpp y herramientas derivadas como Ollama o LM Studio. El modelo declara 25.971.339.550 parametros totales (aproximadamente 26 mil millones) y una activacion de 5.2 mil millones de parametros, lo que sugiere una arquitectura MoE con un subconjunto reducido de expertos activos por token.

La relevancia de esta ficha radica en que se trata de una cuantizacion estatica de un modelo base que, segun las etiquetas de la model card, fue construido mediante mergekit (fusion de modelos). Esto implica que el modelo original es un merge de otros modelos, no un entrenamiento desde cero, lo que condiciona sus capacidades y su licencia. La model card original no detalla la arquitectura interna, los datos de entrenamiento ni los benchmarks, por lo que la mayor parte de la informacion tecnica de esta ficha se limita a lo que se puede inferir de los metadatos disponibles.

El modelo esta etiquetado exclusivamente para ingles (`language: en`) y su uso previsto es conversacional. La licencia no aparece declarada en la informacion disponible, lo que constituye un punto critico para cualquier evaluacion de uso comercial. El repositorio ocupa 187,7 GB e incluye cuantizaciones desde Q2_K (10,9 GB) hasta Q8_0 (27,7 GB), lo que permite desplegarlo en un rango amplio de hardware, desde GPUs de consumo con 12-16 GB de VRAM hasta servidores con multiples aceleradores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) segun el nombre del modelo; detalles internos no disponibles |
| Parametros totales | 25.971.339.550 (aprox. 26B) |
| Parametros activos | 5.2B (segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); variantes imatrix en repo separado |
| Idiomas soportados | Ingles (`en`) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); el modelo base original en transformers/safetensors |
| Tamano del repositorio | 187,7 GB |
| Modelo base | pinkachu/Goodfellows-26B-A5.2B |
| Herramienta de merge | mergekit (etiqueta `mergekit`, `merge`) |
| Descargas | 2217 |
| Likes | 3 |

## Arquitectura y entrenamiento

La informacion disponible no permite reconstruir la arquitectura interna del modelo con detalle. Las etiquetas de la model card (`mergekit`, `merge`) y el propio nombre del modelo indican que Goodfellows-26B-A5.2B es el resultado de una fusion de modelos realizada con mergekit, no de un entrenamiento desde cero. El sufijo A5.2B y el recuento de parametros totales (25,97B) apuntan a una arquitectura de mezcla de expertos en la que se activan aproximadamente 5,2 mil millones de parametros por token, lo que en teoria reduce el coste computacional de inferencia frente a un modelo denso de 26B.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.). Tampoco se documenta la ventana de contexto nativa. Dado que se trata de un merge, las capacidades heredadas dependen de los modelos fuente, que no se especifican en la informacion proporcionada. La cuantizacion la ha realizado mradermacher con cuantizaciones estaticas (no imatrix en este repositorio; las imatrix estan en el repo `mradermacher/Goodfellows-26B-A5.2B-i1-GGUF`).

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta `conversational` y el pipeline declarado.
- Razonamiento y generacion de codigo: no confirmado explicitamente en la informacion disponible; depende de los modelos fuente del merge.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere que puede servirse a traves de infraestructura compatible con la API de Hugging Face.

## Casos de uso

- Despliegue local en estaciones de trabajo: con cuantizaciones Q4_K_M (17,3 GB) o Q4_K_S (16,0 GB) el modelo puede ejecutarse en GPUs de consumo de 24 GB (RTX 3090, RTX 4090) o en configuraciones CPU+GPU con llama.cpp, lo que permite experimentar con un MoE de 26B sin infraestructura de servidor.
- Prototipado de asistentes conversacionales en ingles: al estar etiquetado como `conversational` y soportar el formato GGUF, se puede integrar rapidamente en Ollama o LM Studio para pruebas de dialogo multi-turno.
- Evaluacion de tecnicas de merge: al ser un modelo construido con mergekit, resulta util para investigadores que quieran estudiar el comportamiento de merges MoE frente a modelos densos de tamano comparable.
- Inferencia en entornos con VRAM limitada: la activacion de solo 5,2B parametros por token hace que las cuantizaciones bajas (Q2_K, 10,9 GB; Q3_K_S, 12,6 GB) puedan caber en GPUs de 12-16 GB, aunque con perdida de calidad.
- Servicio de generacion de texto autoalojado: mediante llama.cpp server o vLLM (si se convierte el GGUF o se usa el modelo base en safetensors) se puede exponer una API compatible con OpenAI para aplicaciones internas.
- Filtrado y resumen de documentos en ingles: con contexto no documentado, su uso queda condicionado a la ventana real del modelo base; es adecuado para tareas de resumen de textos cortos y medios en ingles.
- Base para fine-tuning ligero: el modelo base en safetensors (pinkachu/Goodfellows-26B-A5.2B) puede servir como punto de partida para ajustes con LoRA, aunque la falta de licencia declarada es un riesgo a evaluar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: 10,9 GB
  - Q3_K_S: 12,6 GB
  - Q3_K_M: 13,7 GB
  - Q3_K_L: 14,2 GB
  - IQ4_XS: 14,6 GB
  - Q4_K_S: 16,0 GB
  - Q4_K_M: 17,3 GB
  - Q5_K_S: 18,6 GB
  - Q5_K_M: 19,7 GB
  - Q6_K: 23,3 GB
  - Q8_0: 27,7 GB
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; A100 40 GB o H100 para Q6_K y Q8_0 con contexto amplio; RTX 3090 para Q4_K_S y Q4_K_M.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con cuantizaciones Q4 y Q5; en GPUs de 12-16 GB solo con Q2_K, Q3_K_S o IQ4_XS, con perdida de calidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; para el modelo base en safetensors, vLLM o TGI (no confirmado para esta arquitectura MoE concreta).
- Latencia y throughput estimados: no disponibles. Al activar solo 5,2B parametros por token, se espera un throughput superior al de un modelo denso de 26B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas de modelos comparables en la informacion proporcionada. A continuacion se ofrece una comparacion estructural basica con alternativas MoE de tamano similar, marcando los datos no confirmados.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Goodfellows-26B-A5.2B | 25,97B | 5,2B | no disponible | no disponible | GGUF / safetensors |
| Mixtral 8x7B | 46,7B | 12,9B | 32k | Apache 2.0 | safetensors / GGUF |
| Qwen1.5-MoE-A2.7B | 14,3B | 2,7B | 32k | Apache 2.0 | safetensors / GGUF |
| DeepSeek-MoE-16B | 16,4B | 2,8B | 4k | DeepSeek License | safetensors / GGUF |

La comparacion con Mixtral, Qwen1.5-MoE y DeepSeek-MoE es estructural; no se dispone de benchmarks del modelo Goodfellows para comparar calidad. La licencia no declarada del modelo Goodfellows impide una comparacion directa en terminos de uso comercial frente a alternativas con licencias permisivas.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar si el uso comercial esta permitido; es un riesgo critico para produccion.
- Modelo construido mediante merge (mergekit): las capacidades y sesgos dependen de los modelos fuente, que no se documentan; la calidad puede ser irregular.
- Solo ingles: no se debe esperar un rendimiento fiable en castellano u otros idiomas.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay evaluaciones publicadas que lo cuantifiquen.
- Contexto desconocido: al no documentarse la ventana de contexto, no se recomienda su uso en tareas que requieran contextos largos sin verificacion previa.
- Sin benchmarks: no hay evidencia publicada de rendimiento en MMLU, HumanEval, GSM8K ni otras tareas estandar.
- Cuantizaciones bajas (Q2_K, Q3_K_S) degradan la calidad de forma notable; para produccion se recomienda Q4_K_M o superior.
- Popularidad limitada (3 likes, 2217 descargas): poca comunidad y soporte, lo que dificulta resolver problemas.
- El repo ocupa 187,7 GB, lo que exige planificar el almacenamiento y la descarga por partes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Goodfellows-26B-A5.2B-GGUF
- Modelo base: https://huggingface.co/pinkachu/Goodfellows-26B-A5.2B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Goodfellows-26B-A5.2B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Goodfellows-26B-A5.2B-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad por cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
