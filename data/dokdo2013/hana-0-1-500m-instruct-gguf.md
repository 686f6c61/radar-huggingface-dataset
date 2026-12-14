# dokdo2013/Hana-0.1-500M-Instruct-GGUF

## Resumen

Hana-0.1-500M-Instruct-GGUF es la distribucion en formato GGUF del modelo Hana-0.1-500M-Instruct, un modelo de lenguaje conversacional de pequeno tamano (499.192.832 parametros, aproximadamente 500M) desarrollado por dokdo2013 y orientado principalmente al coreano, con soporte secundario de ingles. Esta version GGUF esta pensada para inferencia local en CPU, Apple Silicon y GPU mediante Ollama y llama.cpp, lo que la hace util para entornos con recursos limitados.

El modelo parte de una arquitectura derivada de la familia Qwen3 (segun la etiqueta `qwen3` de la model card) y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. Su interes actual reside en la posibilidad de ejecutar un asistente conversacional coreano-ingles en hardware de consumo e incluso en dispositivos edge, con un peso de entre 330 MB y 1 GB segun cuantizacion.

La ficha se centra en la variante GGUF, que ofrece tres ficheros: Q8_0 (recomendado, ~530 MB), BF16 (~1.0 GB) y Q4_K_M (~330 MB). El autor justifica el uso de BF16 en lugar de F16 porque el modelo incorpora un escalado residual de 1/32 en los pesos de proyeccion durante la exportacion a HF, y BF16 preserva el rango de exponente de FP32 sin subdesbordamiento de subnormales de FP16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3 (segun etiqueta de la model card) |
| Parametros totales | 499.192.832 (~500M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, BF16, Q4_K_M |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de la etiqueta `qwen3`, que sugiere una base transformer de la familia Qwen3 adaptada y reducida a ~500M de parametros. El modelo base es `dokdo2013/Hana-0.1-500M-Base`, sobre el que se aplico un ajuste de instrucciones para producir `dokdo2013/Hana-0.1-500M-Instruct`. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

Un detalle tecnico relevante es el escalado residual de 1/32 incorporado en los pesos de proyeccion durante la exportacion a Hugging Face. Por ello, el autor distribuye BF16 en lugar de F16 como referencia sin perdida, y cuantiza Q8_0 y Q4_K_M directamente desde ese BF16. La model card incluye un `Modelfile` para Ollama con `repeat_penalty 1.12` y tokens de parada de ChatML, lo que indica que el modelo usa el formato de chat ChatML.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Ajuste de instrucciones (Instruct) para respuestas a peticiones directas.
- Formato de chat ChatML con tokens de parada definidos.
- Inferencia local en CPU, Apple Silicon y GPU via llama.cpp y Ollama.
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades de vision, audio o modo thinking: no disponibles en la informacion.

## Casos de uso

- Asistente conversacional coreano local: el modelo puede gestionar dialogos multi-turno en coreano en un portatil o mini-PC sin GPU dedicada, usando la cuantizacion Q8_0 (~530 MB) con Ollama.
- Prototipado rapido de chatbots: gracias a su tamano reducido y a la ejecucion en un solo comando (`ollama run hf.co/...`), sirve para validar flujos conversacionales antes de escalar a modelos mayores.
- Aplicaciones edge y moviles: la cuantizacion Q4_K_M (~330 MB) permite desplegar el modelo en dispositivos con memoria muy limitada para tareas de generacion de texto breve.
- Traduccion y asistencia bilingue coreano-ingles: el modelo esta entrenado en ambos idiomas y puede emplearse para reescritura, resumen o respuesta en entornos bilingues.
- Educacion y demos: su licencia Apache 2.0 y su bajo coste de inferencia lo hacen adecuado para talleres, cursos y demostraciones de IA local.
- Filtrado y clasificacion de texto ligero: con prompts de instruccion puede usarse para tareas de etiquetado o generacion de respuestas cortas en pipelines de bajo coste.
- Integracion en herramientas de linea de comandos: mediante `llama-cli` con modo conversacional (`-cnv`) para asistentes de terminal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la ficha del modelo original `dokdo2013/Hana-0.1-500M-Instruct` para resultados de evaluacion, pero esos datos no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: aproximadamente 530 MB para Q8_0, ~1.0 GB para BF16 y ~330 MB para Q4_K_M (tamanos de fichero indicados por el autor; el consumo en memoria es similar o ligeramente superior).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4090, integradas con memoria compartida) e incluso en Apple Silicon.
- Opciones de despliegue: Ollama (recomendado, con `Modelfile` incluido), llama.cpp (`llama-cli`), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparaciones con otros modelos de tamano similar (por ejemplo, variantes pequenas de Qwen, Gemma o Phi), por lo que no es posible establecer una comparativa rigurosa sin inventar cifras.

## Limitaciones y advertencias

- Modelo de ~500M de parametros: capacidad de razonamiento y conocimiento factual limitados en comparacion con modelos de mayor tamano.
- Riesgo de alucinacion elevado en preguntas factuales o tareas que requieran conocimiento especializado.
- Cobertura linguistica limitada a coreano e ingles; el rendimiento en castellano no esta documentado y previsiblemente sera bajo.
- Longitud de contexto no especificada; no se debe asumir una ventana amplia.
- El autor remite a la ficha del modelo original para la arquitectura de seguridad y las limitaciones completas, que no se detallan en esta informacion.
- Licencia Apache 2.0: permite uso comercial, pero el fichero `NOTICE` del modelo original contiene atribuciones de datos de entrenamiento que deben respetarse.
- El repositorio GGUF registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/dokdo2013/Hana-0.1-500M-Instruct-GGUF
- Modelo original BF16: https://huggingface.co/dokdo2013/Hana-0.1-500M-Instruct
- Modelo base: https://huggingface.co/dokdo2013/Hana-0.1-500M-Base
- Codigo y nota tecnica: https://github.com/dokdo2013/hana
- Sitio del proyecto: https://hanalabs.kr
