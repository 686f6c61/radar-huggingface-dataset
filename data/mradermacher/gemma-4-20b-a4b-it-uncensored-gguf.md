# mradermacher/Gemma-4-20B-A4B-it-Uncensored-GGUF

## Resumen

Gemma-4-20B-A4B-it-Uncensored-GGUF es la version cuantizada en formato GGUF del modelo Nitral-AI/Gemma-4-20B-A4B-it-Uncensored, un derivado de la familia Gemma 4 de Google con arquitectura de mezcla de expertos (MoE) y un proceso de "descensura" mediante la tecnica heretic. El modelo base conserva las capacidades multimodales (vision) del Gemma 4 original, pero ha sido modificado para eliminar las capas de rechazo y alineamiento de seguridad, orientandose a casos de uso donde se requiere generar contenido sin filtros. Cuenta con 19.520.941.406 parametros totales segun los pesos en safetensors, aunque al ser MoE solo una fraccion (A4B, aproximadamente 4 mil millones) se activa por token.

El trabajo de cuantizacion lo firma mradermacher, un prolifico publicador de quants GGUF para llama.cpp, que ofrece un espectro amplio de niveles de compresion (desde Q2_K hasta Q8_0) mas los suplementos multimodales mmproj. La licencia declarada es Apache 2.0 y el idioma soportado es unicamente el ingles. El modelo esta pensado para despliegue local en consumer GPUs y estaciones de trabajo, con la posibilidad de ejecutar la parte de vision mediante los ficheros mmproj.

