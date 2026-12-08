# cameronbedard/Yi-Coder-1.5B-Chat-GGUF

## Resumen

Yi-Coder-1.5B-Chat-GGUF es una conversion no oficial al formato GGUF del modelo 01-ai/Yi-Coder-1.5B-Chat, desarrollado originalmente por 01.AI. Esta publicacion, obra del usuario cameronbedard, no aporta pesos nuevos: se limita a convertir el checkpoint original a GGUF y a generar tres cuantizaciones (F16, Q8_0 y Q4_K_M) para su uso con llama.cpp y herramientas compatibles. El modelo base es un transformer decoder-only de 1.476.495.360 parametros, especializado en generacion de codigo y conversacion, con licencia Apache 2.0.

La relevancia de esta ficha es practica: el autor original no publica GGUF oficiales de Yi-Coder-1.5B-Chat, de modo que esta conversion cubre un hueco para quienes quieren ejecutar el modelo en CPU, en GPUs de gama baja o en entornos embebidos mediante llama.cpp, Ollama u otros runners compatibles con GGUF. Al tratarse de una cuantizacion de un modelo ya existente, sus capacidades y limitaciones son las del checkpoint original de 01.AI.

El repositorio tiene 5,5 GB de tamano total y no registra descargas ni likes en el momento de la consulta. El autor declara que la conversion se hizo con `convert_hf_to_gguf.py` de llama.cpp (revision f6d944f) y la cuantizacion con `llama-quantize` build 12849, partiendo del GGUF F16. Los pesos no se han modificado mas alla de la conversion de formato y la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base 01-ai/Yi-Coder-1.5B-Chat; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 1.476.495.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (corresponde al modelo base) |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M |
| Idiomas soportados | no disponible (el modelo base Yi-Coder es multilingue en codigo, pero no se detalla en la informacion proporcionada) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (F16, Q8_0, Q4_K_M) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base 01-ai/Yi-Coder-1.5B-Chat, un transformer decoder-only de aproximadamente 1,48 mil millones de parametros orientado a generacion de codigo y conversacion. La informacion proporcionada no detalla la configuracion interna (numero de capas, dimensiones, atencion, etc.) ni los datos de entrenamiento (numero de tokens, composicion del dataset, fases de RLHF o DPO). Tampoco se documentan innovaciones tecnicas especificas del checkpoint original.

Lo unico documentado en esta publicacion es el proceso de conversion: se uso `convert_hf_to_gguf.py` de llama.cpp en la revision f6d944f6d5d3fd08e21414811d592a68d1f2c558 con `--outtype f16`, y despues se generaron las cuantizaciones Q8_0 y Q4_K_M con `llama-quantize` (build 12849, commit 84250b88e) a partir del F16. Los pesos no se han alterado mas alla del cambio de formato y la cuantizacion.

## Capacidades

