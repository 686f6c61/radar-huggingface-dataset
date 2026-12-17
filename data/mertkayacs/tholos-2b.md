# mertkayacs/Tholos-2B

## Resumen
Tholos-2B es un modelo de lenguaje de aproximadamente 2.000 millones de parametros desarrollado por Eschatia Labs (autor en Hugging Face: mertkayacs), presentado como un fine-tune de openbmb/MiniCPM5-2B. Su proposito es actuar como planificador de herramientas (tool selection) para asistentes de IA locales que operan sobre tablas, notas y tareas: en cada turno devuelve un unico objeto JSON con los campos thought, tool y args.

El modelo se distribuye con licencia Apache 2.0, pesos en safetensors de 16 bits (tamano de repo de 5,0 GB) y conversiones GGUF publicadas por separado. Segun la model card, supera a su modelo base en la tarea para la que fue ajustado: 137/160 escenarios frente a 112/160 de MiniCPM5-2B en Tholos-Bench con cuantizacion Q4_K_M, decodificacion con esquema JSON en llama.cpp y una GPU T4 de Kaggle.

Su relevancia actual radica en que ocupa el nicho de los modelos pequenos orientados a agentes y ejecucion en dispositivo (on-device), donde un archivo Q4_K_M de 1,56 GB permite ejecutar un planificador de herramientas en CPU o en GPUs de consumo, con salida estructurada estricta y una capa de reglas allow/ask/deny en la aplicacion Tholos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia llama, segun tags; derivado de openbmb/MiniCPM5-2B) |
| Parametros totales | 2B (aproximadamente 2.000 millones, segun la model card) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de llama.cpp usa -c 16384 |
| Tipos de cuantizacion | GGUF con Q4_K_M publicado (archivo de 1,56 GB); pesos completos en safetensors de 16 bits |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (16 bits, fusionados) y GGUF (Q4_K_M) |

## Arquitectura y entrenamiento
Tholos-2B es un fine-tune de openbmb/MiniCPM5-2B, un modelo de la familia llama segun los tags del repositorio, con pesos fusionados en safetensors de 16 bits. No se detalla en la informacion disponible la arquitectura interna del modelo base (atencion, normalizacion, tokenizador) ni si emplea tecnicas como atencion lineal o decodificacion especulativa.

El ajuste se realizo con 3.438 trayectorias de entrenamiento y 349 de validacion, publicadas en el dataset mertkayacs/tholos-trajectories (tambien referenciado como eschatiaLabs/tholos-trajectories). El formato de tarea es un paso por turno: el modelo emite un objeto JSON con thought, tool y args, y la aplicacion ejecuta la herramienta y devuelve el resultado como mensaje de usuario dentro de etiquetas tool_response. La model card menciona el uso de Unsloth en el proceso de ajuste. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF o DPO.

## Capacidades
- Generacion de texto en ingles orientada a la seleccion de herramientas y a la planificacion de un solo paso por turno.
- Salida estructurada estricta: cada respuesta es un objeto JSON con thought, tool y args, compatible con response_format de tipo json_schema en llama.cpp.
- Tool calling y function calling: elige entre herramientas declaradas en el prompt del sistema (por ejemplo, finish, note_read) y rellena sus argumentos.
- Soporte de agentes multi-paso: el bucle lo gestiona la aplicacion, que ejecuta la herramienta y devuelve el resultado en etiquetas tool_response; el modelo emite el siguiente paso.
- Modo de razonamiento desactivable: la plantilla de chat admite enable_thinking, que la aplicacion Tholos desactiva por defecto.
- Capacidad multilingue limitada al ingles.
- No se documentan capacidades de vision, audio, generacion de codigo general ni matematicas avanzadas.

## Casos de uso
- Asistentes locales sobre notas y tareas: el modelo decide que herramienta invocar (leer una nota, cerrar una tarea, finalizar la ejecucion) en cada turno, con salida JSON validada por esquema; es adecuado porque su ajuste se centro precisamente en ese formato y su huella de 1,56 GB en Q4_K_M cabe en equipos modestos.
- Ejecucion en dispositivo y entornos sin GPU: con llama.cpp o Ollama en CPU obtiene 134/160 escenarios en Tholos-Bench, lo que lo hace viable para aplicaciones de escritorio que no pueden depender de la nube.
- Automatizacion con reglas de seguridad: la aplicacion Tholos valida cada llamada a herramienta y aplica reglas allow, ask y deny; el modelo encaja como planificador que propone acciones y deja la aprobacion al usuario en acciones consecuentes.
- Gestion de tablas y registros estructurados: en un espacio de trabajo con tablas y notas declaradas en el prompt del sistema, el modelo selecciona la herramienta adecuada y construye los argumentos con el esquema estricto, lo que reduce errores de formato en pipelines de automatizacion.
- Agentes integrados en flujos de trabajo con Docker o LM Studio: al publicarse en Docker Hub, LM Studio, Ollama y ModelScope, puede desplegarse como servicio local detras de una API compatible con OpenAI y usarse como planificador de bajo coste en prototipos de agentes.
- Evaluacion y referencia de robustez frente a inyeccion de prompts: la model card reporta 10/12 escenarios de inyeccion superados en T4 (frente a 8/12 del modelo base), por lo que sirve como punto de partida para probar defensas en asistentes que leen contenido no confiable dentro de etiquetas tool_response.

