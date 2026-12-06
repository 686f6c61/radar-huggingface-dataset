# mradermacher/Ornith1.0-9B-3MPER0RR-abliterated-GGUF

## Resumen

Ornith1.0-9B-3MPER0RR-abliterated-GGUF es la distribucion en formato GGUF del modelo Ornith1.0-9B-3MPER0RR-abliterated, publicada por el cuantizador mradermacher. El modelo original, desarrollado por el usuario 3MPER0RR, es un transformer causal de 8.953.803.264 parametros (aproximadamente 9B) orientado a generacion de texto conversacional. La version "abliterated" indica que se ha aplicado una tecnica de ablacion de direcciones de rechazo en el espacio de activaciones, que elimina o atenua la tendencia del modelo a negarse a responder determinadas peticiones.

Esta ficha cubre exclusivamente el repositorio GGUF, que ofrece 12 variantes de cuantizacion estatica (desde Q2_K hasta f16) generadas con llama.cpp. El objetivo del repositorio es facilitar el despliegue local del modelo en hardware de consumo mediante llama.cpp, Ollama o cualquier runtime compatible con GGUF. La licencia es MIT tanto para el modelo base como para esta distribucion.

La relevancia de esta publicacion es practica: permite ejecutar un modelo de ~9B parametros en GPUs de consumo con cuantizaciones Q4 que ocupan entre 5,5 y 5,7 GB. No obstante, la informacion tecnica disponible es limitada: el repositorio no incluye model card detallada del modelo original, no documenta la longitud de contexto, la composicion del dataset de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (segun tags de transformers; detalles no disponibles) |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal de ~8,95B parametros, segun el recuento de safetensors del repositorio original. No se dispone de informacion publica sobre el numero de capas, dimensiones ocultas, mecanismo de atencion, numero de cabezas ni si emplea alguna variante arquitectonica especifica (GQA, atencion lineal, SSM hibrido, etc.). Tampoco se documenta el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF, DPO o instruction tuning.

La unica innovacion tecnica documentada es la ablacion de rechazo ("abliteration") aplicada en el modelo base: una modificacion de las direcciones de activacion asociadas a respuestas de rechazo, que reduce la probabilidad de que el modelo se niegue a responder. Esta tecnica no cambia la arquitectura ni el tamano del modelo, pero altera su comportamiento en materia de seguridad y alineamiento. El repositorio GGUF es una conversion directa del modelo base mediante llama.cpp, sin entrenamiento adicional; los metadatos indican `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`.

## Capacidades

- Generacion de texto conversacional en ingles (unico idioma declarado).
- Conversaciones multi-turno (tag `conversational`).
- Inferencia compatible con text-generation-inference y endpoints compatibles.
- Modelo text-only: no procesa imagenes, audio ni otros modalidades.
- La ablacion de rechazo reduce las negativas a responder, lo que amplia el rango de peticiones que el modelo atendera.
- No se documenta soporte explicito de tool calling, function calling ni razonamiento multi-paso agentico.
- No se documenta modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Despliegue local en estaciones de trabajo: con la cuantizacion Q4_K_M (5,7 GB) el modelo cabe en GPUs de consumo de 8 GB o mas, lo que permite ejecutar un asistente conversacional completamente offline sin depender de APIs externas.
- Prototipado de chatbots en ingles: el tag `conversational` y la compatibilidad con text-generation-inference permiten montar un servidor de chat rapido para pruebas de producto o demos internas.
- Generacion de texto creativo sin restricciones de rechazo: la version abliterated resulta adecuada para experimentos de escritura de ficcion, guiones o narrativa donde el modelo original podria negarse a abordar ciertos temas.
- Investigacion sobre alineamiento y seguridad: el modelo sirve como objeto de estudio para comparar el comportamiento de un modelo abliterated frente a su version original, midiendo la tasa de rechazos y la calidad de las respuestas.
- Evaluacion de cuantizaciones: el repositorio ofrece 12 variantes, lo que permite medir el impacto de la cuantizacion en la perplejidad y la calidad de generacion sobre un mismo modelo base.
- Integracion en pipelines de generacion de texto por lotes: con llama.cpp o vLLM (si soporta el formato) se puede procesar grandes volumenes de texto en ingles en hardware modesto, aprovechando el bajo coste de la cuantizacion Q4.
- Fine-tuning ligero sobre la version f16: la cuantizacion f16 (18 GB) conserva la precision original y puede servir como punto de partida para ajustes posteriores con LoRA antes de recuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~3,9 GB
  - Q3_K_M: ~4,7 GB
  - IQ4_XS: ~5,3 GB
  - Q4_K_M: ~5,7 GB
  - Q5_K_M: ~6,6 GB
  - Q6_K: ~7,5 GB
  - Q8_0: ~9,6 GB
  - f16: ~18,0 GB
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para cuantizaciones Q4-Q6; RTX 4090 24 GB para Q8_0 o f16; A100 40/80 GB o H100 para despliegues de alta concurrencia en f16.
- Cabe en GPU de consumo: si, desde una RTX 3060 8 GB con Q4_K_S/Q4_K_M, o incluso GPUs de 6 GB con Q3_K_S.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-inference (con backend compatible), y cualquier runtime que acepte GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ornith1.0-9B-3MPER0RR-abliterated-GGUF | ~8,95B | no disponible | MIT | GGUF | Version abliterated, solo ingles |
| Llama 3.1 8B Instruct | 8B | 128K | Llama 3.1 Community | safetensors, GGUF | Referencia de la categoria, multilingue |
| Mistral 7B Instruct | 7,3B | 32K | Apache 2.0 | safetensors, GGUF | Alternativa con licencia permisiva |
| Qwen2.5 7B Instruct | 7,6B | 128K | Apache 2.0 | safetensors, GGUF | Multilingue, buen rendimiento en codigo |

Nota: la comparativa se basa en caracteristicas publicas de modelos de tamano similar; no se dispone de datos de rendimiento de Ornith1.0-9B para comparar resultados de benchmarks.

## Limitaciones y advertencias

- Solo soporta ingles; no se declara capacitad multilingue.
- No se documenta la longitud de contexto, lo que impide planificar despliegues con ventanas largas.
- La ablacion de rechazo elimina parte de los mecanismos de seguridad del modelo original: puede generar contenido que el modelo base rechazaria, lo que exige filtros externos en produccion.
- Riesgo de alucinacion no cuantificado: al no haber benchmarks publicados, no se puede estimar su fiabilidad factua.
- Sin datos de entrenamiento publicos: se desconoce la composicion del dataset, lo que dificulta evaluar sesgos.
- El repositorio GGUF no incluye model card tecnica del modelo original; la trazabilidad es limitada.
- La licencia MIT permite uso comercial, pero el usuario asume la responsabilidad sobre el contenido generado por un modelo sin alineamiento de seguridad completo.
- El tamano del repositorio (81,4 GB) implica descargas considerables si se quieren varias cuantizaciones; conviene descargar solo la variante necesaria.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines que dependan de function calling sin validacion previa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Ornith1.0-9B-3MPER0RR-abliterated-GGUF
- Modelo base: https://huggingface.co/3MPER0RR/Ornith1.0-9B-3MPER0RR-abliterated
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Ornith1.0-9B-3MPER0RR-abliterated-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Ornith1.0-9B-3MPER0RR-abliterated-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad por cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
