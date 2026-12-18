# mradermacher/Kitchoon-Reforged-26B-A4B-GGUF

## Resumen

Kitchoon-Reforged-26B-A4B es un modelo de lenguaje de tipo Mixture of Experts (MoE) con arquitectura Gemma 4, afinado para roleplay y conversacion sin censura. Lo desarrolla el usuario SubMaroon y esta cuantizado en formato GGUF por mradermacher. El modelo cuenta con 25.233.142.046 parametros totales (aproximadamente 25,2 mil millones) y la nomenclatura "A4B" indica que activa unos 4 mil millones de parametros por token, lo que reduce el coste computacional en inferencia frente a un modelo denso del mismo tamano.

El modelo esta disenado para casos de uso conversacionales y de roleplay, con enfasis en la ausencia de filtros de contenido ("uncensored", "heretic") y compatibilidad con frontends como SillyTavern. Se distribuye bajo licencia Apache 2.0, lo que permite uso comercial y modificacion. La relevancia actual radica en que ofrece una alternativa abierta y cuantizable para despliegue local en escenarios de generacion conversacional donde se requiere control total sobre el comportamiento del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en Gemma 4 |
| Parametros totales | 25.233.142.046 (~25,2 B) |
| Parametros activos | ~4 B (segun la nomenclatura A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (tambien disponibles quants con imatrix en el repo i1-GGUF) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado desde safetensors del modelo base) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) de la familia Gemma 4, con 25,2 mil millones de parametros totales y aproximadamente 4 mil millones activos por token. Esta arquitectura permite un rendimiento cercano al de un modelo denso de mayor tamano con un coste de inferencia mucho menor, ya que solo se activa una fraccion de los parametros en cada paso. La model card no detalla el numero de expertos, la dimension del estado oculto ni el mecanismo de enrutamiento.