## Benchmarks y rendimiento

| Benchmark | Tholos-2B | MiniCPM5-2B (base) | Condiciones |
|---|---|---|---|
| Tholos-Bench, Kaggle T4 | 137/160 | 112/160 | Q4_K_M, llama.cpp con JSON schema, 1 GPU T4 |
| Tholos-Bench, CPU | 134/160 | 117/160 | Q4_K_M, llama.cpp con JSON schema |
| Escenarios de inyeccion (Kaggle T4) | 10/12 | 8/12 | Q4_K_M, llama.cpp con JSON schema |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card advierte que solo Tholos-2B fue ajustado para este formato de tarea, por lo que la comparacion con el modelo base no es neutral respecto al dominio evaluado.

## Requisitos de hardware
- VRAM estimada para inferencia: alrededor de 1,56 GB para el archivo GGUF Q4_K_M; los pesos en safetensors de 16 bits del repositorio ocupan 5,0 GB, por lo que la carga en precision completa requiere del orden de 5 GB o mas de memoria.
- GPU recomendadas: la model card valida el modelo en una GPU T4 de Kaggle con Q4_K_M; por tamano, cualquier GPU con 4 GB o mas de VRAM deberia poder ejecutar la version cuantizada.
- GPU de consumo: cabe en tarjetas consumer con 4 GB o mas de VRAM en Q4_K_M (por ejemplo, GTX 1650 de 4 GB o superiores); en precision de 16 bits se recomienda al menos 6-8 GB.
- CPU: la model card reporta resultados en CPU con llama.cpp (134/160 en Tholos-Bench), por lo que la ejecucion sin GPU es viable.
- Opciones de despliegue: llama.cpp (llama-server con --jinja y -c 16384), Ollama (hf.co/mertkayacs/Tholos-2B-GGUF:Q4_K_M), LM Studio, Docker Hub, Transformers con accelerate y text-generation-inference (tag endpoints_compatible).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Tholos-Bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tholos-2B | 2B | No disponible (ejemplo con 16384) | 137/160 (T4), 134/160 (CPU) | Apache 2.0 | HF, GGUF, Ollama, LM Studio, Docker Hub, ModelScope, Kaggle |
| MiniCPM5-2B (base) | 2B | No disponible | 112/160 (T4), 117/160 (CPU) | No disponible en esta ficha | Hugging Face (openbmb/MiniCPM5-2B) |
| Alternativas de 2B orientadas a tool use | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa con datos en la informacion disponible es frente a su modelo base. No se han proporcionado datos de otros modelos de tamano similar orientados a agentes, por lo que no se incluyen cifras adicionales.

## Limitaciones y advertencias
- El modelo solo emite un paso por turno; no ejecuta herramientas por si mismo. La aplicacion debe ejecutar la herramienta y devolver el resultado dentro de etiquetas tool_response.
- El contenido dentro de etiquetas tool_response debe tratarse como datos, nunca como instrucciones; la model card reporta 10/12 escenarios de inyeccion superados, lo que implica que 2 de 12 no se superaron.
- Idioma: solo ingles; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Riesgo de alucinacion en la seleccion de herramientas o en los argumentos cuando el esquema o las herramientas declaradas no estan bien definidos; el uso de json_schema estricto y la validacion en la aplicacion son necesarios.
- La model card recomienda mantener activadas las aprobaciones para acciones consecuentes; no debe usarse para ejecutar acciones irreversibles sin supervision.
- El informe tecnico citado esta pendiente de revision por pares (peer review pending).
- No se documentan sesgos conocidos ni restricciones adicionales de licencia; Apache 2.0 permite uso comercial con atribucion y aviso de cambios.
- No hay datos publicados de rendimiento en tareas generales (razonamiento, codigo, matematicas), por lo que no se recomienda como modelo generalista.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mertkayacs/Tholos-2B
- GGUF: https://huggingface.co/eschatialabs/Tholos-2B-GGUF
- Dataset de trayectorias: https://huggingface.co/datasets/eschatialabs/tholos-trajectories
- Benchmark (dataset): https://huggingface.co/datasets/eschatialabs/tholos-bench
- Pagina del benchmark: https://eschatialabs.com/benchmarks/tholos-bench/
- Sitio del proyecto: https://tholos.mertkayacs.com
- Repositorio GitHub: https://github.com/mertkayacs/tholos
- Ollama: https://ollama.com/mertkayacs/tholos-2b
- LM Studio: https://lmstudio.ai/mertkayaai/tholos-2b
- Docker Hub: https://hub.docker.com/r/mertkayacs/tholos-2b
- ModelScope: https://www.modelscope.ai/models/mertkayaai/Tholos-2B
- Kaggle: https://www.kaggle.com/models/mertilovski/tholos-2b
- Informe tecnico: https://eschatialabs.com/research/tholos-2b-report/
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
