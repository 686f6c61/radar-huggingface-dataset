# lm-kit/minicpm5-15b-a2.5b-lmk

## Resumen

MiniCPM5 15B-A2.5B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por OpenBMB, con aproximadamente 15.000 millones de parametros totales y 2.500 millones de parametros activos por token. Esta ficha corresponde a la distribucion `lm-kit/minicpm5-15b-a2.5b-lmk`, un paquete de pesos cuantizados en formato GGUF y archivo LMK publicados por lm-kit para su uso con el runtime LM-Kit, derivado del modelo base `openbmb/MiniCPM5-15B-A2.5B`.

El modelo esta disenado para generacion de texto con soporte explicito de razonamiento (modo thinking) y de llamada a herramientas (tool calling), y declara una ventana de contexto de 524.288 tokens, lo que lo situa en la gama alta de longitud de contexto para su tamano. Su arquitectura MoE con solo 2,5 mil millones de parametros activos reduce el coste computacional por token frente a un modelo denso de 15.000 millones, lo que lo hace atractivo para despliegue en entornos con recursos limitados o para servir con alta concurrencia.

La relevancia de esta publicacion concreta es de empaquetado y distribucion: lm-kit ofrece los pesos en cuantizaciones Q4_K_M y Q8_0, ademas de un archivo BF16, y una integracion de primer nivel con su SDK en C# (carga por ID de catalogo `minicpm5:15b-a2.5b`, gestion de etiquetas think y registro de funciones via `MultiTurnConversation.Tools`). La licencia es Apache 2.0, lo que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; detalles de capas y atencion no disponibles |
| Parametros totales | 15.002.556.640 (~15 B) |
| Parametros activos | ~2,5 B por token |
| Longitud de contexto | 524.288 tokens |
| Tipos de cuantizacion | Q4_K_M (GGUF y LMK), Q8_0 (GGUF), BF16 (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M, Q8_0, BF16) y archivo LMK (empaqueta el Q4_K_M GGUF) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts: de los aproximadamente 15.000 millones de parametros totales, solo unos 2.500 millones se activan por token, lo que reduce el coste de inferencia y memoria de computo respecto a un modelo denso del mismo tamano. La model card distribuida por lm-kit no detalla el numero de expertos, la estrategia de enrutamiento, el tipo de atencion ni innovaciones especificas de decodificacion.

Tampoco se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF, DPO u otras tecnicas de alineacion. Estos datos deberian consultarse en la model card del modelo base de OpenBMB, que no forma parte de la informacion disponible en esta ficha.

## Capacidades

- Generacion de texto conversacional de un solo turno y multiturno.
- Razonamiento explicito en modo thinking, activable mediante `ReasoningLevel.Medium` en el SDK de LM-Kit.
- Respuestas directas sin razonamiento, con `ReasoningLevel.None`.
- Tool calling / function calling: registro de funciones mediante `MultiTurnConversation.Tools`, con gestion del formato XML de llamadas del modelo por parte del runtime.
- Contexto largo de hasta 524.288 tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles; la model card lo describe como modelo de texto.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multiturno con historial extenso gracias a su ventana de 524.288 tokens, permitiendo incluir manuales de producto o historial completo de tickets en el contexto sin truncar.
- Analisis de documentos largos: resumen, extraccion de entidades y respuesta a preguntas sobre contratos, informes o codigo fuente de gran extension en una sola pasada de contexto.
- Agentes con herramientas: integracion en flujos de automatizacion donde el modelo decide que funcion invocar (consultas a bases de datos, APIs internas, busquedas) mediante tool calling, con el runtime gestionando el formato XML de las llamadas.
- Asistencia a la programacion: generacion y explicacion de codigo dentro de pipelines de desarrollo, con la ventaja de que los 2,5 B de parametros activos permiten servir el modelo con menor coste por token que un denso de 15 B.
- Razonamiento asistido en modo thinking: tareas de analisis que requieren pasos intermedios (planificacion, descomposicion de problemas, verificacion) activando `ReasoningLevel.Medium`, y respuestas rapidas en modo directo cuando la latencia es critica.
- Despliegue en aplicaciones .NET: integracion nativa mediante el SDK LM-Kit en C#, cargando el modelo por ID de catalogo, lo que facilita incorporar inferencia local en aplicaciones de escritorio o servidor sin infraestructura Python.
- Procesamiento por lotes con cuantizacion Q4_K_M: clasificacion, etiquetado y generacion masiva de texto en entornos con GPU de gama media, aprovechando el menor peso del archivo cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion y overhead del runtime): Q4_K_M en torno a 9-10 GB; Q8_0 en torno a 16-17 GB; BF16 en torno a 30 GB.
- GPU recomendadas: para Q4_K_M, una RTX 4090 (24 GB) o RTX 4080 (16 GB) es suficiente; para Q8_0, RTX 4090 o A100 40 GB; para BF16, A100 40/80 GB o H100.
- Cabe en GPU de consumo: si, en Q4_K_M y Q8_0 con GPUs de 16 GB o mas; el BF16 requiere GPUs profesionales o configuraciones multi-GPU.
- Opciones de despliegue: runtime LM-Kit (carga por ID `minicpm5:15b-a2.5b`), llama.cpp y derivados (Ollama, LM Studio) al estar en formato GGUF; vLLM y TGI dependerian de soporte para la arquitectura MiniCPM5, no confirmado en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato |
|---|---|---|---|---|
| MiniCPM5 15B-A2.5B (esta ficha) | ~15 B / ~2,5 B | 524.288 | Apache 2.0 | GGUF, LMK |
| Modelos MoE de ~15-20 B con ~2-3 B activos de otros fabricantes | no disponible | no disponible | no disponible | no disponible |
| Modelos densos de ~7-8 B | ~7-8 B | variable | variable | GGUF, safetensors |

No se dispone en la informacion proporcionada de datos de benchmarks ni de especificaciones de modelos alternativos concretos que permitan una comparacion cuantitativa fiable. Se recomienda consultar la model card del modelo base de OpenBMB para comparativas oficiales.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos conocidos del modelo; debe evaluarse empíricamente antes de usarlo en produccion.
- Riesgo de alucinacion inherente a los modelos generativos; el modo thinking no garantiza correccion factual.
- Idiomas soportados no documentados en esta ficha; verificar el comportamiento multilingue antes de desplegar en escenarios no ingleses.
- La ventana de 524.288 tokens es la declarada por el autor; el rendimiento real en contextos muy largos puede degradarse y no esta verificado con benchmarks publicados en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos del modelo base de OpenBMB por si anaden condiciones adicionales.
- Esta distribucion concreta (lm-kit) esta pensada para el runtime LM-Kit; el uso con otros motores requiere los GGUF standalone del mismo release.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion comunitaria de esta distribucion.

## Enlaces

- Repositorio de esta distribucion: https://huggingface.co/lm-kit/minicpm5-15b-a2.5b-lmk
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Release GGUF de OpenBMB: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-GGUF/tree/9f0e57b2c67d789c4d746ea10090653fa37886c9
