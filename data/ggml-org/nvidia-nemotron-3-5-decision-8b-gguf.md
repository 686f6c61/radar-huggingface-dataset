# ggml-org/NVIDIA-Nemotron-3.5-Decision-8B-GGUF

## Resumen

NVIDIA Nemotron 3.5 Decision 8B es un modelo de 8.489.553.920 parametros orientado a la toma de decisiones y clasificacion de texto, publicado por NVIDIA y redistribuido en formato GGUF cuantizado por el proyecto ggml-org. A diferencia de un modelo generativo convencional, la model card lo describe explicitamente como un "decision model" pensado para consumirse a traves de un endpoint especifico (`/v1/systemone`) de llama.cpp, lo que apunta a un uso como componente de enrutamiento, clasificacion o seleccion entre alternativas dentro de un pipeline, mas que como chatbot generalista.

La relevancia de esta publicacion es practica: NVIDIA distribuye el modelo base en BF16 y en NVFP4, y ggml-org aporta la conversion a GGUF para ejecucion local con llama.cpp y la aplicacion Llama. Esto permite desplegar un modelo de 8.500 millones de parametros en hardware de consumo con cuantizacion, algo relevante para equipos que quieren incorporar una etapa de decision local sin depender de una API externa.

La informacion disponible es limitada: no se publican idiomas soportados, resultados de benchmarks ni detalles de arquitectura o entrenamiento en los materiales proporcionados. Esta ficha refleja unicamente lo que consta en los metadatos del Hub y en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer de NVIDIA; detalles no publicados en la informacion disponible) |
| Parametros totales | 8.489.553.920 (aproximadamente 8,49 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado (variantes concretas no detalladas en la informacion disponible); el modelo base se ofrece en BF16 y NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 38,4 GB, con multiples ficheros de cuantizacion); base en BF16 y NVFP4 |

## Arquitectura y entrenamiento

No se dispone de informacion publicada sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Los metadatos del Hub identifican el modelo base como `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16`, con una variante adicional en NVFP4, y etiquetan la tarea como `text-classification` con el tag `decision-model`.

El unico detalle tecnico destacable en la informacion disponible es el mecanismo de consumo: el modelo esta disenado para invocarse mediante el endpoint `/v1/systemone` de llama.cpp, introducido en el pull request 29818 del repositorio ggml-org/llama.cpp. La conversion a GGUF se realiza de forma automatica con la herramienta ggml-org/convert. No se documentan innovaciones de arquitectura como atencion lineal, decodificacion especulativa o modos de razonamiento extendido.

## Capacidades

- Toma de decisiones y clasificacion de texto: es la funcion declarada del modelo, con pipeline `text-classification` y tag `decision-model`.
- Integracion via API especifica: se consume a traves de `/v1/systemone` en llama.cpp, no como generacion de texto generica.
- Conversacional: el tag `conversational` aparece en los metadatos del Hub, aunque no se detalla el formato de prompt esperado.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que puede servirse mediante infraestructura de endpoints compatible.
- Ejecucion local: distribucion en GGUF para llama.cpp y la aplicacion Llama (`llama serve -hf ggml-org/NVIDIA-Nemotron-3.5-Decision-8B-GGUF`).
- Tool calling, agentes multi-paso, vision, audio, codigo y matematicas: no disponible en la informacion proporcionada.

## Casos de uso

- Enrutamiento de peticiones en un sistema multi-modelo: el modelo puede actuar como clasificador que decide a que modelo o herramienta derivar cada consulta, aprovechando su naturaleza de decision model y su ejecucion local con llama.cpp.
- Filtrado y moderacion de contenido: al ser un modelo de clasificacion de 8,49 B, puede evaluar entradas de usuario y asignar categorias antes de que lleguen a un modelo generativo mayor, reduciendo coste y latencia en la primera etapa.
- Clasificacion de tickets y correos en soporte: se usaria para etiquetar automaticamente la intencion o categoria de cada mensaje entrante y dirigirlo al equipo o flujo correspondiente.
- Seleccion entre respuestas candidatas: en un pipeline de generacion con varias salidas, el modelo puede puntuar o elegir la mejor opcion como etapa de reranking o juicio.
- Automatizacion de decisiones en back-office: aprobacion o rechazo de solicitudes con reglas combinadas con el juicio del modelo, siempre que el contexto de la tarea quepa en la ventana del modelo (longitud no disponible).
- Control de calidad en pipelines de datos: clasificacion de documentos o muestras para decidir si pasan a entrenamiento, revision humana o descarte.
- Despliegue en entornos sin conectividad: al estar en GGUF y ejecutarse con llama.cpp, es adecuado para entornos on-premise o air-gapped donde no se permite enviar datos a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia orientativa basada en el tamano de parametros (8,49 B), una cuantizacion de 4 bits rondaria los 5 GB de pesos mas overhead de contexto y KV cache; una de 8 bits rondaria los 9 GB. Estas cifras son estimaciones generales, no datos publicados para este modelo.
- GPU recomendadas: no disponible. El modelo base se distribuye en BF16 y NVFP4, lo que sugiere soporte en GPUs NVIDIA con capacidad de computo adecuada para NVFP4, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: previsiblemente si en cuantizaciones bajas (el repo GGUF tiene 38,4 GB en total, lo que indica que incluye varias cuantizaciones de distinto tamano), pero no se confirma en la informacion disponible.
- Opciones de despliegue: llama.cpp mediante `llama serve -hf ggml-org/NVIDIA-Nemotron-3.5-Decision-8B-GGUF`, la aplicacion Llama (https://llama.app) y cualquier servidor compatible con el endpoint `/v1/systemone`. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparativa fundamentada. Como referencia estructural, el propio ecosistema NVIDIA Nemotron 3.5 ofrece variantes del mismo modelo en BF16 y NVFP4, que serian las alternativas mas directas en cuanto a precision y formato de pesos, pero no se dispone de datos comparativos de rendimiento.

## Limitaciones y advertencias

- Informacion muy escasa: no hay datos publicados de arquitectura, contexto, idiomas ni entrenamiento, lo que dificulta evaluar su idoneidad para produccion.
- Modelo especializado: esta pensado para consumirse via `/v1/systemone`; usarlo como modelo generativo convencional puede no producir resultados validos.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; al ser un modelo de decision, los errores se manifestarian como clasificaciones incorrectas.
- Limitaciones de contexto e idioma: no se especifica la longitud de contexto ni los idiomas soportados.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de la licencia (incluir aviso de copyright y licencia, indicar cambios). No se identifican restricciones adicionales en la informacion disponible.
- Repositorio recien creado: 0 descargas y 0 likes en el momento de la consulta, sin historial de uso que permita validar su comportamiento.
- Conversion automatica: la model card indica que el GGUF se genera automaticamente con ggml-org/convert, por lo que conviene verificar la fidelidad de las cuantizaciones frente al modelo base BF16.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggml-org/NVIDIA-Nemotron-3.5-Decision-8B-GGUF
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Variante NVFP4: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-NVFP4
- Pull request de llama.cpp con el endpoint `/v1/systemone`: https://github.com/ggml-org/llama.cpp/pull/29818
- Herramienta de conversion: https://github.com/ggml-org/convert
- Aplicacion Llama: https://llama.app
