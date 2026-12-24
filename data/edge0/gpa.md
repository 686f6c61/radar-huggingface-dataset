# Edge0/GPA

## Resumen

GPA (General Purpose Audio) es un modelo unificado de audio desarrollado por Edge0 que integra en un unico transformer autorregresivo tres tareas de voz: sintesis de voz (TTS), reconocimiento automatico del habla (ASR) y conversion de voz (VC). El modelo comparte un backbone de tipo LLM (etiquetado como Qwen3 en los metadatos del repositorio) junto con modulos semanticos y acusticos que procesan combinaciones distintas de audio fuente, texto objetivo y audio de referencia segun la tarea solicitada.

La version publicada en este repositorio tiene 0.3B parametros, lo que la situa en el rango de despliegue en dispositivos de borde. El proyecto incluye codigo de entrenamiento, ajuste fino y despliegue eficiente, y el autor publica ademas GPA-TTS, un runtime derivado y destilado con cuantizacion INT8/INT4, decodificador seleccionable en tiempo de ejecucion (INT8/FP16/FP32) y clonacion de voz zero-shot. La relevancia actual reside en que, segun el autor, es uno de los pocos sistemas abiertos con soporte nativo de inferencia concurrente y en streaming.

Los idiomas soportados son ingles y chino. La licencia es Apache 2.0 y los pesos se publican en safetensors y ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo con backbone LLM compartido (etiqueta qwen3) y modulos semanticos y acusticos |
| Parametros totales | 0.3B (segun model card); el recuento de parametros del repositorio no esta verificado |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 e INT4 en el runtime derivado GPA-TTS; FP16 y FP32 en el decodificador |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

GPA utiliza un backbone compartido de tipo LLM sobre el que se montan modulos semanticos y acusticos. Segun la descripcion del autor, cada tarea emplea una combinacion distinta de entradas: Understanding (ASR) recibe audio fuente y devuelve texto; Generation (TTS) recibe texto objetivo y produce audio; Editing (Voice Conversion) toma audio fuente y audio de referencia para re-sintetizarlo con la identidad vocal de referencia. Los requisitos de etiquetas de tipo function calling en los metadatos ("custom_code", "text-generation-inference", "endpoints_compatible") indican que el modelo se sirve a traves de infraestructura TGI compatible con endpoints de generacion de texto.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre el uso de RLHF o DPO en la informacion proporcionada. El modelo card menciona que el repositorio incluye pipelines de entrenamiento y ajuste fino, y que la variante GPA-TTS es un runtime destilado del modelo principal orientado a despliegue en el borde con cuantizacion INT8/INT4 y clonacion de voz zero-shot a partir de una referencia corta.

## Capacidades

- Sintesis de voz (TTS) a partir de texto, con soporte de streaming (TTFC medido).
- Reconocimiento automatico del habla (ASR) con streaming y salida de texto.
- Conversion de voz (VC / voice conversion) mediante audio de referencia.
- Clonacion de voz zero-shot en GPA-TTS a partir de una referencia corta.
- Inferencia concurrente, con benchmark publicado hasta 160 peticiones concurrentes.
- Despliegue local sin dependencia de un LLM externo en GPA-TTS.
- API REST lista para produccion con gestion de voces en GPA-TTS.
- Idiomas: ingles y chino.
- Decodificador seleccionable en tiempo de ejecucion en GPA-TTS (INT8, FP16, FP32) para equilibrar calidad y eficiencia.

## Casos de uso

- Asistente de voz en tiempo real: el soporte de streaming con TTFC medio de 258.8 ms a concurrencia 1 permite construir agentes conversacionales de baja latencia con reconocimiento y sintesis en un mismo modelo.
- Call centers y atencion al cliente: la capacidad de concurrencia (benchmarks hasta 160 peticiones, con RTF medio de 1.718 en ese punto) permite servir multiples conversaciones simultaneas en una sola instancia.
- Clonacion de voz personalizada: mediante GPA-TTS, se puede generar voz sintetica a partir de una muestra corta de audio de referencia, util para locuciones personalizadas o accesibilidad.
- Transcripcion de audio en tiempo real: el modo ASR streaming con TTFT medio de 157.5 ms a concurrencia 1 sirve para subtitulado en vivo o dictado.
- Conversion de voz para doblaje o anonimizacion: el modo VC permite re-sintetizar audio fuente manteniendo prosodia y cambiando la identidad vocal, aplicable a produccion audiovisual o privacidad.
- Despliegue en dispositivos de borde: con 0.3B parametros y cuantizacion INT8/INT4 en GPA-TTS, el modelo puede ejecutarse en entornos con recursos limitados sin acceso a red.
- Integracion en pipelines CI/CD de audio: la API REST y los formatos ONNX/safetensors facilitan la validacion automatizada de calidad de sintesis y transcripcion en procesos de integracion.

## Benchmarks y rendimiento

El autor publica mediciones de servicio end-to-end obtenidas con los scripts oficiales de despliegue, no de inferencia offline.

### TTS en streaming (latencia y throughput)

