# moltherm5/Qwen3-235B-A22B

## Resumen

Qwen3-235B-A22B es un modelo de lenguaje causal de tipo mixture-of-experts (MoE) desarrollado por el equipo Qwen (Alibaba). Con 235.000 millones de parametros totales y 22.000 millones activos por token, se posiciona como la variante mas grande de la familia Qwen3, disenada para tareas de razonamiento complejo, generacion de codigo, matematicas y uso como agente con llamadas a herramientas.

El modelo destaca por integrar en una sola arquitectura dos modos de operacion conmutables: un modo de razonamiento (thinking) y un modo directo (non-thinking), controlables mediante el parametro `enable_thinking` en la plantilla de chat. Su ventana de contexto nativa es de 32.768 tokens, ampliable a 131.072 mediante tecnicas de escalado posicional YaRN.

Esta ficha se elabora a partir de la model card publicada en el repositorio de Hugging Face `moltherm5/Qwen3-235B-A22B`, que es un espejo del modelo original `Qwen/Qwen3-235B-A22B`. La licencia Apache 2.0 y el soporte en ecosistemas como vLLM, SGLang, llama.cpp u Ollama lo hacen relevante para despliegues en produccion y evaluacion de modelos abiertos de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal MoE (mixture-of-experts) |
| Parametros totales | 235B (234B sin embeddings) |
| Parametros activos | 22B |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | mas de 100 idiomas y dialectos (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 24 GB en transformers) |

## Arquitectura y entrenamiento

Qwen3-235B-A22B es un transformer causal con arquitectura MoE que consta de 94 capas, 128 expertos en total y 8 expertos activados por token. La atencion utiliza Grouped Query Attention (GQA) con 64 cabezas para las consultas y 4 para claves y valores. Esta configuracion permite mantener un coste de inferencia cercano al de un modelo denso de 22B mientras se dispone de la capacidad representacional de un modelo de 235B.

El modelo se ha entrenado en dos fases: preentrenamiento y post-entrenamiento. La model card indica mejoras significativas en razonamiento, seguimiento de instrucciones, capacidades de agente y soporte multilingue respecto a generaciones anteriores (QwQ y Qwen2.5). No se detallan en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas concretas de RLHF o DPO. Una innovacion destacable es la capacidad de alternar entre modo de razonamiento y modo directo dentro de un mismo modelo, mediante etiquetas think en la salida.

## Capacidades

