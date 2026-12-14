# flintglass/Gemma-4-E4B-PrismJQ-GGUF

## Resumen

Gemma-4-E4B-PrismJQ-GGUF es la distribucion en formato GGUF del modelo flintglass/Gemma-4-E4B-PrismJQ, un ajuste fino de la familia Gemma 4 orientado especificamente a la generacion y transformacion de JSON mediante `jq`. Lo desarrolla Flintglass Labs, un laboratorio independiente, y su proposito es cubrir una tarea muy concreta: producir filtros `jq` correctos y ejecutables para transformaciones de documentos JSON en entornos de linea de comandos, DevOps y agentes de terminal. El modelo base declarado en los metadatos del Hub cuenta con 7.463.013.674 parametros, aunque la nomenclatura "E4B" sugiere una variante eficiente derivada de la arquitectura Gemma 4.

La relevancia de esta publicacion es doble. Por un lado, demuestra que un ajuste fino pequeno y focalizado puede multiplicar el rendimiento en una tarea de dominio estrecho: segun la model card, el modelo pasa del 9,40% al 59,20% en Pass@1 de ejecucion sobre el benchmark PrismJQ-Hard. Por otro, la disponibilidad de cuantizaciones GGUF Q4_K_M, Q5_K_M y Q8_0 permite ejecutar el modelo en local con llama.cpp, Ollama u otros runtimes compatibles, sin depender de infraestructura en la nube.

La licencia Apache-2.0 y el enfoque en un unico idioma (ingles) lo posicionan como una herramienta de infraestructura mas que como un asistente generalista: un componente especializado para pipelines que necesitan manipular JSON de forma programatica y verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4, variante E4B); no se detalla la configuracion exacta en la informacion disponible |
| Parametros totales | 7.463.013.674 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (4,94 GB), Q5_K_M (5,33 GB), Q8_0 (7,43 GB); evaluacion de referencia en BF16 |
| Idiomas soportados | ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp, Ollama y runtimes compatibles) |

## Arquitectura y entrenamiento

El modelo deriva de la familia Gemma 4 en su variante E4B y se distribuye como un ajuste fino de flintglass sobre el checkpoint base. La model card no detalla la arquitectura interna (numero de capas, dimension del modelo, tipo de atencion ni ventana de contexto), por lo que esos datos deben considerarse no disponibles a partir de la informacion proporcionada. El ajuste se realizo mediante LoRA, segun se desprende de la nota de evaluacion, que indica que las metricas se midieron sobre el modelo BF16 fusionado (merged BF16 / LoRA model).

El entrenamiento se apoya en el dataset flintglass/PrismJQ-Hard-Corpus, disenado para tareas de transformacion JSON con `jq`. La model card no especifica el numero de tokens de entrenamiento, la composicion exacta del corpus ni si se aplicaron fases de RLHF o DPO. La innovacion principal no es arquitectonica sino de especializacion: el ajuste concentra la capacidad del modelo en generar filtros `jq` sintacticamente validos y semanticamente correctos, reduciendo ademas la longitud media de las respuestas un 25,2% (de 114,4 a 85,6 tokens), lo que abarata la inferencia en produccion.

## Capacidades

- Generacion de filtros `jq` para transformaciones de documentos JSON: seleccion, filtrado, mapeo, agrupacion y reestructuracion de datos.
- Ejecucion correcta de pipelines `jq` en tareas de dificultad alta, con una tasa de validez sintactica del 89,40% segun la model card.
- Generacion de texto conversacional en ingles, heredada del modelo base Gemma 4.
- Integracion en flujos de linea de comandos y agentes de terminal (tags `cli`, `devops`).
- Compatibilidad con llama.cpp y Ollama mediante formato GGUF.
- Soporte de endpoints compatibles (tag `endpoints_compatible` en el Hub).
- No se documentan capacidades de vision, audio, tool calling estructurado ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Transformacion de JSON en pipelines de CI/CD: el modelo genera filtros `jq` que se aplican sobre artefactos de build, manifiestos de despliegue o salidas de herramientas, reduciendo el tiempo de escritura manual de expresiones complejas.
- Procesamiento de respuestas de API en scripts de automatizacion: dado un JSON de entrada y un esquema de salida deseado, el modelo produce el filtro `jq` intermedio, lo que simplifica la integracion en shell scripts y herramientas de orquestacion.
- Asistentes de terminal para DevOps: integrado en un agente CLI, el modelo traduce instrucciones en lenguaje natural ("extrae todos los pods con estado distinto de Running") a filtros `jq` ejecutables sobre la salida de `kubectl`.
- Limpieza y normalizacion de logs estructurados: el modelo genera expresiones para aplanar, renombrar claves o filtrar eventos en ficheros JSONL de gran volumen.
- Educacion y documentacion tecnica: sirve para generar ejemplos de filtros `jq` comentados y verificables, utiles en manuales internos o cursos de ingenieria de datos.
- Extraccion de campos en pipelines ETL ligeros: en entornos donde no se justifica un motor de procesamiento completo, el modelo produce el filtro `jq` que un script aplica sobre cada registro.
- Prototipado rapido de transformaciones ad hoc: para analistas que trabajan con `jq` de forma esporadica, el modelo reduce la curva de aprendizaje al generar expresiones correctas a partir de una descripcion en lenguaje natural.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el benchmark PrismJQ-Hard (500 tareas, 1.500 ejecuciones JSON, evaluacion en BF16):

