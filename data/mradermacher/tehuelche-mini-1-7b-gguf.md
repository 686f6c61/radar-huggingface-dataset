# mradermacher/Tehuelche-mini-1.7B-GGUF

## Resumen

Tehuelche-mini-1.7B-GGUF es la version cuantizada en formato GGUF del modelo AI-Tech-AR/Tehuelche-mini-1.7B, un modelo de lenguaje conversacional de 1,7B parametros orientado al espanol y desarrollado por AI-Tech-AR. La cuantizacion la ha realizado mradermacher, un autor conocido por publicar conversiones GGUF de modelos open source para su uso con llama.cpp y herramientas compatibles.

El modelo esta pensado para tareas de generacion de texto en espanol, con enfasis en RAG (retrieval-augmented generation) y aplicaciones conversacionales, segun indican los tags de la model card y los datasets de entrenamiento empleados (SQAC, RAG_Multilingual, aya_dataset y oasst2). Su tamano reducido permite desplegarlo en hardware de consumo, lo que resulta relevante para desarrolladores que necesitan un modelo ligero en espanol para prototipado, asistentes locales o pipelines de RAG sin depender de infraestructura en la nube.

Esta publicacion de mradermacher ofrece 12 variantes de cuantizacion (desde Q2_K hasta f16) junto con los pesos originales, facilitando la descarga y ejecucion con llama.cpp, Ollama u otros runtimes compatibles con GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiquetado como qwen3 en la model card; basado en LoRA sobre el modelo base) |
| Parametros totales | 1,7B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 y f16 |
| Idiomas soportados | espanol (es) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | GGUF (cuantizaciones de mradermacher); modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base mas alla de las etiquetas `qwen3` y `lora`, que sugieren que Tehuelche-mini-1.7B se ha construido mediante ajuste fino con LoRA sobre una arquitectura tipo Qwen3 de 1,7B parametros. Al tratarse de una publicacion de cuantizacion, mradermacher no proporciona informacion adicional sobre capas, atencion, activaciones ni hiperparametros.

Los datasets listados en la model card del modelo base son PlanTL-GOB-ES/SQAC (preguntas y respuestas en espanol), projecte-aina/RAG_Multilingual (datos multilingues orientados a RAG), CohereLabs/aya_dataset (instrucciones multilingues) y OpenAssistant/oasst2 (conversaciones multi-turno). No se especifica el volumen de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo fases de RLHF o DPO. La cuantizacion realizada por mradermacher es de tipo estatica (sin imatrix ni weighted quants segun la model card).

## Capacidades

- Generacion de texto conversacional en espanol.
- Aplicaciones de RAG (retrieval-augmented generation) segun los datasets y tags del modelo.
- Instrucciones y dialogos multi-turno (dataset oasst2).
- Generacion de codigo y matematicas: no disponible de forma explicita en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al espanol segun la model card.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Asistente conversacional local en espanol: el modelo puede ejecutarse con llama.cpp o Ollama en equipos de consumo gracias a sus cuantizaciones de 0,9 a 1,9 GB, ofreciendo un asistente en espanol sin conexion a servicios en la nube.
- Pipelines de RAG en espanol: entrenado con SQAC y RAG_Multilingual, es adecuado para responder preguntas sobre documentos recuperados en aplicaciones de busqueda semantica o atencion al cliente.
- Prototipado de chatbots para desarrolladores: permite iterar rapidamente sobre disenos conversacionales en espanol con requisitos de hardware minimos.
- Generacion de respuestas en entornos con restricciones de privacidad: al ejecutarse localmente con GGUF, los datos no salen del dispositivo, lo que encaja en escenarios con requisitos de cumplimiento.
- Fine-tuning y evaluacion comparativa: sirve como base para experimentos de adaptacion con LoRA sobre modelos ligeros en espanol.
- Educacion y demos: el tamano reducido permite ejecutar el modelo en portatiles o Raspberry Pi con cuantizaciones Q2_K o Q3_K para demostraciones en aula o talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano y cuantizacion): aproximadamente 1 GB con Q2_K, 1,2 GB con Q4_K_M, 1,5 GB con Q6_K y 1,9 GB con Q8_0, mas overhead del runtime.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM para Q4_K_M; RTX 3060, RTX 4060 o superiores permiten ejecutar todas las cuantizaciones con comodidad.
- Cabe en GPU consumer: si, practicamente cualquier GPU moderna e incluso CPU con 4-8 GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-webui, LM Studio y cualquier runtime compatible con GGUF; el modelo base puede servirse con transformers, vLLM o TGI si se dispone de los pesos safetensors originales.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Tehuelche-mini-1.7B-GGUF | 1,7B | no disponible | es | CC-BY-SA-4.0 | GGUF |
| Modelo base AI-Tech-AR/Tehuelche-mini-1.7B | 1,7B | no disponible | es | CC-BY-SA-4.0 | safetensors |
| Alternativas de 1-2B en espanol | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el modelo se ha entrenado sobre datasets que pueden contener sesgos de sus fuentes originales (SQAC, aya_dataset, oasst2).
- Riesgo de alucinacion: inherente a modelos de 1,7B parametros; conviene validar sus respuestas en aplicaciones criticas.
- Limitaciones de contexto o idioma: el modelo esta orientado exclusivamente al espanol segun la model card; no se especifica la ventana de contexto maxima.
- Restricciones de licencia: CC-BY-SA-4.0 exige atribucion y que las obras derivadas se distribuyan bajo la misma licencia, lo que puede afectar a su uso comercial en productos propietarios.
- Caveat para produccion: el recuento de parametros no esta verificado y la model card no detalla arquitectura ni evaluciones; conviene validar el modelo antes de usarlo en entornos productivos.
- Las cuantizaciones estaticas de menor bit (Q2_K, Q3_K_S) pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso general.

## Enlaces

- Hugging Face (cuantizacion GGUF): https://huggingface.co/mradermacher/Tehuelche-mini-1.7B-GGUF
- Modelo base: https://huggingface.co/AI-Tech-AR/Tehuelche-mini-1.7B
- Pagina de conveniencia de cuantizaciones: https://hf.tst.eu/model#Tehuelche-mini-1.7B-GGUF
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de comparacion de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Datasets de entrenamiento: https://huggingface.co/datasets/PlanTL-GOB-ES/SQAC, https://huggingface.co/datasets/projecte-aina/RAG_Multilingual, https://huggingface.co/datasets/CohereLabs/aya_dataset, https://huggingface.co/datasets/OpenAssistant/oasst2
