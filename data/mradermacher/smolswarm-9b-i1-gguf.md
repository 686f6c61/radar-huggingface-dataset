# mradermacher/SmolSwarm-9B-i1-GGUF

## Resumen

SmolSwarm-9B-i1-GGUF es la version cuantizada en formato GGUF del modelo SmolSwarm-9B, desarrollado por HuggingFaceSwarms y cuantizado por mradermacher mediante el metodo i1 (imatrix). Se trata de un modelo de 8.953.803.264 parametros (aproximadamente 9B) orientado a cargas de trabajo de tipo multi-agente y agent-swarm, con enfasis en matematicas y conversacion, afinado mediante SFT sobre el dataset FineSwarms-Math.

El modelo base esta disenado para escenarios de enjambre de agentes, donde varias instancias colaboran en tareas de razonamiento matematico y resolucion de problemas. Esta version GGUF permite ejecutar el modelo en hardware de consumo y en entornos con recursos limitados mediante llama.cpp y motores compatibles, ofreciendo un rango amplio de cuantizaciones desde IQ1_S (3,0 GB) hasta Q6_K (7,5 GB).

La relevancia actual radica en la disponibilidad de cuantizaciones i1 con imatrix, que mejoran la calidad frente a cuantizaciones estaticas equivalentes en tamano, y en su licencia Apache 2.0, que facilita el uso comercial. El modelo esta etiquetado exclusivamente en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, no confirmado en la informacion) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 con imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de detalles tecnicos sobre la arquitectura interna del modelo base SmolSwarm-9B en la informacion proporcionada. La model card indica que el modelo fue afinado mediante SFT (supervised fine-tuning) sobre el dataset HuggingFaceSwarms/FineSwarms-Math, con enfasis en matematicas y conversacion.

La cuantizacion i1 de mradermacher emplea ficheros imatrix (importance matrix) para ponderar la cuantizacion por capas, lo que segun la documentacion del autor produce cuantizaciones de mayor calidad que las estaticas de tamano equivalente. La model card menciona que el modelo base puede ser un modelo de vision (se indica que los ficheros mmproj, si existen, estarian en el repositorio estatico), aunque no se confirma en los metadatos disponibles. No se han publicado datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento matematico y resolucion de problemas, segun el enfasis del dataset de SFT (FineSwarms-Math).
- Capacidades orientadas a multi-agente y agent-swarm, segun las etiquetas del modelo.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: etiquetado como multi-agent y agent-swarm, sin detalles adicionales.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (modo thinking, vision, audio): la model card menciona que es un modelo de vision, pero no se confirma ni se detalla; no disponible.

## Casos de uso

- Enjambres de agentes para resolucion de problemas matematicos: el modelo puede instanciarse multiples veces en un pipeline de agent-swarm donde cada instancia aborda un subproblema y se combinan los resultados, aprovechando su afinado en FineSwarms-Math.
- Tutoria matematica en ingles: el modelo puede gestionar conversaciones multi-turno para explicar conceptos y corregir ejercicios, dado su entrenamiento conversacional y matematico.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M (5,8 GB) e IQ4_XS (5,4 GB) permiten ejecutar el modelo en GPUs consumer con 8 GB de VRAM mediante llama.cpp.
- Prototipado de sistemas multi-agente en local: investigadores pueden desplegar varias instancias del modelo en una sola maquina para experimentar con coordinacion de agentes sin costes de API.
- Generacion de codigo en pipelines de CI/CD: no hay evidencia en la informacion proporcionada de capacidades de codigo ni de tool calling; no se recomienda como caso de uso confirmado.
- Atencion al cliente automatizada en ingles: el modelo puede gestionar conversaciones conversacionales en ingles, aunque no se dispone de datos sobre longitud de contexto para confirmar conversaciones multi-turno largas.
- Evaluacion comparativa de cuantizaciones: el amplio rango de cuantizaciones i1 (desde 3,0 GB hasta 7,5 GB) permite estudiar el compromiso entre tamano y calidad en tareas matematicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,0 GB para IQ1_S, 5,4-5,8 GB para IQ4_XS/Q4_K_M, 6,6 GB para Q5_K_M y 7,5 GB para Q6_K (tamanos de fichero indicados en la model card; la VRAM real depende del contexto y del motor).
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cuantizaciones Q4_K_M o inferiores caben en GPUs consumer de 8 GB (por ejemplo, RTX 3060, RTX 4060) y superiores.
- Cabe en GPU consumer: si, con cuantizaciones de hasta Q5_K_M en GPUs de 8 GB y Q6_K en GPUs de 10-12 GB.
- Opciones de despliegue: llama.cpp y motores compatibles con GGUF (Ollama, LM Studio, entre otros); el modelo esta marcado como endpoints_compatible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de contexto de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| SmolSwarm-9B-i1-GGUF | ~9B | no disponible | Apache 2.0 | GGUF | Hugging Face |
| SmolSwarm-9B (base) | ~9B | no disponible | Apache 2.0 | safetensors | Hugging Face |
| SmolSwarm-9B-GGUF (estatico) | ~9B | no disponible | Apache 2.0 | GGUF | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas.
- Limitaciones de idioma: el modelo esta etiquetado exclusivamente en ingles; el rendimiento en castellano no esta garantizado.
- Limitaciones de contexto: la longitud de contexto no esta documentada, lo que impide planificar conversaciones largas o tareas con documentos extensos.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin restricciones copyleft; no obstante, el modelo base debe verificarse por si tuviera condiciones adicionales.
- Cuantizaciones de baja precision: las cuantizaciones IQ1_S, IQ1_M y Q2_K_S estan marcadas por el autor como de calidad muy baja ("for the desperate", "very low quality"); no se recomiendan para produccion.
- El modelo base podria ser de vision, pero los ficheros mmproj no estan incluidos en este repositorio i1, sino en el repositorio estatico; verificar antes de usar capacidades multimodales.
- No hay datos de benchmarks ni de rendimiento que respalden afirmaciones de calidad frente a otros modelos.

## Enlaces

- Repositorio Hugging Face (i1-GGUF): https://huggingface.co/mradermacher/SmolSwarm-9B-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/SmolSwarm-9B-GGUF
- Modelo base: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B
- Dataset de SFT: https://huggingface.co/datasets/HuggingFaceSwarms/FineSwarms-Math
- Pagina de resumen y descargas del autor: https://hf.tst.eu/model#SmolSwarm-9B-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
