# mradermacher/Tenet-3B-Qwen2.5-Unslop-v1-i1-GGUF

## Resumen

Tenet-3B-Qwen2.5-Unslop-v1-i1-GGUF es la cuantizacion en formato GGUF, generada por mradermacher, del modelo Tenet-3B-Qwen2.5-Unslop-v1 desarrollado por mr-andrey-isachenko. Se trata de un modelo de lenguaje de 3.085.938.688 parametros (aproximadamente 3B) construido sobre la base de Qwen2.5, afinado para tareas agenticas, uso de herramientas (tool-use) y generacion de codigo, con un enfasis explicito en reducir el "slop" (verbosidad y relleno) en las respuestas. La ficha corresponde a la variante cuantizada con imatrix, no al modelo original en safetensors.

El interes practico de esta publicacion reside en que pone a disposicion de equipos con hardware modesto un modelo de 3B en multiples niveles de cuantizacion (desde IQ1_S de 0.9 GB hasta Q6_K de 2.6 GB), lo que permite ejecutarlo en GPUs de consumo e incluso en CPU. El modelo base declara entrenamiento con GRPO (Group Relative Policy Optimization) y dispone de datasets propios orientados a contraste, evaluacion tipo arena y refuerzo con SQL para incidentes, lo que sugiere un pipeline de alineacion centrado en razonamiento agentico y uso de herramientas.