Los datos de entrenamiento incluidos en la model card son OpenAssistant/oasst2, HuggingFaceH4/no_robots, openbmb/UltraData-SFT-2605 y openai/gsm8k, lo que sugiere un proceso de ajuste supervisado (SFT) orientado a conversacion, instrucciones generales y matematicas. No se especifica el numero total de tokens de entrenamiento, ni si se aplico RLHF o DPO. Las etiquetas "heretic" y "uncensored" indican que el modelo fue modificado para eliminar o reducir los mecanismos de rechazo y filtros de contenido del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno, orientada a roleplay y personajes.
- Razonamiento y respuesta a instrucciones generales (segun datasets de SFT como no_robots y oasst2).
- Resolucion de problemas matematicos basicos (dataset gsm8k incluido en el entrenamiento).
- Comportamiento sin censura: el modelo esta disenado para no rechazar solicitudes por contenido sensible, segun las etiquetas "uncensored" y "heretic".
- Compatibilidad con frontends de roleplay como SillyTavern.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles segun la model card.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Roleplay conversacional en local: el modelo puede gestionar conversaciones multi-turno con personajes, gracias a su ajuste especifico para roleplay y su compatibilidad con SillyTavern. Es adecuado porque elimina los rechazos por contenido sensible que otros modelos aplican.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa interactiva donde se necesita libertad de contenido. El ajuste "uncensored" evita bloqueos en temas adultos o controvertidos.
- Asistente personal conversacional en hardware de consumo: con cuantizaciones Q4_K_M (16,9 GB) o Q3_K_M (13,4 GB) puede ejecutarse en GPUs de consumo con 16-24 GB de VRAM, ofreciendo respuestas de calidad razonable.
- Prototipado de chatbots de personaje: desarrolladores que necesitan un modelo base para construir aplicaciones de chat con personalidad definida, aprovechando el ajuste SFT sobre oasst2 y no_robots.
- Investigacion sobre alineacion y censura: el modelo sirve como caso de estudio de tecnicas "heretic" para eliminar mecanismos de rechazo, util en investigacion sobre comportamiento de modelos.
- Generacion de texto en ingles para tareas generales: dado su entrenamiento en gsm8k y datasets de instrucciones, puede usarse para preguntas y respuestas basicas y problemas aritmeticos sencillos.
- Despliegue en entornos con recursos limitados mediante cuantizacion agresiva: la version Q2_K (10,7 GB) permite ejecutar el modelo en GPUs de 12 GB, aunque con perdida de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~10,7 GB; Q3_K_S ~12,3 GB; Q3_K_M ~13,4 GB; Q3_K_L ~13,9 GB; IQ4_XS ~14,2 GB; Q4_K_S ~15,6 GB; Q4_K_M ~16,9 GB; Q5_K_S ~18,1 GB; Q5_K_M ~19,2 GB; Q6_K ~22,7 GB; Q8_0 ~27,0 GB. A estos valores hay que anadir el overhead de contexto y KV cache.
- GPU recomendadas: para Q4_K_M o superiores, GPUs con 24 GB de VRAM (RTX 3090, RTX 4090) o superiores; para cuantizaciones Q3 o Q2, GPUs de 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti). En entornos de servidor, A100 o H100 permiten ejecutar Q8_0 con contexto amplio.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con cuantizaciones Q4_K_M o inferiores; en GPUs de 12 GB solo con Q2_K o Q3_K_S y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; tambien vLLM si se usa el modelo base en safetensors (no el GGUF).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kitchoon-Reforged-26B-A4B | 25,2 B totales / ~4 B activos | no disponible | Apache 2.0 | GGUF, safetensors | MoE Gemma 4, roleplay sin censura |
| Mixtral 8x7B | 46,7 B totales / ~12,9 B activos | 32K | Apache 2.0 | GGUF, safetensors | MoE generalista, no afinado para roleplay |
| Gemma 2 27B | 27 B densos | 8K | Gemma license | GGUF, safetensors | Denso, con filtros de seguridad |
| Qwen2.5 32B | 32,5 B densos | 128K | Apache 2.0 | GGUF, safetensors | Denso, multilingue, contexto largo |

La comparativa se basa en caracteristicas publicas conocidas de esos modelos; no hay datos de benchmarks del modelo evaluado para comparar rendimiento numerico.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al estar entrenado principalmente con datasets en ingles (oasst2, no_robots), puede presentar sesgos propios de esos corpus.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como todo modelo de lenguaje, puede generar contenido factualmente incorrecto.
- Limitaciones de contexto o idioma: solo se declara soporte de ingles; la longitud de contexto no esta documentada. El uso en otros idiomas puede degradar la calidad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, siempre que se incluya el aviso de licencia y atribucion.
- Caveat importante: el modelo esta etiquetado como "uncensored" y "heretic", lo que implica que no aplica filtros de seguridad. En produccion, el operador debe implementar sus propias salvaguardas para contenido sensible, legal y etico.
- El modelo es una cuantizacion GGUF de un modelo base; las cuantizaciones Q2 y Q3 pueden degradar notablemente la calidad de generacion.
- El repo ocupa 182,9 GB en total por incluir todas las cuantizaciones; descargar solo el archivo necesario.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/mradermacher/Kitchoon-Reforged-26B-A4B-GGUF
- Modelo base: https://huggingface.co/SubMaroon/Kitchoon-Reforged-26B-A4B
- Quants con imatrix: https://huggingface.co/mradermacher/Kitchoon-Reforged-26B-A4B-i1-GGUF
- Pagina de descarga del cuantizador: https://hf.tst.eu/model#Kitchoon-Reforged-26B-A4B-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Datasets de entrenamiento: https://huggingface.co/datasets/OpenAssistant/oasst2, https://huggingface.co/datasets/HuggingFaceH4/no_robots, https://huggingface.co/datasets/openbmb/UltraData-SFT-2605, https://huggingface.co/datasets/openai/gsm8k
