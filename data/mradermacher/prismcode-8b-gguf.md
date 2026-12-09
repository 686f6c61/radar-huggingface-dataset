# mradermacher/PrismCode-8B-GGUF

## Resumen

PrismCode-8B-GGUF es la distribucion en formato GGUF del modelo PrismCode-8B, desarrollado originalmente por el usuario flintglass y cuantizado por mradermacher. Se trata de un modelo de lenguaje especializado en generacion de codigo, construido sobre la arquitectura Qwen3 y afinado mediante tecnicas de aprendizaje por refuerzo con retroalimentacion verificable (RLVR) y optimizacion de politica proximal relativa a grupos (GRPO), con evaluacion sobre el conjunto de datos EvalPlus. El modelo cuenta con 8.190.735.360 parametros totales y esta liberado bajo licencia Apache 2.0.

La relevancia de esta ficha radica en que el repositorio original contiene unicamente los pesos en safetensors, mientras que esta version GGUF permite su despliegue en entornos con recursos limitados mediante llama.cpp, Ollama y otras herramientas compatibles. La cuantizacion de mradermacher ofrece un abanico de opciones que van desde Q2_K (3,4 GB) hasta f16 (16,5 GB), lo que facilita su ejecucion en GPUs de consumo.

El modelo esta orientado a tareas de programacion, con enfasis en Python, y ha sido entrenado sobre el corpus Flintglass/PrismCode-Hard-Corpus. Su licencia permisiva y su compatibilidad con endpoints estandar lo convierten en una opcion atractiva para integracion en pipelines de desarrollo y asistentes de codigo autoalojados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3, un transformer decoder-only con atencion por ventanas deslizantes y mecanismos de atencion completa en capas alternas, aunque los detalles exactos de la configuracion no se especifican en la informacion disponible. El proceso de entrenamiento combina un ajuste supervisado inicial con una fase de aprendizaje por refuerzo utilizando RLVR (Reinforcement Learning with Verifiable Rewards) y GRPO (Group Relative Policy Optimization), tecnicas que emplean senales de recompensa verificables, como la correcta ejecucion de tests unitarios, para optimizar la calidad del codigo generado. La evaluacion durante el entrenamiento se realizo sobre el benchmark EvalPlus, que mide la correccion funcional del codigo generado mas alla de la coincidencia superficial.

El corpus de entrenamiento, Flintglass/PrismCode-Hard-Corpus, esta disenado especificamente para tareas de codigo de dificultad elevada, lo que sugiere un enfasis en problemas complejos de programacion. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion detallada del dataset ni la presencia de fases de DPO o RLHF adicionales.

## Capacidades

- Generacion de codigo en Python, con especializacion en problemas de dificultad alta y tareas de programacion competitiva.
- Razonamiento paso a paso orientado a la resolucion de problemas algoritmicos.
- Capacidad de generar codigo funcionalmente correcto, optimizado mediante RLVR con verificacion automatica.
- Soporte de conversacion multi-turno (formato conversational).
- Compatibilidad con endpoints estandar de transformers y herramientas de inferencia GGUF.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se ha documentado soporte explicito de tool calling, function calling, agentes o modos de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Asistente de programacion autoalojado: el modelo puede desplegarse en local mediante llama.cpp u Ollama para ofrecer autocompletado y generacion de funciones Python en entornos con requisitos de privacidad, usando cuantizaciones Q4_K_M (5,1 GB) que caben en GPUs de consumo.
- Generacion de tests unitarios: dado que el modelo fue entrenado con senales de verificacion funcional (EvalPlus), es adecuado para generar casos de prueba que validen el comportamiento del codigo, integrándose en pipelines de CI/CD.
- Resolucion de problemas algoritmicos: su entrenamiento sobre un corpus de dificultad alta lo hace util para plataformas de practica de programacion competitiva o entornos educativos que requieran soluciones correctas y eficientes.
- Refactorizacion de codigo Python: el modelo puede recibir fragmentos de codigo y proponer versiones optimizadas o mas legibles, aprovechando su especializacion en Python y su capacidad conversacional.
- Documentacion automatica de funciones: puede generar docstrings y comentarios explicativos a partir del codigo fuente, reduciendo el trabajo manual en proyectos grandes.
- Prototipado rapido en notebooks: su despliegue ligero en formato GGUF permite integrarlo en entornos de ciencia de datos donde se necesita generar codigo exploratorio sin depender de APIs externas.
- Traduccion de pseudocodigo a Python: el modelo puede convertir descripciones en lenguaje natural o pseudocodigo en implementaciones funcionales, util para equipos que documentan algoritmos antes de codificarlos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3,4 GB (Q2_K) y 16,5 GB (f16), pasando por 5,1 GB (Q4_K_M, recomendado) y 8,8 GB (Q8_0).
- GPU recomendadas: RTX 3060 12 GB o superior para cuantizaciones Q4_K_M y Q5_K_M; RTX 4090 o A100 para f16 y Q8_0 con contexto largo.
- Cabe en GPU de consumo: si, en modelos como RTX 3060, RTX 4060 Ti, RTX 4070 y superiores con cuantizaciones Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y cualquier runtime compatible con GGUF. Para el modelo base en safetensors: transformers, vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Especializacion |
|---|---|---|---|---|---|
| PrismCode-8B-GGUF | 8,19 B | no disponible | Apache 2.0 | GGUF | Codigo Python, RLVR |
| Qwen2.5-Coder-7B | 7,6 B | 128 K | Apache 2.0 | safetensors, GGUF | Codigo general |
| DeepSeek-Coder-V2-Lite | 16 B (2,4 B activos) | 128 K | DeepSeek License | safetensors, GGUF | Codigo general, MoE |
| CodeLlama-7B | 6,7 B | 16 K | Llama 2 License | safetensors, GGUF | Codigo general |

La comparativa se basa en caracteristicas publicas de modelos de la misma categoria; no se dispone de datos de rendimiento comparativo para PrismCode-8B en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado principalmente en ingles; su rendimiento en castellano u otros idiomas no esta documentado y probablemente sea limitado.
- No se dispone de informacion sobre la longitud de contexto soportada, lo que impide garantizar su uso en tareas que requieran ventanas extensas.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en la generacion de APIs o librerias inexistentes.
- La especializacion en Python y en problemas de dificultad alta puede reducir su rendimiento en otros lenguajes o en tareas de codigo mas sencillas.
- Aunque la licencia es Apache 2.0, el modelo base Qwen3 puede tener condiciones adicionales que deben verificarse antes de un uso comercial.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_S) pueden degradar notablemente la correccion del codigo generado; se recomienda Q4_K_M o superior para produccion.
- No se han documentado mecanismos de tool calling ni soporte para agentes, lo que limita su integracion en flujos automatizados complejos.
- El repositorio tiene 0 likes y 1666 descargas, lo que sugiere una validacion comunitaria limitada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/PrismCode-8B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismCode-8B
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/PrismCode-8B-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#PrismCode-8B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismCode-Hard-Corpus
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Web de nethype GmbH: https://www.nethype.de/
