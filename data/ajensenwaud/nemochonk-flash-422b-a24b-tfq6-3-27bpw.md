# ajensenwaud/NemoChonk-Flash-422B-A24B-TFQ6-3.27bpw

## Resumen

NemoChonk-Flash-422B-A24B-TFQ6-3.27bpw es un paquete cuantizado en formato TFQ6 (TensorFold) del modelo Mistral NemoChonk-Flash-422B-A24B-Preview, publicado por el usuario ajensenwaud. Se trata de un modelo de mezcla de expertos (MoE) de 422.100 millones de parametros totales con aproximadamente 24.000 millones activos por token, disenado para servir inferencia multimodal (texto e imagen) sobre dos estaciones DGX Spark con GPU GB10.

La relevancia del paquete radica en que comprime el modelo original a 3,27 bits por peso (172,5 GB en disco), manteniendo la torre de vision, el drafter MTP para decodificacion especulativa y una ventana de contexto de 1.048.576 tokens. Esto permite ejecutar un modelo de 422B en hardware de escritorio de gama alta con memoria unificada, algo inviable con los pesos en BF16.

El modelo base pertenece a la familia Mistral y se distribuye bajo la licencia Mistral 5 Ecosystem Open-Weight, que es MIT con una clausula adicional para uso comercial a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con atencion lineal (gated delta product) y atencion dispersa MQA; sin RoPE |
| Parametros totales | 422,1B |
| Parametros activos | ~24B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | TFQ6 (3,0 bits/peso en expertos y pesos densos), BF16 (router, normas, embeddings, capa MTP, torre de vision, cabeza de salida), MXFP8 (cabeza de salida recodificada al cargar) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight (MIT con clausula comercial) |
| Formato de pesos | TensorFold TFQ6; config.json tipo shim `mistral5`; tokenizer.json derivado de tekken.json |

## Arquitectura y entrenamiento

El modelo base tiene 52 capas: 40 de atencion lineal mediante gated delta product (estado fijo) y 12 de atencion dispersa MQA con 1 cabeza KV, dimension de cabeza 256 y seleccion top-2.048 de claves mediante un indexer. No utiliza RoPE. Contiene 36 capas MoE con 512 expertos enrutados (top-10) mas un experto compartido, y 4 capas FFN densas. Los expertos se entrenaron en MXFP4. Incluye una capa MTP (multi-token prediction) que actua como drafter para decodificacion especulativa, y una torre de vision estilo Pixtral de 1,7B para entrada de imagen. El vocabulario es de 262.144 tokens.

El paquete TFQ6 conserva la torre de vision y el drafter MTP. La cabeza de salida se almacena en BF16 y el motor la recodifica a MXFP8 al cargar. Segun la model card, la decodificacion especulativa no altera las respuestas: el motor pasa 43 comprobaciones de exactitud en dos Sparks, con respuestas generadas, concurrentes y reanudadas identicas token a token a las generadas sin borrador. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en un contexto de hasta 1.048.576 tokens.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text) mediante torre de vision Pixtral de 1,7B.
- Decodificacion especulativa nativa mediante capa MTP integrada como drafter.
- Atencion lineal con estado fijo en 40 capas, orientada a eficiencia en secuencias largas.
- Atencion dispersa con indexer top-2.048 claves en 12 capas.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos con imagenes: la ventana de 1.048.576 tokens permite procesar libros completos, informes o expedientes con figuras y tablas en una sola pasada, combinando la torre de vision con el contexto largo.
- Atencion al cliente automatizada: conversaciones multi-turno con historial extenso y adjuntos de imagen (capturas, facturas) sin truncar el contexto gracias al millon de tokens.
- Generacion de codigo asistida: el modelo puede integrarse en editores o pipelines de CI/CD para revision de codigo y generacion de parches, aprovechando el contexto largo para incluir repositorios completos.
- Procesamiento de datos cientificos y tecnicos: extraccion y resumen de informacion de articulos con graficos, usando la entrada de imagen y el contexto largo para mantener multiples articulos simultaneamente.
- Despliegue local en hardware de escritorio de gama alta: el paquete de 172,5 GB cabe en dos DGX Spark (GB10) con memoria unificada, lo que permite inferencia privada sin depender de la nube.
- Evaluacion y benchmarking interno: la licencia exime de licencia comercial el testing interno y el benchmarking, por lo que es adecuado para comparativas de calidad frente al modelo BF16 original.
- Servicio de inferencia con decodificacion especulativa: el drafter MTP integrado acelera la generacion en produccion manteniendo exactitud token a token respecto a la generacion sin borrador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente reporta metricas de calidad frente al modelo BF16 original:

| Texto | Perplejidad vs fuente | KL | Acuerdo top-1 |
|---|---:|---:|---:|
| Wikipedia | +10,6 % | 0,132 | 85,7 % |
| Codigo | +12,4 % | 0,130 | 92,9 % |
| Respuestas de chat | - | 0,034 | 94,4 % |

La cabeza de salida en MXFP8 obtiene la misma puntuacion que BF16 en estas filas (KL dentro del 1,1 %). Los numeros de velocidad estan en el README de la receta de despliegue.

## Requisitos de hardware

- VRAM/memoria estimada: 172,5 GB en disco para los pesos TFQ6; se sirve repartido entre dos DGX Spark (GB10).
- GPU recomendadas: dos estaciones DGX Spark con GB10, segun la model card.
- Cabe en GPU consumer: no disponible; el tamano de 172,5 GB excede la VRAM de GPU consumer individuales.
- Opciones de despliegue: motor TensorFold con la receta publicada en https://github.com/ajensenwaud/nemochonk-flash-2dgx. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card remite al README de la receta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-TFQ6-3.27bpw | 422,1B totales / ~24B activos | 1.048.576 | mistral-5-ecosystem-open-weight | Hugging Face (paquete TFQ6) |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422,1B totales / ~24B activos | 1.048.576 | mistral-5-ecosystem-open-weight | Hugging Face (modelo base) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa disponible es con el modelo base BF16 del que deriva: mismo numero de parametros y contexto, pero sin cuantizacion TFQ6. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: +10,6 % de perplejidad en Wikipedia y +12,4 % en codigo frente al BF16 original, con acuerdo top-1 del 85,7 % y 92,9 % respectivamente.
- Requiere el motor TensorFold y la receta especifica de dos DGX Spark; no es un paquete GGUF ni safetensors estandar, lo que limita su portabilidad a otros runtimes.
- Licencia Mistral 5 Ecosystem Open-Weight: si se vende el modelo como servicio o la empresa supera los 1.000 millones de dolares de ingresos anuales, se necesita licencia comercial de Mistral. El testing interno y el benchmarking estan exentos.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingue sin verificacion previa.
- Capacidades de tool calling, agentes y modo thinking no documentadas en la informacion disponible.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria.
- El `config.json` es un shim `mistral5` especifico de TensorFold; no es compatible con cargadores genericos de Hugging Face sin adaptacion.

## Enlaces

- Hugging Face: https://huggingface.co/ajensenwaud/NemoChonk-Flash-422B-A24B-TFQ6-3.27bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Receta de despliegue: https://github.com/ajensenwaud/nemochonk-flash-2dgx