| Modelo | All-3 Exec Pass@1 | Sample Exact | Tasa de `jq` valido | Tokens medios |
|---|---:|---:|---:|---:|
| Gemma-4-E4B-PrismJQ (BF16) | 59,20% (+49,80 pts) | 65,80% | 89,40% | 85,6 (-25,2%) |
| google/gemma-4-e4b-it (base sin ajustar) | 9,40% | 11,00% | 23,00% | 114,4 |

La model card advierte que las metricas se midieron sobre el modelo BF16 fusionado y que las cuantizaciones GGUF solo se probaron con `llama-cli` (smoke test), sin evaluacion cuantitativa publicada. No se han publicado resultados en benchmarks generales como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB para Q4_K_M, 6-7 GB para Q5_K_M y 8-9 GB para Q8_0, considerando pesos mas overhead de contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090, A100 y H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, en cualquier GPU con 8 GB o mas para Q4_K_M y Q5_K_M; Q8_0 requiere al menos 10-12 GB para operar con contexto comodo.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama, y cualquier runtime compatible con GGUF (koboldcpp, LM Studio, Jan). No se documenta soporte especifico de vLLM o TGI para esta cuantizacion.
- Latencia y throughput: no disponibles en la informacion proporcionada; la reduccion del 25,2% en tokens de salida respecto al base sugiere un ahorro proporcional en tiempo de generacion a igual hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismJQ-GGUF | 7,46 B | no disponible | Generacion de `jq` / JSON | Apache-2.0 | GGUF en HF |
| google/gemma-4-e4b-it | 7,46 B (aprox.) | no disponible | Asistente generalista | Gemma Terms (no verificada en la informacion) | Pesos originales en HF |
| Modelos generalistas tipo Llama 3.1 8B Instruct | 8 B | 128 K (segun documentacion publica del modelo) | Asistente generalista | Llama Community License | Multiples formatos |

La comparacion directa con alternativas especializadas en `jq` no esta disponible: no se han identificado en la informacion proporcionada otros modelos ajustados especificamente para esta tarea. Frente al base sin ajustar, la mejora medida en PrismJQ-Hard es de 49,80 puntos en Pass@1, lo que constituye la referencia mas solida para evaluar la utilidad del ajuste.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente en ingles; las instrucciones en castellano pueden degradar la calidad de los filtros generados.
- Aunque la tasa de `jq` valido es del 89,40%, un 10,6% de las salidas no son sintacticamente ejecutables: cualquier integracion en produccion debe validar el filtro antes de aplicarlo.
- El Pass@1 de ejecucion correcta es del 59,20%, por lo que aproximadamente 4 de cada 10 tareas no se resuelven correctamente en el primer intento; se recomienda disenar reintentos o validacion con el esquema de salida.
- Las metricas se midieron en BF16; el rendimiento de las cuantizaciones GGUF no se ha evaluado cuantitativamente, solo con smoke tests.
- No se documentan sesgos especificos, pero al derivar de un modelo generalista puede heredar sesgos del corpus original de Gemma 4.
- Riesgo de alucinacion en la construccion de filtros: el modelo puede generar expresiones plausibles pero semanticamente incorrectas que se ejecutan sin error y producen resultados erroneos.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Gemma 4 de Google, ya que las licencias de los modelos derivados pueden estar sujetas a los terminos del modelo original.
- No se especifica la longitud de contexto soportada, lo que limita la planificacion de casos con documentos JSON de gran tamano.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismJQ-GGUF
- Modelo base: https://huggingface.co/flintglass/Gemma-4-E4B-PrismJQ
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismJQ-Hard-Corpus
- Modelo original de Google (referencia): https://huggingface.co/google/gemma-4-e4b-it
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
