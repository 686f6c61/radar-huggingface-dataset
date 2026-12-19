# Aeonthic/Lumen-4-Orion-Lite-it-1219-qat-w4a16-ct

## Resumen

Lumen 4 Orion Lite 1219 es un modelo multimodal de tipo image-text-to-text desarrollado por Aeonthic, derivado mediante fine-tuning de `google/gemma-4-31B-it-qat-w4a16-ct`. Se distribuye con 29B parametros declarados en la model card y pesos cuantizados en formato W4A16 (pesos principalmente en INT4, activaciones en 16 bits) bajo el formato `compressed-tensors`, lo que reduce el almacenamiento del repositorio a 17,6 GB.

Su rasgo diferencial es la aplicacion de Weight Space Programming (WSP) como metodo de post-entrenamiento: en lugar de depender exclusivamente de optimizacion por gradiente convencional, modifica de forma estructurada el espacio de pesos segun la formulacion W_post = W_base + ΔW_WSP. El modelo se presenta como continuacion de la linea de investigacion iniciada con Lumen 3.8 Pulsar (26B-A3B) y como variante "Lite" de la familia Lumen 4 Orion, que incluye una version completa de 31B.

Es relevante ahora porque combina tres lineas tecnicas poco habituales en un mismo checkpoint: edicion de pesos en espacio de parametros, cuantizacion consciente del entrenamiento (QAT) en W4A16 y despliegue multimodal con soporte de seis idiomas (coreano, ingles, japones, chino, espanol y ucraniano). La evaluacion publicada esta pendiente en todos los benchmarks declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivada de Gemma 4 31B IT QAT; detalles de capas no publicados) |
| Parametros totales | 29B (segun model card; recuento de parametros del repo sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4A16 (pesos INT4, activaciones 16 bits), QAT, formato compressed-tensors |
| Idiomas soportados | Coreano (ko), ingles (en), japones (ja), chino (zh), espanol (es), ucraniano (uk) |
| Licencia | Apache 2.0 |
| Formato de pesos | compressed-tensors (safetensors); libreria transformers |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base Gemma 4 31B, por lo que no se puede confirmar si se trata de un transformer denso, un hibrido o una variante con atencion lineal. Lo que si se especifica es que el checkpoint parte de `google/gemma-4-31B-it-qat-w4a16-ct`, un modelo ya sometido a QAT y cuantizado en W4A16, y que sobre el se aplica un pipeline de post-entrenamiento basado en Weight Space Programming (WSP).

El WSP se describe como una modificacion estructurada de los parametros (ΔW_WSP) con cuatro objetivos declarados: mejorar capacidades de razonamiento, preservar conocimiento existente, controlar la magnitud de las modificaciones y mantener compatibilidad con inferencia cuantizada. No se publican datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO u otras fases de alineamiento adicionales. Tampoco se especifica si el fine-tuning se realizo sobre los pesos cuantizados o en precision completa antes de recuantizar.

La cuantizacion QAT se presenta como una linea de investigacion orientada a minimizar discrepancias numericas introducidas por la representacion de pesos en 4 bits. La model card advierte explicitamente de que una alta similitud de reconstruccion de pesos no implica necesariamente distribuciones de salida, trayectorias de razonamiento o rendimiento en benchmarks identicos.

## Capacidades

- Generacion de texto conversacional en modo chat (pipeline `image-text-to-text`).
- Procesamiento de imagenes y texto combinados, con `AutoProcessor` y `AutoModelForImageTextToText`.
- Razonamiento y conocimiento en seis idiomas: coreano, ingles, japones, chino, espanol y ucraniano.
- Inferencia cuantizada W4A16 compatible con backends que soportan `compressed-tensors`.
- Despliegue mediante transformers y vLLM (la model card incluye comandos para ambos).
- No se documenta soporte explicito de tool calling, function calling, modo agente, modo thinking ni audio en la informacion disponible.

## Casos de uso

- Asistente conversacional multilingue: el modelo cubre coreano, japones, chino, espanol, ucraniano e ingles, lo que permite atender usuarios de esas seis comunidades con un unico checkpoint y sin enrutado por idioma.
- Analisis de imagenes con descripcion textual: al ser un modelo image-text-to-text, puede recibir una imagen junto a una pregunta y devolver una respuesta en lenguaje natural, util para clasificacion visual asistida o extraccion de informacion de capturas y documentos.
- Despliegue en infraestructura con VRAM limitada: el formato W4A16 reduce el peso en disco a 17,6 GB, lo que facilita servir el modelo en GPUs de 24 GB o en nodos con varias GPUs consumer, frente a una version en 16 bits.
- Evaluacion de tecnicas de edicion de pesos: investigadores interesados en WSP pueden usar este checkpoint como referencia para comparar modificaciones en espacio de parametros frente al modelo base Gemma 4 31B.
- Fine-tuning posterior sobre dominio especifico: al estar bajo Apache 2.0 y en formato transformers, se puede partir de el para ajustes adicionales en tareas de vision-lenguaje o conversacion.
- Servicio de inferencia con vLLM: la model card proporciona el comando `vllm serve` con `--quantization compressed-tensors`, lo que permite integrarlo en un endpoint compatible con la API de OpenAI para aplicaciones existentes.
- Procesamiento de documentacion tecnica en espanol o ucraniano: el soporte declarado de esos idiomas lo hace apto para resumenes y preguntas sobre textos en esas lenguas, aunque sin benchmarks publicados que lo respalden.

## Benchmarks y rendimiento

La model card indica que los resultados del checkpoint 1219 se publicaran de forma independiente y que no se presentan medidas de checkpoints anteriores como validas para este modelo. Todas las metricas figuran como "Pending".

| Benchmark | Orion Lite 1219 W4A16 |
|---|---|
| KMMLU-Pro | Pendiente |
| CLIcK | Pendiente |
| HLE (Ko) | Pendiente |
| MuSR (Ko) | Pendiente |
| Com2-main (Ko) | Pendiente |
| KoBALT | Pendiente |
| SNU Ko-IFEval | Pendiente |
| NIA K-AI Aggregate | Pendiente |
| Weight cosine similarity | Pendiente |
| KL divergence | Pendiente |
| Perplexity | Pendiente |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 17,6 GB en W4A16, por lo que se necesita al menos esa cifra mas el overhead de activaciones en 16 bits y la cache KV. No se dispone de una estimacion oficial de VRAM total.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano de pesos, encaja en GPUs con 24 GB o mas (por ejemplo, RTX 4090) y en GPUs de centro de datos como A100 o H100, aunque no hay confirmacion del autor.
- Cabe en GPU consumer: probablemente si en tarjetas de 24 GB, condicionado por la longitud de contexto y el tamano de lote; no confirmado.
- Opciones de despliegue: vLLM con `--quantization compressed-tensors` y transformers con `AutoModelForImageTextToText` (ambos documentados en la model card). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| Lumen 4 Orion Lite 1219 | 29B | No disponible | W4A16 (compressed-tensors) | Apache 2.0 | Publicado, benchmarks pendientes |
| Lumen 4 Orion (31B) | 31B | No disponible | W4A16 (compressed-tensors) | No disponible | Publicado como modelo base de investigacion de cuantizacion |
| Lumen 3.8 Pulsar | 26B-A3B (MoE) | No disponible | W4A16 (compressed-tensors) | No disponible | Publicado, linea de investigacion previa |
| google/gemma-4-31B-it-qat-w4a16-ct | No disponible | No disponible | W4A16 QAT | No disponible | Modelo base del fine-tuning |

La comparativa se limita a los modelos de la propia familia Lumen y al modelo base, ya que no se dispone de datos de benchmarks ni de contexto para contrastar con alternativas externas de tamano similar.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta analisis de sesgos.
- Riesgo de alucinacion: no cuantificado; no hay benchmarks publicados que permitan estimarlo.
- Limitaciones de contexto e idioma: la longitud de contexto no se especifica. El soporte multilingue declarado se limita a ko, en, ja, zh, es y uk; no se garantiza calidad en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Gemma 4 31B, ya que el checkpoint hereda su procedencia.
- Caveat de cuantizacion: la model card advierte de que alta similitud de reconstruccion de pesos no implica salidas o rendimiento identicos al modelo sin cuantizar.
- Ausencia de evaluacion: todos los benchmarks y metricas de fidelidad numerica estan pendientes, por lo que no hay evidencia publicada de calidad para produccion.
- Recuento de parametros sin verificar: la plataforma indica que el recuento del repositorio no esta verificado; el dato de 29B proviene solo de la model card.
- Popularidad nula: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la probabilidad de validacion comunitaria.
- Compatibilidad: solo se documentan transformers y vLLM con `compressed-tensors`; otros backends (llama.cpp, Ollama) no estan confirmados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aeonthic/Lumen-4-Orion-Lite-it-1219-qat-w4a16-ct
- Paper de Weight Space Programming: https://arxiv.org/abs/2611.09382
- Model card de Lumen 3.8 Pulsar: https://huggingface.co/Aeonthic/Lumen-3.8-Pulsar-26B-A3B-it-qat-w4a16-ct
- Model card de Lumen 4 Orion 31B: https://huggingface.co/Aeonthic/Lumen-4-Orion-it-qat-w4a16-ct
- Modelo base: https://huggingface.co/google/gemma-4-31B-it-qat-w4a16-ct
