# flintglass/GPT-OSS-20B-PrismRegex-GGUF

## Resumen

GPT-OSS-20B-PrismRegex-GGUF es la distribucion en formato GGUF del modelo afinado flintglass/GPT-OSS-20B-PrismRegex, desarrollado por Flintglass Labs sobre la base openai/gpt-oss-20b. El modelo esta especializado en la sintesis de expresiones regulares seguras frente a ReDoS (Regular Expression Denial of Service), es decir, la generacion automatica de regex que evitan patrones de retroceso catastrofico cuando se ejecutan sobre entradas adversarias. Se distribuye bajo licencia Apache-2.0 y esta pensado para su uso local en llama.cpp, Ollama y agentes integrados en IDE.

El repositorio contiene tres cuantizaciones GGUF (Q4_K_M, Q5_K_M y Q8_0) que cubren desde 14,72 GB hasta 20,73 GB, lo que permite desplegar el modelo en estaciones de trabajo con GPU de consumo alta o en servidores con memoria unificada. El modelo base tiene 20.914.757.184 parametros (aproximadamente 20,9 mil millones) y esta entrenado exclusivamente en ingles, segun los metadatos del Hub.

La relevancia actual del modelo radica en su enfoque vertical: en lugar de competir como modelo generalista, optimiza una tarea concreta de ingenieria de software (generacion de regex robustas) con una mejora declarada de 23,80 puntos porcentuales en la metrica All-12 Safe Pass@1 frente al modelo base sin afinar, y una reduccion del 72,2% en tokens generados. Esta combinacion de mayor precision y menor coste de inferencia lo hace atractivo para pipelines de validacion y saneamiento de entradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de openai/gpt-oss-20b; detalles finos no disponibles) |
| Parametros totales | 20.914.757.184 (aprox. 20,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M (14,72 GB), Q5_K_M (15,73 GB), Q8_0 (20,73 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en safetensors, no confirmado en este repo |

## Arquitectura y entrenamiento

El modelo parte de openai/gpt-oss-20b, un transformer de aproximadamente 20,9 mil millones de parametros. Sobre esa base, Flintglass Labs aplico un ajuste fino supervisado (la model card menciona un modelo LoRA fusionado en BF16) utilizando el dataset flintglass/PrismRegex-Hard-Corpus, orientado a tareas de sintesis de regex con restricciones de seguridad ReDoS. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del corpus ni si se emplearon tecnicas de RLHF o DPO.

La innovacion principal no es arquitectonica sino de especializacion: el modelo aprende a producir patrones de regex que evitan construcciones con retroceso exponencial (por ejemplo, cuantificadores anidados sobre grupos ambiguos) y a la vez cumplen los casos de prueba visibles. La evaluacion se realizo sobre 500 tareas y 6.000 cadenas de prueba del benchmark PrismRegex-Hard. Las cuantizaciones GGUF fueron verificadas con pruebas de humo mediante llama-cli, no con una evaluacion completa, segun advierte la propia model card.

## Capacidades

- Generacion de expresiones regulares seguras frente a ReDoS para un conjunto de cadenas de prueba y contraejemplos.
- Razonamiento sobre restricciones de seguridad: identifica y evita patrones de retroceso catastrofico.
- Generacion de texto conversacional en ingles (tag conversational en el Hub).
- Compatibilidad con llama.cpp y Ollama para inferencia local.
- Integracion en agentes de IDE para asistencia en escritura de regex.
- Salida compacta: el modelo afinado genera una media de 50,3 tokens frente a 181,1 del base, lo que reduce latencia y coste.
- No se documentan capacidades de vision, audio, tool calling ni modo thinking en la informacion disponible.

## Casos de uso

- Saneamiento de entradas en produccion: el modelo genera regex de validacion (emails, identificadores, rutas) que resisten entradas adversarias, reduciendo el riesgo de denegacion de servicio por retroceso catastrofico en servidores expuestos.
- Revision de codigo automatizada en CI/CD: integrado como paso de linting, puede proponer reescrituras seguras de expresiones regulares detectadas como vulnerables en un repositorio.
- Asistencia en IDE para desarrolladores: un agente local basado en Ollama puede sugerir regex seguras mientras se escribe codigo, sin enviar datos a la nube.
- Generacion de filtros y reglas en herramientas de seguridad: construccion de patrones para WAF, deteccion de firmas o analisis de logs con garantias de seguridad ReDoS.
- Extraccion de datos estructurados de texto no estructurado: creacion de regex para parsing de logs, ficheros de configuracion o documentos, con validacion contra cadenas de prueba.
- Educacion y formacion: explicar por que un patron es inseguro y proponer alternativas, aprovechando la naturaleza conversacional del modelo.
- Despliegue en entornos air-gapped: al distribuirse en GGUF y ejecutarse con llama.cpp, puede operar sin conexion en infraestructuras con requisitos de confidencialidad.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre PrismRegex-Hard (n = 500 tareas, 6.000 cadenas de prueba, evaluacion en BF16 sobre el modelo fusionado):

| Modelo | All-12 Safe Pass@1 | Visible-6 Exact | Valid Regex Rate | Avg Tokens |
|---|---:|---:|---:|---:|
| GPT-OSS-20B-PrismRegex (BF16) | 76,80% (+23,80 pts) | 82,00% | 97,80% | 50,3 (-72,2%) |
| openai/gpt-oss-20b (base sin afinar) | 53,00% | 57,40% | 69,20% | 181,1 |

Nota: las metricas se midieron sobre el modelo fusionado en BF16; las cuantizaciones GGUF solo se sometieron a pruebas de humo con llama-cli, por lo que el rendimiento real de las versiones cuantizadas puede diferir.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15 GB para Q4_K_M, 16 GB para Q5_K_M y 21 GB para Q8_0, mas overhead de contexto y KV cache.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 6000 Ada para las cuantizaciones mayores con contexto amplio; RTX 4090 (24 GB) puede alojar Q8_0 con contexto moderado.
- GPU de consumo: Q4_K_M y Q5_K_M caben en RTX 4090 (24 GB) y, con contexto reducido, en GPUs de 16 GB; Q8_0 requiere 24 GB o memoria unificada.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, y servidores compatibles con la API de endpoints (tag endpoints_compatible).
- Latencia y throughput: no disponibles; la reduccion de tokens de salida (50,3 frente a 181,1) sugiere una mejora proporcional en tiempo de generacion, pero no se publican mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPT-OSS-20B-PrismRegex | 20,9 B | no disponible | Regex segura ReDoS | Apache-2.0 | GGUF en Hugging Face |
| openai/gpt-oss-20b (base) | 20,9 B | no disponible | Generacion general | Apache-2.0 | Pesos originales |
| Modelos generalistas de ~20 B | ~20 B | variable | Generacion general | variable | variable |

La comparacion directa con alternativas especializadas en regex no esta disponible en la informacion proporcionada. Frente al modelo base, la mejora medida es de +23,80 puntos en All-12 Safe Pass@1 y +12,60 puntos en Visible-6 Exact.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; el rendimiento en otros idiomas no esta documentado y probablemente sea deficiente.
- Riesgo de alucinacion: puede generar regex que parecen correctas pero fallan en casos limite no cubiertos por el corpus de entrenamiento.
- Las metricas de benchmark corresponden al modelo BF16 fusionado; las cuantizaciones GGUF no fueron evaluadas con el benchmark completo, solo con pruebas de humo.
- El benchmark PrismRegex-Hard es propiedad de Flintglass Labs, lo que limita la comparabilidad independiente.
- No se documentan sesgos especificos, pero al derivar de un modelo generalista puede heredar sesgos del corpus original.
- Uso comercial permitido por Apache-2.0, con las obligaciones habituales de atribucion y aviso de licencia.
- Para produccion se recomienda validar las regex generadas con un analizador estatico de ReDoS antes de desplegarlas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/GPT-OSS-20B-PrismRegex-GGUF
- Modelo base afinado: https://huggingface.co/flintglass/GPT-OSS-20B-PrismRegex
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismRegex-Hard-Corpus
- Modelo original: https://huggingface.co/openai/gpt-oss-20b
