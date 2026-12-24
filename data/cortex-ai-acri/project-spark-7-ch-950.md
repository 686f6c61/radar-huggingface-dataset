# cortex-ai-acri/Project-Spark-7-Ch-950

## Resumen

Project-Spark-7-Ch-950 (tambien etiquetado como NOVA-Spark-7-950) es un checkpoint experimental de la serie NOVA-Spark-7 desarrollada por Cortex AI, un proyecto independiente de IA open source. Se trata de un fine-tuning y entrenamiento continuado sobre Google Gemma 4 E4B IT, con el checkpoint previo NOVA-Spark-7-825 como base intermedia. El modelo tiene 7.996.156.490 parametros totales y un repositorio de 16,0 GB en formato safetensors, con licencia Apache 2.0.

El objetivo declarado del proyecto es construir un asistente versatil que cubra razonamiento, matematicas, programacion, depuracion, conocimiento cientifico, escritura creativa, roleplay y flujos agenticos con uso de herramientas. La model card lo etiqueta como experimental y de tipo any-to-any, e incluye numerosos datasets de destilacion de modelos propietarios (Claude Opus, GPT, GLM, MiniMax) junto con datasets de matematicas, agentes, SQL y corpus en kazajo y ruso.

Es relevante ahora porque representa un caso de estudio de un proyecto pequeno que aplica tecnicas de destilacion masiva de trazas de modelos frontera sobre una base abierta Gemma 4, con soporte multilingue anunciado para kazajo, ruso e ingles. La disponibilidad es muy limitada: 62 descargas y 0 likes en el momento de la revision, sin resultados de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Google Gemma 4 E4B IT (detalles internos no disponibles) |
| Parametros totales | 7.996.156.490 (~8 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/INT8 no anunciadas) |
| Idiomas soportados | kazajo, ruso, ingles (segun tags; la metadata del Hub indica "no disponibles") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Google Gemma 4 E4B IT y se construye como un pipeline de fine-tuning y entrenamiento continuado a lo largo de varios checkpoints (512, 650, 825 y el actual 950). La model card no detalla la arquitectura interna, pero el pipeline_tag "any-to-any" y la familia Gemma 4 sugieren una base multimodal orientada a entrada imagen-texto y generacion de texto. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO.

La innovacion principal declarada es la escala y diversidad de la mezcla de datos de SFT, que incluye decenas de datasets de trazas de razonamiento destiladas de modelos frontera (Claude Opus 4.5/4.6, GPT 5.4/5.5/5.6, GLM 5.1/5.2, MiniMax-M3), datasets de agentes y uso de herramientas (xLAM, Glaive function calling, Hermes function calling, Nemotron-SFT-Agentic, SWE-smith trajectories, Nemotron-Terminal-Corpus), matematicas (OpenR1-Math-220k, NuminaMath-CoT, OpenMathReasoning, GSM8K), ciencia (MegaScience, camel-ai physics/chemistry/biology) y corpus especificos en kazajo y ruso. La model card menciona tambien la etiqueta "replay", lo que indica tecnicas de repeticion de datos para mitigar el olvido catastrofico entre checkpoints.

## Capacidades

- Generacion de texto y razonamiento estructurado en multiples pasos.
- Razonamiento matematico y logico, orientado a resolucion de problemas y explicaciones didacticas.
- Generacion, depuracion y explicacion de codigo en distintos lenguajes.
- Conocimiento cientifico (fisica, quimica, biologia) con foco en contexto educativo.
- Escritura creativa y roleplay multirrol.
- Function calling y tool use con interacciones estructuradas.
- Flujos agenticos con tareas multi-paso y tareas orientadas a terminal.
- Generacion y analisis de SQL y comprension de tablas.
- Capacidades multilingues: kazajo, ruso e ingles.
- Etiquetas "any-to-any" y "image-text-to-text" en los tags, lo que apunta a soporte multimodal de entrada, aunque no hay descripcion detallada en la model card.

## Casos de uso

