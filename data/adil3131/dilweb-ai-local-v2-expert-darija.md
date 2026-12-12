# adil3131/dilweb-ai-local-v2-expert-darija

## Resumen

DilWeb AI Local v2 Expert Darija (publicado en la model card como "v4") es un modelo de lenguaje compacto orientado a conversacion en dariya marroqui (dialecto arabe de Marruecos), desarrollado por Adil para la agencia DilWeb. Su proposito es ofrecer un asistente conversacional que funcione integramente en local, sin conexion a internet, sin claves de API y sin suscripciones, pensado para integrarse en la aplicacion de escritorio DIL Studio mediante descarga de un unico archivo GGUF.

Tecnicamente se distribuye unicamente en formato GGUF con cuantizacion Q8_0 (archivo de 1,65 GB) y cuenta con aproximadamente 1.543 millones de parametros totales, lo que lo situa en la categoria de modelos pequenos de inferencia en CPU o GPU de gama baja. El ajuste fino se realizo sobre 581 ejemplos curados de dariya segun indica el autor, lo que da una idea del alcance limitado del entrenamiento: no es un modelo de proposito general, sino un asistente especializado en conversacion cotidiana.

Su relevancia actual reside en el nicho: los modelos que cubren dariya marroqui con solvencia son escasos, y la mayoria de los asistentes comerciales no tratan bien este dialecto. Un modelo pequeno, offline y con licencia Apache-2.0 permite desplegar asistentes de atencion local en contextos con conectividad limitada o requisitos de privacidad estrictos, aunque con capacidades de razonamiento muy acotadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base no especificada por el autor; familia inferida no disponible) |
| Parametros totales | 1.543.714.304 (~1,54 mil millones) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado) |
| Idiomas soportados | Dariya marroqui, frances, arabe |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors no publicado en el repo) |

## Arquitectura y entrenamiento

La informacion publicada no detalla la arquitectura interna mas alla de tratarse de un modelo de generacion de texto empaquetado en GGUF para ejecucion con llama.cpp. El recuento de parametros (1.543 millones) es compatible con un transformer decoder-only de escala pequena, pero el autor no especifica la familia base, el numero de capas, la dimension oculta ni la longitud de contexto nativa. Tampoco se documenta si hubo destilacion, merging o una base preentrenada concreta.

El ajuste fino se realizo, segun la model card, sobre 581 ejemplos curados de dariya (version v4). No se indica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. El unico artefacto de pesos disponible es la cuantizacion Q8_0, lo que sugiere que el autor priorizo la calidad de inferencia en hardware modesto frente al tamano del archivo. La model card recomienda un system prompt concreto en dariya para fijar el rol del asistente.

## Capacidades

- Generacion de texto conversacional en dariya marroqui (escritura latina), frances y arabe.
- Respuestas breves y directas, optimizadas para chat de un solo turno o conversaciones cortas.
- Ejecucion 100% offline: no requiere red, clave de API ni servicio externo.
- Integracion con DIL Studio y con cualquier runtime compatible con GGUF basado en llama.cpp.
- Personalizacion mediante system prompt para fijar identidad y estilo de respuesta.
- No se documenta soporte de tool calling ni function calling.
- No se documenta capacidad de agentes ni razonamiento multi-paso.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Asistente conversacional de escritorio en dariya: cargar el GGUF en DIL Studio o llama.cpp y ofrecer respuestas cotidianas en dariya sin conexion, adecuado para usuarios que prefieren privacidad total y no quieren depender de APIs en la nube.
- Atencion al cliente local en comercios marroquies: desplegar el modelo en un equipo de oficina para responder preguntas frecuentes en dariya y frances, con la ventaja de que los datos del cliente no salen del local.
- Prototipado rapido de interfaces conversacionales: usar el modelo como backend de pruebas en aplicaciones de chat antes de invertir en modelos mayores, gracias a su tamano reducido y su licencia permisiva.
- Educacion y practica de idiomas: generar respuestas y ejemplos en dariya para materiales de aprendizaje o para comparar registros entre dariya, arabe estandar y frances.
- Despliegue en hardware de gama baja: ejecutar el modelo en portatiles sin GPU dedicada o en mini-PC, ya que el archivo Q8_0 de 1,65 GB cabe en memoria RAM convencional.
- Entornos con conectividad limitada o restringida: usar el asistente en zonas rurales o instalaciones aisladas donde no hay acceso estable a internet.
- Base para ajuste fino adicional: partir de este modelo y de su licencia Apache-2.0 para especializar el comportamiento en un dominio concreto con un conjunto pequeno de ejemplos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones en dariya, y el autor reconoce explicitamente que para razonamiento complejo los modelos en la nube siguen siendo superiores.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 2 GB con la cuantizacion Q8_0 publicada (archivo de 1,65 GB mas overhead de contexto y runtime).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; el modelo cabe holgadamente en tarjetas de gama baja como GTX 1650 o RTX 3050. En A100 o H100 el modelo esta infrautilizado.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna, y tambien en CPU.
- Opciones de despliegue: llama.cpp, Ollama (previa conversion o importacion del GGUF), DIL Studio y otros runtimes compatibles con GGUF. vLLM y TGI no son la via natural para un GGUF Q8_0 de este tamano.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera inferencia en tiempo real en CPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de dariya marroqui ni datos de rendimiento que permitan una comparacion rigurosa. Como referencia de categoria (modelos pequenos multilingues de ~1-2 mil millones de parametros), existirian alternativas como Qwen2.5-1.5B o Gemma-2-2B, pero no se dispone de sus resultados en dariya ni de evaluaciones comparativas publicadas por el autor de este modelo, por lo que no se incluyen cifras.

## Limitaciones y advertencias

- Entrenamiento muy limitado: 581 ejemplos curados segun el autor, lo que restringe la cobertura y la robustez del modelo fuera de conversacion cotidiana.
- Razonamiento debil: el propio autor advierte que para tareas complejas los modelos en la nube son superiores.
- Riesgo de alucinacion elevado en preguntas factuales, matematicas o de codigo, dado el tamano y el alcance del ajuste.
- Longitud de contexto no documentada: no se puede garantizar el manejo de conversaciones largas ni de documentos extensos.
- Cobertura idiomatica desigual: aunque declara dariya, frances y arabe, no hay evaluacion publicada de calidad por idioma.
- Inconsistencia de versiones: el identificador del repo indica "v2" mientras que la model card se titula "v4"; conviene verificar que el archivo descargado corresponde a la version esperada.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; la responsabilidad de validacion en produccion recae en el integrador.
- Al ser un modelo de nicho con 247 descargas y 1 like, la comunidad de validacion es practicamente inexistente: no hay informes independientes de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adil3131/dilweb-ai-local-v2-expert-darija
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados al modelo.
