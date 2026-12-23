# mradermacher/IteraCoder-9B-v2-i1-GGUF

## Resumen

IteraCoder-9B-v2-i1-GGUF es la version cuantizada en formato GGUF del modelo IteraCoder-9B-v2, desarrollado por IteraCompute. Se trata de un modelo de lenguaje de 9.197 millones de parametros orientado especificamente a tareas de programacion, uso de herramientas (tool calling) y flujos agente multi-paso, con un modo de razonamiento adaptativo ("adaptive-thinking") que ajusta el esfuerzo de computo segun la complejidad de la tarea.

El modelo esta construido sobre una base de la familia Qwen 3.5 (segun las etiquetas de la model card) y ha sido afinado mediante una combinacion de tecnicas: SFT sobre un dataset propio de agentes adaptativos, ORPO (optimizacion por preferencias sin modelo de recompensa), RLVR (aprendizaje por refuerzo con recompensas verificables) y GRPO (optimizacion de politica por grupo relativo). Tambien emplea rSLoRA y LoRA+ durante el ajuste fino. Su licencia Apache 2.0 y su disponibilidad en multiples cuantizaciones GGUF lo hacen especialmente atractivo para despliegue local en hardware de consumo.

Esta variante i1-GGUF, publicada por mradermacher, ofrece cuantizaciones con matriz de importancia (imatrix) que van desde IQ1_S (3.1 GB) hasta Q6_K (7.7 GB), permitiendo ejecutar el modelo en GPUs consumer con 8-12 GB de VRAM o incluso en CPU con llama.cpp. El modelo soporta ingles y chino, y esta disenado para integrarse en entornos de produccion con vLLM y SGLang.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen 3.5 (según etiquetas de la model card) |
| Parametros totales | 9.197.093.888 (aproximadamente 9.2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-Q3_K_S, i1-IQ3_XS, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-IQ4_NL, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones con imatrix); el modelo base esta en safetensors/transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de 9.197 millones de parametros basado en la familia Qwen 3.5, segun las etiquetas de la model card. No se dispone de informacion detallada sobre el numero de capas, dimensiones de atencion o si emplea atencion lineal o mecanismos hibridos. El modelo incorpora un modo de razonamiento adaptativo ("adaptive-thinking") que, segun las etiquetas, permite ajustar el nivel de esfuerzo de razonamiento segun la tarea, algo relevante para equilibrar latencia y calidad en produccion.

El entrenamiento se ha realizado en varias fases: ajuste supervisado (SFT) sobre el dataset IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO, seguido de ORPO para optimizacion por preferencias sin modelo de recompensa, RLVR (aprendizaje por refuerzo con recompensas verificables) y GRPO (optimizacion de politica por grupo relativo). Tambien se emplean rSLoRA y LoRA+ en el proceso de ajuste. La model card menciona soporte para vLLM y SGLang, lo que sugiere que el modelo base esta preparado para inferencia de alto rendimiento. No se han publicado datos sobre el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de codigo en multiples lenguajes, con enfasis en tareas de programacion y depuracion.
- Razonamiento adaptativo ("adaptive-thinking"): el modelo puede ajustar el esfuerzo de razonamiento segun la complejidad de la tarea.
- Soporte de tool calling / function calling, segun las etiquetas "tool-use" y "agent".
- Soporte de flujos agente multi-paso y razonamiento multi-turno, segun las etiquetas "agent" y "adaptive-thinking".
- Capacidades multilingues limitadas a ingles y chino.
- Integracion con vLLM y SGLang para despliegue en produccion.
- La model card indica que es un "vision model" y que los archivos mmproj (si los hay) estan en el repositorio estatico, aunque no se detallan las capacidades de vision concretas.
- Conversacional (etiqueta "conversational").

## Casos de uso

- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD para generar parches, sugerencias de codigo o tests unitarios, aprovechando su soporte de tool calling y su entrenamiento especifico en tareas de programacion.
- Agentes autonomos de resolucion de tareas: gracias a su soporte de agentes y razonamiento multi-paso, puede orquestar llamadas a herramientas y APIs en flujos de automatizacion de tareas de desarrollo.
- Asistente de programacion en IDE: con cuantizaciones Q4_K_M (5.9 GB) o Q5_K_M (6.8 GB) puede ejecutarse localmente en GPUs consumer, ofreciendo autocompletado y explicacion de codigo sin depender de la nube.
- Atencion al cliente tecnica: el modelo puede gestionar conversaciones multi-turno con contexto tecnico, aunque la longitud de contexto no esta disponible y debe verificarse antes de desplegar en produccion.
- Generacion de documentacion tecnica: puede resumir y documentar codigo, APIs y repositorios, aprovechando su entrenamiento en tareas de codigo y su soporte para ingles y chino.
- Automatizacion de tareas de analisis de datos: con tool calling puede invocar funciones de analisis, consultas SQL o scripts de procesamiento, integrándose en pipelines de datos.
- Despliegue en entornos con recursos limitados: las cuantizaciones IQ2/IQ3 (3.4-4.7 GB) permiten ejecutar el modelo en GPUs con 6-8 GB de VRAM o en CPU, ideal para prototipado y entornos de desarrollo locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3.1 GB (IQ1_S) y 7.7 GB (Q6_K) solo para los pesos; hay que anadir overhead de contexto KV cache (depende de la longitud de contexto, no disponible).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070 12 GB, RTX 4090 24 GB para cuantizaciones Q4-Q6 con contexto amplio; A100/H100 para despliegue en produccion con vLLM/SGLang.
- Cabe en GPU consumer: si, en GPUs con 8-12 GB de VRAM usando cuantizaciones Q4_K_M (5.9 GB) o Q5_K_M (6.8 GB); las cuantizaciones IQ2/IQ3 caben en GPUs de 6 GB.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, SGLang, transformers (modelo base), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| IteraCoder-9B-v2-i1-GGUF | 9.2B | no disponible | Apache 2.0 | GGUF | Especializado en codigo, agentes y tool calling; modo adaptive-thinking |
| Qwen 2.5 Coder 7B | 7.6B | 128K | Apache 2.0 | safetensors, GGUF | Modelo de codigo de referencia de la familia Qwen; contexto amplio |
| DeepSeek Coder V2 Lite | 16B (MoE, 2.4B activos) | 128K | DeepSeek License | safetensors, GGUF | MoE eficiente para codigo; requiere revisar licencia para uso comercial |
| CodeLlama 7B | 6.7B | 16K | Llama 2 License | safetensors, GGUF | Modelo de codigo de Meta; contexto mas corto y licencia restrictiva |

Nota: la comparativa se basa en caracteristicas publicas conocidas de estos modelos; no se dispone de benchmarks comparativos directos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos especificos en la informacion disponible; al estar entrenado principalmente en ingles y chino, puede tener un rendimiento inferior en otros idiomas.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar codigo o respuestas incorrectas; se recomienda validacion en produccion, especialmente en tareas de codigo critico.
- Limitaciones de contexto o idioma: solo soporta ingles y chino; la longitud de contexto no esta disponible y debe verificarse antes de desplegar en casos que requieran ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el modelo base y el dataset de entrenamiento pueden tener sus propias condiciones que conviene revisar.
- Caveats para produccion: las cuantizaciones IQ1/IQ2 tienen calidad reducida (la propia model card indica "for the desperate" o "very low quality"); para produccion se recomienda Q4_K_M o superior. La model card menciona que es un "vision model" pero no detalla las capacidades de vision ni si los archivos mmproj estan disponibles en el repositorio estatico.
- El modelo esta etiquetado como basado en Qwen 3.5, pero no se dispone de detalles oficiales sobre la arquitectura exacta ni sobre el proceso de entrenamiento completo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/IteraCoder-9B-v2-i1-GGUF
- Modelo base: https://huggingface.co/IteraCompute/IteraCoder-9B-v2
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/IteraCoder-9B-v2-GGUF
- Pagina de overview del modelo: https://hf.tst.eu/model#IteraCoder-9B-v2-i1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