- Generacion de codigo: el modelo base Yi-Coder esta especializado en tareas de programacion (autocompletado, generacion de funciones, explicacion de codigo).
- Conversacion multi-turno: la variante Chat esta ajustada para dialogos conversacionales.
- Razonamiento sobre codigo: comprension y transformacion de fragmentos de codigo en distintos lenguajes (segun el modelo base; no se detalla lista de lenguajes en la informacion proporcionada).
- Ejecucion local: al estar en GGUF, puede ejecutarse con llama.cpp, Ollama y runners compatibles en CPU y GPU.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no detalladas en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Autocompletado de codigo en el editor: el modelo, con 1,5 B de parametros y cuantizacion Q4_K_M (unos 963 MB), puede ejecutarse en local para sugerir lineas y funciones en tiempo casi real sin depender de la nube.
- Asistente de programacion en equipos sin GPU dedicada: la version Q4_K_M cabe en CPU y permite integrar un chatbot de codigo en herramientas internas de desarrollo.
- Explicacion y documentacion de codigo: dado un fragmento, el modelo puede generar comentarios y descripciones; util para pipelines de documentacion automatica en proyectos pequenos.
- Prototipado rapido de asistentes conversacionales: la variante Chat permite montar demos de atencion tecnica o soporte de primer nivel con bajo coste de infraestructura.
- Entornos con restricciones de privacidad: al ejecutarse integramente en local, el codigo del usuario no sale del equipo; adecuado para empresas con requisitos de confidencialidad.
- Educacion y experimentacion: modelo ligero para aprender a desplegar LLM con llama.cpp u Ollama, comparar cuantizaciones (F16 vs Q8_0 vs Q4_K_M) y medir latencia en hardware modesto.
- Integracion en dispositivos edge: el tamano reducido del archivo Q4_K_M permite desplegarlo en mini-PCs o dispositivos con poca memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta conversion no incluye metricas de MMLU, HumanEval, GSM8K ni similares, y no se proporcionan datos del modelo base en esta ficha.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - F16: ~2,95 GB de archivo; requiere al menos ~3,5-4 GB de memoria disponible.
  - Q8_0: ~1,57 GB de archivo; requiere al menos ~2-2,5 GB.
  - Q4_K_M: ~0,96 GB de archivo; requiere al menos ~1,5 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM puede ejecutar la version Q4_K_M; una RTX 3060/4060 o superior permite cargar F16 con holgura. En A100/H100 el modelo es muy pequeno y quedaria limitado por el ancho de banda, no por la VRAM.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas con 4 GB o mas; tambien en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runner compatible con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia tipo Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Yi-Coder-1.5B-Chat (GGUF, esta publicacion) | 1,48 B | no disponible | GGUF (F16, Q8_0, Q4_K_M) | Apache 2.0 | Conversion no oficial; sin benchmarks publicados en la ficha |
| 01-ai/Yi-Coder-1.5B-Chat (original) | 1,48 B | no disponible | safetensors | Apache 2.0 | Checkpoint oficial de 01.AI; requiere conversion a GGUF para uso local |
| Otros modelos de codigo de ~1-2 B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

La comparativa se limita al modelo base original, ya que la informacion proporcionada no incluye datos de rendimiento ni especificaciones de alternativas de la misma categoria.

## Limitaciones y advertencias

- Conversion no oficial: los archivos los genera un tercero (cameronbedard), no 01.AI; no hay garantia de mantenimiento ni de equivalencia exacta con el checkpoint oficial mas alla de lo declarado.
- Sin benchmarks: no hay metricas publicadas que permitan validar el rendimiento de esta conversion frente al modelo original.
- Modelo pequeno: con 1,48 B de parametros, la calidad en tareas complejas de razonamiento y codigo sera inferior a la de modelos de mayor tamano; no es adecuado para tareas de alta exigencia sin validacion.
- Riesgo de alucinacion: como todo LLM, puede generar codigo incorrecto o APIs inexistentes; requiere revision humana en produccion.
- Contexto e idiomas no documentados: no se dispone de la longitud de contexto ni de la lista de idiomas en la informacion proporcionada.
- Licencia: Apache 2.0 permite uso comercial, pero se debe conservar la atribucion a 01.AI y el aviso de licencia; los derechos de autor originales pertenecen a 01.AI.
- Cuantizacion Q4_K_M: introduce perdida de precision respecto a F16; para tareas sensibles conviene usar Q8_0 o F16 si el hardware lo permite.
- Sin soporte oficial: al no ser una publicacion de 01.AI, no hay soporte del autor original para estos archivos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/cameronbedard/Yi-Coder-1.5B-Chat-GGUF
- Modelo base original: https://huggingface.co/01-ai/Yi-Coder-1.5B-Chat
- Revision del modelo base usada: `92fdd1b2f1539ac990e7f4a921db5601da2f0299`
- llama.cpp (herramienta de conversion y cuantizacion): https://github.com/ggml-org/llama.cpp