La licencia Apache 2.0 facilita su adopcion comercial, y los tags del autor mencionan compatibilidad con vLLM, OpenRouter y fp8, ademas de los idiomas ingles, chino y ruso. No obstante, la informacion publica disponible sobre arquitectura interna, contexto y benchmarks es muy limitada, por lo que esta ficha marca explicitamente los datos no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5; detalles internos no disponibles) |
| Parametros totales | 3.085.938.688 (aproximadamente 3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (mas fichero imatrix) |
| Idiomas soportados | en, zh, ru (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado con imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base es mr-andrey-isachenko/Tenet-3B-Qwen2.5-Unslop-v1, lo que implica una arquitectura transformer heredada de la familia Qwen2.5 con aproximadamente 3.085 millones de parametros. No se detalla en la informacion proporcionada el numero de capas, dimensiones ocultas, mecanismo de atencion ni si incorpora innovaciones como atencion lineal o decodificacion especulativa. Tampoco se especifica la longitud de contexto nativa.

En cuanto al entrenamiento, los tags y metadatos mencionan GRPO (Group Relative Policy Optimization) como tecnica de alineacion, junto con tres datasets propios: Tenet-Contrast-TriAnchor (contraste), Tenet-Unslop-Arena-Bench (evaluacion tipo arena) y Tenet-Incident-SQL-RLVR (refuerzo con SQL para incidentes). Esto sugiere un pipeline de ajuste orientado a reducir respuestas verbosas, mejorar el razonamiento multi-paso y reforzar habilidades de uso de herramientas y SQL. No se dispone del numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF/DPO adicional. La cuantizacion GGUF ha sido realizada por mradermacher con fichero imatrix, lo que mejora la calidad de las cuantizaciones de baja precision.

## Capacidades

- Generacion de texto conversacional en ingles, chino y ruso.
- Razonamiento agentico y multi-paso (tag "agentic").
- Uso de herramientas y function calling (tag "tool-use").
- Generacion de codigo (tag "coding").
- Entrenamiento orientado a reducir verbosidad y relleno ("unslop").
- Refuerzo especifico en tareas SQL (dataset Tenet-Incident-SQL-RLVR).
- Compatibilidad declarada con vLLM, OpenRouter y fp8 en el modelo base.
- Capacidades de vision, audio o thinking mode: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes de automatizacion con tool calling: el modelo esta etiquetado como agentic y tool-use, por lo que puede integrarse en orquestadores que requieran llamadas a funciones y razonamiento multi-paso, con la ventaja de su tamano reducido para despliegues en edge.
- Asistente de codigo en local: al estar disponible en GGUF desde 0.9 GB, puede ejecutarse en portatiles con llama.cpp u Ollama para autocompletado y generacion de fragmentos de codigo sin depender de la nube.
- Generacion y depuracion de SQL: el dataset de refuerzo Incident-SQL-RLVR sugiere un ajuste especifico para consultas SQL y resolucion de incidentes de datos, adecuado para asistentes internos de analistas.
- Chatbot de atencion al cliente multilingue: soporta en, zh y ru, lo que permite desplegar un asistente en esos idiomas con cuantizaciones Q4_K_M de 2.0 GB en una GPU de consumo.
- Prototipado rapido de pipelines agenticos: su compatibilidad con vLLM y su licencia Apache 2.0 permiten montar entornos de prueba sin coste de licencia y con requisitos de VRAM bajos.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 24 variantes GGUF mas el fichero imatrix, lo que facilita estudios de compromiso calidad/tamano en hardware limitado.
- Despliegue en entornos con CPU: las cuantizaciones IQ2/IQ3 (1.0-1.6 GB) permiten inferencia en CPU con llama.cpp para tareas de baja latencia no critica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1.0-1.5 GB para IQ2/IQ3, 1.9-2.1 GB para Q4, 2.3-2.6 GB para Q5/Q6, mas overhead de contexto y KV cache.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060) para cuantizaciones Q4; A100/H100 no son necesarias por el tamano del modelo.
- Cabe en GPU consumer: si, en la mayoria de tarjetas modernas con 4-8 GB de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, y segun los tags del modelo base, vLLM y OpenRouter; el formato GGUF es directamente compatible con llama.cpp y derivados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-3B-Qwen2.5-Unslop-v1 (este) | ~3B | no disponible | Apache 2.0 | GGUF, safetensors | Afinado agentico/tool-use con GRPO |
| Qwen2.5-3B-Instruct | ~3B | 32K (segun documentacion publica de Qwen) | Apache 2.0 | safetensors, GGUF | Base de la que deriva; contexto documentado publicamente |
| Llama-3.2-3B-Instruct | ~3B | 128K (segun documentacion publica de Meta) | Llama 3.2 Community License | safetensors, GGUF | Alternativa de tamano similar con contexto amplio |
| Phi-3.5-mini | ~3.8B | 128K (segun documentacion publica de Microsoft) | MIT | safetensors, GGUF | Enfasis en razonamiento y codigo |

Nota: los datos de contexto de los modelos comparables provienen de su documentacion publica general; no se dispone de comparaciones de rendimiento con este modelo en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado benchmarks que permitan validar las capacidades declaradas (agentic, tool-use, coding); conviene evaluar empiricamente antes de produccion.
- La model card no detalla la longitud de contexto, lo que impide planificar casos de uso con ventanas largas.
- El soporte multilingue declarado se limita a en, zh y ru; no se menciona castellano.
- Riesgo de alucinacion inherente a modelos de 3B, especialmente en tareas de razonamiento complejo o SQL.
- Las cuantizaciones de baja precision (IQ1, IQ2, Q2_K) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- La licencia Apache 2.0 del modelo cuantizado no exime de revisar las condiciones del modelo base ni de los datasets de entrenamiento.
- No se dispone de informacion sobre sesgos conocidos ni sobre filtros de seguridad aplicados.
- El repositorio tiene 0 likes y una fecha de creacion futura en los metadatos (2026-11-19), lo que sugiere datos de publicacion atipicos; conviene verificar la vigencia del modelo.

## Enlaces

- Repositorio Hugging Face (cuantizacion GGUF): https://huggingface.co/mradermacher/Tenet-3B-Qwen2.5-Unslop-v1-i1-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-3B-Qwen2.5-Unslop-v1
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Tenet-3B-Qwen2.5-Unslop-v1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Tenet-3B-Qwen2.5-Unslop-v1-i1-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI del modelo: https://doi.org/10.5281/zenodo.24705758
