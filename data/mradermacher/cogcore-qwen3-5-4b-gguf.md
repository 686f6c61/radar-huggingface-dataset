# mradermacher/CogCore-Qwen3.5-4B-GGUF

## Resumen

CogCore-Qwen3.5-4B-GGUF es la version cuantizada en formato GGUF del modelo johnrobinsn/CogCore-Qwen3.5-4B, un modelo de 4.205.751.296 parametros derivado de la familia Qwen3.5 y orientado a razonamiento y uso de herramientas. La cuantizacion la ha realizado mradermacher, un autor habitual de repositorios GGUF en Hugging Face, y esta pensada para su despliegue en entornos locales mediante llama.cpp, Ollama u otros runtimes compatibles con GGUF.

El modelo original incorpora etiquetas de tipo cognitive-core, reasoning, rlvr, grpo y tool-use, lo que indica un entrenamiento orientado a razonamiento con refuerzo mediante verificacion (RLVR) y optimizacion de politica con GRPO, ademas de capacidades de llamada a herramientas. Al tratarse de una cuantizacion estatica del modelo base, no anade capacidades nuevas: su valor esta en ofrecer pesos comprimidos (desde 2,1 GB en Q2_K hasta 8,5 GB en f16) que permiten ejecutar un modelo de 4B con requisitos de memoria reducidos.

La relevancia actual radica en que los modelos pequenos con razonamiento y tool calling son candidatos para agentes locales y pipelines de automatizacion en hardware de consumo. No obstante, la ficha del repositorio no documenta datos de entrenamiento, contexto, benchmarks ni detalles de arquitectura mas alla de lo inferible de los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5 (detalles especificos no disponibles) |
| Parametros totales | 4.205.751.296 (aproximadamente 4,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, ademas de mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repositorio cuantizado); el modelo base esta en formato transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su pertenencia a la familia Qwen3.5 y de los tags que lo describen como modelo de razonamiento con RLVR y GRPO. Los tags "cognitive-core", "reasoning", "rlvr", "grpo" y "tool-use" sugieren un entrenamiento con refuerzo basado en verificacion de recompensas y optimizacion de politica por grupo, orientado a mejorar el razonamiento multi-paso y el uso de herramientas. No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset, fases de RLHF o DPO, ni innovaciones tecnicas concretas.

El repositorio cuantizado incluye ficheros mmproj (Q8_0 y f16), lo que indica que el modelo base podria tener componentes multimodales (vision), aunque la model card no lo confirma explicitamente. La cuantizacion es estatica y de tipo "convert_type: hf"; el autor indica que no ha generado cuantizaciones ponderadas o con imatrix en el momento de publicar el repositorio.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento multi-paso, segun los tags "reasoning" y "cognitive-core".
- Uso de herramientas y llamadas a funciones (tool-use), segun los tags del repositorio.
- Entrenamiento con RLVR y GRPO, orientado a tareas verificables de razonamiento.
- Posible soporte multimodal (vision) por la presencia de ficheros mmproj, no confirmado en la model card.
- Capacidades multilingues: solo ingles declarado; no se indica soporte de otros idiomas.
- No se documentan capacidades de agente autonomo, modo thinking explicito ni audio.

## Casos de uso

- Agentes locales de uso de herramientas: el tag "tool-use" y el formato GGUF permiten ejecutar el modelo con llama.cpp u Ollama para orquestar llamadas a APIs y funciones en entornos de escritorio o servidores pequenos.
- Razonamiento verificable en pipelines de datos: el entrenamiento con RLVR y GRPO lo hace adecuado para tareas de resolucion de problemas con respuesta comprobable, como matematicas basicas o clasificacion logica, en un entorno controlado.
- Asistente conversacional en ingles en hardware de consumo: con cuantizaciones Q4_K_M (2,8 GB) o Q5_K_M (3,2 GB) cabe en GPUs de 8 GB, permitiendo un chatbot local sin dependencia de la nube.
- Prototipado de agentes multi-paso: su tamano de 4,2B y su orientacion a razonamiento lo hacen util para experimentar con cadenas de pensamiento y descomposicion de tareas antes de escalar a modelos mayores.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes de cuantizacion, lo que permite medir el impacto de la compresion en calidad y velocidad en un mismo modelo.
- Integracion en aplicaciones de escritorio con requisitos de privacidad: al ejecutarse en local con GGUF, los datos no salen del equipo, algo relevante para procesamiento de texto confidencial en ingles.
- Fine-tuning ligero o destilacion: el modelo base en transformers (4,2B) puede servir como punto de partida para ajustes especificos en tareas de razonamiento o tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K aproximadamente 2,1 GB; Q4_K_M aproximadamente 2,8 GB; Q8_0 aproximadamente 4,6 GB; f16 aproximadamente 8,5 GB (mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090 o superiores para mayor velocidad; A100/H100 no son necesarias para un modelo de 4B.
- Cabe en GPU de consumo: si, en GPUs de 8 GB o mas con cuantizaciones Q4_K_M o Q5_K_M; en GPUs de 6 GB con Q3_K_M o Q4_K_S.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y otros runtimes compatibles con GGUF; el modelo base puede ejecutarse con transformers y, potencialmente, vLLM o TGI en formato no cuantizado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| CogCore-Qwen3.5-4B-GGUF | 4,2B | no disponible | Apache 2.0 | GGUF | Cuantizacion de un modelo Qwen3.5 con RLVR/GRPO y tool-use |
| Qwen3.5-4B (base) | 4,2B | no disponible | no disponible | transformers | Modelo original de la familia Qwen3.5; no se dispone de ficha en la informacion |
| Alternativas de 4B en GGUF | no disponible | no disponible | no disponible | GGUF | No se dispone de datos concretos de modelos comparables en la informacion proporcionada |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- No se documentan datos de entrenamiento, composicion del dataset ni proceso de alineacion, lo que dificulta evaluar sesgos y riesgos de alucinacion.
- La model card no incluye benchmarks, por lo que no hay evidencia publicada de calidad frente a modelos similares.
- La cuantizacion introduce perdida de calidad, especialmente en Q2_K y Q3_K_S; para produccion se recomienda Q4_K_M o superior.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base podria tener condiciones adicionales no reflejadas en esta ficha; conviene revisar la ficha del modelo original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- La presencia de ficheros mmproj sugiere componentes multimodales, pero no se documenta su funcionamiento ni calidad; no debe asumirse soporte de vision sin verificacion.
- El autor indica que no hay cuantizaciones ponderadas o con imatrix disponibles, lo que puede afectar a la calidad de las cuantizaciones de baja precision.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/CogCore-Qwen3.5-4B-GGUF
- Modelo base: https://huggingface.co/johnrobinsn/CogCore-Qwen3.5-4B
- Pagina de descargas del autor: https://hf.tst.eu/model#CogCore-Qwen3.5-4B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
