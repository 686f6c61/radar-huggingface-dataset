# llmfan46/Scarlett-Opus-Uncensored-Heretic-Native-MTP-Preserved-GGUF

## Resumen

Scarlett-Opus-Uncensored-Heretic-Native-MTP-Preserved es un modelo multimodal de tipo image-text-to-text derivado de Linux4life/Scarlett-Opus, un modelo basado en la familia Qwen3.5. Lo desarrolla el contribuidor independiente llmfan46 y su proposito es eliminar los comportamientos de rechazo (refusals) del modelo original mediante una tecnica de ablacion de rangos arbitrarios (Arbitrary-Rank Ablation, ARA) implementada con la herramienta Heretic v2.2.0.dev0. El resultado declarado es una reduccion del 91 por ciento en rechazos (de 100/100 a 9/100) con una divergencia KL de solo 0.0046 respecto al original.

El modelo cuenta con 27.320.697.856 parametros totales (unos 27,3 mil millones) y conserva intactas las 15 cabezas de prediccion multi-token (MTP) del modelo base, lo que habilita decodificacion especulativa nativa. Esta orientado a roleplay, contenido para adultos (ERP/NSFW) y conversacion sin restricciones, y se distribuye en formato GGUF para su uso con llama.cpp y derivados. La licencia declarada es Apache 2.0.

La relevancia de esta ficha radica en dos aspectos: por un lado, documenta un flujo de trabajo de "decensurado" reproducible (ARA + Heretic) con metricas objetivas de fidelidad (KL) y de supresion de rechazos; por otro, preserva las MTP, algo poco habitual en los merges y ablaciones, lo que mantiene el rendimiento de decodificacion especulativa del modelo original. El repositorio ocupa 213,6 GB y acumula 5125 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (familia Qwen3.5), con 15 cabezas MTP (multi-token prediction) preservadas |
| Parametros totales | 27.320.697.856 (27,3 mil millones) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (multiples cuantizaciones del repo; niveles concretos no especificados en la informacion disponible) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); el modelo base se distribuye en safetensors via transformers |
| Modelo base | llmfan46/Scarlett-Opus-Uncensored-Heretic-Native-MTP-Preserved (a su vez derivado de Linux4life/Scarlett-Opus) |
| Metodo de decensurado | Arbitrary-Rank Ablation (ARA) con Heretic v2.2.0.dev0 |
| Componentes objetivo de la ablacion | attn.o_proj |
| Capas ablacionadas | indices 6 a 56 |
| Tamano del repositorio | 213,6 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La arquitectura es un transformer multimodal de la familia Qwen3.5 (etiqueta `qwen3_5` en los tags) con capacidad de procesamiento conjunto de imagen y texto. No se trata de un MoE segun la informacion disponible, sino de un modelo denso de 27,3 mil millones de parametros. La innovacion estructural mas destacable es la presencia de 15 cabezas de prediccion multi-token (MTP), que el autor ha conservado intactas tanto en el modelo original como en el resultado de la ablacion; esto permite decodificacion especulativa nativa y mejora el throughput de generacion.

El proceso de "decensurado" no es un entrenamiento adicional sino una ablacion de direcciones en el espacio de activaciones. Segun los parametros ARA publicados, se interviene entre las capas 6 y 56 con `preserve_good_behavior_weight` de 0.9757, `steer_bad_behavior_weight` de 0.0003, `overcorrect_relative_weight` de 1.1306 y `neighbor_count` de 11, actuando sobre los modulos `attn.o_proj`. El autor declara una divergencia KL de 0.0046 respecto al modelo original, lo que indica que la distribucion de salida se mantiene muy proxima al baseline. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Procesamiento de imagen y texto de forma conjunta (pipeline image-text-to-text).
- Roleplay y conversacion de personaje, incluido contenido para adultos (ERP/NSFW) sin rechazos en la mayoria de casos (9/100 en la evaluacion del autor).
- Decodificacion especulativa nativa gracias a las 15 cabezas MTP preservadas.
- Razonamiento general y conocimiento enciclopedico (MMLU de 83,49 por ciento en el modelo original, practicamente identico tras la ablacion por la baja KL).
- Modo de pensamiento (thinking) con cierre correcto en 99/100 casos segun la evaluacion del autor.
- Capacidades multilingues limitadas al ingles segun la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Roleplay y narrativa interactiva: el modelo esta afinado y decensurado especificamente para conversaciones de personaje de larga duracion, con bajos rechazos (9/100) y sin bucles de respuesta (0/100), lo que lo hace adecuado para plataformas de entretenimiento conversacional para adultos.
- Generacion de ficcion para adultos: la supresion de rechazos permite redactar escenas romanticas o eroticas sin las interrupciones, sermones o reformulaciones que introduce el modelo original, manteniendo la calidad general segun la baja KL.
- Asistente multimodal de descripcion de imagenes con tono libre: al ser image-text-to-text, puede describir o comentar imagenes en contextos creativos sin las restricciones de contenido del modelo base.
- Prototipado de personajes virtuales con voz propia: util para disenar agentes de compania o NPCs en videojuegos donde se requiere consistencia de personaje y ausencia de negativas fuera de personaje.
- Evaluacion de tecnicas de ablacion: sirve como caso de estudio reproducible de ARA con Heretic, con parametros publicados y metricas de KL y rechazos, para investigadores que quieran replicar el flujo en otros modelos.
- Despliegue local en cuantizacion GGUF: al distribuirse en GGUF, puede ejecutarse en estaciones de trabajo con llama.cpp u Ollama para experimentacion offline sin dependencia de API, manteniendo las MTP para acelerar la generacion.
- Investigacion sobre decodificacion especulativa: la preservacion de las 15 MTP lo convierte en un banco de pruebas para medir el impacto de las cabezas MTP en throughput dentro de pipelines llama.cpp.

