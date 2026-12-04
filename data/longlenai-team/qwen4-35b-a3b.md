# longlenai-team/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado por el equipo longlenai-team en Hugging Face bajo licencia Apache 2.0. Se presenta como parte de la serie abierta Qwen4, construida sobre la misma arquitectura y tecnicas de entrenamiento que el modelo insignia Qwen4-Max. Combina un transformer hibrido con atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention), junto con una capa de mezcla de expertos (MoE) y embeddings de n-gramas, lo que le permite operar con una ventana de contexto nativa de 1.048.576 tokens.

El modelo declara 35.000 millones de parametros con 3.000 millones activos por token, mas 20.000 millones adicionales en embeddings de n-gramas y 2.000 millones en un modulo MTP (multi-token prediction). El repositorio de safetensors suma 56.823.261.843 parametros reales, coherente con la suma de componentes. Su diseno esta orientado a eficiencia en inferencia de secuencias largas y a tareas agenticas de horizonte prolongado, con soporte de tool calling y razonamiento multi-paso.

La relevancia actual del modelo radica en su combinacion de contexto de un millon de tokens, esparsidad agresiva (8 expertos enrutados mas 1 compartido de 256 totales) y capacidades multimodales, todo bajo una licencia permisiva que facilita el despliegue autoalojado. El pipeline declarado es image-text-to-text, por lo que integra un codificador de vision ademas del modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con Gated DeltaNet (atencion lineal) y Qwen Sparse Attention, capas MoE, embeddings de n-gramas y MTP |
| Parametros totales | 35B en el LM (56.823.261.843 en safetensors, incluyendo embeddings de n-gramas y MTP) |
| Parametros activos | 3B por token (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo emplea un diseno hibrido de 40 capas con un patron repetido 10 veces: tres bloques compuestos por Gated DeltaNet seguido de MoE, y un bloque con Qwen Sparse Attention seguido de MoE. Gated DeltaNet usa 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimension de cabeza 256, RoPE de 64 dimensiones y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida; el presupuesto de atencion dispersa es de 512 bloques (2048 tokens). La dimension oculta es 2048 y el embedding de tokens esta acolchado a 248.320.

La capa MoE contiene 256 expertos con dimension intermedia 512, activando 8 enrutados mas 1 compartido por token. Ademas, incorpora 10 millones de embeddings de bigramas y trigramas en la capa 2, que mejoran la calidad sin coste adicional de computo ni memoria de acelerador. El modulo Gated Residual tiene 4 ramas con rango de cuello de botella 256. El modulo MTP consta de 1 capa entrenada con multiples pasos, orientada a decodificacion especulativa y prediccion multi-token. El modelo se entrena en dos fases (preentrenamiento y postentrenamiento), aunque la model card no detalla el numero de tokens, la composicion del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con niveles de esfuerzo de pensamiento (thinking) claramente separados y mas concisos que en iteraciones anteriores.
- Comprension de imagenes y texto (pipeline image-text-to-text), incluyendo tareas de graficos y documentos visuales.
- Generacion de codigo, con enfasis declarado en desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Soporte de tool calling y function calling, orientado a flujos agenticos.
- Capacidades agenticas de horizonte largo: entrega sostenida de tareas, menos rondas de interaccion y menor coste total por tarea.
- Capacidades multilingues: la model card no especifica la lista de idiomas soportados.
- Modo de pensamiento (etiquetas think) con niveles de esfuerzo configurables.
- Contexto nativo de 1.048.576 tokens para documentos y conversaciones muy extensas.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con historiales muy largos gracias a su ventana de 1.048.576 tokens, sin necesidad de truncar o resumir el contexto de interacciones previas.
- Generacion de codigo en produccion: su soporte de tool calling y su capacidad para tareas de frontend y desarrollo de videojuegos lo hacen adecuado para integrarse en pipelines de CI/CD y asistentes de IDE que consultan herramientas externas.
- Agentes autonomos de larga duracion: tareas que requieren decenas de pasos y contexto acumulado (investigacion, automatizacion de flujos de trabajo) se benefician de la esparsidad de 3B parametros activos y del contexto de un millon de tokens.
- Analisis de documentos extensos y multimodal: procesamiento de contratos, informes o expedientes con imagenes y texto combinados, aprovechando el codificador de vision y la ventana de contexto nativa.
- Asistencia a trabajo del conocimiento: la model card menciona un benchmark interno (Work360) orientado a flujos industriales y profesionales, lo que sugiere uso en tareas de productividad empresarial.
- Despliegue autoalojado en infraestructura propia: la licencia Apache 2.0 y la compatibilidad con vLLM, SGLang y TokenSpeed permiten servir el modelo en entornos privados sin dependencia de API externa.
- Razonamiento sobre graficos y visualizacion de datos: la model card cita un benchmark de ChartoGraphy, lo que apunta a casos de interpretacion de graficos e imagenes tecnicas.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks, pero no proporciona los valores numericos en texto. Los benchmarks citados son Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1 y AutomationBench-AA (fuente: Artificial Analysis), APEX-Agents v1.1 (leaderboard de Mercor), Work360 (benchmark interno) y ChartoGraphy. No se dispone de las cifras concretas en la informacion proporcionada.

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 113,7 GB en safetensors (precision completa o BF16). En cuantizacion de 8 bits se estimarian unos 57 GB, y en 4 bits unos 29 GB, aunque la model card no confirma los tipos de cuantizacion soportados.
- GPU recomendadas: para pesos completos en BF16 se requiere un conjunto multi-GPU de clase A100/H100 (por ejemplo, 2x H100 80 GB o 4x A100 80 GB). Para cuantizacion de 4 bits podria caber en una sola GPU de 48 GB o en configuraciones de 2x RTX 4090.
- Cabe en GPU de consumo: probablemente solo en cuantizaciones agresivas (4 bits) y con offloading parcial; no confirmado por el autor.
- Opciones de despliegue: transformers, vLLM, SGLang y TokenSpeed, segun la model card. Tambien se menciona compatibilidad con endpoints.
- Latencia y throughput: no disponibles. La arquitectura esta disenada para reducir la huella de cache y acelerar la inferencia en secuencias largas, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 35B (+20B n-gram +2B MTP) | 3B | 1.048.576 | Apache 2.0 | Hugging Face |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | API / blog |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: la model card no documenta sesgos especificos; como modelo entrenado con datos web, es probable que herede sesgos de genero, raza y cultura, pero no se detalla.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; el modelo puede generar contenido facticamente incorrecto, especialmente en tareas de conocimiento especializado.
- Limitaciones de contexto o idioma: aunque el contexto nativo es de 1.048.576 tokens, el rendimiento en el extremo de la ventana no esta cuantificado. La lista de idiomas soportados no esta disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la model card.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere una publicacion muy reciente o poco validada por la comunidad. El repositorio ocupa 113,7 GB, lo que exige infraestructura de almacenamiento y memoria considerable. La model card no detalla el dataset de entrenamiento ni los procesos de alineacion, lo que limita la evaluacion de riesgos.
- El identificador del autor (longlenai-team) no coincide con el equipo oficial de Qwen; conviene verificar la procedencia de los pesos antes de usarlos en produccion.

## Enlaces

- [Hugging Face: longlenai-team/Qwen4-35B-A3B](https://huggingface.co/longlenai-team/Qwen4-35B-A3B)
- [Blog de Qwen4-Max](https://qwen.ai/blog?id=qwen4-max)
- [Qwen Cloud: Qwen4-35B-A3B](https://www.qwencloud.com/models/qwen4-35b-a3b)
- [Qwen Cloud](https://www.qwencloud.com)
- [SGLang](https://www.sglang.io/)
- [Cookbook de SGLang para Qwen4-35B-A3B](https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B)
- [vLLM](https://vllm.ai/)
- [Artificial Analysis](https://artificialanalysis.ai/)
- [Leaderboard APEX-Agents de Mercor](https://www.mercor.com/apex/apex-agents-leaderboard/)
