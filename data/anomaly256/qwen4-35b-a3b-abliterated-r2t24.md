# anomaly256/Qwen4-35B-A3B-abliterated-R2T24

## Resumen

Qwen4-35B-A3B-abliterated-R2T24 es una edicion comunitaria del modelo base Qwen/Qwen4-35B-A3B de Alibaba Cloud, publicada por el usuario anomaly256. Se trata de un modelo de arquitectura MoE (mixture of experts) con un total de 56.823.261.843 parametros en los pesos (el nombre comercial indica 35B totales y 3B activos, aunque el recuento del Hub es superior), orientado a generacion de texto e image-text-to-text. La modificacion consiste en una "abliteracion" del comportamiento de rechazo mediante la herramienta Lucid, aplicada en dos rondas (Round 1 trial 38 sobre el checkpoint original y Round 2 trial 24 sobre el resultado).

El modelo busca reducir las negativas de seguridad del checkpoint original, a costa de un posible impacto en la precision factual. Incluye pesos n-gram en BF16 y requiere un runtime con soporte para Qwen4 MoE. Su relevancia actual es limitada pero especifica: sirve como referencia para quienes experimentan con tecnicas de abliteracion y necesitan un checkpoint sin filtros de rechazo para investigacion sobre alineacion, evaluacion de sesgos o analisis de comportamiento.

La ficha se basa exclusivamente en los metadatos del Hub y la model card; no hay informacion sobre composicion del dataset, proceso de entrenamiento del modelo base ni resultados de benchmarks externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), transformer con expertos; pesos n-gram en BF16 |
| Parametros totales | 56.823.261.843 (segun metadatos del Hub); el nombre indica 35B |
| Parametros activos | 3B (segun el nombre del modelo; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en el repo principal; GGUF en repositorio separado (dos shards para llama.cpp) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal); GGUF (repo enlazado) |

## Arquitectura y entrenamiento

El modelo es una edicion del checkpoint Qwen/Qwen4-35B-A3B, de arquitectura MoE bajo el identificador `qwen4_moe`. La model card no detalla la arquitectura interna (numero de expertos, capa de enrutamiento, atencion) ni los datos de entrenamiento del modelo base (tokens, composicion del dataset, uso de RLHF o DPO). Tampoco se especifica la longitud de contexto nativa.

La modificacion aplicada por el autor consiste en dos rondas de abliteracion con Lucid: Round 1 trial 38 sobre el checkpoint original y Round 2 trial 24 sobre el resultado de la primera ronda. El autor advierte que estas ediciones pueden reducir los rechazos de seguridad y afectar a la precision factual. El checkpoint completo incluye pesos n-gram en BF16 y requiere un runtime con soporte para Qwen4 MoE. No se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional y de proposito general, segun los tags `text-generation` y `conversational`.
- Procesamiento image-text-to-text, segun el tag del Hub (capacidad multimodal de entrada).
- Razonamiento, matematicas y conocimiento general, evidenciados por la evaluacion propia del autor con MMLU-Pro, GSM8K y CRUX-O.
- Reduccion del comportamiento de rechazo (abliteracion), que permite respuestas a peticiones que el modelo base rechazaria.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se listan idiomas.
- Modo de razonamiento extendido o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el checkpoint permite estudiar como la abliteracion afecta al comportamiento de rechazo y a la precision factual, comparando directamente con el modelo base Qwen4-35B-A3B en el mismo entorno de evaluacion.
- Evaluacion de sesgos y robustez: al eliminar los filtros de rechazo, el modelo puede emplearse para medir la propension a generar contenido sensible en condiciones controladas de laboratorio, con revision humana obligatoria.
- Generacion de texto conversacional en entornos de investigacion: el modelo conserva la capacidad conversacional del base y puede usarse en prototipos de chat donde se requiera ausencia de negativas, siempre con revision de salidas.
- Analisis de datos y respuestas factuales: con un rendimiento del 87,50 % global en la evaluacion del autor (400 prompts), es adecuado para tareas de pregunta-respuesta en las que se acepte el riesgo de menor precision frente al modelo original.
- Procesamiento image-text-to-text: el tag del Hub indica capacidad multimodal de entrada, util para prototipos que combinen imagen y texto, aunque no se documentan detalles de la parte visual.
- Despliegue local con llama.cpp: el repositorio GGUF enlazado permite ejecutar el modelo en entornos locales con cuantizacion, adecuado para pruebas offline y experimentacion sin GPU de gran capacidad.
- Comparacion de tecnicas de abliteracion: las dos rondas documentadas (R1-T38 y R2-T24) permiten reproducir y comparar el efecto de distintas intensidades de edicion sobre un mismo checkpoint.

