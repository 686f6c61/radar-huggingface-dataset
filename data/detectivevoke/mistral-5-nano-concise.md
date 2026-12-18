# detectivevoke/Mistral-5-Nano-Concise

## Resumen

Mistral-5-Nano-Concise es un ajuste fino (fine-tune) del modelo Mistral 5 Nano (`NemoChonk-Nano-95B-A7B-Preview`), desarrollado por el usuario detectivevoke. Su objetivo es reducir la verbosidad del razonamiento interno del modelo base sin degradar la precision en tareas de codigo, matematicas y uso de herramientas. El modelo mantiene la misma arquitectura y pesos troncales del original, pero ha sido entrenado con DPO (Direct Preference Optimization) sobre pares de respuestas generadas por el propio modelo, priorizando cadenas de pensamiento mas cortas.

La relevancia de este ajuste radica en la eficiencia computacional: reduce el numero de tokens generados en un 63% en HumanEval, un 39% en GSM8K y un 52% en llamadas a herramientas, manteniendo la precision dentro del margen de ruido estadistico. Esto se traduce en menor latencia, menor coste por consulta y mayor throughput en despliegues de produccion, especialmente en entornos con limites de tokens o presupuestos ajustados.

El modelo se distribuye en el formato nativo de Mistral (`consolidated-*.safetensors`, `params.json`, `tekken.json`), con los expertos enrutados en MXFP4 y el tronco en BF16. Requiere el build de vLLM de Mistral 5 para su despliegue y esta pensado para ejecutarse en una unica GPU H200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) derivada de NemoChonk-Nano-95B-A7B-Preview |
| Parametros totales | 95B (segun el nombre del modelo base) |
| Parametros activos | 7B (segun el nombre del modelo base, sufijo A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 en expertos enrutados; BF16 en tronco; GGUF disponible en repo separado |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (MIT modificada) |
| Formato de pesos | safetensors (formato nativo Mistral: `consolidated-*.safetensors`, `params.json`, `tekken.json`); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `NemoChonk-Nano-95B-A7B-Preview`, un transformer MoE con 95B parametros totales y 7B activos por token. Los expertos enrutados se mantienen en MXFP4, mientras que el tronco se carga en BF16 (en lugar del FP8 del base) para preservar los cambios introducidos por el fine-tune, lo que implica un consumo de memoria ligeramente superior al modelo original.

El entrenamiento se realizo en cuatro fases: primero, el modelo base respondio 4.800 preguntas cuatro veces cada una, cubriendo GSM8K-train y MATH para matematicas, MBPP y LeetCode para codigo, y ToolACE para llamadas a herramientas. Ninguna pregunta de HumanEval, GSM8K-test ni MATH-500 fue utilizada. Segundo, todas las respuestas se evaluaron automaticamente (ejecucion de codigo contra tests, comparacion de resultados matematicos, comparacion de llamadas esperadas). Tercero, se construyeron 2.698 pares de preferencia, prefiriendo la respuesta correcta mas corta sobre una correcta mucho mas larga (al menos 1,4x y 40 tokens mas) o sobre una incorrecta; 225 pares de preguntas separadas se reservaron como conjunto de validacion. Cuarto, se aplico DPO con LoRA (rango 32, beta 0,1, con un pequeno termino SFT sobre las respuestas preferidas), deteniendose en el paso 30, momento en el que el conjunto de validacion preferia la respuesta corta el 94,7% de las veces. Finalmente, el LoRA se fusiono en los pesos. Todo el texto de entrenamiento fue generado por el propio modelo.

## Capacidades

- Generacion de texto con modo de razonamiento (las etiquetas think se devuelven en `message.reasoning`).
- Razonamiento matematico y resolucion de problemas (evaluado en GSM8K).
- Generacion y ejecucion de codigo (evaluado en HumanEval).
- Llamadas a herramientas (tool calling / function calling) con parser nativo de Mistral.
- Soporte de agentes y razonamiento multi-paso mediante `reasoning_effort` configurable.
- Decodificacion especulativa con MTP (Multi-Token Prediction) y 3 tokens especulativos.
- Cadenas de pensamiento concisas: el razonamiento interno se presenta como notas telegraficas, mientras que las respuestas finales mantienen su longitud y estilo normales.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con llamadas a herramientas para consultar bases de datos o sistemas de ticketing, reduciendo un 52% los tokens dedicados a tool calls, lo que abarata el coste por interaccion en produccion.
- Generacion de codigo en pipelines de CI/CD: con soporte de tool calling y un 63% menos de tokens en HumanEval, el modelo es adecuado para revisiones de codigo automatizadas, generacion de tests y correccion de errores donde la latencia y el coste por token son criticos.
- Asistentes de razonamiento matematico: en aplicaciones educativas o de analisis financiero, el modelo reduce un 39% los tokens en GSM8K manteniendo la precision, lo que permite servir mas consultas por GPU.
- Agentes autonomos multi-paso: la combinacion de tool calling, `reasoning_effort` configurable y cadenas de pensamiento concisas lo hace adecuado para agentes que deben encadenar varias herramientas sin agotar el presupuesto de tokens.
- Despliegue en entornos con limites estrictos de tokens: aplicaciones con cuotas de tokens por usuario o por peticion se benefician directamente de la reduccion del 39-63% en tokens de razonamiento.
- Servicios de inferencia de alto throughput: al reducir la longitud media de las cadenas de pensamiento (de 1.487 a 674 caracteres en HumanEval), el modelo permite mayor concurrencia por GPU en despliegues con vLLM.
- Evaluacion comparativa de tecnicas de eficiencia: util como referencia para investigar DPO aplicado a compresion de cadenas de pensamiento en modelos MoE.

## Benchmarks y rendimiento

Los resultados provienen de la model card del autor. Ambos modelos se ejecutaron con el mismo servidor, muestreo recomendado (temperatura 1.0, top_p 1.0, min_p 0.005), `reasoning_effort: high` y dos semillas por evaluacion. La linea base es el modelo sin ajustar con el mismo tronco en BF16.

| Benchmark | Base: correctas | Concise: correctas | Base: tokens | Concise: tokens | Cambio en tokens |
|---|---|---|---|---|---|
| HumanEval (164) | 159,5 | 158,0 | 182.944 | 68.641 | -63% |
| GSM8K (250 preguntas) | 244,5 | 243,0 | 92.459 | 56.190 | -39% |
| Tool calls, exact match (200) | 165,0 | 166,0 | — | — | — |
| Tool calls, herramienta correcta (200) | 186,0 | 189,0 | — | — | — |
| Preguntas sin llamada resueltas sin herramienta (50) | 37,5 | 39,0 | — | — | — |
| Conjunto de tool calls, total 250 | — | — | 84.406 | 40.579 | -52% |

Las puntuaciones son la media de dos semillas. La precision varia uno o dos puntos entre semillas en ambos modelos, por lo que las diferencias observadas estan dentro del ruido. Las llamadas a herramientas se evaluaron sobre 250 preguntas de ToolACE no utilizadas en entrenamiento. Ninguno de los dos modelos produjo JSON invalido.

Cambios observados: la mediana del razonamiento en HumanEval baja de 1.487 a 674 caracteres, mientras que las respuestas finales mantienen la misma longitud. El razonamiento interno se presenta como notas recortadas que eliminan palabras de relleno; las respuestas finales se leen con normalidad.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base con tronco FP8 cabe en una H200; esta version, con tronco en BF16, requiere ligeramente mas memoria, pero el autor indica que se ejecuta en una unica H200 (141 GB de HBM3e).
- GPU recomendadas: H200 (unica GPU, segun el autor). No se especifican otras configuraciones.
- Cabe en GPU de consumo: no disponible; con 95B parametros totales y 7B activos, el peso completo en MXFP4/BF16 supera ampliamente la VRAM de GPUs consumer. Existe una version GGUF para llama.cpp que podria permitir despliegues con cuantizacion agresiva, pero no se proporcionan requisitos concretos.
- Opciones de despliegue: vLLM con el build de Mistral 5 (comando de ejemplo en la model card con `--tokenizer-mode mistral`, `--config-format mistral`, `--load-format mistral`, `--reasoning-parser mistral`, `--tool-call-parser mistral`, `--enable-auto-tool-choice` y decodificacion especulativa MTP con 3 tokens). Para llama.cpp, usar el repo GGUF separado.
- Latencia y throughput estimados: no disponibles numericamente. La reduccion del 39-63% en tokens de razonamiento implica una mejora proporcional en latencia y throughput, pero no se publican cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-5-Nano-Concise | 95B totales / 7B activos (MoE) | no disponible | HumanEval 158,0; GSM8K 243,0; -63% tokens en HumanEval | Mistral 5 Ecosystem Open-Weight License | Hugging Face (repo principal + GGUF) |
| Mistral 5 Nano (base: NemoChonk-Nano-95B-A7B-Preview) | 95B totales / 7B activos (MoE) | no disponible | HumanEval 159,5; GSM8K 244,5; tokens base | Mistral 5 Ecosystem Open-Weight License | Hugging Face |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa directa disponible en la informacion proporcionada es frente al modelo base, que comparte arquitectura, tamano y licencia. No se dispone de datos de benchmarks frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada.
- Riesgo de alucinacion: no se evalua explicitamente; el modelo hereda el comportamiento del base y el ajuste solo modifica la longitud del razonamiento, no la verificacion factual.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada.
- Restricciones de licencia: se distribuye bajo la Mistral 5 Ecosystem Open-Weight License (MIT modificada). Es necesario revisar `LICENSE.md` para conocer las condiciones exactas de uso comercial y la obligacion de atribucion (2026 - Mistral).
- El tronco se carga en BF16 en lugar de FP8, lo que incrementa el consumo de memoria respecto al modelo base.
- Requiere el build especifico de vLLM para Mistral 5; no es compatible con versiones genericas de vLLM sin los flags de formato Mistral.
- El ajuste se entreno unicamente con datos generados por el propio modelo y en dominios concretos (matematicas, codigo, tool calls); su comportamiento fuera de esos dominios no esta documentado.
- Las diferencias de precision frente al base estan dentro del ruido estadistico (variacion de 1-2 puntos entre semillas), por lo que no debe interpretarse como una mejora de precision.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/detectivevoke/Mistral-5-Nano-Concise
- Repositorio GGUF: https://huggingface.co/detectivevoke/Mistral-5-Nano-Concise-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: `LICENSE.md` en el repositorio principal
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
