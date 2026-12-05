# loom-ai-org/smollm2-360m-instruct-loom

## Resumen

`loom-ai-org/smollm2-360m-instruct-loom` es una exportación del modelo instructivo SmolLM2-360M-Instruct de HuggingFaceTB al formato GGUF propietario del runtime loom.cpp, empaquetada por el colectivo loom-ai-org. No se trata de un modelo nuevo ni de un ajuste fino: los pesos son los originales de SmolLM2-360M-Instruct, sin modificar, reempaquetados en un GGUF "autodescriptivo" que incluye sus propias topologías de grafo, tokenizador y script de controlador. Su interés es, por tanto, de infraestructura más que de modelado.

SmolLM2-360M-Instruct es un transformer decoder-only de 361.821.153 parámetros, entrenado por Hugging Face para ejecución en dispositivos con recursos muy limitados. Esta exportación conserva esa orientación: un artefacto único que un runtime específico puede cargar y ejecutar sin depender del ecosistema estándar de transformers, con API de alto nivel para chat, chat multi-turno y streaming.

La relevancia de esta ficha es acotada: el modelo base es pequeño, solo inglés y con conocimiento limitado, y la exportación depende de un runtime joven (loom-py-rt) con muy poca adopción (190 descargas en el momento de la consulta). Resulta útil para evaluar el formato loom.cpp y para prototipos de generación de texto en inglés en hardware modesto, no como sustituto de modelos instructivos de mayor tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-360M-Instruct) |
| Parametros totales | 361.821.153 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible; el repo distribuye un unico GGUF (`smollm2-360m-instruct.gguf`) sin detallar el esquema de cuantizacion |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF especifico de loom.cpp (autodescriptivo, con grafo, tokenizador y driver embebidos) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de SmolLM2-360M-Instruct: un transformer decoder-only denso de aproximadamente 362 millones de parametros, disenado por Hugging Face para inferencia en CPU y en GPUs de gama baja. Esta exportacion no altera ni los pesos ni el entrenamiento; el trabajo de loom-ai-org se limita al empaquetado mediante loom-exporter en un GGUF que transporta la topologia del grafo, el tokenizador y un script de controlador con la logica de ventaneo, muestreo y ensamblado.

No se dispone en la informacion proporcionada de datos sobre volumen de tokens de entrenamiento, composicion del dataset, fases de RLHF/DPO ni innovaciones tecnicas del modelo base. La unica innovacion atribuible a esta publicacion es el formato: un unico fichero autodescriptivo que expone una API de inferencia (`model.infer(...)`) documentada en el propio driver, lo que permite ajustar parametros sin depender de una libreria externa de tokenizacion o de definicion de grafo.

## Capacidades

- Generacion de texto en ingles con ajuste instructivo (formato de chat usuario/asistente).
- Conversacion multi-turno mediante `model.chat([...])`, con historial pasado como lista de tuplas.
- Generacion en streaming token a token mediante `chat_stream`.
- Control de decodificacion: temperatura (incluido `temperature=0.0` para decodificacion greedy) y `max_new_tokens`.
- Acceso de bajo nivel a los argumentos del driver embebido a traves de `model.infer(...)` y `model.driver_source`.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio, modo de razonamiento explicito ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Prototipado de pipelines loom.cpp: sirve para validar la cadena loom-exporter, loom-py-rt y el driver embebido antes de portar modelos mayores al mismo runtime.
- Generacion de texto en ingles en dispositivos sin GPU: con 362 millones de parametros, el modelo cabe en CPU y en GPUs integradas, lo que permite demos locales sin infraestructura dedicada.
- Respuestas conversacionales de un solo turno en asistentes embebidos: el ajuste instructivo y la API `text2text.chat` permiten integrar un chatbot simple en aplicaciones de escritorio o moviles.
- Generacion con streaming para interfaces de usuario: `chat_stream` devuelve fragmentos conforme se decodifican, adecuado para mostrar texto progresivo en una UI sin esperar la respuesta completa.
- Pruebas de regresion de infraestructura: al ser un artefacto pequeno y determinista con `temperature=0.0`, resulta util como caso de prueba reproducible en CI para el runtime.
- Educacion y experimentacion: permite estudiar el comportamiento de un LM instructivo pequeno y el efecto de la temperatura y la longitud de generacion sin coste de computo relevante.
- Evaluacion comparativa de formatos de empaquetado: util para medir sobrecarga de carga y latencia del GGUF de loom.cpp frente a GGUF estandar o safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion, y los resultados de busqueda web no aportan datos tecnicos sobre el modelo.

