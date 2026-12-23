# mradermacher/K2-Horizon-32B-GGUF

## Resumen

K2-Horizon-32B-GGUF es la distribucion en formato GGUF del modelo K2-Horizon-32B de IFM, una familia densa de 32B parametros (34.779.304.960 parametros segun los metadatos del Hub) publicada con pesos abiertos bajo licencia Apache 2.0. La ficha corresponde a la cuantizacion realizada por mradermacher, que ofrece el modelo en una bateria de cuantizaciones K-quant e IQ-quants listas para su uso con llama.cpp y motores compatibles con GGUF, ademas de una variante con cuantizacion ponderada por imatrix en un repositorio separado.

El modelo base esta orientado a conversacion y razonamiento en ingles, con datasets de entrenamiento declarados especificos para texto (TxT360-v2), razonamiento sobre codigo (Code-Reasoning), razonamiento matematico (Math-Reasoning) y comportamientos de preentrenamiento (Pretrain-Behaviors). Su relevancia practica radica en que permite ejecutar un modelo de 32B parametros en hardware de consumo mediante cuantizaciones de 13,4 GB (Q2_K) a 37,1 GB (Q8_0), con opciones intermedias recomendadas de 20-25 GB en Q4 y Q5.

La informacion disponible no incluye detalles de arquitectura interna, longitud de contexto, datos de entrenamiento cuantitativos ni resultados de benchmarks; esta ficha se limita a lo documentado en la model card y en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (etiqueta "dense" en la model card; detalles internos no disponibles) |
| Parametros totales | 34.779.304.960 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; versiones ponderadas/imatrix en repositorio i1-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de cuantizacion); el modelo base IFM/K2-Horizon-32B usa formato transformers/safetensors, no disponible en detalle |
| Tamano del repositorio | 238,8 GB |
| Libreria | transformers (metadato del Hub) |
| Modelo base | IFM/K2-Horizon-32B |

## Arquitectura y entrenamiento

La model card identifica el modelo como "dense" y "open-weights", con 34.779.304.960 parametros totales y sin parametros activos diferenciales, lo que descarta una arquitectura MoE. No se documentan el numero de capas, dimensiones ocultas, tipo de atencion ni si emplea tecnicas como decodificacion especulativa o atencion lineal. El repositorio esta etiquetado como "conversational", lo que indica un ajuste orientado a dialogos multi-turno.

Los datasets declarados en la model card son IFM/TxT360-v2 (texto general), IFM/Code-Reasoning (razonamiento sobre codigo), IFM/Math-Reasoning (razonamiento matematico) e IFM/Pretrain-Behaviors (comportamientos de preentrenamiento). No se especifica el numero de tokens de entrenamiento, la composicion porcentual del dataset, ni si se aplicaron fases de RLHF, DPO o similar. La cuantizacion GGUF ha sido generada por mradermacher con quantize_version 2 y output_tensor_quantised 1, a partir de la conversion del modelo base en formato Hugging Face.

## Capacidades