| Concurrencia | TTFC medio (ms) | TTFC P50 (ms) | TTFC P99 (ms) | RTF medio | RTF P50 | RTF P99 | Duracion audio (s) |
|---|---|---|---|---|---|---|---|
| 1 | 258.8 | 258.8 | 258.8 | 0.197 | 0.197 | 0.197 | 6.44 |
| 5 | 385.0 | 394.7 | 396.2 | 0.218 | 0.217 | 0.248 | 6.76 |
| 10 | 544.6 | 564.2 | 566.7 | 0.282 | 0.301 | 0.313 | 6.49 |
| 20 | 977.8 | 977.9 | 982.9 | 0.470 | 0.490 | 0.538 | 7.19 |
| 40 | 1797.0 | 1736.4 | 2564.5 | 0.421 | 0.400 | 0.587 | 6.33 |
| 80 | 3786.4 | 4054.4 | 5415.8 | 0.763 | 0.763 | 1.096 | 6.32 |
| 160 | 9847.9 | 10239.9 | 14350.3 | 1.718 | 1.740 | 2.577 | 6.44 |

### ASR en streaming (latencia frente a concurrencia)

| Concurrencia | TTFT medio (ms) | TTFT P50 (ms) | TTFT P99 (ms) | Total medio (ms) |
|---|---|---|---|---|
| 1 | 157.5 | 157.5 | 157.5 | 190.9 |
| 5 | 394.1 | 393.7 | 395.9 | 400.0 |
| 10 | 589.6 | 721.3 | 723.3 | 598.1 |
| 20 | 1316.3 | 1495.6 | 1500.4 | 1317.8 |
| 40 | 2690.9 | 2678.3 | 2861.4 | 2693.7 |
| 80 | 3833.4 | 3961.3 | 4027.0 | 3845.1 |
| 160 | 5037.0 | 5689.3 | 6676.0 | 5044.0 |

La informacion proporcionada incluye el encabezado de una tabla de evaluacion de TTS con la columna "test-zh CER (%)" (error de caracteres en chino), pero el contenido de la fila no aparece en el extracto disponible. Por tanto, los valores de CER no estan disponibles. Tampoco hay resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 0.3B parametros, los pesos en FP16 ocupan aproximadamente 0.6 GB, y en INT8/INT4 previsiblemente menos; estos valores son estimaciones orientativas basadas en el tamano, no datos publicados. El repositorio pesa 5.0 GB, lo que incluye pesos en safetensors y ONNX de toda la tarea (TTS, ASR y VC).
- GPU recomendadas: el modelo esta disenado para dispositivos de borde. No se han publicado requisitos especificos de GPU (A100, H100, RTX 4090, etc.) en la informacion disponible.
- Cabe en GPU de consumo: previsiblemente si, por su tamano de 0.3B parametros, aunque no se confirma en la model card.
- Opciones de despliegue: Transformers (`library_name: transformers`), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`), ONNX Runtime para los pesos ONNX, y la API REST de GPA-TTS. No se mencionan llama.cpp, Ollama ni TGI en detalle mas alla de las etiquetas.
- Latencia y throughput estimados: ver tablas de benchmarks (TTFC medio de 258.8 ms a concurrencia 1 en TTS; TTFT medio de 157.5 ms a concurrencia 1 en ASR).
- Nota: el recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.

## Comparativa con modelos similares

En la informacion proporcionada no se incluyen modelos comparables con especificaciones detalladas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPA (Edge0) | 0.3B | no disponible | Tablas de streaming publicadas (TTS/ASR) | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas: solo ingles y chino. No hay soporte declarado de castellano ni de otros idiomas.
- Riesgo de alucinacion en ASR: como ocurre con modelos generativos de voz a texto, no se han publicado tasas de error especificas para el idioma chino en la informacion disponible (la tabla CER esta truncada).
- Licencia Apache 2.0: permite uso comercial con atribucion; no se identifican restricciones adicionales en los metadatos.
- Tamano reducido (0.3B): la calidad de sintesis y de transcripcion puede ser inferior a la de modelos de mayor escala; no se proporcionan metricas de calidad objetivas (MOS, WER) en el extracto disponible.
- Concurrencia alta: en TTS, con 160 peticiones concurrentes el TTFC medio asciende a 9847.9 ms y el RTF medio a 1.718, lo que implica sintesis mas lenta que en tiempo real; por tanto, el dimensionamiento del servicio debe ajustarse a la concurrencia prevista.
- Dependencia de codigo personalizado: la etiqueta `custom_code` indica que requiere cargar codigo propio del repositorio, lo que puede complicar la portabilidad entre frameworks.
- No se han publicado resultados de benchmarks de razonamiento o conocimiento general (MMLU, HumanEval, GSM8K); el modelo esta orientado exclusivamente a tareas de audio.
- El recuento de parametros aparece marcado como no verificado en los metadatos, por lo que las estimaciones de VRAM deben tratarse con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/Edge0/GPA
- Pagina del proyecto: https://autoark.github.io/GPA/
- Repositorio GitHub: https://github.com/AutoArk/GPA
- Subproyecto GPA-TTS en GitHub: https://github.com/AutoArk/GPA/tree/main/GPA_TTS
- Web de Edge0: https://edge0.ai/
- Paper (arXiv, etiqueta referenciada): arxiv:2601.10770