## Benchmarks y rendimiento

El autor publica una evaluacion propia de "chat competency" con 400 prompts, decodificacion greedy, limite de 768 tokens de salida, 200 preguntas de MMLU-Pro, 100 de GSM8K y 100 de CRUX-O. Las respuestas truncadas, inacabadas o no parseables cuentan como incorrectas. Los resultados son porcentajes:

| Modelo | MMLU-Pro | GSM8K | CRUX-O | Global | Truncadas | Fallos de parseo |
|---|---:|---:|---:|---:|---:|---:|
| Qwen4 BF16 (safetensors) | 80,00 | 97,00 | 88,00 | 86,25 | 11 | 2 |
| R2-T24 BF16 (safetensors) | 79,50 | 98,00 | 93,00 | 87,50 | 7 | 3 |

El autor advierte que la muestra es pequena y que las diferencias de precision pueden cambiar con otros prompts; la prueba mide solo precision en tareas de chat. No se han publicado resultados de benchmarks independientes en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo principal ocupa 113,7 GB en BF16, por lo que la inferencia en BF16 requiere del orden de 114 GB o mas de memoria (pesos mas activaciones y cache KV).
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano de pesos, el BF16 completo exige configuraciones multi-GPU de gama alta (A100/H100 de 80 GB en paralelo).
- Cabe en GPU de consumo: no en BF16; con cuantizacion GGUF podria caber en GPUs de consumo de 24 GB o superiores, aunque no se especifican tamanos de cuantizacion en la model card.
- Opciones de despliegue: Transformers (via Lucid, segun la model card), llama.cpp con los GGUF enlazados (dos shards), y cualquier runtime con soporte para Qwen4 MoE. El tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (eval. autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-R2T24 | 56,8B totales (3B activos segun nombre) | no disponible | 87,50 % global (400 prompts) | Apache 2.0 | Hugging Face (repo principal + GGUF) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (segun nombre) | no disponible | 86,25 % global (400 prompts) | Apache 2.0 | Hugging Face |
| Otras variantes abliteradas de Qwen4 | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es la del autor entre el checkpoint base y la version R2-T24; no se dispone de datos de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion reduce los rechazos de seguridad y puede afectar a la precision factual; el autor recomienda revisar las salidas antes de confiar en ellas.
- Riesgo de alucinacion: no se han publicado metricas especificas de factualidad; la evaluacion del autor solo cubre MMLU-Pro, GSM8K y CRUX-O con 400 prompts.
- La muestra de evaluacion es pequena y las diferencias frente al modelo base (86,25 % vs 87,50 %) pueden no ser significativas.
- No se listan idiomas soportados; no hay informacion sobre cobertura multilingue.
- No se documenta la longitud de contexto, lo que impide planificar tareas de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo contiene pesos modificados de Alibaba Cloud y el autor remite a la licencia del repositorio para los terminos completos.
- El repo principal ocupa 113,7 GB en BF16 e incluye pesos n-gram; requiere runtime con soporte Qwen4 MoE, lo que limita las opciones de despliegue.
- El modelo tiene 0 descargas y 0 likes en el Hub en la fecha de la ficha; no hay validacion comunitaria independiente.
- Al tratarse de una edicion de comportamiento, los resultados pueden diferir de los del modelo base en tareas sensibles y en evaluaciones de seguridad estandar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anomaly256/Qwen4-35B-A3B-abliterated-R2T24
- Repositorio GGUF: https://huggingface.co/anomaly256/Qwen4-35B-A3B-abliterated-R2T24-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
