# mradermacher/Mixtral-8x7B-v0.1-instruct-l2-norm-post-SFT-pruned-4-experts-GGUF

## Resumen

Esta ficha describe una coleccion de cuantizaciones GGUF estaticas del modelo `Mixtral-8x7B-v0.1-instruct-l2-norm-post-Gates-LoRA-SFT-pruned-4-experts`, publicada por el usuario mradermacher en Hugging Face. El modelo subyacente deriva de Mixtral-8x7B-v0.1 de Mistral AI, una arquitectura de mezcla de expertos (MoE) con 8 expertos por capa, que ha sido podada a 4 expertos y ajustada mediante LoRA y SFT sobre el dataset `Na0s/sft-ready-Text-Generation-Augmented-Data`. El resultado es un modelo conversacional en ingles con aproximadamente 24.150 millones de parametros totales segun los metadatos del Hub.

La relevancia de esta publicacion reside en que ofrece versiones cuantizadas listas para usar con llama.cpp y servidores compatibles con GGUF, reduciendo el peso en disco desde decenas de gigabytes hasta unos 8,9 GB en Q2_K y 25,8 GB en Q8_0. Esto permite desplegar un modelo MoE de gran tamano en hardware de consumo o en servidores modestos, a cambio de una perdida de calidad proporcional al nivel de cuantizacion y a la poda de expertos aplicada al modelo base.

No se dispone de informacion sobre la licencia, la longitud de contexto ni los resultados de evaluacion del modelo en la informacion proporcionada, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) derivada de Mixtral-8x7B-v0.1, podada a 4 expertos por capa |
| Parametros totales | 24.153.690.112 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base se distribuye en formato transformers |

## Arquitectura y entrenamiento

El modelo base es una variante podada de Mixtral-8x7B-v0.1, un transformer de mezcla de expertos con atencion por ventana deslizante y enrutamiento top-2 en la version original. En esta variante se han eliminado expertos hasta dejar 4 por capa, lo que reduce el numero de parametros totales respecto al Mixtral original (que ronda los 46.700 millones). Segun el nombre del modelo base, se han aplicado tecnicas de normalizacion L2 tras las puertas de enrutamiento (`l2-norm-post-Gates`), un ajuste LoRA y un posterior ajuste supervisado (SFT) sobre el dataset `Na0s/sft-ready-Text-Generation-Augmented-Data`.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles, con formato de chat (etiqueta `conversational` en los metadatos).
- Razonamiento y respuesta a instrucciones, gracias al ajuste SFT aplicado sobre el modelo base.
- Capacidad de codigo y matematicas: no confirmada explicitamente en la informacion disponible, aunque heredada potencialmente del modelo base Mixtral.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language: en`.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional en ingles para entornos de desarrollo: el modelo puede mantener dialogos multi-turno en ingles y generar respuestas tecnicas, aprovechando su naturaleza instructiva y su formato conversacional.
- Despliegue local en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M (14,7 GB) o Q4_K_S (13,8 GB) permiten ejecutar el modelo en GPUs con 16-24 GB de VRAM mediante llama.cpp u Ollama, sin necesidad de infraestructura en la nube.
- Prototipado rapido de aplicaciones de generacion de texto: la disponibilidad de multiples niveles de cuantizacion permite ajustar el equilibrio entre calidad y recursos en funcion del entorno de pruebas.
- Servidores de inferencia compatibles con GGUF: el tag `endpoints_compatible` indica que el modelo puede servirse a traves de endpoints compatibles con la API de Hugging Face o servidores GGUF como llama.cpp server o vLLM (con soporte GGUF experimental).
- Evaluacion comparativa de tecnicas de poda de expertos: este modelo sirve como caso de estudio para investigar el impacto de reducir de 8 a 4 expertos en un MoE, comparando su rendimiento con el Mixtral original.
- Generacion de texto en entornos con restricciones de memoria: la version Q2_K (8,9 GB) permite ejecutar el modelo en GPUs de 12 GB o incluso en CPU con suficiente RAM, aunque con menor calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~8,9 GB; Q3_K_M ~11,7 GB; Q4_K_M ~14,7 GB; Q5_K_M ~17,2 GB; Q6_K ~19,9 GB; Q8_0 ~25,8 GB. A estas cifras hay que sumar el overhead de contexto y el espacio para la cache KV.
- GPU recomendadas: para Q4_K_M, una RTX 4090 (24 GB) o una A5000/A6000; para Q8_0, una A100 40 GB o H100; para cuantizaciones bajas (Q2_K, IQ3_XS), una RTX 3060 12 GB o RTX 4070.
- Cabe en GPU de consumo: si, en cuantizaciones Q4_K_S/Q4_K_M en GPUs de 16-24 GB; en Q2_K/IQ3 en GPUs de 12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores GGUF compatibles; tambien es posible usar vLLM con soporte GGUF experimental. El modelo base en formato transformers puede servirse con TGI o vLLM si se dispone de VRAM suficiente (aproximadamente 48 GB en fp16).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Mixtral-8x7B-v0.1 (original) | ~46,7B totales, ~12,9B activos | 32.768 tokens (segun documentacion publica de Mistral) | Apache 2.0 (segun documentacion publica de Mistral) | safetensors, GGUF | Hugging Face |
| Mixtral-8x7B-instruct-l2-norm-post-SFT-pruned-4-experts (base de esta ficha) | 24,15B | no disponible | no disponible | transformers | Hugging Face (Na0s) |
| Esta version GGUF | 24,15B | no disponible | no disponible | GGUF | Hugging Face (mradermacher) |

Nota: los datos del Mixtral original provienen de documentacion publica de Mistral AI y no de la informacion proporcionada en esta busqueda; se incluyen como referencia contextual. No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- La poda de expertos (de 8 a 4) puede degradar la calidad y la capacidad de generalizacion respecto al Mixtral original; no se han publicado evaluaciones que cuantifiquen esta perdida.
- El modelo esta entrenado y orientado al ingles; su rendimiento en castellano u otros idiomas no esta garantizado.
- La licencia no esta disponible en la informacion proporcionada, lo que impide confirmar si se permite el uso comercial. Es imprescindible verificar la licencia del modelo base antes de usarlo en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mecanismos de mitigacion especificos.
- Las cuantizaciones de baja precision (Q2_K, IQ3_XS) pueden introducir degradaciones notables en la calidad de generacion; se recomienda Q4_K_M o superior para uso en produccion.
- No se dispone de informacion sobre sesgos conocidos, datos de entrenamiento detallados ni evaluaciones de seguridad.
- El modelo es una variante experimental publicada por un usuario individual (mradermacher) a partir de un modelo base tambien de usuario (Na0s); no cuenta con el respaldo oficial de Mistral AI.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/mradermacher/Mixtral-8x7B-v0.1-instruct-l2-norm-post-SFT-pruned-4-experts-GGUF
- Modelo base: https://huggingface.co/Na0s/Mixtral-8x7B-v0.1-instruct-l2-norm-post-Gates-LoRA-SFT-pruned-4-experts
- Cuantizaciones weighted/imatrix: https://huggingface.co/mradermacher/Mixtral-8x7B-v0.1-instruct-l2-norm-post-SFT-pruned-4-experts-i1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Mixtral-8x7B-v0.1-instruct-l2-norm-post-SFT-pruned-4-experts-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
