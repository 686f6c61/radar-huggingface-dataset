# mradermacher/Sentinel-3B-i1-GGUF

## Resumen

Sentinel-3B-i1-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo Sentovara/Sentinel-3B, un modelo de lenguaje de 3.075.098.624 parametros (aproximadamente 3B) especializado en function calling y tool use. Las cuantizaciones han sido generadas por mradermacher utilizando el metodo i1 (imatrix) de llama.cpp, que emplea un fichero de importancia para preservar mejor la calidad en tasas de compresion agresivas. El modelo base deriva de la familia SmolLM3, segun indican las etiquetas de la model card.

El modelo esta disenado especificamente para tareas de invocacion de funciones, uso de herramientas y conversacion estructurada, entrenado sobre datasets de referencia en ese dominio como Salesforce/xlam-function-calling-60k, NousResearch/hermes-function-calling-v1 y glaiveai/glaive-function-calling-v2. Su licencia Apache 2.0 permite uso comercial sin restricciones adicionales, lo que lo hace atractivo para integraciones en produccion.

La relevancia de esta publicacion radica en que ofrece el modelo en un rango muy amplio de cuantizaciones (desde IQ1_S de 0,9 GB hasta Q6_K de 2,6 GB), lo que permite desplegarlo en hardware muy modesto, incluidas GPUs de consumo e incluso CPU, manteniendo el enfoque funcional de tool calling. El repositorio ocupa 36,4 GB en total por acumular todas las variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de SmolLM3, segun etiquetas de la model card) |
| Parametros totales | 3.075.098.624 (aproximadamente 3B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base Sentovara/Sentinel-3B es un transformer de aproximadamente 3.075 millones de parametros, con etiqueta smollm3 en la model card, lo que sugiere que parte de la arquitectura SmolLM3. No se detallan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El entrenamiento esta claramente orientado a function calling y tool use, con tres datasets de referencia: Salesforce/xlam-function-calling-60k, NousResearch/hermes-function-calling-v1 y glaiveai/glaive-function-calling-v2. Estos corpus son habituales para dotar al modelo de capacidad de generar llamadas a funciones en formatos estructurados (JSON, esquemas de herramientas). Las cuantizaciones de este repositorio emplean el metodo i1 de llama.cpp con fichero imatrix, que pondera la cuantizacion segun la importancia de los tensores para preservar la calidad en compresiones agresivas. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles.
- Function calling y tool use: generacion de llamadas a funciones estructuradas, segun los datasets de entrenamiento (xlam, hermes, glaive).
- Soporte de conversaciones multi-turno en formato chat.
- Integracion con endpoints compatibles (etiqueta endpoints_compatible en la model card).
- Capacidad de ejecucion en entornos con recursos limitados gracias al rango de cuantizaciones (desde 0,9 GB).
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- No se documentan en la informacion disponible capacidades de vision, audio, modo thinking explicito ni razonamiento multi-paso avanzado.

## Casos de uso

- Agentes de automatizacion de tareas: el modelo puede generar llamadas a funciones para orquestar APIs y herramientas en flujos de trabajo, aprovechando su entrenamiento especifico en function calling con datasets como xlam y hermes.
- Asistentes de atencion al cliente con integracion de backend: puede interpretar la intencion del usuario y emitir llamadas estructuradas a servicios internos (consultas de pedidos, reservas), desplegado en una GPU de consumo con cuantizacion Q4_K_M de 2,0 GB.
- Enrutamiento de consultas en pipelines RAG: el modelo puede decidir que herramienta o fuente de datos invocar segun la pregunta, actuando como clasificador y generador de llamadas en un sistema de recuperacion aumentada.
- Prototipado rapido en local: con cuantizaciones IQ2 o Q3 de 1,0-1,8 GB, permite probar flujos de tool calling en portatiles sin GPU dedicada mediante llama.cpp u Ollama.
- Automatizacion de tareas de desarrollo: generacion de llamadas a funciones para scripts de CI/CD o herramientas internas, integrado en pipelines que requieran un modelo ligero y de licencia permisiva.
- Despliegue en entornos con restricciones de privacidad: al poder ejecutarse en local (CPU o GPU de consumo) con licencia Apache 2.0, es adecuado para procesar datos sensibles sin enviarlos a servicios en la nube.
- Educacion e investigacion: modelo de tamano reducido para experimentar con tecnicas de function calling, evaluacion de cuantizaciones y comparativas de calidad entre niveles de compresion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: IQ1_S aproximadamente 0,9 GB; IQ2_M aproximadamente 1,2 GB; IQ3_M aproximadamente 1,6 GB; Q4_K_M aproximadamente 2,0 GB; Q5_K_M aproximadamente 2,3 GB; Q6_K aproximadamente 2,6 GB. Anadir margen para el contexto KV cache (no documentado).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM puede ejecutar las cuantizaciones Q4 y superiores; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son sobredimensionadas para este modelo pero validas para despliegues concurrentes.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 4-8 GB de VRAM; las cuantizaciones IQ1-IQ2 pueden ejecutarse incluso en iGPU o CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base puede servirse con transformers y, previsiblemente, con vLLM o TGI en formato safetensors (no confirmado en la informacion disponible).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Sentinel-3B-i1-GGUF | aproximadamente 3B | no disponible | Function calling / tool use | Apache 2.0 | GGUF |
| SmolLM3 (familia base) | no disponible | no disponible | Proposito general | no disponible | safetensors |
| Qwen2.5-3B-Instruct | aproximadamente 3B | no disponible | Proposito general | no disponible | safetensors, GGUF |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Idioma: el modelo esta etiquetado unicamente para ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: como todo modelo de 3B, puede generar llamadas a funciones con argumentos incorrectos o inventados; se recomienda validacion estricta de esquemas en produccion.
- Contexto: no se documenta la longitud de contexto, lo que impide planificar conversaciones largas con seguridad.
- Cuantizaciones agresivas: las variantes IQ1 e IQ2 (0,9-1,2 GB) degradan la calidad de forma notable; la model card advierte que IQ1_S es "for the desperate" y Q2_K_S es "very low quality".
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Sentovara/Sentinel-3B y de los datasets de entrenamiento.
- Datos de entrenamiento: no se detalla la composicion exacta ni posibles sesgos heredados de los corpus xlam, hermes y glaive.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en tareas de function calling para este modelo concreto.
- Fecha de creacion del repositorio (2026-12-01) posterior a la fecha de referencia habitual; verificar vigencia de los enlaces.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Sentinel-3B-i1-GGUF
- Modelo base: https://huggingface.co/Sentovara/Sentinel-3B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Sentinel-3B-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Sentinel-3B-i1-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Dataset Salesforce/xlam-function-calling-60k: https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Dataset glaiveai/glaive-function-calling-v2: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
