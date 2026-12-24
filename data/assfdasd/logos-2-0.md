# assFDASD/logos-2.0

## Resumen

Logos 2.0 es un modelo de lenguaje de 4.022 millones de parametros (aproximadamente 4B) desarrollado por el usuario assFDASD y publicado en Hugging Face bajo el identificador `assFDASD/logos-2.0`. Esta especializado en ingenieria de software: generacion de codigo, depuracion, analisis de compromisos tecnicos (trade-offs) y diseno de sistemas, y se distribuye exclusivamente en formato GGUF para su uso con Ollama y otras herramientas compatibles con llama.cpp.

El modelo esta orientado a despliegue local en hardware modesto. Con cuantizacion Q4_K_M ocupa unos 2.6 GB y cabe en GPUs de 8 GB de VRAM con una ventana de contexto de 8192 tokens, lo que lo posiciona como un asistente de programacion ejecutable en equipos de consumo. La model card incluye configuraciones listas para Ollama (`Modelfile` y `Modelfile.q8`) e instrucciones para aceleracion por GPU en tarjetas AMD RDNA1 mediante el backend Vulkan.

Su relevancia actual radica en su combinacion de tamano reducido, licencia Apache 2.0 permisiva y etiquetas orientadas a tareas de desarrollo, si bien el proyecto es reciente (creado el 21 de diciembre de 2026) y cuenta con poca traccion publica (300 descargas, 0 likes). Los datos de arquitectura interna y entrenamiento no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo denso de 4B segun parametros totales) |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (configurado en los Modelfile; no se documenta el maximo nativo) |
| Tipos de cuantizacion | Q4_K_M, Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo en la model card ni en los metadatos disponibles; solo se conoce el recuento de parametros (4.022.468.096), que apunta a un modelo denso de aproximadamente 4B. No se documenta si emplea Transformer estandar, atencion linear u otra variante, ni detalles de la capa de atencion.

Tampoco se han publicado datos sobre el entrenamiento: numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO u otras) o innovaciones tecnicas destacables. La unica informacion funcional es la orientacion declarada a tareas de ingenieria de software (coding, debugging, systems design) y la configuracion recomendada en Ollama con temperatura 0.4 y `num_ctx` 8192. No se debe asumir ningun procedimiento de entrenamiento concreto ante esta ausencia de datos.

## Capacidades

- Generacion de texto conversacional en ingles (`pipeline_tag: text-generation`, etiqueta `conversational`).
- Programacion y generacion de codigo, segun la especializacion declarada del modelo.
- Depuracion y analisis de errores (debugging).
- Razonamiento sobre compromisos de ingenieria (engineering trade-offs).
- Diseno de sistemas (systems design).
- Compatible con endpoints (`endpoints_compatible`), lo que permite su uso mediante API compatible con OpenAI en Ollama.
- Soporte de tool calling / function calling: no disponible en la documentacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentacion.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo de razonamiento explicito (thinking mode): no disponible.

## Casos de uso

- Asistente de programacion local en estaciones de desarrollo: con la cuantizacion Q4_K_M (~2.6 GB) se puede ejecutar via Ollama en un portatil con GPU de 8 GB, integrandolo en el flujo de trabajo para autocompletado, explicacion de fragmentos y generacion de funciones sin depender de la nube.
- Revision de codigo en pipelines de pre-commit: el modelo puede invocarse desde scripts locales para senalar problemas evidentes antes de abrir un pull request, aprovechando su especializacion en debugging.
- Depuracion de errores en entornos aislados: al ejecutarse completamente en local con datos que no salen de la maquina, es adecuado para analizar logs y fragmentos de codigo bajo restricciones de confidencialidad.
- Diseno de sistemas asistido: puede usarse como apoyo para redactar propuestas de arquitectura y comparar alternativas tecnicas (trade-offs) en documentos de diseno, dentro de sus capacidades declaradas.
- Prototipado en GPUs AMD de gama antigua: la documentacion detalla el uso del backend Vulkan en Ollama, LM Studio y llama.cpp, lo que permite aceleracion por GPU en tarjetas RDNA1 como la RX 5700 XT.
- Entorno de investigacion para modelos pequenos de codigo: las dos cuantizaciones publicadas (Q4_K_M y Q8_0) permiten comparar la perdida de calidad por cuantizacion en tareas de programacion.
- Aplicaciones de chat tecnico en ingles con 8192 tokens de contexto: suficiente para conversaciones multi-turno sobre un repositorio o un fichero de codigo medio, con la configuracion de temperatura 0.4 recomendada por el autor.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks, pero no proporciona la tabla numerica en texto. El autor advierte explicitamente que las cifras de HumanEval pass@1 de esa visual son estimaciones previas a la evaluacion (`~67–72% est.`) y deben sustituirse por resultados medidos tras la evaluacion.