La relevancia de esta ficha radica en que combina tres tendencias actuales: los modelos MoE eficientes en inferencia, la cuantizacion agresiva para hardware de consumo y la personalidad "uncensored" que atrae a desarrolladores que necesitan control total sobre las respuestas del modelo. No obstante, la ausencia de benchmarks publicados y de documentacion detallada sobre el proceso de entrenamiento limita la evaluacion rigurosa de su calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), poda de expertos mediante REAP, derivado de Gemma 4 |
| Parametros totales | 19.520.941.406 |
| Parametros activos | Aproximadamente 4 mil millones (nomenclatura A4B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura transformer con mezcla de expertos (MoE), heredada de la familia Gemma 4. La nomenclatura "A4B" indica que, pese a los cerca de 19.500 millones de parametros totales, solo unos 4 mil millones se activan por token, lo que reduce el coste computacional en inferencia manteniendo una capacidad de representacion elevada. El tag "expert-pruning" y "reap" sugiere que el modelo ha pasado por un proceso de poda de expertos (REAP, Router-weighted Expert Activation Pruning) para eliminar expertos redundantes o poco utilizados, lo que explicaria la reduccion respecto a un Gemma 4 completo.

El proceso de "descensura" se ha realizado mediante la tecnica heretic, un metodo de ablacion de direcciones de rechazo en el espacio de activaciones que elimina el comportamiento de negativa a responder. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO posteriores a la ablacion. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La model card del quantizador es puramente operativa y no aporta detalles sobre el entrenamiento.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento y respuesta a instrucciones sin capas de rechazo ni filtros de seguridad.
- Capacidades multimodales de vision: los ficheros mmproj permiten procesar imagenes junto con texto.
- Soporte de tool calling y function calling heredado del modelo base Gemma 4 (segun los tags de la familia, no verificado en esta ficha).
- Capacidad de agente y razonamiento multi-paso (heredado del modelo base, no documentado explicitamente).
- Generacion de codigo y matematicas (capacidad esperable en un Gemma 4, no verificada con benchmarks).
- Modo de razonamiento extendido (thinking mode) si el modelo base lo incorpora; no confirmado en la informacion disponible.
- Multilingue limitado: solo se declara ingles.

## Casos de uso

- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa adulta donde los modelos alineados rechazan el contenido. El modelo, al haber sido sometido a heretic, responde sin negativas.
- Investigacion sobre alineamiento y seguridad: analisis de como se comporta un modelo sin capas de rechazo, util para estudiar sesgos, toxicidad y mecanismos de negativa en modelos MoE.
- Despliegue local en estaciones de trabajo: con cuantizaciones Q4_K_M (13,1 GB) o Q5_K_M (14,9 GB) cabe en GPUs de 16-24 GB de VRAM, permitiendo inferencia privada sin conexion.
- Procesamiento de documentos con vision: usando los ficheros mmproj, el modelo puede extraer informacion de imagenes y PDFs escaneados en un pipeline local con llama.cpp.
- Prototipado de asistentes conversacionales: gracias a su naturaleza MoE con ~4B parametros activos, ofrece latencia baja en hardware de consumo, adecuado para iterar rapidamente en demos.
- Experimentacion con tecnicas de cuantizacion: el repositorio ofrece 11 niveles de cuantizacion distintos, lo que permite comparar calidad frente a tamano en un mismo modelo.
- Fine-tuning posterior sobre dominio especifico: al estar bajo Apache 2.0 y en formato GGUF, se puede usar como base para LoRA o para generar variantes especializadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~8,4 GB
  - Q3_K_M: ~10,4 GB
  - IQ4_XS: ~11,0 GB
  - Q4_K_M: ~13,1 GB
  - Q5_K_M: ~14,9 GB
  - Q6_K: ~17,6 GB
  - Q8_0: ~20,9 GB
  - Suplemento de vision mmproj-Q8_0: ~0,9 GB adicionales
- GPU recomendadas:
  - RTX 3060 12 GB / RTX 4060 Ti 16 GB: Q4_K_S o IQ4_XS con contexto moderado.
  - RTX 4090 24 GB / RTX 3090 24 GB: Q6_K o Q8_0 con contexto amplio.
  - A100 40/80 GB o H100: Q8_0 con contexto maximo y vision activada.
- Cabe en consumer GPU: si, en tarjetas de 12 GB o mas con cuantizaciones Q4 o inferiores; en 16-24 GB con Q5-Q8.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, vLLM o TGI si se dispone del formato original.
- Latencia y throughput estimados: no disponibles. Al ser MoE con ~4B activos, se espera un throughput superior al de un denso de 20B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Gemma-4-20B-A4B-it-Uncensored-GGUF | 19,5B | ~4B | No disponible | Apache 2.0 | GGUF | Uncensored, vision, cuantizado por mradermacher |
| Gemma 4 20B A4B it (original) | 19,5B | ~4B | No disponible | Gemma license | Safetensors | Version alineada con filtros de seguridad |
| Mixtral 8x7B | 46,7B | ~12,9B | 32k | Apache 2.0 | Safetensors, GGUF | MoE denso mas grande, sin vision |
| Qwen2.5-VL-7B | 7B | 7B | 128k | Apache 2.0 | Safetensors, GGUF | Vision, denso, contexto largo |

La comparativa con el Gemma 4 original es la mas directa: misma arquitectura y tamano, pero con la capa de seguridad eliminada. Frente a Mixtral 8x7B, este modelo es mas pequeno en activos y anade vision, aunque carece de contexto documentado. Frente a Qwen2.5-VL-7B, el modelo de Nitral ofrece mas parametros totales pero menos activos y sin contexto largo confirmado.

## Limitaciones y advertencias

- Modelo "uncensored": no aplica filtros de seguridad, por lo que puede generar contenido toxico, ilegal o danino. No apto para produccion orientada al publico sin moderacion externa.
- Riesgo elevado de alucinacion: al haber eliminado las capas de rechazo, el modelo puede inventar respuestas con mayor confianza en lugar de admitir desconocimiento.
- Solo soporta ingles; el rendimiento en castellano u otros idiomas no esta garantizado ni documentado.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales (por ejemplo, en materia de discurso de odio o proteccion de menores).
- No hay benchmarks publicados: la calidad real frente a otros modelos es desconocida.
- La cuantizacion Q2_K y Q3_K_M degradan notablemente la calidad segun el propio autor ("lower quality" en Q3_K_M).
- El proceso heretic no esta auditado: puede haber degradado capacidades de razonamiento o vision junto con la eliminacion del rechazo.
- La fecha de creacion (2026-12-09) y la ausencia de descargas o likes sugieren un modelo muy reciente y sin validacion comunitaria.
- El contexto maximo no esta documentado, lo que impide planificar despliegues con ventanas largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Gemma-4-20B-A4B-it-Uncensored-GGUF
- Modelo base: https://huggingface.co/Nitral-AI/Gemma-4-20B-A4B-it-Uncensored
- Pagina de resumen del quantizador: https://hf.tst.eu/model#Gemma-4-20B-A4B-it-Uncensored-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Web de nethype GmbH: https://www.nethype.de/