- Generacion de texto en modo conversacional y en modo de razonamiento profundo (thinking mode).
- Razonamiento logico y matematico, con mejoras declaradas frente a QwQ-32B en modo thinking.
- Generacion de codigo y tareas de programacion.
- Soporte de tool calling y function calling en ambos modos (thinking y non-thinking), orientado a agentes.
- Razonamiento multi-paso y ejecucion de tareas complejas con integracion de herramientas externas.
- Capacidades multilingues: mas de 100 idiomas y dialectos, con enfasis en seguimiento de instrucciones y traduccion.
- Alineacion con preferencias humanas: escritura creativa, role-playing, dialogos multi-turno.
- Control de modo thinking/non-thinking mediante el parametro `enable_thinking` en la plantilla de chat.
- No se mencionan capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Razonamiento matematico y cientifico: el modo thinking permite descomponer problemas complejos en pasos intermedios, util para tutoria automatica o generacion de soluciones verificables en entornos educativos.
- Generacion de codigo en produccion: con soporte de tool calling y 131.072 tokens de contexto via YaRN, puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests o refactorizacion de modulos extensos.
- Agentes autonomos con herramientas: la combinacion de razonamiento multi-paso y function calling permite construir agentes que consultan APIs, bases de datos o servicios externos para resolver tareas de negocio.
- Atencion al cliente automatizada: el modo non-thinking ofrece respuestas rapidas y naturales en conversaciones multi-turno, con soporte de mas de 100 idiomas para atender usuarios internacionales.
- Traduccion y localizacion: el soporte multilingue declarado lo hace adecuado para traduccion de documentacion tecnica o contenido de producto con seguimiento de instrucciones de estilo.
- Analisis de documentos largos: con la ventana ampliada a 131.072 tokens, puede procesar contratos, informes o expedientes completos para extraccion de informacion y resumen.
- Escritura creativa y role-playing: la alineacion con preferencias humanas permite generar contenido narrativo o personajes conversacionales con coherencia a lo largo de dialogos extensos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Como referencia orientativa, un modelo MoE de 235B en precision BF16 requiere aproximadamente 470 GB de memoria, por lo que el despliegue en produccion exige cuantizacion o paralelismo multi-GPU.
- GPU recomendadas: no se especifican en la model card. Por el tamano del modelo, el despliegue tipico requiere nodos multi-GPU (por ejemplo, 8x H100 o 8x A100) con tensor parallelism, como indica el ejemplo de SGLang con `--tp 8`.
- Cabe en GPU consumer: no de forma directa en precision completa. La model card menciona soporte en Ollama, LMStudio, MLX-LM, llama.cpp y KTransformers, lo que sugiere que existen rutas de cuantizacion para entornos con menos memoria, aunque no se detallan requisitos concretos.
- Opciones de despliegue: SGLang (>=0.4.6.post1), vLLM (>=0.8.5), Ollama, LMStudio, MLX-LM, llama.cpp, KTransformers, y transformers (>=4.51.0 para soporte de `qwen3_moe`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-235B-A22B | 235B | 22B | 32.768 (131.072 con YaRN) | Apache 2.0 | Hugging Face, vLLM, SGLang, Ollama |
| QwQ-32B | 32B | 32B (denso) | no disponible | no disponible | citado como referencia en la model card |
| Qwen2.5 instruct | no disponible | no disponible | no disponible | no disponible | citado como referencia en la model card |

La model card menciona que Qwen3-235B-A22B supera a QwQ-32B en modo thinking y a Qwen2.5 instruct en modo non-thinking en matematicas, generacion de codigo y razonamiento logico comun. No se proporcionan cifras concretas de benchmarks ni datos detallados de los modelos comparados en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la informacion proporcionada; como todo modelo entrenado con datos web a gran escala, es previsible que herede sesgos de sus fuentes.
- Riesgo de alucinacion: no se cuantifica en la model card; el modo thinking puede reducir errores en tareas de razonamiento, pero no los elimina.
- Limitaciones de contexto: la ventana nativa es de 32.768 tokens; ampliarla a 131.072 requiere configurar YaRN, lo que puede afectar al rendimiento en tareas que no requieran contextos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; conviene revisar el archivo LICENSE del repositorio original `Qwen/Qwen3-235B-A22B`.
- Caveats para produccion: el despliegue requiere infraestructura multi-GPU o cuantizacion agresiva; el modo thinking consume mas tokens de salida y aumenta la latencia, por lo que debe activarse solo cuando la tarea lo justifique. La model card advierte de no usar greedy decoding en modo thinking y recomienda Temperature=0.6, TopP=0.95, TopK=20 y MinP=0.
- El repositorio `moltherm5/Qwen3-235B-A22B` es un espejo con 0 descargas y 0 likes; para produccion se recomienda usar el repositorio oficial `Qwen/Qwen3-235B-A22B`.

## Enlaces

- Repositorio Hugging Face (espejo): https://huggingface.co/moltherm5/Qwen3-235B-A22B
- Repositorio Hugging Face (oficial): https://huggingface.co/Qwen/Qwen3-235B-A22B
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Documentacion de despliegue en SGLang: https://qwen.readthedocs.io/en/latest/deployment/sglang.html#thinking-non-thinking-modes
- Documentacion de despliegue en vLLM: https://qwen.readthedocs.io/en/latest/deployment/vllm.html#thinking-non-thinking-modes
- Licencia: https://huggingface.co/Qwen/Qwen3-235B-A22B/blob/main/LICENSE
- Papers referenciados en los tags: arxiv:2309.00071 y arxiv:2505.09388
