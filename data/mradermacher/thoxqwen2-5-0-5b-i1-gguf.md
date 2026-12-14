# mradermacher/ThoxQwen2.5-0.5B-i1-GGUF

## Resumen

ThoxQwen2.5-0.5B-i1-GGUF es una coleccion de cuantizaciones en formato GGUF, generadas con metodo imatrix (i1), del modelo ThoxQwen2.5-0.5B de Thox-ai. Se trata de un modelo de 494 millones de parametros derivado de la familia Qwen2.5, afinado mediante SFT sobre el dataset Thox-ai/thox-factory-sft-v5 y orientado a despliegue en dispositivo (on-device), edge y entornos local-first. La cuantizacion la firma mradermacher, un conocido generador de GGUF de la comunidad.

El modelo base esta pensado para ejecucion local en hardware modesto, con especial enfasis en escenarios de inferencia en el borde y en integracion con Ollama. Al estar cuantizado con imatrix, se ofrecen variantes desde IQ1_S (0,4 GB) hasta Q6_K (0,6 GB), lo que permite ajustar el equilibrio entre tamano, velocidad y calidad segun las restricciones de memoria del dispositivo.

Su relevancia actual radica en la proliferacion de pipelines de IA local y agentes ligeros que requieren modelos pequenos pero conversacionales, ejecutables en CPU o GPU de consumo. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5; detalles de capas y atencion no disponibles) |
| Parametros totales | 494.032.768 (aproximadamente 0,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF imatrix (i1): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q3_K_S, IQ3_S, IQ3_XS, Q2_K, IQ3_M, IQ4_XS, IQ4_NL, Q4_0, Q3_K_M, Q3_K_L, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1); el modelo base se distribuye en formato transformers/safetensors |

## Arquitectura y entrenamiento

El modelo base es ThoxQwen2.5-0.5B, un modelo de 494 millones de parametros construido sobre la arquitectura Qwen2.5 (transformer denso). No se dispone de informacion detallada sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni sobre el proceso de entrenamiento previo del modelo base.

El modelo ha sido afinado mediante SFT (supervised fine-tuning) sobre el dataset Thox-ai/thox-factory-sft-v5, segun los metadatos de la model card. La model card menciona etiquetas como "sft", "merged" y "wave-c2", lo que sugiere un proceso de fusion de adaptadores o checkpoints, aunque no se detalla la metodologia. No se indica si hubo RLHF, DPO u otras tecnicas de alineacion. Las cuantizaciones i1 se han generado con el metodo imatrix, que emplea una matriz de importancia para reducir el error de cuantizacion en pesos sensibles.

## Capacidades

- Generacion de texto conversacional en ingles (etiqueta "conversational").
- Razonamiento basico y respuesta a instrucciones, derivado del afinado SFT.
- Capacidad de ejecucion local en dispositivos de borde (etiquetas "on-device", "edge", "local-first").
- Compatibilidad con Ollama y con el ecosistema de endpoints compatibles (etiqueta "endpoints_compatible").
- Soporte multilingue limitado al ingles (idioma declarado: en).
- No se documentan capacidades de vision, audio, tool calling, function calling ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Asistente conversacional local en dispositivos de borde: el modelo, con cuantizaciones de 0,4-0,6 GB, puede ejecutarse en Raspberry Pi, moviles o mini-PC para mantener conversaciones en ingles sin conexion, gracias a su tamano reducido y su formato GGUF compatible con llama.cpp.
- Chatbot embebido en aplicaciones de escritorio: integrable via Ollama o llama.cpp para ofrecer asistencia basica en ingles dentro de herramientas locales, con licencia Apache 2.0 que permite redistribucion.
- Prototipado rapido de agentes ligeros: sirve como modelo de prueba en pipelines de desarrollo de agentes antes de escalar a modelos mayores, reduciendo costes de inferencia en fases tempranas.
- Clasificacion y etiquetado de texto en ingles: su tamano permite procesar grandes volumenes de texto en CPU para tareas de categorizacion simple o extraccion de informacion.
- Generacion de respuestas en entornos con recursos limitados: util en escenarios donde no hay GPU disponible y se necesita inferencia en CPU con latencia aceptable.
- Educacion y experimentacion: modelo adecuado para aprender a desplegar modelos GGUF con llama.cpp, probar cuantizaciones imatrix y comparar calidad entre variantes IQ y Q.
- Filtrado de contenido o preprocesamiento en pipelines de datos: como primer eslabon de un pipeline que filtra o resume textos antes de pasarlos a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,4 GB (IQ1_S/IQ2) y 0,6 GB (Q6_K) solo para pesos; con el contexto y overhead de llama.cpp, el consumo real suele situarse entre 0,6 y 1,2 GB segun la cuantizacion y la longitud de contexto.
- GPU recomendadas: cualquier GPU con 1-2 GB de VRAM es suficiente (GTX 1050, RTX 3050, integradas modernas); tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer, incluidas integradas y placas de gama baja.
- Opciones de despliegue: llama.cpp, Ollama (etiqueta "ollama"), y cualquier runtime compatible con GGUF; el modelo base en transformers puede cargarse con la libreria transformers.
- Latencia y throughput estimados: no disponibles; al tratarse de un modelo de 0,5B en GGUF, se espera inferencia en tiempo real en CPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThoxQwen2.5-0.5B-i1-GGUF | 0,5B | no disponible | Apache 2.0 | GGUF (imatrix) | Afinado SFT en ingles, orientado a edge |
| Qwen2.5-0.5B (original) | 0,5B | 32K (segun documentacion de Qwen2.5) | Apache 2.0 | safetensors, GGUF | Modelo base multilingue de Alibaba |
| SmolLM2-360M | 0,36B | 8K (segun documentacion) | Apache 2.0 | safetensors, GGUF | Modelo pequeno de Hugging Face, multilingue |
| Llama-3.2-1B | 1,2B | 128K (segun documentacion) | Llama 3.2 Community License | safetensors, GGUF | Mayor tamano, licencia restrictiva |

Nota: los datos de contexto y benchmarks de los modelos comparables provienen de documentacion publica general y no de la informacion proporcionada; se indican como referencia orientativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al derivar de Qwen2.5 y afinarse en ingles, es probable que herede sesgos del modelo base y del dataset SFT, pero no se documentan.
- Riesgo de alucinacion: alto en modelos de 0,5B; no apto para tareas que requieran precision factual sin verificacion.
- Limitaciones de contexto o idioma: solo ingles declarado; el contexto maximo no esta documentado en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, conviene revisar la licencia del modelo base (Qwen2.5, tambien Apache 2.0).
- Caveats para produccion: las cuantizaciones de baja precision (IQ1, IQ2, Q2_K) degradan notablemente la calidad; para produccion se recomienda Q4_K_M o superior. El modelo no documenta soporte de tool calling ni de agentes, por lo que no debe asumirse. La fecha de creacion (2026-12-14) y el hecho de tener 0 descargas y 0 likes sugieren un modelo poco validado por la comunidad.

## Enlaces

- Hugging Face (cuantizaciones i1): https://huggingface.co/mradermacher/ThoxQwen2.5-0.5B-i1-GGUF
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/ThoxQwen2.5-0.5B-GGUF
- Modelo base: https://huggingface.co/Thox-ai/ThoxQwen2.5-0.5B
- Dataset de SFT: https://huggingface.co/datasets/Thox-ai/thox-factory-sft-v5
- Pagina de resumen del autor: https://hf.tst.eu/model#ThoxQwen2.5-0.5B-i1-GGUF
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
