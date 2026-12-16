# eschatialabs/Tholos-2B

## Resumen

Tholos-2B es un modelo de lenguaje de 2.000 millones de parametros desarrollado por Eschatia Labs (un laboratorio de investigacion open source independiente y sin animo de lucro) mediante fine-tuning de `openbmb/MiniCPM5-2B`. Su proposito concreto es actuar como motor de decision para agentes de IA locales que operan sobre tablas, notas y tareas: en cada turno el modelo elige una herramienta, genera sus argumentos en JSON estricto y produce un breve razonamiento, en lugar de mantener conversaciones abiertas.

La propuesta de valor es el despliegue en dispositivo: con un archivo GGUF Q4_K_M de 1,56 GB puede ejecutarse en una GPU T4 de Kaggle o en CPU, lo que lo hace viable para asistentes personales y automatizaciones locales sin depender de APIs en la nube. El autor reporta 137/160 escenarios superados en su benchmark propio Tholos-Bench frente a 112/160 del modelo base, con decodificacion por esquema JSON en llama.cpp.

Es relevante ahora porque el fine-tuning especializado en trayectorias de uso de herramientas permite que un modelo de 2B iguale o supere en tareas acotadas de function calling a modelos mucho mayores, a un coste de inferencia minimo. El modelo se publica bajo licencia Apache 2.0 y esta disponible en Hugging Face, Ollama, LM Studio, Docker Hub, ModelScope y Kaggle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de openbmb/MiniCPM5-2B) |
| Parametros totales | 2B (segun model card; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; el ejemplo de llama.cpp usa `-c 16384` |
| Tipos de cuantizacion | GGUF Q4_K_M (1,56 GB); safetensors en 16 bits (repo de 5,0 GB) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (16 bits, fusionados) y GGUF |

## Arquitectura y entrenamiento

Tholos-2B es un fine-tuning completo del modelo base `openbmb/MiniCPM5-2B`, un transformer decoder-only de 2B parametros. No se documenta en la informacion disponible ningun cambio arquitectonico respecto al modelo base ni el numero total de tokens de entrenamiento. El repositorio de Hugging Face contiene pesos safetensors en 16 bits fusionados, y el autor distribuye ademas builds GGUF en un repositorio separado (`eschatialabs/Tholos-2B-GGUF`).

El entrenamiento se realizo sobre el dataset `mertkayacs/tholos-trajectories`, con 3.438 trayectorias de entrenamiento y 349 de validacion. El autor indica que el pipeline uso Unsloth (etiqueta `unsloth`). El formato de entrenamiento ensena al modelo a emitir un objeto JSON por turno con los campos `thought`, `tool` y `args`, y a tratar el contenido dentro de etiquetas `tool_response` como datos y nunca como instrucciones, lo que constituye una defensa explicita frente a inyeccion de prompts en resultados de herramientas. El autor tambien indica que se desactiva el modo de razonamiento extendido (`enable_thinking: false`) en el uso recomendado.

## Capacidades

- Generacion de texto en ingles con salida estructurada en JSON estricto (`json_schema`, `strict: true`).
- Seleccion de herramientas (function calling) y generacion de argumentos tipados por turno.
- Razonamiento de un paso por turno: campo `thought` breve antes de la llamada a herramienta.
- Ejecucion de agentes multi-paso: el bucle lo gestiona la aplicacion, que ejecuta la herramienta y devuelve el resultado como mensaje de usuario.
- Resistencia a inyeccion de prompts en resultados de herramientas: 10/12 escenarios superados en T4 frente a 8/12 del modelo base.
- Capacidad conversacional limitada al formato de agente; no esta pensado como chatbot generalista.
- No se documentan capacidades de vision, audio, codigo general ni matematicas avanzadas.

## Casos de uso

- Gestion de notas locales: un asistente que lee, crea y actualiza notas en Markdown llamando a herramientas `note_read` y similares, con el modelo decidiendo que nota consultar en cada paso y devolviendo un resumen final mediante `finish`.
- Automatizacion de tareas sobre tablas: el modelo elige operaciones de lectura o escritura sobre tablas estructuradas y genera los argumentos en JSON validado por esquema, lo que reduce errores de formato en pipelines de datos.
- Agente de escritorio en CPU: al caber en 1,56 GB con Q4_K_M y superar 134/160 escenarios en CPU, es adecuado para asistentes personales en portatiles sin GPU.
- Orquestacion con reglas de permiso: integrado en la aplicacion Tholos, que valida cada llamada y aplica politicas de permitir, preguntar o denegar, util para acciones con efectos secundarios como modificar tareas.
- Clasificacion y enrutado de intenciones en pipelines: dado un conjunto reducido de herramientas, el modelo selecciona la adecuada con salida JSON estricta, sirviendo como router barato delante de modelos mayores.
- Prototipado de agentes en entornos con GPU limitada: con una T4 de Kaggle o una RTX consumer se pueden ejecutar bucles de agente completos con llama.cpp y `--jinja`, usando `-c 16384` como ventana de trabajo.
- Evaluacion de robustez frente a inyeccion de prompts: el modelo puede usarse como referencia en pruebas de seguridad de agentes, ya que el autor publica el benchmark y los escenarios de inyeccion.

## Benchmarks y rendimiento

Datos publicados por el autor en Tholos-Bench (160 escenarios, llama.cpp con decodificacion por esquema JSON):

| Escenario | Tholos-2B | MiniCPM5-2B (base) |
|---|---|---|
| Kaggle T4, Q4_K_M | 137/160 | 112/160 |
| CPU | 134/160 | 117/160 |
| Escenarios de inyeccion superados (T4) | 10/12 | 8/12 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor advierte que solo Tholos-2B fue ajustado para este formato de tarea, por lo que la comparacion con el modelo base mide especializacion, no capacidad general.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,6 GB con GGUF Q4_K_M (archivo de 1,56 GB); en torno a 4-5 GB con safetensors en 16 bits.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizacion Q4_K_M; el autor valida en una T4 de Kaggle.
- Cabe en GPU consumer: si, en tarjetas de gama media y baja con 4 GB o mas (por ejemplo, GTX 1650, RTX 3050, RTX 4060).
- Ejecucion en CPU: validada por el autor con llama.cpp (134/160 escenarios superados).
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja`), Ollama (`ollama pull hf.co/mertkayacs/Tholos-2B-GGUF:Q4_K_M`), LM Studio, Docker Hub, Transformers con `torch`, `transformers` y `accelerate`, y text-generation-inference (etiqueta `text-generation-inference`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tholos-Bench (T4) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tholos-2B | 2B | no disponible (ejemplo con 16384) | 137/160 | Apache 2.0 | HF, Ollama, LM Studio, Docker Hub, ModelScope, Kaggle |
| MiniCPM5-2B (base) | 2B | no disponible | 112/160 | no disponible en la informacion | HF |
| Otros modelos de 2B para agentes | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos es frente al modelo base, que no fue ajustado para el formato de trayectorias de Tholos. No se dispone de datos de benchmarks de terceros para situar a Tholos-2B frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Solo soporta ingles; no hay datos de rendimiento en otros idiomas.
- El modelo no ejecuta herramientas por si mismo: la aplicacion debe ejecutar la herramienta elegida y devolver el resultado dentro de etiquetas `tool_response`. Sin ese bucle, el modelo no puede completar tareas.
- El benchmark Tholos-Bench es propio del autor y esta pendiente de revision por pares (el informe tecnico se cita como "peer review pending"), por lo que los resultados deben tomarse con cautela.
- El recuento de parametros de Hugging Face no esta verificado; el tamano de 2B proviene de la model card.
- Riesgo de alucinacion en la seleccion de herramientas o en los argumentos cuando el esquema JSON es laxo; se recomienda `strict: true` y validacion en la aplicacion.
- El autor recomienda mantener activadas las aprobaciones para acciones con consecuencias, lo que implica que el modelo no debe usarse con ejecucion automatica sin supervision en operaciones destructivas.
- La longitud de contexto soportada no se documenta; el valor de 16384 aparece solo en el ejemplo de llama.cpp.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base MiniCPM5-2B, cuya licencia no se detalla en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eschatialabs/Tholos-2B
- Builds GGUF: https://huggingface.co/eschatialabs/Tholos-2B-GGUF
- Dataset de trayectorias: https://huggingface.co/datasets/eschatialabs/tholos-trajectories
- Benchmark: https://huggingface.co/datasets/eschatialabs/tholos-bench
- Pagina del benchmark: https://eschatialabs.com/benchmarks/tholos-bench/
- Sitio del proyecto: https://tholos.mertkayacs.com
- Repositorio GitHub: https://github.com/mertkayacs/tholos
- Informe tecnico: https://eschatialabs.com/research/tholos-2b-report/
- Ollama: https://ollama.com/mertkayacs/tholos-2b
- LM Studio: https://lmstudio.ai/mertkayaai/tholos-2b
- Docker Hub: https://hub.docker.com/r/mertkayacs/tholos-2b
- ModelScope: https://www.modelscope.ai/models/mertkayaai/Tholos-2B
- Kaggle: https://www.kaggle.com/models/mertilovski/tholos-2b
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