## Requisitos de hardware

- VRAM estimada: no disponible con precision al no documentarse el esquema de cuantizacion. Como referencia de orden de magnitud, 362 millones de parametros en fp16 ocupan unos 0,7 GB de pesos; una cuantizacion de 8 bits quedaria en torno a 0,4 GB y una de 4 bits en torno a 0,2 GB, mas overhead de runtime y cache KV.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de memoria libre deberia ser suficiente; el modelo esta pensado para ejecucion en CPU.
- GPU consumer: si, cabe en practicamente cualquier GPU consumer moderna e incluso en graficas integradas.
- Opciones de despliegue: `loom-py-rt` (PyPI, extra `[hub]`) es la via documentada. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el GGUF es especifico de loom.cpp y no debe asumirse interoperable con llama.cpp.
- Latencia y throughput: no disponibles. No se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Runtime |
|---|---|---|---|---|---|
| smollm2-360m-instruct-loom | 361.821.153 | no disponible | en | apache-2.0 | loom-py-rt (GGUF propio) |
| HuggingFaceTB/SmolLM2-360M-Instruct | 361.821.153 | no disponible en esta ficha | en | apache-2.0 | transformers, llama.cpp y otros |
| SmolLM2-135M-Instruct | no disponible en esta ficha | no disponible | en | apache-2.0 | transformers y ecosistema estandar |
| Qwen2.5-0.5B-Instruct | no disponible en esta ficha | no disponible | multilingue | apache-2.0 | transformers y ecosistema estandar |

La comparacion relevante es contra el propio modelo base: mismos pesos y misma licencia, con la diferencia de que la version de HuggingFaceTB es portable al ecosistema estandar y esta tiene mas adopcion, mientras que esta exportacion solo se ejecuta en loom.cpp.

## Limitaciones y advertencias

- Capacidad limitada por tamano: con 362 millones de parametros, el razonamiento multi-paso, las matematicas y la generacion de codigo no compleja son debiles; no es adecuado para tareas que requieran precision factual alta.
- Solo ingles: la model card declara unicamente `en`; no hay soporte multilingue documentado.
- Riesgo de alucinacion elevado en un modelo de este tamano, especialmente en preguntas factuales y en contextos largos.
- Sesgos: no se documenta ninguna evaluacion de sesgos ni de seguridad en la informacion disponible; deben asumirse los sesgos heredados de los datos de entrenamiento del modelo base.
- Dependencia de un runtime propietario: el GGUF es especifico de loom.cpp y no es probable que funcione en llama.cpp u otros motores. Esto crea riesgo de dependencia de un proyecto con muy poca adopcion (190 descargas, 0 likes).
- Versionado joven: `loom-py-rt>=1.0.0` es la version documentada; cambios en el formato o en el driver podrian romper la compatibilidad del artefacto.
- Licencia apache-2.0: permite uso comercial y modificacion con atribucion, pero conviene verificar las condiciones del modelo base por si se anaden restricciones adicionales en futuras revisiones.
- Longitud de contexto no documentada: no se puede planificar el uso en conversaciones largas sin consultar la configuracion del modelo base.
- El repositorio ocupa 7,2 GB pese al reducido numero de parametros, lo que sugiere la presencia de artefactos adicionales no descritos en la model card; conviene revisar la lista de ficheros antes de descargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-ai-org/smollm2-360m-instruct-loom
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Repositorio loom.cpp: https://github.com/loom-ai-org/loom.cpp
- Repositorio loom-exporter: https://github.com/loom-ai-org/loom-exporter
- Repositorio loom-py: https://github.com/loom-ai-org/loom-py
- Paquete en PyPI: https://pypi.org/project/loom-py-rt/
