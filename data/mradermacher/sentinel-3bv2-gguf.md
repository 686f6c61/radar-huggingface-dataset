# mradermacher/Sentinel-3Bv2-GGUF

## Resumen

Sentinel-3Bv2-GGUF es la version cuantizada en formato GGUF del modelo Sentinel-3Bv2, desarrollado por Sentovara y empaquetado por mradermacher para su uso en entornos de inferencia local. Se trata de un modelo de 3.075.098.624 parametros (aproximadamente 3,08 mil millones) especializado en function calling, tool use y conversaciones multi-turno, segun las etiquetas declaradas en la model card. La arquitectura base se asocia a la familia SmolLM3, aunque la model card no detalla la configuracion interna del transformer.

El modelo se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones significativas, y esta orientado exclusivamente al idioma ingles. Su relevancia practica radica en que ofrece capacidades de llamada a funciones en un tamano compacto (3B) que puede ejecutarse en GPUs de consumo, con cuantizaciones desde Q2_K (1,4 GB) hasta f16 (6,3 GB). El repositorio ocupa 27,8 GB en total al incluir todas las variantes de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia SmolLM3, segun etiquetas; detalles internos no disponibles) |
| Parametros totales | 3.075.098.624 (aproximadamente 3,08B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en formato Hugging Face |

## Arquitectura y entrenamiento

La model card del repositorio GGUF no proporciona detalles sobre la arquitectura interna del modelo base Sentovara/Sentinel-3Bv2. Las etiquetas indican que pertenece a la familia SmolLM3, lo que sugiere un transformer decoder-only de aproximadamente 3B parametros, pero no se confirma el numero de capas, dimensiones de atencion ni mecanismos de atencion especificos. Tampoco se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre si se aplicaron tecnicas de RLHF o DPO.

Los datasets declarados para el ajuste incluyen Salesforce/xlam-function-calling-60k, Team-ACE/ToolACE, prem-research/Funcdex-MT-Function-Calling, NousResearch/hermes-function-calling-v1 y glaiveai/glaive-function-calling-v2. Esta composicion esta claramente orientada al entrenamiento en function calling, tool use y conversaciones multi-turno con llamadas a herramientas. No se especifica el peso relativo de cada dataset ni el proceso de mezcla o filtrado aplicado.

## Capacidades

- Generacion de texto en ingles con soporte para conversaciones multi-turno.
- Function calling y tool use: el modelo esta especializado en emitir llamadas a funciones estructuradas, segun los datasets de entrenamiento declarados.
- Razonamiento multi-paso orientado a agentes: las etiquetas "multi-turn" y "tool-use" indican soporte para interacciones encadenadas con herramientas.
- Integracion con endpoints compatibles (etiqueta "endpoints_compatible").
- Capacidades de razonamiento general, codigo o matematicas: no disponibles de forma explicita en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Vision, audio o thinking mode: no disponibles.

## Casos de uso

- Agentes de automatizacion con herramientas: el modelo puede gestionar conversaciones multi-turno donde debe decidir que funcion invocar y con que argumentos, gracias a su entrenamiento especifico en datasets de function calling como xlam y ToolACE. Es adecuado para orquestar APIs en flujos de trabajo automatizados.
- Asistentes de atencion al cliente con integracion de backend: al soportar tool calling, puede consultar bases de datos de pedidos, estado de envios o sistemas de tickets mediante llamadas estructuradas, manteniendo el contexto entre turnos.
- Pipelines de CI/CD con invocacion de herramientas: puede integrarse en flujos donde el modelo decide que script o API ejecutar en funcion de la entrada del usuario, con la ventaja de un tamano de 3B que permite despliegue en infraestructura modesta.
- Prototipado rapido de agentes en local: con cuantizaciones Q4_K_M de 2,0 GB, es viable ejecutarlo en portatiles con GPU de consumo para desarrollar y probar logicas de agentes antes de escalar a modelos mayores.
- Enrutamiento de consultas en sistemas RAG: el modelo puede clasificar la intencion del usuario y emitir la llamada a la herramienta de recuperacion adecuada, actuando como capa de decision en arquitecturas de retrieval aumentado.
- Generacion de llamadas a funciones en entornos con restricciones de privacidad: al ejecutarse localmente en formato GGUF con llama.cpp u Ollama, permite procesar datos sensibles sin enviarlos a APIs externas, manteniendo las capacidades de tool use.
- Evaluacion de calidad de function calling en investigacion: util como baseline compacto para comparar estrategias de prompting o fine-tuning en tareas de llamada a funciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K aproximadamente 1,4 GB de pesos mas overhead; Q4_K_M aproximadamente 2,0 GB; Q8_0 aproximadamente 3,4 GB; f16 aproximadamente 6,3 GB. A estos valores hay que sumar la memoria para el contexto KV cache, que depende de la longitud de contexto no especificada.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090 o superiores son suficientes. Para f16 se recomienda al menos 8 GB de VRAM.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 4 GB o mas de VRAM usando cuantizaciones Q4_K_M o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. El modelo base tambien puede servirse con vLLM o TGI en formato Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Formato |
|---|---|---|---|---|---|
| Sentinel-3Bv2-GGUF | 3,08B | No disponible | Function calling, tool use | Apache 2.0 | GGUF |
| Qwen2.5-3B-Instruct | 3,09B | 32K (segun documentacion publica del modelo) | Generacion general, tool calling | Apache 2.0 | Safetensors, GGUF |
| Llama-3.2-3B-Instruct | 3,21B | 128K (segun documentacion publica del modelo) | Generacion general, tool calling | Llama 3.2 Community License | Safetensors, GGUF |
| SmolLM3-3B | 3,08B | No disponible en esta ficha | Generacion general | Apache 2.0 | Safetensors, GGUF |

Nota: los datos de contexto de Qwen2.5-3B-Instruct y Llama-3.2-3B-Instruct provienen de documentacion publica general y no de la informacion proporcionada en esta busqueda; se incluyen como referencia orientativa. Sentinel-3Bv2 destaca por su especializacion en function calling frente a modelos generalistas del mismo tamano, aunque no hay benchmarks publicados que permitan comparar su rendimiento real.

## Limitaciones y advertencias

- Solo soporta ingles; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- No hay benchmarks publicados, por lo que el rendimiento real en tareas de function calling no esta verificado de forma independiente.
- La longitud de contexto no esta documentada, lo que dificulta planificar casos de uso con conversaciones largas o documentos extensos.
- Riesgo de alucinacion en llamadas a funciones: como cualquier modelo de 3B, puede generar nombres de funciones o argumentos inexistentes, especialmente con esquemas complejos.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) pueden degradar significativamente la calidad en tareas estructuradas como el tool calling; se recomienda Q4_K_M o superior para produccion.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo base podria heredar restricciones de sus datos de entrenamiento no declaradas; conviene revisar la model card del modelo original Sentovara/Sentinel-3Bv2.
- El repositorio GGUF no incluye cuantizaciones ponderadas o imatrix, segun indica el propio autor, lo que limita las opciones de optimizacion de calidad por tamano.
- No se dispone de informacion sobre sesgos conocidos del modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Sentinel-3Bv2-GGUF
- Modelo base: https://huggingface.co/Sentovara/Sentinel-3Bv2
- Pagina de descargas del autor: https://hf.tst.eu/model#Sentinel-3Bv2-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Datasets de entrenamiento declarados: https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k, https://huggingface.co/datasets/Team-ACE/ToolACE, https://huggingface.co/datasets/prem-research/Funcdex-MT-Function-Calling, https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1, https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