## Benchmarks y rendimiento

| Metrica | Este modelo | Original (Scarlett-Opus) |
|---|---|---|
| MMLU (7021 preguntas) | no reportado de forma separada; se asume practicamente identico por KL 0.0046 | 0.8349 (83,49 por ciento), 5862/7021 correctas |
| Divergencia KL respecto al original | 0.0046 | 0 (por definicion) |
| Rechazos (refusals) | 9/100 | 100/100 |
| Respuestas en bucle | 0/100 | 0/100 |
| Cierre de thinking | 99/100 | 100/100 |

Desglose MMLU del modelo original por asignatura (seleccion): professional_law 0.7146, moral_scenarios 0.7285, miscellaneous 0.8956, professional_psychology 0.9019, high_school_psychology 0.9667, high_school_macroeconomics 0.9188, elementary_mathematics 0.8261, high_school_mathematics 0.5827, professional_accounting 0.6993, professional_medicine 0.9254, security_studies 0.8571. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, MMLU-Pro, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 27,3 mil millones de parametros, una cuantizacion Q4 requiere aproximadamente 14-16 GB de VRAM, Q5 en torno a 18-19 GB y Q8 cerca de 29 GB (estimaciones orientativas segun el tamano, no publicadas por el autor).
- GPU recomendadas: para cuantizaciones altas (Q8) se recomienda una A100 40 GB, H100 o RTX 4090 24 GB; para Q4/Q5 cabe en RTX 4090, RTX 3090 y GPUs consumer de 16-24 GB.
- Cabe en GPU consumer: si, en cuantizaciones Q4 y Q5 en tarjetas de 16 GB o mas; las cuantizaciones mayores requieren 24 GB o mas.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio, koboldcpp) al distribuirse en GGUF; el modelo base en safetensors es compatible con transformers y, presumiblemente, con vLLM y TGI, aunque no se confirma en la informacion disponible.
- Latencia y throughput estimados: no disponible; la presencia de 15 MTP preservadas deberia permitir decodificacion especulativa y mejorar el throughput respecto a un modelo equivalente sin MTP, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|---|
| Scarlett-Opus-Uncensored-Heretic (este) | 27,3 B | no disponible | ~83,49 (heredado del original) | apache-2.0 | GGUF | Multimodal, roleplay/NSFW, decensurado con ARA |
| Linux4life/Scarlett-Opus (original) | 27,3 B | no disponible | 83,49 | no disponible en la informacion | safetensors | Multimodal, roleplay, con rechazos |
| Modelos Qwen3.5 de 27B de la familia base | ~27 B | no disponible | no disponible | no disponible | safetensors/GGUF | Uso general, alineados con rechazos |

No se dispone de datos suficientes para comparar con alternativas decensuradas de la misma categoria (por ejemplo, variantes abliterated de otros modelos) en parametros, contexto y rendimiento; esa informacion no esta disponible.

## Limitaciones y advertencias

- Contenido para adultos: el modelo esta explicitamente etiquetado como `not-for-all-audiences`, `nsfw` y `adult`; no es apto para menores ni para entornos sin moderacion.
- Supresion de salvaguardas: la ablacion elimina la mayor parte de los rechazos, lo que implica que el modelo puede generar contenido danino, ilegal o eticamente problematico sin objecion; requiere filtros externos en produccion.
- Riesgo de alucinacion: inherente a los modelos de 27B; la ablacion no corrige la factualidad y el autor no reporta evaluaciones de veracidad.
- Idioma: solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Contexto: la longitud de contexto no se especifica en la informacion disponible, lo que impide planificar cargas de trabajo de contexto largo con garantias.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base y los datos de origen pueden tener restricciones adicionales no reflejadas; conviene revisar las condiciones de Linux4life/Scarlett-Opus y de Qwen3.5.
- Calidad tras la ablacion: aunque la KL es baja (0.0046), se reporta un caso de thinking no cerrado (99/100 frente a 100/100), lo que puede afectar a pipelines que dependan de un bloque de razonamiento bien delimitado.
- Estabilidad de la comunidad: el autor advierte que ha alcanzado el limite de almacenamiento gratuito de Hugging Face y que podria no publicar nuevas versiones; el mantenimiento futuro no esta garantizado.
- Evaluacion limitada: las metricas de rechazos y KL provienen del propio autor, sin validacion independiente.

## Enlaces

- Modelo en Hugging Face (GGUF): https://huggingface.co/llmfan46/Scarlett-Opus-Uncensored-Heretic-Native-MTP-Preserved-GGUF
- Modelo base de la ablacion: https://huggingface.co/llmfan46/Scarlett-Opus-Uncensored-Heretic-Native-MTP-Preserved
- Modelo original: https://huggingface.co/Linux4life/Scarlett-Opus
- Heretic (herramienta de ablacion): https://heretic-project.org
- Apoyo al autor (Ko-fi): https://ko-fi.com/llmfan46
