# mradermacher/FinReason-Qwen2.5-1.5B-R1-GGUF

## Resumen

FinReason-Qwen2.5-1.5B-R1-GGUF es la version cuantizada en formato GGUF del modelo FinReason-Qwen2.5-1.5B-R1, un modelo de lenguaje de 1.500 millones de parametros derivado de Qwen2.5 y ajustado mediante LoRA para razonamiento financiero con cadenas de pensamiento (chain-of-thought) al estilo de DeepSeek-R1. Lo publica el usuario mradermacher, que genera cuantizaciones estaticas de modelos existentes; el modelo base es gitmoney313/FinReason-Qwen2.5-1.5B-R1.

El modelo esta especializado en finanzas y finanzas cuantitativas, y su entrenamiento se apoya en el dataset gitmoney313/financial-reasoning-cot-r1. La relevancia practica de esta publicacion reside en que ofrece el modelo en una amplia gama de cuantizaciones GGUF (desde Q2_K de 0,8 GB hasta f16 de 3,2 GB), lo que permite ejecutarlo en hardware muy modesto, incluidos portatiles sin GPU dedicada, mediante llama.cpp u Ollama.

Es un modelo solo en ingles, con licencia Apache 2.0, pensado para tareas de razonamiento financiero en entornos con recursos limitados mas que para uso generalista de alta capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5, ajuste LoRA fusionado) |
| Parametros totales | 1.500 millones (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5, un transformer denso de 1.500 millones de parametros. Sobre ese modelo base se aplico un ajuste fino con LoRA orientado a razonamiento financiero y chain-of-thought, inspirado en el estilo de DeepSeek-R1, y posteriormente los adaptadores se fusionaron en los pesos (tag "merged"). El dataset de entrenamiento declarado es gitmoney313/financial-reasoning-cot-r1, orientado a razonamiento financiero con cadenas de pensamiento.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card de esta publicacion corresponde a la cuantizacion de mradermacher, que no documenta el proceso de entrenamiento del modelo base. Las cuantizaciones son estaticas (quantize_version 2, output_tensor_quantised 1); el autor indica que no hay cuantizaciones ponderadas o con imatrix disponibles en el momento de la publicacion.

## Capacidades

- Generacion de texto y razonamiento financiero con cadenas de pensamiento (chain-of-thought), con etiquetas think al estilo DeepSeek-R1.
- Razonamiento cuantitativo y analisis financiero en ingles.
- Conversacion multi-turno (tag "conversational").
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Capacidades de codigo, matematicas generales, tool calling o agentes: no documentadas especificamente en la informacion disponible, aunque hereda las capacidades base de Qwen2.5.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Analisis financiero asistido en local: el modelo puede generar explicaciones paso a paso sobre ratios financieros, valoraciones o estados contables en ingles, ejecutandose en un portatil con la cuantizacion Q4_K_M (1,1 GB) mediante llama.cpp.
- Prototipado de asistentes de razonamiento financiero: util para desarrolladores que quieran validar pipelines de chain-of-thought financiero antes de escalar a modelos mayores, gracias a su bajo coste de inferencia.
- Educacion y formacion financiera: generacion de explicaciones razonadas sobre conceptos de finanzas cuantitativas, con la traza de razonamiento visible para fines didacticos.
- Clasificacion y extraccion de informacion financiera en ingles: procesamiento de informes o noticias financieras en entornos sin GPU dedicada, aprovechando las cuantizaciones Q4_K_S o Q5_K_M.
- Evaluacion comparativa de cuantizaciones: el amplio rango de quants (de Q2_K a f16) permite medir el impacto de la cuantizacion en la calidad del razonamiento financiero en un modelo pequeno.
- Despliegue en entornos con restricciones de memoria: integracion en aplicaciones de escritorio o edge con Ollama o llama.cpp usando Q3_K_M (0,9 GB) o IQ4_XS (1,0 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB segun cuantizacion (Q4_K_M ocupa 1,1 GB en disco; Q8_0, 1,7 GB; f16, 3,2 GB), mas el espacio para la ventana de contexto.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con memoria compartida. Tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual e incluso en CPU con RAM suficiente.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base es compatible con transformers y endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| FinReason-Qwen2.5-1.5B-R1 (este) | 1,5B | No disponible | Razonamiento financiero (en) | Apache 2.0 | GGUF |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (segun documentacion de Qwen2.5) | Uso general, multilingue | Apache 2.0 | Safetensors, GGUF |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | 32.768 tokens (segun documentacion de DeepSeek) | Razonamiento general | MIT | Safetensors, GGUF |

Nota: los datos de contexto de los modelos comparables provienen de su documentacion publica general y no de la informacion proporcionada en esta busqueda; verifiquelos antes de usarlos en produccion. No se dispone de comparativas de rendimiento entre estos modelos en la informacion disponible.

## Limitaciones y advertencias

- Modelo solo en ingles: no soporta castellano ni otros idiomas segun la model card.
- Tamano reducido (1,5B): capacidad de razonamiento limitada en comparacion con modelos mayores; riesgo elevado de alucinacion en cuestiones financieras complejas.
- Especializado en finanzas: su rendimiento en tareas generales puede ser inferior al del Qwen2.5 base sin ajustar.
- No debe usarse como fuente de asesoramiento financiero real sin verificacion humana.
- Las cuantizaciones de baja precision (Q2_K, Q3_K) degradan la calidad del razonamiento; el autor recomienda Q4_K_S o Q4_K_M como equilibrio rapido y de calidad.
- No hay cuantizaciones ponderadas o imatrix disponibles en el momento de la publicacion.
- El recuento de parametros no esta verificado; no se debe inferir el tamano de los pesos ni la VRAM a partir de el.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria ni evidencia publica de calidad.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/FinReason-Qwen2.5-1.5B-R1-GGUF
- Modelo base: https://huggingface.co/gitmoney313/FinReason-Qwen2.5-1.5B-R1
- Dataset de entrenamiento: https://huggingface.co/datasets/gitmoney313/financial-reasoning-cot-r1
- Lista de descargas y vision general: https://hf.tst.eu/model#FinReason-Qwen2.5-1.5B-R1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
