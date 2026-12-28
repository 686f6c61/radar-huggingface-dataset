# Maxens404/Huihui-Qwen3.5-9B-abliterated-GGUF

## Resumen

Huihui-Qwen3.5-9B-abliterated-GGUF es una recopilacion de cuantizaciones en formato GGUF del modelo huihui-ai/Huihui-Qwen3.5-9B-abliterated, una variante "abliterated" del Qwen3.5-9B de Alibaba. El termino "abliterated" indica que se ha aplicado una tecnica de ablation de direcciones de rechazo para eliminar el comportamiento de negativa a ciertas peticiones, produciendo un modelo "uncensored" con menos restricciones de contenido. La cuantizacion ha sido realizada por mradermacher y redistribuida bajo el identificador Maxens404.

El modelo cuenta con aproximadamente 8.950 millones de parametros (8,95 B), licencia Apache 2.0 y soporte declarado para el idioma ingles. El repositorio incluye cuantizaciones estaticas en el rango de Q2_K (3,7 GB) a f16 (18,0 GB), ademas de suplementos multimodales mmproj (0,7 GB en Q8_0 y 1,0 GB en f16), lo que sugiere capacidad de vision o entrada multimodal en el modelo base.

Este lanzamiento es relevante para desarrolladores que necesitan ejecutar un modelo de ~9 B de parametros en hardware de consumo mediante llama.cpp y sus derivados, con la flexibilidad adicional de un modelo sin las restricciones de seguridad habituales del Qwen original. El repositorio, sin embargo, presenta metadatos muy limitados (0 descargas, 0 likes, sin benchmarks ni documentacion tecnica detallada), por lo que la evaluacion debe apoyarse en el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-9B); detalles exactos no disponibles |
| Parametros totales | 8.953.803.264 (~8,95 B) |
| Parametros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; ademas mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | Ingles (segun metadatos; el modelo base Qwen suele ser multilingue, pero no se documenta) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); el modelo base se distribuye en formato transformers/safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al Qwen3.5-9B de Alibaba, un transformer denso de aproximadamente 8,95 B de parametros. Sobre ese modelo, huihui-ai aplico una tecnica de "abliteration", consistente en identificar y restar las direcciones de activacion asociadas al comportamiento de rechazo en las capas del modelo, reduciendo la probabilidad de respuestas de negativa sin reentrenamiento completo. No se dispone del numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base.

El modelo incluye suplementos multimodales (archivos mmproj), lo que indica capacidad de procesamiento de imagenes junto con texto, probablemente mediante un proyector visual acoplado al transformer de lenguaje. En este repositorio solo se distribuyen las cuantizaciones GGUF generadas con la herramienta de cuantizacion de mradermacher (quantize_version 2); no se documentan innovaciones tecnicas propias de esta variante mas alla de la ablation. Existe tambien una version con cuantizaciones ponderadas/imatrix publicada por mradermacher.

## Capacidades

- Generacion de texto conversacional en ingles, con estilos de chat (pipeline "conversational" y tag "endpoints_compatible").
- Capacidad multimodal probable (entrada de imagenes) gracias a los archivos mmproj incluidos.
- Comportamiento "uncensored": responde a peticiones que el Qwen base habitualmente rechazaria por politica de contenido.
- Razonamiento y generacion de codigo: heredados del Qwen3.5-9B, aunque no documentados en esta ficha.
- Soporte de tool calling: no documentado en la informacion disponible (el Qwen base suele soportarlo, pero no esta confirmado aqui).
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: solo ingles declarado en metadatos, aunque el Qwen base es multilingue (no confirmado).

## Casos de uso

- Generacion de texto creativo sin filtros: el modelo permite producir ficcion, guiones o narrativa con tematicas que modelos alineados rechazan, ejecutado localmente con llama.cpp en una GPU de consumo.
- Investigacion sobre seguridad y alineacion: permite estudiar el efecto de la abliteration comparando respuestas frente al Qwen3.5-9B original, usando las cuantizaciones Q4_K_M (~5,7 GB) para iterar rapidamente.
- Asistente personal local en ingles: con 8,95 B de parametros y cuantizacion Q4_K_S (5,4 GB), puede ejecutarse en un portatil con GPU de 8 GB (por ejemplo, RTX 3070) mediante Ollama o llama.cpp.
- Analisis de imagenes con texto: los archivos mmproj permiten entrada multimodal, util para describir imagenes o extraer informacion de capturas en herramientas locales.
- Redaccion y reescritura de contenido editorial sin bloqueos: util para redactores que necesitan reescribir material sensible sin que el modelo se niegue a abordar el tema.
- Prototipado de agentes conversacionales: los tags "endpoints_compatible" y "conversational" facilitan la integracion con servidores compatibles con OpenAI (llama.cpp server, vLLM con GGUF) para pruebas rapidas en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye MMLU, HumanEval, GSM8K ni comparativas. La cuantizacion suele degradar ligeramente la perplexity respecto al modelo original; existe una grafica publica de comparacion de calidad entre tipos de cuantizacion enlazada en la model card, pero sin numeros concretos.

