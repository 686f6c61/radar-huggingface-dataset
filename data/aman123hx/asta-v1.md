# Aman123hx/asta-v1

## Resumen

Asta es una familia de modelos de lenguaje decoder-only de muy pequeño tamaño (12,3 millones de parámetros) entrenados desde cero por el autor independiente Aman123hx: tokenizador, arquitectura, preentrenamiento y ajuste fino conversacional, sin partir de pesos preentrenados ni de librerías de modelos. El proyecto se entrenó íntegramente en una única NVIDIA T4 de Google Colab, con unas 40 minutos de tiempo total de GPU para las seis versiones entrenadas; una séptima versión (`blend-v1`) es una media de pesos y no requirió entrenamiento.

El modelo está pensado como referencia reproducible de cómo se construye, evalúa y versiona un pequeño modelo de chat. Genera respuestas conversacionales breves y cotidianas, pero a 12M de parámetros no tiene conocimiento factual y pierde el hilo de la conversación tras unos pocos turnos. Su relevancia es educativa y de ingeniería: demuestra un pipeline completo (tokenizador BPE byte-level de 4.096 tokens, preentrenamiento en TinyStories, ajuste fino en DailyDialog y SODA, exportación a safetensors y ONNX int8, evaluación con perplejidad y demo en el navegador) ejecutable en CPU.

