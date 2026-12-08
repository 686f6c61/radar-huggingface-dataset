# mradermacher/Llama-2-7b-chat-hf_fictional_v1-GGUF

## Resumen

Llama-2-7b-chat-hf_fictional_v1-GGUF es una recopilación de cuantizaciones en formato GGUF del modelo yzhuang/Llama-2-7b-chat-hf_fictional_v1, publicada por mradermacher. El modelo subyacente es un ajuste fino (SFT mediante TRL) sobre Llama-2-7b-chat-hf de Meta, orientado a un dataset denominado "generator" y con fines que la model card no detalla. Esta versión GGUF permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles, algo inviable con los pesos originales en precisión completa.

El interés práctico de esta ficha reside en que ofrece un abanico de cuantizaciones estáticas (desde Q2_K hasta f16) que cubren desde 2,6 GB hasta 13,6 GB, lo que permite desplegar un transformer de 6.738.415.616 parámetros en GPUs de gama media o incluso en CPU. No obstante, se trata de un modelo derivado de Llama 2 con licencia no especificada en el repositorio, sin benchmarks publicados y con un dataset de entrenamiento no documentado, por lo que su idoneidad para producción debe evaluarse con cautela.

La relevancia actual es limitada: Llama 2 quedó desfasado frente a Llama 3 y modelos posteriores, y este ajuste concreto no aporta información sobre su propósito ("fictional") ni sobre su calidad. Se recomienda tratarlo como un artefacto experimental o de investigación más que como una base para aplicaciones críticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 2) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Llama 2 base: 4096 tokens) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas) |

## Arquitectura y entrenamiento

El modelo base es Llama-2-7b-chat-hf, un transformer decoder-only con 32 capas, atención multi-cabeza con RoPE y normalización RMSNorm, preentrenado por Meta y posteriormente alineado mediante RLHF para uso conversacional. Sobre él, yzhuang aplicó un ajuste fino supervisado (SFT) con la librería TRL sobre un dataset llamado "generator", cuyo contenido, tamaño y composición no se documentan en la model card. No se especifica si hubo DPO, RLHF adicional ni qué volumen de tokens se utilizó en el ajuste.

La contribución de mradermacher es exclusivamente de cuantización: genera cuantizaciones estáticas (no hay versiones ponderadas/imatrix disponibles según la model card) en formato GGUF, lo que permite la inferencia con llama.cpp. No se documentan innovaciones técnicas adicionales como decodificación especulativa, atención lineal o modos de razonamiento extendido.

## Capacidades

- Generación de texto conversacional en inglés, heredada de Llama-2-7b-chat.
- Razonamiento básico y respuesta a instrucciones, limitado por el tamaño de 7B.
- Generación de código y matemáticas a nivel básico (capacidades de Llama 2, no reforzadas específicamente).
- Soporte de conversaciones multi-turno mediante plantilla de chat de Llama 2.
- Capacidades multilingües: únicamente inglés declarado; el rendimiento en otros idiomas no está garantizado.
- No se documenta soporte de tool calling, function calling, agentes ni modos de razonamiento explícito.
- No dispone de visión, audio ni otras modalidades.

## Casos de uso

- Experimentación con cuantizaciones GGUF: permite comparar la degradación de calidad entre Q2_K y f16 en un mismo modelo, útil para investigar el impacto de la cuantización en tareas conversacionales.
- Despliegue en hardware de consumo: la variante Q4_K_M (4,2 GB) cabe en GPUs con 6-8 GB de VRAM, lo que facilita prototipos locales de chatbots en inglés sin infraestructura dedicada.
- Evaluación de ajustes finos derivados de Llama 2: sirve como caso de estudio de cómo un SFT sobre un dataset no documentado ("generator") afecta al comportamiento del modelo base.
- Generación de texto offline en entornos sin conectividad: mediante llama.cpp en CPU, la variante Q2_K (2,6 GB) puede ejecutarse en portátiles modestos para tareas de redacción en inglés.
- Pruebas de pipelines de inferencia: útil para validar integraciones con llama.cpp, Ollama o servidores compatibles con la API de OpenAI antes de migrar a modelos más capaces.
- Docencia y divulgación: ejemplo didáctico de cuantización estática y del ecosistema GGUF, dado el amplio conjunto de variantes publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q2_K ~2,6 GB; Q4_K_M ~4,2 GB; Q6_K ~5,6 GB; Q8_0 ~7,3 GB; f16 ~13,6 GB.
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para Q8_0/f16; RTX 3060 8 GB, RTX 4060 o RTX 2070 para Q4_K_M; A100/H100 solo si se busca throughput alto con f16.
- Cabe en GPU de consumo: sí, en la mayoría de modelos con 8 GB o más para cuantizaciones Q4-Q5; Q2_K y Q3_K_S pueden ejecutarse incluso en iGPU o CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con la API de OpenAI (endpoints_compatible según los tags), y cargadores GGUF de terceros.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Llama-2-7b-chat-hf_fictional_v1-GGUF (este) | 6,74 B | no disponible (base 4096) | no disponible | GGUF | SFT sobre dataset no documentado |
| Llama-2-7b-chat-hf (Meta) | 6,74 B | 4096 | Llama 2 Community License | safetensors, GGUF | Base oficial, ampliamente evaluada |
| Mistral-7B-Instruct-v0.2 | 7,24 B | 32768 | Apache 2.0 | safetensors, GGUF | Contexto mucho mayor y licencia permisiva |
| Zephyr-7b-beta | 7,24 B | 32768 | MIT | safetensors, GGUF | SFT + DPO documentado, benchmarks públicos |

## Limitaciones y advertencias

- Licencia no especificada en el repositorio: no se puede confirmar si el uso comercial está permitido; el modelo base Llama 2 impone restricciones adicionales (Llama 2 Community License).
- Dataset de entrenamiento ("generator") no documentado: se desconoce la composición, el volumen de tokens y los posibles sesgos introducidos.
- Sin benchmarks publicados: imposible comparar su calidad objetivamente con el modelo base u otras alternativas.
- Riesgo de alucinación inherente a un modelo de 7B de la generación Llama 2, agravado por la falta de evaluación.
- Contexto limitado (presumiblemente 4096 tokens, herencia de Llama 2) y solo inglés declarado; el rendimiento en castellano no está garantizado.
- Cuantizaciones estáticas sin versiones imatrix: la calidad en Q2_K y Q3 puede degradarse notablemente frente a cuantizaciones ponderadas.
- Modelo desfasado: Llama 3 y modelos posteriores de 7-8B superan ampliamente a Llama 2 en razonamiento, código y multilingüismo.
- Solo 146 descargas y 0 likes: escasa validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Llama-2-7b-chat-hf_fictional_v1-GGUF
- Modelo base: https://huggingface.co/yzhuang/Llama-2-7b-chat-hf_fictional_v1
- Página de descargas del autor: https://hf.tst.eu/model#Llama-2-7b-chat-hf_fictional_v1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantización: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Llama 2 (Meta): https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
