# nchapman/Muse-Glimmer-1.5-30B-W4A16-HGPTQ

## Resumen

Muse-Glimmer-1.5-30B-W4A16-HGPTQ es una cuantización post-entrenamiento (PTQ) en formato W4A16-HGPTQ del modelo multimodal Muse-Glimmer-1.5-30B de Meta, publicada por el usuario nchapman. El modelo base es un modelo de imagen-texto a texto (pipeline `image-text-to-text`) de 30.000 millones de parámetros, y esta versión reduce los pesos a 4 bits con grupos de 64 pesos y rotaciones Walsh-Hadamard en línea de 64 elementos, manteniendo las activaciones en 16 bits. El repositorio ocupa 18,5 GB repartidos en cinco shards de pesos, con la cabeza de salida no atada en W8 sin rotar y embeddings, patch embedding y normalizaciones en BF16.

La relevancia de esta ficha radica en que se trata de una cuantización experimental con requisitos de carga muy específicos: no basta con desempaquetar los pesos, sino que el loader debe aplicar las transformaciones de entrada definidas en `quantization_config.transform_config` exactamente una vez. Además, la ruta de evaluación utilizada descomprime los pesos a BF16 en tiempo de ejecución, por lo que el consumo de memoria real supera el tamaño en disco. No se trata de una conversión de la versión INT4 QAT de Meta, sino de una cuantización propia sobre el modelo BF16.

El modelo está orientado a cargas conversacionales multimodales (imagen y texto) y se distribuye bajo licencia Apache 2.0, con una política de uso adicional en el repositorio. No se han publicado datos sobre idiomas soportados ni sobre motores de serving optimizados verificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base multimodal de tipo transformer, detalles no especificados en la informacion proporcionada) |
| Parametros totales | 30B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (la calibracion uso secuencias de hasta 4.096 tokens, pero no se confirma como contexto maximo) |
| Tipos de cuantizacion | W4A16-HGPTQ: pesos simetricos W4 con grupos de 64, activaciones en 16 bits, rotaciones Walsh-Hadamard en linea de 64; cabeza de salida no atada en W8 con grupos de 64 sin rotar; embeddings, patch embedding y normas en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con politica de uso adicional en USAGE_POLICY.md) |
| Formato de pesos | safetensors (compressed-tensors, GPTQ, 4-bit); 5 shards, 18,48 GB en disco |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (tipo de transformer, atencion, capas, etc.). Lo que si se especifica es el esquema de cuantizacion aplicado: 416 proyecciones de texto y 303 proyecciones de vision usan W4 simetrico con grupos de 64 pesos, orden de activacion estatico y rotaciones Walsh-Hadamard en linea de 64 elementos sobre la entrada. La cabeza de salida no atada emplea grupos W8 de 64 sin rotar, y los embeddings de tokens, el patch embedding y las normalizaciones permanecen en BF16. Se incluye el procesador nativo y la plantilla de chat, pero no el asistente especulativo separado.

La calibracion se realizo con 984 secuencias de texto retenidas de 999 solicitadas (`calib-cascade-v1`, hasta 4.096 tokens) y con imagenes del conjunto `vision-calib-v2`. La evaluacion se llevo a cabo con `warp_quant.hadamard_gptq.load_quant_model_with_transforms` en warp34-quant-lab (commit `1ef80d4`) junto con Transformers `71c2a8c1`. Es importante senalar que esa ruta de evaluacion descomprime los pesos a BF16, de modo que la memoria en tiempo de ejecucion supera el tamano en disco. No se han verificado motores de serving optimizados para este formato.

## Capacidades

- Generacion de texto conversacional en formato multimodal (entrada de imagen y texto, salida de texto).
- Comprension de imagenes: el pipeline declarado es `image-text-to-text`, con 303 proyecciones de vision cuantizadas.
- Conversacion multi-turno mediante la plantilla de chat incluida en el repositorio.
- Procesamiento de imagenes con el procesador nativo incluido.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, audio u otras capacidades especiales.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente conversacional con imagenes: el modelo puede mantener dialogos multi-turno donde el usuario adjunta imagenes y formula preguntas, usando la plantilla de chat y el procesador nativos incluidos en el repositorio. Es adecuado para prototipos de asistencia visual siempre que se use un loader compatible con las transformaciones de entrada.
- Descripcion y analisis de imagenes en entornos de investigacion: con 303 proyecciones de vision cuantizadas y una fidelidad medida de coseno 0,9751 en el encoder, el modelo sirve para experimentos de captioning o respuesta visual a pregunta (VQA) donde se acepte una ligera perdida de fidelidad frente al BF16.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye `fidelity.json` y `rot_receipt.json` con desgloses por dominio y ajustes de cuantizacion, lo que lo convierte en un caso de estudio para investigar PTQ con rotaciones Hadamard y grupos de 64 pesos.
- Prototipado de pipelines multimodales en local: al ocupar 18,48 GB en disco, puede desplegarse en estaciones de trabajo con GPU de 24 GB o superiores para pruebas de concepto, teniendo en cuenta que la ruta de evaluacion conocida descomprime a BF16 y aumenta el consumo de memoria.
- Generacion de descripciones accesibles de imagenes: el modelo puede producir texto descriptivo a partir de imagenes en flujos de accesibilidad, con la advertencia de que no se han publicado benchmarks de precision en tareas concretas.
- Integracion en aplicaciones de chat con soporte visual: mediante la plantilla de chat incluida se puede construir una interfaz conversacional que acepte imagenes y texto, aunque no se ha verificado el rendimiento con motores de serving optimizados como vLLM o TGI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Lo que si se proporciona son metricas de fidelidad teacher-forced frente al modelo BF16, que son comparaciones de distribucion y no puntuaciones de precision en tareas:

