# DENLIAI/Vex-Xargon-1.7B

## Resumen

Vex-Xargon-1.7B es un modelo de lenguaje de 1.720.574.976 parametros derivado de Qwen/Qwen3-1.7B mediante ajuste supervisado (SFT) y distribuido en formato GGUF cuantizado en Q4_K_M. Lo publica el usuario DENLIAI en Hugging Face y esta orientado a generacion de texto conversacional en persian (farsi) e ingles, con enfasis en ejecucion local rapida y bajo consumo de memoria.

El modelo se apoya en la arquitectura Qwen3 de 1.7B, un transformer denso con soporte de razonamiento y modo conversacional, y se ofrece exclusivamente como archivo GGUF de aproximadamente 1,03 GB, pensado para `llama.cpp` y `llama-cpp-python`. Su relevancia practica radica en que permite desplegar un asistente en persian sobre CPU o GPU de gama baja sin salir del entorno local, con licencia MIT y plantilla de chat ChatML.

La informacion publicada por el autor es escasa: no detalla el conjunto de datos de SFT, el numero de tokens de entrenamiento ni resultados de benchmarks. La ficha refleja unicamente los datos disponibles en la model card y en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens en el ejemplo de uso de la model card; no se especifica el maximo nativo |
| Tipos de cuantizacion | Q4_K_M (unica publicada) |
| Idiomas soportados | persian (fa), ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3-1.7B, un transformer denso de 1.720.574.976 parametros. Sobre esa base, el autor ha aplicado un ajuste supervisado (SFT) segun la etiqueta `sft` del repositorio, orientado a mejorar la calidad de las respuestas en persian. No se documenta el volumen de datos de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO.

La unica innovacion destacable en la distribucion es la cuantizacion Q4_K_M en GGUF, que reduce el peso a aproximadamente 1,03 GB y habilita inferencia en CPU y GPU economicas mediante `llama.cpp`. La model card recomienda usar la plantilla ChatML (`<|im_start|>` / `<|im_end|>`) para obtener los mejores resultados en modo conversacional. No se mencionan tecnicas como decodificacion especulativa, atencion lineal ni modos de razonamiento explicitos.

## Capacidades

- Generacion de texto conversacional en persian e ingles.
- Soporte de formato Markdown: la model card indica buen desempeno en generacion de tablas, listas y bloques de codigo.
- Ejecucion completamente offline en equipos personales mediante `llama.cpp` / `llama-cpp-python`.
- Inferencia en CPU y GPU de gama baja gracias a la cuantizacion Q4_K_M.
- Compatibilidad con la plantilla de chat ChatML.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- No se documenta el maximo de contexto nativo; el ejemplo de la model card emplea `n_ctx=4096`.

## Casos de uso

- Asistente conversacional en persian para uso personal o interno: el modelo responde en farsi con la plantilla ChatML y puede ejecutarse en un portatil sin conexion a internet, gracias a su tamano de 1,03 GB en Q4_K_M.
- Generacion de documentacion tecnica en Markdown: la model card destaca la produccion de tablas, listas y bloques de codigo, lo que lo hace util para redactar README, notas de API o guias en persian e ingles.
- Prototipado de chatbots de bajo coste: al caber en CPU y GPU economicas, sirve para validar flujos conversacionales antes de migrar a un modelo mayor.
- Traduccion y asistencia bilingue persian-ingles en entornos sin conectividad: el modelo cubre ambos idiomas y puede desplegarse en equipos aislados.
- Educacion y tutoria en persian: generacion de explicaciones, resumenes y ejercicios en farsi con inferencia local, sin coste de API.
- Integracion en aplicaciones de escritorio o embebidas mediante `llama-cpp-python`: la libreria permite cargar el GGUF directamente y exponer una funcion de generacion dentro de una aplicacion Python.
- Generacion de contenido en Markdown para wikis internas: el soporte de tablas y listas reduce el postprocesado necesario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye como tarea pendiente explicitamente "anadir mas benchmarks en persian" y no reporta metricas de MMLU, HumanEval, GSM8K ni evaluaciones en farsi.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,03 GB para los pesos en Q4_K_M, mas la memoria de la ventana de contexto (del orden de cientos de MB adicionales para 4096 tokens).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo cabe en RTX 3050, RTX 3060, RTX 4060 y superiores. Tambien es viable en A100/H100 aunque desaprovecha su capacidad.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 2 GB o mas de VRAM.
- Opciones de despliegue: `llama.cpp`, `llama-cpp-python`, y cualquier runtime compatible con GGUF (por ejemplo Ollama o servidores basados en llama.cpp). No se menciona soporte de vLLM ni TGI.
- Latencia y throughput estimados: no disponibles; el autor solo afirma ejecucion "rapida" en CPU/GPU sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Vex-Xargon-1.7B | 1.720.574.976 | 4096 en ejemplo (maximo no disponible) | fa, en | MIT | GGUF (Q4_K_M) | SFT sobre Qwen3-1.7B, enfocado a persian |
| Qwen/Qwen3-1.7B | ~1.7B | no disponible en esta ficha | multilingue (segun Qwen) | no disponible en esta ficha | safetensors | Modelo base sin el ajuste SFT en persian |
| Otros modelos persian de ~1-2B | no disponible | no disponible | fa, en | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

La comparativa se limita al modelo base Qwen/Qwen3-1.7B, del que Vex-Xargon-1.7B es una derivacion directa; no se dispone de datos verificados de otros modelos persian comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al derivar de Qwen3-1.7B hereda los sesgos del modelo base y de los datos de SFT no publicados.
- Riesgo de alucinacion: presente como en cualquier modelo de 1.7B; no hay evaluaciones publicadas que lo cuantifiquen.
- Limitaciones de contexto e idioma: el contexto documentado en el ejemplo es de 4096 tokens; no se especifica el maximo nativo. El soporte se declara solo para persian e ingles.
- Restricciones de licencia: MIT, permite uso comercial y modificacion con atribucion; no obstante, conviene revisar la licencia del modelo base Qwen3-1.7B, no incluida en esta ficha.
- Caveats para produccion: no hay benchmarks publicados, el repositorio tiene 204 descargas y 0 likes, y la model card no documenta el dataset de SFT ni el proceso de entrenamiento. La cuantizacion Q4_K_M introduce perdida de precision frente al modelo en punto flotante.
- El autor marca como tarea pendiente la publicacion de benchmarks en persian, lo que indica que la evaluacion en el idioma objetivo es incompleta.

## Enlaces

- Hugging Face: https://huggingface.co/DENLIAI/Vex-Xargon-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