- Generacion de texto conversacional en ingles, con etiqueta "conversational" en el Hub.
- Razonamiento sobre codigo, respaldado por el dataset IFM/Code-Reasoning.
- Razonamiento matematico, respaldado por el dataset IFM/Math-Reasoning.
- Comportamientos de preentrenamiento ajustados (IFM/Pretrain-Behaviors), orientados a instrucciones y dialogos.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible" en el Hub).
- Soporte de cuantizacion GGUF para inferencia local con llama.cpp y derivados.
- Capacidades de tool calling, function calling, agentes, vision, audio o modo de razonamiento explicito: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede gestionar dialogos multi-turno en un equipo de sobremesa usando la cuantizacion Q4_K_M (21,2 GB), que la model card marca como "fast, recommended", sin depender de APIs externas.
- Razonamiento sobre codigo en entornos sin conexion: gracias al entrenamiento declarado con IFM/Code-Reasoning, puede usarse para explicar fragmentos, revisar logica o proponer refactorizaciones en un IDE local con llama.cpp como backend.
- Resolucion de problemas matematicos paso a paso: el dataset IFM/Math-Reasoning sugiere capacidad para problemas de algebra y aritmetica; adecuado para herramientas educativas o de apoyo al estudio en ingles.
- Despliegue en servidores con GPU de gama media: con cuantizaciones Q3_K_M (17,2 GB) o IQ4_XS (19,2 GB) cabe en GPUs de 24 GB, permitiendo servir el modelo a varios usuarios mediante endpoints compatibles.
- Evaluacion y experimentacion en investigacion: al ser Apache 2.0 y con pesos GGUF de distintos tamanos, es util para comparar el impacto de la cuantizacion en calidad (Q2_K frente a Q8_0) en tareas de razonamiento.
- Prototipado de pipelines conversacionales: la etiqueta "endpoints_compatible" y el formato GGUF facilitan integrarlo en servicios que exponen una API compatible con OpenAI para pruebas internas.
- Distribucion en estaciones de trabajo sin GPU dedicada: la cuantizacion Q2_K (13,4 GB) permite ejecucion en CPU con llama.cpp, aunque con perdida de calidad respecto a Q4 o superiores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache): Q2_K 13,4 GB; Q3_K_S 15,6 GB; Q3_K_M 17,2 GB; Q3_K_L 18,6 GB; IQ4_XS 19,2 GB; Q4_K_S 20,1 GB; Q4_K_M 21,2 GB; Q5_K_S 24,2 GB; Q5_K_M 24,8 GB; Q6_K 28,6 GB; Q8_0 37,1 GB.
- GPU recomendadas: Q4_K_M y Q5_K_M encajan en GPUs de 24 GB (RTX 4090, RTX 3090, A10G); Q6_K y Q8_0 requieren 32-40 GB (A100 40 GB, L40S, H100 si se busca margen para contexto largo).
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizaciones Q4 y Q5; en GPUs de 16 GB solo con Q3_K_S o Q2_K y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; la etiqueta "endpoints_compatible" sugiere uso con servidores de endpoints tipo llama.cpp server. vLLM y TGI no soportan GGUF de forma nativa, por lo que habria que usar el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| K2-Horizon-32B-GGUF (este) | 34,78B densos | No disponible | Apache 2.0 | GGUF | Cuantizaciones de 13,4 a 37,1 GB; solo ingles |
| IFM/K2-Horizon-32B (base) | 34,78B densos | No disponible | Apache 2.0 | transformers/safetensors | Modelo original sin cuantizar; requiere mas VRAM |
| Alternativas de ~32B densos | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de informacion sobre modelos comparables en la busqueda proporcionada; no se incluyen cifras de rendimiento ni comparativas de benchmarks.

## Limitaciones y advertencias

- Solo soporta ingles segun el metadato de idiomas; no se garantiza calidad en castellano ni en otros idiomas.
- La longitud de contexto no esta documentada, por lo que no se puede planificar el uso en tareas de contexto largo sin verificacion previa.
- No hay benchmarks publicados; el rendimiento real en codigo, matematicas y razonamiento no esta verificado de forma independiente.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mecanismos de mitigacion ni tasas de error.
- Las cuantizaciones Q2_K y Q3_K_M tienen advertencias explicitas de calidad en la model card ("lower quality" en Q3_K_M); para produccion se recomienda Q4_K_M o superior.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales de uso aceptable del modelo base IFM/K2-Horizon-32B.
- El repositorio ocupa 238,8 GB por incluir todas las cuantizaciones; la descarga completa no es necesaria, solo el archivo GGUF elegido.
- No se documentan sesgos conocidos ni evaluaciones de seguridad del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/K2-Horizon-32B-GGUF
- Modelo base: https://huggingface.co/IFM/K2-Horizon-32B
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/K2-Horizon-32B-i1-GGUF
- Vista general de cuantizaciones: https://hf.tst.eu/model#K2-Horizon-32B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion (mradermacher): https://huggingface.co/mradermacher/model_requests
- Empresa patrocinadora: https://www.nethype.de/
