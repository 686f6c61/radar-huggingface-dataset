# mradermacher/Indraa-Med-2B-GGUF

## Resumen

Indraa-Med-2B-GGUF es la version cuantizada en formato GGUF del modelo Henil1/Indraa-Med-2B, un modelo de lenguaje de ~2.000 millones de parametros orientado al dominio medico y afinado para hindi e ingles. El modelo original fue desarrollado por Henil1 y este repositorio lo publica mradermacher, que ofrece conversiones estaticas a distintos niveles de cuantizacion para facilitar la ejecucion local con llama.cpp y herramientas compatibles.

El modelo parte de una base de la familia Qwen (etiquetada como qwen3.5 en los tags) y ha sido ajustado mediante LoRA con la libreria Unsloth sobre el dataset MedMCQA, en su version original y en una variante bilingue hindi-ingles de 5.000 ejemplos (Henil1/medmcqa-hindi-english-5k). Su proposito es responder preguntas de opcion multiple y consultas medicas tanto en hindi como en ingles, un nicho poco cubierto por los modelos generalistas.

La relevancia de esta ficha radica en que el repositorio GGUF incluye cuantizaciones desde Q2_K (1,1 GB) hasta f16 (4,0 GB), ademas de ficheros mmproj que sugieren soporte multimodal, lo que permite desplegar el modelo en hardware modesto, incluso en GPUs de consumo o en CPU. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen, etiqueta qwen3.5); ajuste LoRA |
| Parametros totales | 2B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj Q8_0 y f16 |
| Idiomas soportados | hi (hindi), en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repositorio cuantizado); modelo base en transformers |

## Arquitectura y entrenamiento

El modelo base Henil1/Indraa-Med-2B emplea una arquitectura transformer de la familia Qwen (los tags indican qwen3.5) con aproximadamente 2.000 millones de parametros. El ajuste se realizo con LoRA mediante Unsloth, una tecnica de fine-tuning eficiente en memoria que actualiza matrices de bajo rango en lugar de todos los pesos. No se dispone de informacion sobre el numero total de tokens de entrenamiento ni sobre si se aplicaron tecnicas de RLHF o DPO.

Los datos de ajuste provienen de dos fuentes: openlifescienceai/medmcqa (el dataset MedMCQA de preguntas medicas de opcion multiple) y Henil1/medmcqa-hindi-english-5k, una version bilingue hindi-ingles de 5.000 ejemplos. La presencia de ficheros mmproj en el repositorio GGUF sugiere que el modelo base incorpora algun componente multimodal (probablemente vision), aunque la model card no lo detalla. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en hindi e ingles, orientada a contenido medico.
- Responder preguntas de opcion multiple de tipo MedMCQA.
- Conversacion multi-turno (el tag conversational esta presente).
- Posible soporte multimodal (vision) por la existencia de ficheros mmproj, aunque no confirmado en la model card.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta modo de razonamiento ni etiquetas think.
- Capacidades multilingues limitadas a hindi e ingles.

## Casos de uso

