# mradermacher/jqweave-7b-synthetic-v2-GGUF

## Resumen

jqweave-7b-synthetic-v2-GGUF es la version cuantizada en formato GGUF del modelo jqweave-7b-synthetic-v2, desarrollado por asterbraid y cuantizado por mradermacher. Se trata de un modelo de 7.615.616.512 parametros (aproximadamente 7,6 mil millones) orientado a la generacion de codigo jq y JSON, con enfasis en la generacion de texto a codigo verificada por ejecucion. La model card lo etiqueta como un modelo pequeno para uso local, con soporte conversacional y compatible con endpoints.

El modelo base esta construido sobre la familia Qwen (segun las etiquetas de la model card) y se distribuye bajo licencia Apache 2.0. Su proposito principal es resolver tareas de generacion de expresiones jq y transformaciones JSON, un nicho tecnico donde los modelos generalistas suelen fallar por la sintaxis particular de jq. El entrenamiento se realizo sobre el dataset asterbraid/jqweave-data con verificacion por ejecucion, lo que apunta a un pipeline supervisado orientado a la correccion funcional del codigo generado.

La relevancia de esta ficha radica en que mradermacher proporciona cuantizaciones estaticas en multiples niveles (Q3_K_S hasta f16), lo que permite desplegar el modelo en hardware de consumo. El modelo solo soporta ingles y no se han publicado datos de benchmarks ni de contexto en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen, segun etiquetas de la model card) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K_S, Q3_K_L, Q4_K_S, Q8_0, f16 (segun tabla de quants proporcionada) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de la etiqueta "qwen" y la libreria transformers. Por el numero de parametros (7,6 mil millones) y las etiquetas, se trata de un transformer denso de la familia Qwen, sin indicios de arquitectura MoE, SSM ni hibrida. No se especifica el numero de capas, dimensiones de atencion ni mecanismos de atencion lineal o decodificacion especulativa.

El entrenamiento se realizo sobre el dataset asterbraid/jqweave-data, con la etiqueta "execution-verified" que sugiere que las muestras de generacion de codigo fueron validadas ejecutando el codigo jq generado. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones. Tampoco se documenta el proceso de cuantizacion mas alla de que mradermacher indica que son cuantizaciones estaticas y que las cuantizaciones ponderadas o con imatrix no estaban disponibles en el momento de la publicacion.

## Capacidades

- Generacion de texto conversacional en ingles.
- Generacion de codigo jq y transformaciones JSON (text-to-code).
- Generacion de codigo verificada por ejecucion durante el entrenamiento, orientada a la correccion funcional.
- Soporte de formato conversacional (etiqueta "conversational").
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Generacion de expresiones jq en pipelines de datos: el modelo puede convertir descripciones en lenguaje natural en filtros jq para procesar ficheros JSON en scripts de automatizacion, aprovechando su entrenamiento especifico en jq y su verificacion por ejecucion.
- Transformacion de JSON en herramientas CLI: integrado en utilidades de linea de comandos que reciben un JSON de entrada y una instruccion, el modelo genera el filtro jq adecuado para extraer o reformatear campos, reduciendo la necesidad de escribir filtros manualmente.
- Asistente local para desarrolladores: al ser un modelo de 7,6 mil millones de parametros cuantizado en GGUF, puede ejecutarse en un portatil para ayudar a escribir y depurar expresiones jq sin enviar datos a la nube.
- Validacion y correccion de filtros jq existentes: el modelo puede recibir un filtro jq y una descripcion del objetivo para proponer correcciones, util en revisiones de codigo de scripts de procesamiento de datos.
- Generacion de codigo en entornos con requisitos de privacidad: al ejecutarse localmente con llama.cpp u Ollama, es adecuado para organizaciones que no pueden enviar consultas a APIs externas.
- Prototipado rapido de consultas sobre APIs JSON: el modelo puede generar consultas jq para extraer campos de respuestas JSON de APIs, acelerando el desarrollo de integraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun el tamano de los quants proporcionados: Q3_K_S (3,6 GB), Q3_K_L (4,2 GB), Q4_K_S (4,6 GB), Q8_0 (8,2 GB) y f16 (15,3 GB). A estas cifras hay que anadir el overhead de contexto y del runtime (tipicamente 1-2 GB adicionales segun la longitud de contexto).
- GPU recomendadas: para Q4_K_S y Q3_K_L, tarjetas consumer con 8 GB de VRAM (por ejemplo, RTX 3060, RTX 4060) son suficientes; para Q8_0, se recomienda 12 GB o mas (RTX 4070, RTX 3060 12 GB); para f16, 24 GB (RTX 4090, A100 40 GB, H100).
- Cabe en GPU consumer: si, en configuraciones de 8 GB o mas con cuantizaciones Q3/Q4, y en 12 GB o mas con Q8_0.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base puede desplegarse con transformers, vLLM o TGI si se usa el formato safetensors original.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de contexto que permitan una comparativa cuantitativa fiable con modelos de la misma categoria. Como referencia cualitativa, modelos de ~7B orientados a codigo como Qwen2.5-Coder-7B o DeepSeek-Coder-7B comparten tamano y licencia permisiva, pero no se han publicado datos que permitan comparar el rendimiento de jqweave-7b-synthetic-v2 frente a ellos en tareas de jq o JSON.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| jqweave-7b-synthetic-v2 | 7,6B | no disponible | Apache 2.0 | jq / JSON, text-to-code |
| Qwen2.5-Coder-7B | ~7B | no disponible en esta ficha | Apache 2.0 | codigo general |
| DeepSeek-Coder-7B | ~7B | no disponible en esta ficha | permisiva | codigo general |

## Limitaciones y advertencias

- El modelo solo soporta ingles; no se garantiza un buen rendimiento en castellano u otros idiomas.
- No se han publicado benchmarks, por lo que el rendimiento real en tareas de jq y JSON no esta cuantificado de forma publica.
- Riesgo de alucinacion en la generacion de codigo jq: aunque el entrenamiento es execution-verified, no se documenta la tasa de acierto en produccion.
- La model card no documenta sesgos conocidos ni limitaciones de contexto.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset de entrenamiento deben verificarse por separado para confirmar compatibilidad.
- Las cuantizaciones Q3 y Q4 pueden degradar la calidad del codigo generado; se recomienda Q8_0 o f16 para tareas criticas.
- No se dispone de informacion sobre la longitud de contexto soportada, lo que limita la planificacion de despliegues con entradas largas.
- El modelo no documenta soporte de tool calling ni de agentes, por lo que no es adecuado para flujos agenticos complejos sin validacion adicional.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/jqweave-7b-synthetic-v2-GGUF
- Modelo base: https://huggingface.co/asterbraid/jqweave-7b-synthetic-v2
- Dataset: https://huggingface.co/datasets/asterbraid/jqweave-data
- Pagina de resumen de quants: https://hf.tst.eu/model#jqweave-7b-synthetic-v2-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de quants (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
