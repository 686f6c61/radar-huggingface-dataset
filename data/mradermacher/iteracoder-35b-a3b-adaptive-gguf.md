# mradermacher/IteraCoder-35B-A3B-Adaptive-GGUF

## Resumen

IteraCoder-35B-A3B-Adaptive-GGUF es una coleccion de cuantizaciones estaticas en formato GGUF del modelo IteraCoder-35B-A3B-Adaptive, publicado por el usuario mradermacher en Hugging Face. El modelo base, alojado en el repositorio IteraCompute/IteraCoder-35B-A3B-Adaptive, es un modelo de lenguaje de arquitectura MoE (Mixture of Experts) con 35.505.251.456 parametros totales y, segun la nomenclatura "A3B", aproximadamente 3.000 millones de parametros activos por token. Esta orientado a tareas de generacion de codigo y conversacion, a juzgar por su nombre y su etiqueta "conversational".

El repositorio ofrece unicamente pesos cuantizados en GGUF, lo que permite ejecutar el modelo en hardware de consumo mediante llama.cpp, Ollama o motores compatibles con GGUF, sin necesidad de GPUs de datacenter. El tamano del repositorio (153,6 GB) refleja la inclusion de multiples niveles de cuantizacion, desde x-f16 hasta Q2_K, pasando por Q3, Q4, Q5, Q6, Q8 e IQ4_XS.

La relevancia de esta ficha radica en que el modelo base no dispone de model card publica con detalles de entrenamiento, licencia o idiomas, por lo que la informacion disponible se limita a los metadatos del Hub y a la lista de cuantizaciones generadas. Cualquier evaluacion en produccion deberia complementarse con pruebas propias sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), inferida por la nomenclatura "A3B"; detalles no disponibles |
| Parametros totales | 35.505.251.456 (aproximadamente 35,5B) |
| Parametros activos | Aproximadamente 3B (inferido del sufijo "A3B"); no confirmado en la model card |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas generadas con quantize_version 2, convert_type hf) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base mas alla de lo que sugiere su nombre: un transformer con mezcla de expertos (MoE) de aproximadamente 35,5B parametros totales y unos 3B activos por token. El repositorio de mradermacher es exclusivamente un espacio de cuantizacion: no contiene codigo de entrenamiento, dataset, hiperparametros ni detalles de RLHF o DPO.

El proceso de conversion indica que los pesos originales estaban en formato Hugging Face (convert_type: hf) y se transformaron a GGUF con quantize_version 2. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y conversacion multi-turno (etiqueta "conversational" en el Hub).
- Generacion de codigo, inferida por el nombre "IteraCoder"; no confirmada en documentacion.
- Razonamiento y matematicas: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Asistente de programacion en local: el modelo puede desplegarse con llama.cpp u Ollama en una estacion de trabajo con GPU de consumo, permitiendo autocompletado y generacion de codigo sin enviar datos a la nube, gracias a las cuantizaciones Q4_K_M o Q5_K_M que reducen el peso a un rango manejable.
- Chat conversacional con contexto moderado: la etiqueta "conversational" sugiere uso en dialogos multi-turno; conviene validar la ventana de contexto real antes de integrarlo en atencion al cliente.
- Prototipado rapido de agentes: al ser un MoE con pocos parametros activos, la latencia por token es menor que la de un modelo denso de 35B, lo que favorece iteraciones rapidas en pipelines de agentes.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye 12 variantes, lo que permite medir el impacto de Q2_K frente a Q8_0 en calidad y velocidad sobre el mismo modelo base.
- Despliegue en entornos con VRAM limitada: las variantes Q3_K_S y Q2_K permiten ejecutar el modelo en GPUs de 16-24 GB, aunque con perdida de calidad.
- Fine-tuning posterior sobre GGUF: no es un caso directo, pero las cuantizaciones x-f16 pueden servir como referencia para validar la fidelidad de pesos antes de un ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 70 GB en x-f16 (35,5B x 2 bytes), unos 20-22 GB en Q4_K_M, unos 13-15 GB en Q3_K_M y unos 10-12 GB en Q2_K. Estimaciones basadas en el numero de parametros; no confirmadas por el autor.
- GPU recomendadas: A100 80 GB o H100 para x-f16 y Q8_0; RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; RTX 3090 (24 GB) para Q4_K_M; GPUs de 16 GB para Q3_K_M con margen ajustado.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y, con cuantizaciones bajas, en GPUs de 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput estimados: no disponibles. Al ser MoE con aproximadamente 3B activos, se espera un throughput superior al de un denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| IteraCoder-35B-A3B-Adaptive-GGUF | 35,5B totales / ~3B activos | No disponible | No disponible | GGUF | Hugging Face |
| Qwen2.5-Coder-32B (referencia) | 32B densos | 128K | Apache 2.0 | safetensors, GGUF | Hugging Face |
| DeepSeek-Coder-V2-Lite (referencia) | 16B totales / 2,4B activos | 128K | MIT | safetensors, GGUF | Hugging Face |
| Mixtral 8x7B (referencia) | 46,7B totales / 12,9B activos | 32K | Apache 2.0 | safetensors, GGUF | Hugging Face |

La comparativa es orientativa: no hay datos publicados de rendimiento del modelo IteraCoder que permitan establecer una comparacion cuantitativa con los modelos de referencia.

## Limitaciones y advertencias

- No se dispone de model card del modelo base con sesgos conocidos, datos de entrenamiento ni evaluaciones de seguridad.
- Riesgo de alucinacion: no evaluado; al no haber benchmarks publicados, no puede descartarse.
- Limitaciones de contexto e idioma: desconocidas; la ausencia de la lista de idiomas impide confirmar soporte multilingue.
- Restricciones de licencia: la licencia no esta declarada en el Hub, por lo que no puede asumirse uso comercial sin consultar al autor del modelo base (IteraCompute).
- Las cuantizaciones Q2_K y Q3_K_S degradan la calidad de forma notable; para produccion se recomienda Q4_K_M o superior.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- La fecha de creacion (2026-12-21) y el autor de cuantizacion (mradermacher) sugieren un modelo reciente y poco probado; conviene realizar pruebas propias antes de adoptarlo.
- No se ha verificado que el modelo base sea compatible con tool calling ni con agentes; no asumirlo sin pruebas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/IteraCoder-35B-A3B-Adaptive-GGUF
- Modelo base: https://huggingface.co/IteraCompute/IteraCoder-35B-A3B-Adaptive
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