## Requisitos de hardware

- VRAM estimada para inferencia (con overhead de contexto incluido, orientativo): Q4_K_M (~5,7 GB de pesos) necesita aproximadamente 7-8 GB de VRAM; Q8_0 (~9,6 GB) requiere ~11-12 GB; f16 (~18 GB) requiere ~20 GB o mas.
- GPU recomendadas: RTX 4090 (24 GB) para Q8_0 y f16; RTX 3080/4070 (10-12 GB) para Q6_K/Q8_0; RTX 3060 (12 GB) o 3070 (8 GB) para Q4_K_M; A100/H100 sobredimensionadas para este tamano, utiles solo para alto throughput.
- Cabe en GPU de consumo: si, desde Q2_K (3,7 GB) en GPUs de 4-6 GB hasta Q8_0 (9,6 GB) en GPUs de 12 GB. El modelo completo f16 (18 GB) cabe en RTX 4090 y en GPUs de 24 GB.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, text-generation-webui, y servidores compatibles con la API de OpenAI. vLLM puede cargar GGUF experimentalmente, aunque su soporte para cuantizaciones K-quant es limitado. Los archivos mmproj requieren llama.cpp o Ollama con soporte multimodal.
- Latencia y throughput estimados: no disponibles. Como referencia de orden de magnitud, un modelo de ~9 B en Q4_K_M en una RTX 4090 puede superar los 50-80 tokens/s, pero no hay mediciones publicadas para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3.5-9B-abliterated-GGUF (este) | ~8,95 B | No disponible | Apache 2.0 | HF (Maxens404, mradermacher) | Cuantizaciones GGUF, sin censura |
| Qwen3.5-9B (oficial) | ~8,95 B | No disponible en esta ficha | Apache 2.0 | HF (Qwen) | Version alineada con politicas de seguridad |
| huihui-ai/Huihui-Qwen3.5-9B-abliterated (base) | ~8,95 B | No disponible | Apache 2.0 | HF (huihui-ai) | Pesos en formato transformers; origen de esta cuantizacion |
| Otras variantes GGUF equivalentes (por ejemplo, mradermacher i1-GGUF) | ~8,95 B | No disponible | Apache 2.0 | HF (mradermacher) | Cuantizaciones con imatrix, mayor calidad a igual tamano |

La comparativa detallada de rendimiento entre estas variantes no esta disponible al no existir benchmarks publicados en la informacion proporcionada.

## Limitaciones y advertencias

- Alucinacion: como cualquier modelo de ~9 B sin documentacion de benchmarks, el riesgo de generar informacion falsa es relevante, especialmente en tareas factuales.
- Sesgos: la abliteration elimina direcciones de rechazo pero no corrige sesgos subyacentes del Qwen3.5-9B; puede aumentar la probabilidad de contenido ofensivo o inapropiado.
- Restricciones de licencia: la licencia es Apache 2.0, lo que permite uso comercial, pero el modelo deriva de Qwen3.5-9B y se enlaza a la licencia oficial de Qwen; conviene revisar la licencia del modelo base por si introduce condiciones adicionales (por ejemplo, terminos de uso aceptable).
- Idioma: solo ingles declarado en metadatos; el rendimiento en castellano no esta verificado y podria ser inferior al esperado en un modelo multilingue.
- Calidad de cuantizaciones bajas: Q2_K, Q3_K_S y Q3_K_M presentan degradacion significativa de calidad; para produccion se recomienda Q4_K_M o superior.
- Multimodalidad: la presencia de mmproj indica capacidad visual, pero no hay documentacion de como usarla ni de su calidad; requiere verificar con llama.cpp u Ollama en la version correspondiente.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la ficha, creado el 28 de diciembre de 2026; es una redistribucion reciente de un modelo ya existente, sin garantia de mantenimiento.
- Uso responsable: al ser un modelo "uncensored", el despliegue debe acompanarse de politicas de moderacion en el lado de la aplicacion si se expone a usuarios finales.

## Enlaces

- Repositorio Hugging Face (esta ficha): https://huggingface.co/Maxens404/Huihui-Qwen3.5-9B-abliterated-GGUF
- Modelo base (abliterated): https://huggingface.co/huihui-ai/Huihui-Qwen3.5-9B-abliterated
- Cuantizaciones originales de mradermacher: https://huggingface.co/mradermacher/Huihui-Qwen3.5-9B-abliterated-GGUF
- Cuantizaciones imatrix/weighted de mradermacher: https://huggingface.co/mradermacher/Huihui-Qwen3.5-9B-abliterated-i1-GGUF
- Modelo Qwen3.5-9B oficial (licencia): https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ de mradermacher sobre solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