- Asistente de programacion y depuracion: con los datasets de trazas de codigo y debugging, el modelo puede resolver errores en repositorios y explicar la causa raiz en tareas de CI/CD asistidas.
- Agente con function calling: integrable en flujos con herramientas estructuradas (APIs, busquedas, ejecucion controlada) usando su soporte declarado de tool calling.
- Tareas de terminal: util como asistente para generacion de comandos shell y analisis de salidas en entornos DevOps.
- Analisis de datos y SQL: para generar y revisar consultas SQL y responder preguntas sobre tablas tabulares, gracias a los datasets de text-to-SQL y TableInstruct.
- Educacion matematica y cientifica: util para generar explicaciones paso a paso de problemas de matematicas, fisica, quimica y biologia en contextos escolares.
- Soporte en kazajo y ruso: el modelo puede atender consultas y generar contenido en esos idiomas, algo poco frecuente en modelos de 8 B abiertos.
- Escritura creativa y roleplay: generacion de relatos, prompts y conversaciones inmersivas.
- Asistente multimodal basico: el tag any-to-any permite plantear tareas de descripcion de imagenes y comprension conjunta de texto e imagen, aunque sin detalles tecnicos publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16, ~8 B de parametros): aproximadamente 16-18 GB.
- En cuantizacion 8 bits: aproximadamente 8-10 GB.
- En cuantizacion 4 bits (si se genera una version GGUF no oficial): aproximadamente 5-6 GB.
- GPU recomendadas: A100, H100, L40S o RTX 4090 para BF16; RTX 3090 (24 GB) suficiente para BF16 con margen ajustado.
- Consumer GPU apta: si y cabe en GPUs de 8-16 GB tras cuantizacion (aunque no se han publicado cuantizaciones oficiales).
- Opciones de despliegue: transformers (libreria declarada), y presumiblemente vLLM, TGI o llama.cpp si se generan conversiones; no consta soporte nativo de Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Project-Spark-7-Ch-950 | ~8 B | no disponible | Apache 2.0 | 62 descargas, 0 likes | Checkpoint experimental sobre Gemma 4 E4B IT |
| google/gemma-4-E4B-it | no disponible en la informacion | no disponible | Google Gemma terms | Ampliamente disponible | Modelo base oficial de Google |
| cortex-ai-nova/NOVA-Spark-7-825 | ~8 B (checkpoint anterior) | no disponible | Apache 2.0 | Disponible | Checkpoint previo del mismo proyecto |
| cortex-ai-nova/NOVA-Spark-7-650 | no disponible | no disponible | Apache 2.0 | Disponible | Checkpoint anterior |

La comparativa con otros modelos abiertos de ~8 B (como Llama 3.1 8B Instruct, Qwen 2.5 7B) no se incluye porque no se dispone de datos de rendimiento del modelo para establecer una comparacion justa.

## Limitaciones y advertencias

- Modelo marcado explicitamente como experimental y "checkpoint": no se garantiza estabilidad ni calidad final.
- No se han publicado benchmarks; el rendimiento real frente al modelo base o a modelos similares es desconocido.
- La mezcla de datos incluye trazas destiladas de modelos propietarios (Claude Opus, GPT, GLM, MiniMax) cuyo uso y redistribucion como dataset puede tener implicaciones legales en funcion de la jurisdiccion; aunque la licencia del repo es Apache 2.0, conviene revisar la procedencia de los datos.
- La metadata del Hub indica "Idiomas: no disponibles", en conflicto con los tags (kazajo, ruso, ingles). No hay verificacion independiente del soporte real.
- El pipeline es any-to-any, pero no se describe el stack multimodal ni el modelo de vision subyacente, lo que dificulta su uso en produccion multimodal.
- No se especifica la longitud de contexto efectiva, ni si la ventana nativa de Gemma 4 se ha preservado tras el fine-tuning.
- Riesgo de alucinacion y de sesgos propio de SFT sobre trazas destiladas sinteticamente, con foco en dominios de codigo y matematicas; el comportamiento fuera de dominio no esta documentado.
- La disponibilidad es muy baja (62 descargas) y no hay comunidad que haya validado el modelo, lo que reduce la confianza para despliegues en produccion.
- El tamaño del repo (16 GB) sugiere que se publican pesos en varios formatos o con checkpoints intermedios; conviene revisar la rama y los archivos antes de descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cortex-ai-acri/Project-Spark-7-Ch-950
- Checkpoint actual del proyecto original: https://huggingface.co/cortex-ai-nova/NOVA-Spark-7-950
- Checkpoint previo NOVA-Spark-7-825: https://huggingface.co/cortex-ai-nova/NOVA-Spark-7-825
- Checkpoint previo NOVA-Spark-7-650: https://huggingface.co/cortex-ai-nova/NOVA-Spark-7-650
- Checkpoint previo NOVA-Spark-7-512: https://huggingface.co/cortex-ai-nova/NOVA-Spark-7-512
- Organizacion Cortex AI: https://huggingface.co/cortex-ai-nova
- Modelo base Google Gemma 4 E4B IT: https://huggingface.co/google/gemma-4-E4B-it