La ventana de contexto es de solo 256 tokens, lo que limita drásticamente cualquier uso que requiera memoria conversacional o documentos largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, 6 capas, 6 cabezas, anchura 384 |
| Parametros totales | 12.318.720 (embeddings de entrada y salida compartidos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | fp32 (safetensors) y ONNX int8 |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (49 MB por version), ONNX int8 (14 MB por version) |
| Tokenizador | BPE byte-level, 4.096 tokens, entrenado sobre TinyStories |
| Preentrenamiento | 131M tokens de 200k historias de TinyStories (2,9 epocas) |
| Ajuste fino conversacional | DailyDialog y despues SODA; perdida calculada solo en los turnos del bot |
| Inferencia | CPU suficiente, sin GPU |

## Arquitectura y entrenamiento

Asta es un transformer decoder-only convencional de 6 capas, 6 cabezas de atencion y anchura 384, con embeddings de entrada y salida atados (*tied*), lo que reduce el recuento total a 12.318.720 parametros. El tokenizador es un BPE byte-level de 4.096 tokens entrenado especificamente sobre TinyStories, no sobre un corpus general.

El entrenamiento se divide en dos fases. La preetapa usa 131 millones de tokens procedentes de 200.000 historias del dataset `roneneldan/TinyStories`, equivalentes a unas 2,9 epocas. Despues se aplica ajuste fino conversacional primero sobre `frankdarkluo/DailyDialog` y luego sobre `allenai/soda`, calculando la perdida unicamente sobre los turnos del asistente. No se menciona RLHF ni DPO en la informacion disponible. El proyecto incluye seis versiones entrenadas (`dailydialog-single`, `dailydialog-multi`, `soda-v1`, `soda-v2`, `soda-v3` y `base-tinystories`) mas la mencionada `blend-v1`, que es una media de pesos de tres versiones. No consta ninguna innovacion tecnica como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto breve en ingles, orientada a continuacion de historias (version `base-tinystories`) y a conversacion cotidiana (versiones `soda-*` y `dailydialog-*`).
- Respuestas conversacionales cortas de estilo cotidiano, con perdida calculada solo en turnos del asistente.
- Continuacion de historias infantiles sencillas a partir de un prompt tipo "Once upon a time".
- Soporte de cuantizacion int8 mediante exportaciones ONNX, ejecutables en el navegador con onnxruntime-web.
- API de chat con historial (`ChatSession`) y selector de versiones en la libreria del proyecto.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue no disponible: solo ingles segun la model card.
- Conocimiento factual nulo a 12M de parametros, segun el propio autor.

## Casos de uso

- Docencia y formacion en construccion de LLM: el repositorio incluye tokenizador, arquitectura, scripts de entrenamiento, evaluacion y versionado, por lo que sirve como referencia completa y reproducible para explicar el ciclo de vida de un modelo de lenguaje pequeno.
- Demos interactivas en navegador sin instalacion: las exportaciones ONNX int8 (14 MB por version) se ejecutan con onnxruntime-web en el Space `Aman123hx/asta-chat`, lo que permite mostrar un chat funcional en cualquier equipo sin GPU.
- Pruebas de infraestructura de despliegue: al caber en CPU y pesar 49 MB en fp32, es util para validar pipelines de inferencia (scripts propios, Gradio, ONNX Runtime) antes de pasar a modelos mayores.
- Generacion de microcuentos y continuacion creativa: la version `base-tinystories` alcanza perplejidad 4,23 en TinyStories y puede producir continuaciones de historias infantiles sencillas a partir de un prompt.
- Investigacion sobre ajuste fino conversacional a escala minima: permite estudiar el efecto de entrenar primero en DailyDialog y luego en SODA, con perdida restringida a turnos del bot, y comparar versiones con perplejidades publicadas.
- Experimentos de mezcla de pesos (*model merging*): `blend-v1` es una media de pesos de tres versiones sin entrenamiento adicional, util como caso practico de evaluacion de merges en modelos pequenos.
- Evaluacion comparativa de cuantizacion: la disponibilidad simultanea de fp32 en safetensors y ONNX int8 permite medir el impacto de la cuantizacion en perplejidad y latencia en CPU.
- Prototipado de chatbots de juguete: para dialogos de dos o tres turnos sobre temas cotidianos, la version `soda-v3` (perplejidad 6,11 en SODA) genera respuestas naturales dentro de su ventana de 256 tokens.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son perplejidades de test (menor es mejor):

| Version | SODA | DailyDialog | TinyStories |
|---|---|---|---|
| `soda-v3` (por defecto) | 6,11 | no disponible | no disponible |
| `blend-v1` | 8,95 | 20,58 | 11,50 |
| `base-tinystories` | no disponible | no disponible | 4,23 |

La model card indica ademas que `soda-v3` tiene una perdida de validacion de 1,841 y perplejidad 6,3 en el bloque automatico de version por defecto, y que se continuo entrenando sobre conversaciones de SODA de 400k a 800k tokens no vistas por versiones anteriores. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: practicamente nula; el autor indica que la CPU es suficiente y no se requiere GPU. El peso fp32 ocupa 49 MB por version y la exportacion ONNX int8, 14 MB.
- GPU recomendadas: no aplica para inferencia; el entrenamiento se realizo en una unica NVIDIA T4 de Google Colab.
- Cabe en cualquier GPU consumer y tambien en CPU; no hay requisitos minimos relevantes.
- Opciones de despliegue: scripts propios del repositorio (`chat.py`, `app.py` con Gradio), ONNX Runtime y onnxruntime-web para navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia de categoria, los modelos de chat habituales con los que se podria contrastar (por ejemplo, familias de 0,5B a 1B parametros) son entre uno y dos ordenes de magnitud mayores, pero no hay datos de rendimiento de Asta frente a ellos en la informacion proporcionada, por lo que no se ofrece tabla comparativa.

## Limitaciones y advertencias

- Conocimiento factual nulo: a 12M de parametros el modelo no almacena hechos y no debe usarse para preguntas informativas.
- Perdida de contexto conversacional: pierde el hilo tras unos pocos turnos, segun el propio autor; la ventana es de solo 256 tokens.
- Solo ingles: la model card declara `language: en`; no hay soporte multilingue.
- Riesgo de alucinacion alto en cualquier pregunta factual, derivado de la ausencia de conocimiento y del entrenamiento en dialogos cotidianos y cuentos.
- Sesgos: no se documentan sesgos especificos, pero los datasets de origen (TinyStories, DailyDialog, SODA) condicionan el estilo y los temas; no disponible informacion adicional.
- Licencia Apache 2.0: permite uso comercial, pero las licencias de los datasets de entrenamiento deben revisarse por separado; la model card incluye una seccion de licencias de datos.
- Caveat de produccion: el proyecto se presenta como referencia reproducible y educativa, no como modelo listo para produccion; las respuestas son breves y a menudo incoherentes fuera de su dominio.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que refleja su caracter experimental y su escasa validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Aman123hx/asta-v1
- Demo en el navegador (Space): https://huggingface.co/spaces/Aman123hx/asta-chat
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset SODA: https://huggingface.co/datasets/allenai/soda
- Dataset DailyDialog: https://huggingface.co/datasets/frankdarkluo/DailyDialog