- Formacion medica en hindi: el modelo puede generar y explicar preguntas de opcion multiple estilo MedMCQA para estudiantes de medicina que estudian en hindi, aprovechando el ajuste especifico sobre ese dataset bilingue.
- Evaluacion de conocimiento medico: util como generador de respuestas de referencia en pipelines de evaluacion de examenes tipo test, con la ventaja de ejecutarse localmente en hardware modesto.
- Asistente de consulta medica de primer nivel en ingles: para responder dudas generales de salud en entornos con recursos limitados, dado su tamano reducido (1,3-1,6 GB en cuantizaciones Q4/Q5).
- Despliegue en dispositivos de borde: al caber en 1-2 GB de VRAM en cuantizaciones Q4, puede ejecutarse en portatiles, Raspberry Pi con suficiente RAM o moviles mediante llama.cpp.
- Prototipado rapido de aplicaciones de salud bilingues hindi-ingles: permite iterar sin coste de API y sin conexion a internet.
- Investigacion sobre modelos medicos de bajo coste: sirve como linea base para comparar tecnicas de fine-tuning LoRA en dominios medicos bilingues.
- Traduccion y adaptacion de material medico entre hindi e ingles: el ajuste bilingue facilita tareas de reformulacion entre ambos idiomas en contexto clinico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano de fichero GGUF): Q2_K ~1,1 GB; Q3_K_S ~1,1 GB; Q4_K_S ~1,3 GB; Q4_K_M ~1,4 GB; Q5_K_M ~1,6 GB; Q6_K ~1,7 GB; Q8_0 ~2,2 GB; f16 ~4,0 GB. A esto hay que sumar el overhead de contexto y el mmproj (0,5-0,8 GB) si se usa el componente multimodal.
- GPU recomendadas: cualquier GPU con 2-4 GB de VRAM para cuantizaciones Q4-Q8; RTX 3060, RTX 4060, GTX 1660 o superiores son suficientes. Para f16 se recomienda al menos 6 GB.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas; en cuantizaciones Q4 incluso en GPUs integradas o CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. El tag endpoints_compatible sugiere compatibilidad con endpoints tipo TGI o vLLM, aunque no se detalla.
- Latencia y throughput estimados: no disponible. En cuantizaciones Q4 sobre una RTX 4090 se esperaria un throughput alto para un modelo de 2B, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Indraa-Med-2B-GGUF | 2B | no disponible | hi, en | Apache 2.0 | GGUF |
| Qwen2.5-1.5B-Instruct | 1,5B | 32K (segun documentacion publica de Qwen) | multilingue | Apache 2.0 | safetensors, GGUF |
| Gemma-2-2B-it | 2B | 8K (segun documentacion publica de Google) | multilingue | Gemma Terms | safetensors, GGUF |
| Meditron-7B | 7B | 4K (segun documentacion publica) | en | Llama 2 license | safetensors |

Nota: los datos de contexto y licencia de los modelos comparables provienen de documentacion publica general y no de la informacion proporcionada en esta busqueda; se incluyen solo como referencia orientativa. Indraa-Med-2B destaca por su ajuste especifico en hindi e ingles medico, algo que los modelos generalistas no cubren de forma nativa.

## Limitaciones y advertencias

- El recuento de parametros de 2B proviene del nombre del modelo y no esta verificado; no debe usarse para inferir tamano de pesos ni VRAM de forma rigurosa.
- El modelo esta ajustado sobre un dataset de preguntas de opcion multiple (MedMCQA); su rendimiento en generacion libre de texto medico puede ser limitado y no se ha evaluado.
- Riesgo de alucinacion en contenido medico: al ser un modelo de 2B ajustado con LoRA, no debe usarse como fuente de diagnostico ni consejo clinico sin supervision profesional.
- Contexto maximo no documentado; no se recomienda para tareas que requieran ventanas largas.
- Soporte multilingue restringido a hindi e ingles; no hay evidencia de buen rendimiento en castellano u otros idiomas.
- Los ficheros mmproj sugieren multimodalidad, pero la model card no describe su funcionamiento ni calidad; debe tratarse con cautela.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), el modelo base Qwen y los datasets de origen pueden tener sus propias condiciones que conviene revisar.
- Las cuantizaciones Q2_K y Q3_K_S tienen calidad reducida; para produccion se recomienda Q4_K_M o superior.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Indraa-Med-2B-GGUF
- Modelo base: https://huggingface.co/Henil1/Indraa-Med-2B
- Dataset bilingue: https://huggingface.co/datasets/Henil1/medmcqa-hindi-english-5k
- Dataset MedMCQA: https://huggingface.co/datasets/openlifescienceai/medmcqa
- Pagina de descargas del autor: https://hf.tst.eu/model#Indraa-Med-2B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
