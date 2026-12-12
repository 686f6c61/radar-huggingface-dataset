# Gaym/Mellum2.1-12B-A2.5B-Instruct-Consumer-GGUF

## Resumen

Mellum2.1-12B-A2.5B-Instruct-Consumer-GGUF es una cuantizacion en formato GGUF del modelo Mellum 2.1 Instruct desarrollado por JetBrains, un modelo de mezcla de expertos (MoE) orientado a tareas de codigo y function calling. El autor de la cuantizacion es el usuario Gaym, que publica dos variantes (IQ3_XS y Q6_K) pensadas para ejecutarse en GPUs de consumo mediante llama.cpp. El modelo base emplea 12.149.923.072 parametros totales, de los cuales solo 2.5B se activan por token, lo que permite velocidades de generacion muy superiores a las de un modelo denso del mismo tamano.

El proposito del modelo es resolver tareas rapidas de programacion: preguntas sobre codigo, correcciones pequenas, bucles de herramientas y subagentes. Responde directamente, sin preambulo de razonamiento, lo que lo hace adecuado para integrarse en flujos automatizados donde la latencia importa. JetBrains lo entreno con aprendizaje por refuerzo dentro de repositorios reales, recompensando al modelo cuando las pruebas pasaban, y reporta un 89,1% en HumanEval+ y un 40,4% en SWE-bench Verified para el modelo de precision completa.

La relevancia de esta publicacion concreta reside en la cuantizacion: segun el autor, sus archivos presentan una deriva (divergencia KL media) menor que las alternativas conocidas del mismo tipo sobre datos de codigo, manteniendo tamano y velocidad equivalentes. Esto permite desplegar un modelo de 12B con contexto de hasta 131.072 tokens en tarjetas de 8 GB o 16 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; arquitectura `mellum` en llama.cpp |
| Parametros totales | 12.149.923.072 |
| Parametros activos | 2.5B por token |
| Longitud de contexto | Hasta 131.072 tokens (probado a 8K y 32K en esta cuantizacion) |
| Tipos de cuantizacion | IQ3_XS (5,86 GiB) y Q6_K (10,13 GiB) |
| Idiomas soportados | Ingles (`en`); los datos de calibracion incluyen prosa tecnica en chino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 12.149.923.072 parametros totales y 2.5B activos por token, lo que reduce el coste computacional por token frente a un modelo denso equivalente. JetBrains lo entreno mediante aprendizaje por refuerzo en repositorios reales, con recompensa basada en el exito de las pruebas, un enfoque orientado a mejorar el rendimiento en tareas de ingenieria de software mas alla de la generacion de codigo aislada. La variante Instruct responde de forma directa, sin preambulo de razonamiento, a diferencia de la variante Thinking del mismo autor.

La cuantizacion de Gaym utiliza tipos estandar de llama.cpp con el mismo diseno de tensores que los archivos de referencia, diferenciandose en los datos de calibracion: 876 ejemplos completos (unos 300.000 tokens) de codigo de la biblioteca estandar de Python, conversaciones de function calling, documentacion de Python y prosa tecnica en chino. Los ejemplos se introducen enteros para no truncar funciones ni intercambios de herramientas, y la capa de salida tambien se calibra, un paso que llama.cpp omite por defecto. La receta, el informe de calibracion y los registros de compilacion estan publicados en el repositorio para su reproduccion.

## Capacidades

- Generacion de texto y codigo en ingles, con respuestas directas sin preambulo de razonamiento.
- Preguntas y respuestas sobre codigo, correcciones pequenas y explicaciones tecnicas.
- Function calling y tool calling: ambos archivos superaron las 60 comprobaciones funcionales y completaron un tool call de dos turnos, igual que el modelo original; requiere `--jinja` para usar la plantilla de chat del modelo.
- Soporte de bucles de herramientas y subagentes, segun la model card del modelo base.
- Contexto largo de hasta 131.072 tokens para trabajar con repositorios o conversaciones extensas.
- Capacidades multilingues limitadas: el modelo declara solo ingles, aunque la calibracion incluye prosa tecnica en chino.
- No se mencionan capacidades de vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Asistente de codigo en el IDE: el modelo responde preguntas sobre fragmentos de codigo y propone correcciones pequenas con baja latencia, gracias a sus 2.5B parametros activos y a la ausencia de preambulo de razonamiento, lo que encaja en el flujo de edicion de JetBrains.
- Automatizacion de code review en CI/CD: con tool calling y contexto de hasta 131.072 tokens puede analizar diferencias de codigo y consultar herramientas externas (linters, ejecutores de pruebas) dentro de un pipeline automatizado.
- Agentes de reparacion de incidencias: su entrenamiento con refuerzo en repositorios reales y su resultado de 40,4% en SWE-bench Verified lo hacen util para tareas de resolucion de bugs acotadas, con verificacion mediante pruebas.
- Despliegue local en estaciones de trabajo: la variante IQ3_XS cabe en GPUs de 8 GB (6,35 GiB con contexto de 8K) y la Q6_K en GPUs de 16 GB o Macs (10,67 GiB con 8K), lo que permite inferencia privada sin conexion.
- Servidor OpenAI-compatible embebido: `llama-server` expone una API compatible con OpenAI en `http://localhost:8080`, util para prototipar aplicaciones que luego migraran a un endpoint compatible.
- Generacion de codigo en produccion con cuantizacion Q6_K: coincide con el siguiente token del modelo original el 97,8% de las veces en la muestra de codigo, por lo que es la opcion recomendada cuando hay memoria suficiente.
- Subagentes dentro de sistemas multiagente: la velocidad de generacion (212 tokens/s en IQ3_XS y 173 tokens/s en Q6_K sobre una NVIDIA A40) permite encadenar muchos turnos de herramienta sin cuellos de botella.