| Split de texto | Tokens | PPL BF16 | PPL W4A16 | Cambio | KL medio | KL ponderado |
|---|---:|---:|---:|---:|---:|---:|
| probe-v4 | 860.717 | 5,3433 | 5,3529 | +0,180% | 0,043715 | 0,026656 |
| probe-guard | 29.731 | 106,5808 | 106,9921 | +0,386% | 0,041461 | 0,028533 |

| Split de vision | Imagenes | Tokens de respuesta | Coseno del encoder | KL medio extremo a extremo | Acuerdo Top-1 |
|---|---:|---:|---:|---:|---:|
| vision-probe-v2 | 96 | 241 | 0,9751 | 0,03794 | 97,51% |
| vision-guard-v2 | 48 | 136 | 0,9788 | 0,00736 | 97,79% |

## Requisitos de hardware

- Tamano en disco: 18,48 GB en cinco shards de safetensors.
- VRAM estimada para inferencia: no disponible de forma verificada. La ruta de evaluacion conocida descomprime los pesos a BF16 en tiempo de ejecucion, por lo que la memoria real supera el tamano en disco; con un modelo base de 30B en BF16 se requeririan del orden de 60 GB o mas, aunque este dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: no disponible. Por el tamano del modelo base (30B) y la descompresion a BF16 de la ruta de evaluacion, serian necesarias GPU de clase A100/H100 de 80 GB o configuraciones multi-GPU; no se confirma que quepa en GPU de consumo.
- Opciones de despliegue: el loader de referencia es `warp_quant.hadamard_gptq.load_quant_model_with_transforms` en warp34-quant-lab (commit `1ef80d4`) con Transformers `71c2a8c1`. No se han verificado motores de serving optimizados (vLLM, llama.cpp, Ollama, TGI, etc.).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-W4A16-HGPTQ (este) | 30B (no verificado) | No disponible | W4A16-HGPTQ, safetensors | Apache 2.0 | Cuantizacion PTQ experimental con rotaciones Hadamard; requiere loader especifico |
| Muse-Glimmer-1.5-30B (BF16, Meta) | 30B (no verificado) | No disponible | BF16 | Apache 2.0 | Modelo base de referencia; mayor fidelidad, mayor huella de memoria |
| Version INT4 QAT de Meta | No disponible | No disponible | INT4 QAT | No disponible | Mencionada en la model card como distinta de esta cuantizacion; no se dispone de mas datos |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Requisito critico de carga: es imprescindible usar un loader que aplique las transformaciones de entrada de `quantization_config.transform_config` exactamente una vez; desempaquetar los pesos no es suficiente y produce resultados incorrectos.
- La ruta de evaluacion conocida descomprime los pesos a BF16, por lo que el consumo de memoria en tiempo de ejecucion supera el tamano en disco (18,48 GB).
- No se han verificado motores de serving optimizados; el despliegue en produccion con vLLM, TGI u otros no esta confirmado.
- No es una conversion de la version INT4 QAT de Meta, sino una cuantizacion post-entrenamiento propia; los resultados pueden diferir de la version oficial cuantizada.
- Las metricas publicadas son de fidelidad de distribucion (KL, perplejidad, acuerdo Top-1), no de precision en tareas; no hay benchmarks de MMLU, HumanEval, GSM8K ni similares.
- El asistente especulativo separado no esta incluido en el repositorio.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto.
- La licencia es Apache 2.0, pero existe una politica de uso adicional en `USAGE_POLICY.md` que debe revisarse antes de uso comercial.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nchapman/Muse-Glimmer-1.5-30B-W4A16-HGPTQ
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B (revision `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa`)
- Licencia: LICENSE (en el repositorio)
- Politica de uso: USAGE_POLICY.md (en el repositorio)
- Metricas de fidelidad: fidelity.json (en el repositorio)
- Ajustes de cuantizacion: rot_receipt.json (en el repositorio)
- Repositorio de evaluacion: warp34-quant-lab (commit `1ef80d4`), funcion `warp_quant.hadamard_gptq.load_quant_model_with_transforms`
- Transformers: commit `71c2a8c1`