| Benchmark | Resultado |
|---|---|
| HumanEval pass@1 | Estimacion previa del autor: ~67-72% (no medido) |
| MMLU | no disponible |
| GSM8K | no disponible |

No se han publicado resultados de benchmarks medidos en la informacion disponible mas alla de la estimacion indicada por el propio autor.

## Requisitos de hardware

- VRAM estimada: ~2.6 GB con Q4_K_M y ~4.3 GB con Q8_0, segun los tamanos de fichero indicados en la model card.
- Compatibilidad con GPU de consumo: si, ambas cuantizaciones caben en GPUs de 8 GB de VRAM con `num_ctx` de 8192, tal como indica el autor.
- GPU recomendadas: no se especifican modelos concretos; la documentacion menciona expresamente tarjetas AMD RDNA1 como la RX 5700 XT, usando el backend Vulkan en Ollama, LM Studio o llama.cpp.
- Opciones de despliegue: Ollama (con los `Modelfile` incluidos), llama.cpp y LM Studio (compatibles con GGUF); otros frameworks GGUF como TGI o vLLM no se mencionan.
- Latencia y throughput: no disponibles.
- Tamano del repositorio en Hugging Face: 14.3 GB (incluye ficheros auxiliares como imagenes y configuraciones, ademas de los dos GGUF).

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada. La tabla siguiente recoge unicamente los parametros conocidos de Logos 2.0; los modelos alternativos no estan documentados en los datos disponibles.

| Modelo | Parametros | Contexto | Licencia | Rendimiento publicado | Disponibilidad |
|---|---|---|---|---|---|
| Logos 2.0 (assFDASD) | ~4B | 8192 (configurado) | Apache 2.0 | Solo estimacion de HumanEval (~67-72%, no medida) | Hugging Face, GGUF/Ollama |
| Alternativa de ~4B orientada a codigo | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles; no hay indicios de capacidad multilingue y el castellano no esta respaldado por la documentacion.
- Modelo de 4B parametros: la precisión en tareas complejas de razonamiento, matematicas o arquitecturas de software extensas sera limitada comparada con modelos mayores, y el riesgo de alucinacion de APIs y detalles tecnicos es relevante.
- Los unicos datos de rendimiento existentes son estimaciones del propio autor (HumanEval ~67-72% estimado) no medidas; deben tratarse con cautela hasta que haya evaluaciones independientes.
- No hay documentacion sobre entrenamiento, datos, sesgos ni alineacion, lo que impide evaluar riesgos de sesgo o comportamiento en produccion.
- Proyecto muy reciente y con escaso respaldo de la comunidad (300 descargas, 0 likes al momento de la consulta); no hay evidencia de mantenimiento continuado.
- La ventana de 8192 tokens esta configurada en los Modelfile, pero no se documenta el contexto maximo nativo del modelo ni el rendimiento a contextos mayores.
- La licencia Apache 2.0 permite uso comercial y modificacion, pero el usuario debe verificar de forma independiente que los pesos del modelo y los datos subyacentes cumplan las condiciones que el autor no ha hecho publicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/assFDASD/logos-2.0
- Banner incluido en la model card: https://huggingface.co/assFDASD/logos-2.0/resolve/main/banner.png
- Imagen de benchmarks: https://huggingface.co/assFDASD/logos-2.0/resolve/main/benchmark.png
- Repositorio de ficheros GGUF y Modelfile: https://huggingface.co/assFDASD/logos-2.0/tree/main