## Benchmarks y rendimiento

Datos reportados por JetBrains para el modelo de precision completa (segun la model card de la cuantizacion):

| Benchmark | Resultado |
|---|---|
| HumanEval+ | 89,1% |
| SWE-bench Verified | 40,4% |

Mediciones de la cuantizacion frente al modelo original (divergencia KL media, menor es mejor; muestra de 508 tokens de codigo y 508 de prosa):

| Cuantizacion | Comparada con | Muestra | Esta version | Otra GGUF | Diferencia |
|---|---|---|---|---|---|
| IQ3_XS | bartowski | Codigo | 0,0741 | 0,0830 | 10,7% mejor |
| IQ3_XS | bartowski | Prosa | 0,3051 | 0,3164 | 3,6% mejor |
| Q6_K | JetBrains | Codigo | 0,0093 | 0,0146 | 36,2% mejor |
| Q6_K | JetBrains | Prosa | 0,0634 | 0,0596 | 6,3% peor |

Coincidencia con el siguiente token del modelo original en la muestra de codigo: 97,8% para Q6_K (igual que el GGUF sin cuantizar) y 95,3% para IQ3_XS. El autor advierte que la muestra es pequena y que las diferencias deben leerse como una orientacion.

## Requisitos de hardware

- VRAM con contexto de 8K: 6,35 GiB (IQ3_XS) y 10,67 GiB (Q6_K).
- VRAM con contexto de 32K: 6,71 GiB (IQ3_XS) y 11,03 GiB (Q6_K).
- GPU recomendadas: NVIDIA A40 para servidor; GPUs de 8 GB para IQ3_XS; GPUs de 16 GB o Macs para Q6_K.
- Cabe en GPU de consumo: si, IQ3_XS en tarjetas de 8 GB y Q6_K en tarjetas de 16 GB. En un Mac de 8 GB, IQ3_XS usa 6,2 GiB con contexto de 8K sobre una M5 de 24 GB, dejando menos de 2 GiB para el sistema.
- Despliegue: llama.cpp (probado en el commit `1579b02`), con `llama-server` o `llama-cli`; Ollama y LM Studio deberian encontrar los archivos, pero solo se probo llama.cpp para esta version y ambos necesitan un motor que soporte la arquitectura `mellum`. vLLM y TGI no se mencionan en la informacion disponible.
- Rendimiento: 212 tokens/s (IQ3_XS) y 173 tokens/s (Q6_K) en una NVIDIA A40; 67 tokens/s (IQ3_XS) y 53 tokens/s (Q6_K) en un Apple M5, a contexto de 8K.
- Muestreo recomendado por JetBrains: `--temp 0.6 --top-p 0.95 --top-k 20`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Mellum2.1-12B-A2.5B-Instruct (esta cuantizacion) | 12,1B totales, 2,5B activos | 131.072 | Apache 2.0 | GGUF | Enfocado a codigo y tool calling, sin preambulo de razonamiento |
| Mellum2.1-12B-A2.5B-Thinking (JetBrains) | 12,1B totales, 2,5B activos | no disponible | no disponible | no disponible | Variante recomendada por JetBrains para tareas largas con razonamiento paso a paso |
| GGUF IQ3_XS de bartowski (mismo modelo base) | 12,1B totales, 2,5B activos | no disponible | Apache 2.0 | GGUF | Deriva en codigo un 10,7% mayor segun el autor de esta cuantizacion |
| GGUF Q6_K de JetBrains (mismo modelo base) | 12,1B totales, 2,5B activos | no disponible | Apache 2.0 | GGUF | Deriva en codigo un 36,2% mayor; ligeramente mejor en prosa |

No se dispone de datos de benchmarks de modelos de otros autores en la informacion proporcionada para una comparacion mas amplia.

## Limitaciones y advertencias

- El modelo declara soporte unicamente de ingles; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en explicaciones de codigo y APIs poco comunes; conviene verificar con pruebas.
- La evaluacion de la cuantizacion se basa en una muestra pequena (508 tokens de codigo y 508 de prosa), por lo que las diferencias deben interpretarse como orientativas.
- Q6_K es ligeramente peor que el GGUF de JetBrains en prosa (6,3% mas de deriva), aunque mejor en codigo.
- Requiere una compilacion de llama.cpp que reconozca la arquitectura `mellum`; versiones antiguas no cargaran los archivos.
- El tool calling depende de la plantilla de chat del modelo; sin `--jinja` no funciona correctamente.
- Con contexto de 131.072 tokens el consumo de memoria crece respecto a los valores medidos a 8K y 32K.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los terminos del modelo base de JetBrains.
- Para tareas largas y dificiles que requieran razonamiento paso a paso, JetBrains recomienda la variante Thinking en lugar de esta.
- No se dispone de informacion sobre sesgos especificos ni sobre evaluaciones de seguridad en la documentacion proporcionada.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/Gaym/Mellum2.1-12B-A2.5B-Instruct-Consumer-GGUF
- Modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Instruct
- Variante Thinking: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking
- Benchmarks completos de la cuantizacion: https://huggingface.co/Gaym/Mellum2.1-12B-A2.5B-Instruct-GGUF/blob/main/BENCHMARKS.md
- Resultados en bruto: https://huggingface.co/Gaym/Mellum2.1-12B-A2.5B-Instruct-GGUF/tree/main/evidence
- Commit de llama.cpp probado: https://github.com/ggml-org/llama.cpp/tree/1579b02545274244eb159d204218d8dfab37baf0
