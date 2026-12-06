# flintglass/Gemma-4-E4B-PrismAgent-GGUF

## Resumen

Gemma-4-E4B-PrismAgent es un ajuste fino del modelo Gemma-4 en su variante "Edge 4B" (4 mil millones de parametros nominales, 7.463.013.674 parametros reales en los pesos safetensors publicados), orientado especificamente a agentes conversacionales multi-turno, uso de herramientas (tool calling) y consultas SQL sobre bases de datos SQLite. Lo desarrolla el usuario flintglass y se distribuye bajo licencia Apache 2.0. La ficha que nos ocupa es la version cuantizada en formato GGUF, pensada para ejecucion local con llama.cpp y Ollama.

El modelo resuelve el problema de desplegar agentes con capacidades de llamada a funciones y protocolo MCP (Model Context Protocol) en hardware de gama consumer, incluyendo portatiles con 8 GB de memoria. Segun la model card, el ajuste consigue una mejora de +6,68 puntos en la macro media de cuatro suites de evaluacion, +12,50 puntos en la suite fuera de distribucion PrismMCP-Test con un 41 % menos de tokens consumidos, y +26,80 puntos en tareas de SQL sobre SQLite en vivo, con una velocidad de inferencia un 44 % superior.

La relevancia actual radica en la combinacion de tamano reducido, licencia permisiva y especializacion en tool calling y agentes, lo que lo hace candidato para entornos de borde (edge), asistentes locales y automatizacion de bases de datos sin depender de APIs en la nube. El repositorio GGUF ocupa 19 GB e incluye tres cuantizaciones verificadas con llama-cli.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma-4, variante Edge 4B); detalles internos no disponibles |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (5,0 GB), Q5_K_M (5,4 GB), Q8_0 (7,5 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (pesos originales en safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de su pertenencia a la familia Gemma-4 en la variante Edge 4B. No se especifican el numero de capas, la dimension del modelo, el tipo de atencion ni si emplea tecnicas como atencion lineal o decodificacion especulativa. El dato de parametros totales (7.463.013.674) corresponde a los pesos safetensors del modelo base, superior al nominal "4B" de la designacion comercial.

Respecto al entrenamiento, la model card indica que se trata de un ajuste fino del modelo base flintglass/Gemma-4-E4B-PrismAgent, especializado en conversaciones multi-turno, tool calling, integracion con MCP y generacion de SQL sobre SQLite. No se publican el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o similares. La evaluacion reportada abarca 5.377 tareas en cuatro suites mas una suite fuera de distribucion (PrismMCP-Test), lo que sugiere un enfasis en evaluacion de agentes y uso de herramientas.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Tool calling y function calling, con soporte para integracion en flujos de agentes.
- Integracion con MCP (Model Context Protocol) para conectar herramientas externas.
- Generacion y ejecucion de consultas SQL sobre bases de datos SQLite en vivo.
- Razonamiento multi-paso orientado a agentes (segun la denominacion "Multi-Turn MCP, Tool-Calling & SQL Agent").
- Optimizacion para despliegue en el borde (edge): portatiles de 8 GB, moviles y escritorio.
- Compatibilidad con endpoints (tag endpoints_compatible) y con llama.cpp y Ollama.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (thinking mode) en la informacion disponible.

## Casos de uso

- Agente local de atencion al cliente: el modelo gestiona conversaciones multi-turno y puede invocar herramientas (consulta de pedidos, estado de cuenta) mediante tool calling, ejecutandose en un portatil sin conexion a la nube.
- Automatizacion de consultas sobre SQLite: genera y ejecuta SQL sobre bases de datos locales, adecuado para paneles internos, herramientas de analitica embebida o asistentes de BI ligeros.
- Asistente de escritorio con MCP: integrado como backend de un agente que se conecta a servidores MCP para acceder a ficheros, calendarios o APIs internas, con la ventaja de la licencia Apache 2.0 para distribucion comercial.
- Automatizacion de flujos en CI/CD: su soporte de tool calling permite integrarlo en pipelines que requieran interpretar resultados de herramientas y decidir pasos siguientes, con bajo coste de inferencia.
- Despliegue en dispositivos de borde: al caber en 5 GB con Q4_K_M, es viable en portatiles de 8 GB, mini-PC y entornos con GPU integrada, para asistentes offline o kioscos.
- Prototipado rapido de agentes con Ollama: el formato GGUF y la etiqueta ollama permiten arrancar un agente funcional con un solo comando, util para validar disenos de flujos agenticos antes de escalar a modelos mayores.
- Educacion e investigacion: modelo pequeno y permisivo para experimentar con tecnicas de tool calling y evaluacion de agentes sin coste de API.

## Benchmarks y rendimiento

La model card reporta mejoras relativas respecto al modelo base, no valores absolutos por suite:

| Metrica | Mejora reportada |
|---|---|
| Macro media de 4 suites (5.377 tareas) | +6,68 puntos |
| PrismMCP-Test (fuera de distribucion) | +12,50 puntos con -41 % de tokens |
| SQL sobre SQLite en vivo | +26,80 puntos |
| Velocidad de inferencia | +44 % |

No se publican los valores absolutos de MMLU, HumanEval, GSM8K ni de las suites individuales en la informacion disponible, por lo que no es posible presentar una tabla comparativa numerica fiable.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5,0 GB para Q4_K_M, 5,4 GB para Q5_K_M y 7,5 GB para Q8_0, mas overhead de contexto y cache KV.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 y H100 para despliegues de mayor concurrencia; tambien viable en GPU integradas y CPU.
- Cabe en GPU consumer: si, en cualquier GPU con 8 GB o mas para Q4_K_M; en 6 GB puede requerir offload parcial a CPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama; otros runners compatibles con GGUF no confirmados.
- Latencia y throughput: la model card indica un 44 % mas de velocidad que el modelo base, pero no se publican tokens por segundo absolutos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks absolutos ni de especificaciones de contexto que permitan una comparacion rigurosa con alternativas. Se indica "no disponible" para los campos no documentados.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Gemma-4-E4B-PrismAgent (GGUF) | 7,46 B (pesos safetensors) | no disponible | Apache 2.0 | Especializado en agentes, MCP y SQL |
| Modelo base Gemma-4-E4B-PrismAgent | 7,46 B | no disponible | Apache 2.0 | Referencia de comparacion en la model card |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta cobertura multilingue.
- No se publican datos de sesgos, por lo que se desconoce su comportamiento en dominios sensibles.
- Riesgo de alucinacion inherente a modelos de este tamano, especialmente en generacion de SQL y llamadas a herramientas con argumentos incorrectos; se recomienda validacion y sandboxing de las consultas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los terminos de Gemma pueden imponer condiciones adicionales que conviene verificar antes de distribuir.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.
- La longitud de contexto no esta documentada; no se debe asumir una ventana amplia en produccion.
- Las mejoras reportadas son relativas al modelo base y no se acompanan de valores absolutos, lo que limita la comparacion con terceros.
- El tamano del repo (19 GB) incluye las tres cuantizaciones; descargar solo el fichero necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismAgent-GGUF
- Modelo base: https://huggingface.co/flintglass/Gemma-4-E4B-PrismAgent
