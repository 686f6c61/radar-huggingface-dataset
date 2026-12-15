# flintglass/PrismPolars-4B-GGUF

## Resumen

PrismPolars-4B-GGUF es la distribucion en formato GGUF del modelo PrismPolars-4B, desarrollado por el usuario flintglass y orientado especificamente a tareas de ingenieria de datos con Polars y Python. El modelo base cuenta con 4.205.751.296 parametros (aproximadamente 4,2 mil millones) y esta publicado bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

La relevancia de este modelo radica en su especializacion: segun la model card, alcanza un 62,40 % de Both-DF Exec Pass@1 en el corpus PrismPolars-Hard-Corpus, lo que representa una mejora de 57,20 puntos respecto al modelo base, con un 89,80 % de codigo valido. Esta orientacion a la generacion de codigo Polars lo convierte en una opcion interesante para pipelines de procesamiento de datos en entornos donde se requiere ejecucion correcta de codigo, no solo sintaxis valida.

El repositorio GGUF incluye tres cuantizaciones (Q4_K_M, Q5_K_M y Q8_0) pensadas para despliegue con llama.cpp y Ollama, con tamanos que van de 2,55 GB a 4,17 GB. El modelo esta entrenado exclusivamente en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, no confirmado en la informacion) |
| Parametros totales | 4.205.751.296 (~4,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (2,55 GB), Q5_K_M (2,88 GB), Q8_0 (4,17 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con soporte para Ollama |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base PrismPolars-4B mas alla de su naturaleza de modelo de generacion de texto con 4,2 mil millones de parametros. No se especifica si emplea atencion estandar, atencion lineal u otra variante, ni se indican detalles sobre la composicion del dataset de entrenamiento salvo la referencia al corpus flintglass/PrismPolars-Hard-Corpus.

El modelo ha sido ajustado especificamente para tareas de generacion de codigo Polars y Python en el ambito de la ingenieria de datos, segun se desprende de los tags y de los resultados reportados en la model card. No se documenta el uso de tecnicas como RLHF, DPO o decodificacion especulativa. La distribucion GGUF es una conversion del modelo base flintglass/PrismPolars-4B realizada por el mismo autor.

## Capacidades

- Generacion de texto y codigo especializado en Polars y Python para ingenieria de datos.
- Generacion de codigo ejecutable: la model card reporta un 89,80 % de codigo valido y un 62,40 % de Both-DF Exec Pass@1 en el corpus de evaluacion.
- Conversacion multi-turno (tag "conversational").
- Compatibilidad con endpoints (tag "endpoints_compatible").
- No se indica soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Generacion de pipelines de Polars: el modelo puede producir codigo Python con expresiones de Polars para transformaciones de DataFrames, aprovechando su especializacion y el alto porcentaje de codigo valido reportado.
- Asistencia en tareas de ingenieria de datos: generacion de scripts de limpieza, agregacion y union de datos en entornos de desarrollo, con la ventaja de estar ajustado al dominio.
- Integracion en herramientas de autocompletado de codigo: al estar disponible en GGUF, puede desplegarse localmente con llama.cpp u Ollama para asistir en editores sin depender de la nube.
- Prototipado rapido en notebooks: el modelo puede generar fragmentos de codigo Polars para exploracion de datos, reduciendo el tiempo de escritura manual.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecucion en GPU de consumo o incluso CPU, adecuado para estaciones de trabajo de desarrollo.
- Evaluacion y formacion: al estar bajo Apache-2.0 y ser un modelo pequeno, puede usarse como base para experimentos de ajuste fino en tareas de datos sin restricciones de licencia comercial.
- Generacion de codigo en pipelines de CI/CD: puede integrarse en flujos automatizados para generar o validar codigo Polars en pruebas, aunque no se documenta soporte de tool calling.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Both-DF Exec Pass@1 | 62,40 % | En flintglass/PrismPolars-Hard-Corpus |
| Mejora vs base | +57,20 puntos | Respecto al modelo base |
| Codigo valido | 89,80 % | En el mismo corpus |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,55 GB para Q4_K_M, 2,88 GB para Q5_K_M y 4,17 GB para Q8_0, mas el overhead de contexto y runtime.
- GPU recomendadas: no se especifican; por el tamano, cabe en GPU de consumo como RTX 3060 (12 GB), RTX 4070, RTX 4090, y en GPUs de datacenter como A100 o H100 sin problemas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 6 GB o mas de VRAM para Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama (comando `ollama run hf.co/flintglass/PrismPolars-4B-GGUF:Q4_K_M`), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo esta especializado en Polars y Python, y no se han encontrado alternativas equivalentes documentadas en la busqueda. No disponible.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Especializacion muy concreta en Polars y Python: fuera de ese dominio, el rendimiento puede degradarse respecto a modelos generalistas.
- No se documenta longitud de contexto, lo que impide evaluar su idoneidad para tareas con ventanas largas.
- No se indica soporte de tool calling ni de agentes, lo que limita su uso en flujos automatizados complejos.
- Riesgo de alucinacion en la generacion de codigo: aunque el 89,80 % de codigo valido es alto, un 10,2 % de codigo invalido requiere validacion en produccion.
- La licencia Apache-2.0 permite uso comercial sin restricciones, pero el modelo base y el corpus de entrenamiento deben verificarse por separado si se redistribuye.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un modelo reciente y sin validacion comunitaria amplia.
- No se han publicado benchmarks independientes fuera del corpus del propio autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/flintglass/PrismPolars-4B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismPolars-4B
- Dataset de evaluacion: https://huggingface.co/datasets/flintglass/PrismPolars-Hard-Corpus
