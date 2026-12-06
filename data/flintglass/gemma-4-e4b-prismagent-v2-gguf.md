# flintglass/Gemma-4-E4B-PrismAgent-v2-GGUF

## Resumen

Gemma-4-E4B-PrismAgent-v2-GGUF es la distribucion en formato GGUF del modelo flintglass/Gemma-4-E4B-PrismAgent-v2, un ajuste fino de google/gemma-4-e4b-it orientado especificamente a tool calling, function calling y agentes basados en el protocolo MCP (Model Context Protocol). Lo desarrolla Flintglass Labs y se publica bajo licencia Apache-2.0. El modelo base es la variante Edge de la familia Gemma 4 de Google, con 7.463.013.674 parametros totales.

El objetivo del ajuste es mejorar la fiabilidad del modelo base en tareas de invocacion de herramientas y ejecucion de flujos multi-paso. Segun la model card, el modelo alcanza un 74,77 % de macro media en cuatro suites (5.377 tareas), lo que supone +8,51 puntos respecto al base y +1,83 respecto a la version v1, con una reduccion del 41 % en tiempo de reloj. Tambien reporta mejoras de +12,24 puntos en el conjunto fuera de distribucion PrismMCP-Test (55,51 %), +7,70 puntos en BFCL Live frente a v1 (75,19 %, superando al base con un 36 % menos de tokens) y +26,50 puntos en Live-SQLite (81,90 %).

Esta publicacion concreta contiene unicamente las cuantizaciones GGUF verificadas con llama.cpp (Q4_K_M, Q5_K_M y Q8_0), pensadas para despliegue local en portatiles, equipos Apple Silicon y servidores compatibles con llama-server u Ollama. El repositorio ocupa 19,0 GB e incluye los pesos en tres niveles de precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante Edge); detalles internos no disponibles |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens (valor sugerido en el ejemplo de llama-server; maximo nativo no disponible) |
| Tipos de cuantizacion | Q4_K_M (5,0 GB), Q5_K_M (5,4 GB), Q8_0 (7,5 GB); BF16 en el repo del modelo base |
| Idiomas soportados | Ingles y multilingue (segun etiquetas de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors disponibles en el repo base |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint google/gemma-4-e4b-it, perteneciente a la familia Gemma 4 de Google en su variante Edge. La informacion disponible no detalla la arquitectura interna (numero de capas, dimension del modelo, atencion, posibles componentes MoE o hibridos) ni el volumen o composicion del dataset de ajuste. Tampoco se especifica si el entrenamiento empleo RLHF, DPO u otra tecnica de alineamiento.

La innovacion principal declarada es el enfoque de entrenamiento orientado a agentes y MCP: el modelo esta optimizado para emitir llamadas a herramientas con argumentos correctos en flujos multi-paso, y los benchmarks reportados se centran en esa capacidad (BFCL Live, PrismMCP-Test, Live-SQLite) mas que en tareas genericas de conocimiento. Los datos de evaluacion indican una mejora sustancial en eficiencia de tokens (36 % menos en BFCL Live frente al base) y en latencia (41 % menos de tiempo de reloj). No se dispone de informacion sobre tecnicas de decodificacion especulativa ni de atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas (etiqueta multilingue).
- Tool calling y function calling: emision de llamadas estructuradas con argumentos, verificado en BFCL Live.
- Soporte del protocolo MCP (Model Context Protocol) para integracion con servidores de herramientas.
- Razonamiento multi-paso y comportamiento agentico: encadenamiento de llamadas a herramientas para resolver tareas.
- Generacion y ejecucion de consultas SQLite en escenarios de agente (Live-SQLite, 81,90 %).
- Integracion con llama.cpp mediante plantilla Jinja (flag --jinja) y servidor compatible con la API de OpenAI.
- Compatibilidad con Ollama mediante el identificador hf.co del repositorio.
- Capacidades multimodales, de vision o de audio: no disponibles en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de automatizacion con MCP: el modelo puede conectarse a servidores MCP y decidir que herramienta invocar en cada paso, gracias a su entrenamiento especifico en el protocolo y a su rendimiento en PrismMCP-Test.
- Asistentes de bases de datos: generacion de consultas SQLite correctas en flujos conversacionales (81,90 % en Live-SQLite), util para interfaces de consulta en lenguaje natural sobre datos locales.
- Despliegue local en portatiles: la cuantizacion Q4_K_M (5,0 GB) permite ejecutar el modelo en equipos con 8-16 GB de RAM o Apple Silicon, adecuado para prototipos de agentes sin conexion.
- Integracion en pipelines de CI/CD: el servidor llama-server expone una API compatible con OpenAI, lo que facilita sustituir llamadas a APIs remotas por inferencia local en pruebas automatizadas de agentes.
- Automatizacion de tareas de escritorio o linea de comandos: el modelo puede orquestar herramientas locales (ficheros, shell, APIs) en flujos multi-paso con contexto de hasta 16.384 tokens.
- Chatbot de soporte tecnico con acceso a herramientas: combinacion de conversacion multi-turno y llamadas a funciones para consultar estado de sistemas o tickets, con la ventaja de ejecucion local y licencia permisiva.
- Evaluacion y experimentacion en investigacion de agentes: al ser Apache-2.0 y estar disponible en GGUF, sirve como referencia reproducible para comparar estrategias de tool calling sin coste de API.

## Benchmarks y rendimiento

Datos reportados en la model card (modelo base: google/gemma-4-e4b-it; comparaciones frente a Base y v1):

| Benchmark | Resultado | Comparacion |
|---|---|---|
| Macro media 4 suites (5.377 tareas) | 74,77 % | +8,51 pts vs Base; +1,83 pts vs v1; -41 % tiempo de reloj |
| PrismMCP-Test (OOD) | 55,51 % | +12,24 pts vs Base |
| BFCL Live | 75,19 % | +7,70 pts vs v1; supera al Base con -36 % tokens |
| Live-SQLite | 81,90 % | +26,50 pts vs Base |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks genericos en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: Q4_K_M ~5,0 GB; Q5_K_M ~5,4 GB; Q8_0 ~7,5 GB (mas overhead de contexto KV).
- GPU recomendadas: no especificadas en la informacion disponible; por tamano, cualquier GPU con 8 GB o mas de VRAM (RTX 3060/4060 en adelante) puede ejecutar Q4_K_M y Q5_K_M; Q8_0 requiere 10-12 GB o memoria unificada de 16 GB.
- Cabe en GPU de consumo: si, especialmente en Apple Silicon con memoria unificada de 8-16 GB y en GPUs de gama media.
- Opciones de despliegue: llama.cpp (llama-server con --jinja), Ollama (ollama run hf.co/...), y cualquier frontend compatible con la API de OpenAI apuntando a llama-server.
- Latencia y throughput: no disponibles de forma absoluta; la model card menciona una reduccion del 41 % en tiempo de reloj frente al modelo base en las suites de evaluacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismAgent-v2 (este) | 7,46 B | 16.384 (sugerido) | Tool calling / MCP / agentes | Apache-2.0 | GGUF en HF; BF16 en repo base |
| google/gemma-4-e4b-it (base) | no disponible | no disponible | Modelo generalista Edge | Apache-2.0 (segun la model card) | HF |
| flintglass/Gemma-4-E4B-PrismAgent-v2 (v1) | no disponible | no disponible | Tool calling / agentes | Apache-2.0 | HF |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye comparaciones con modelos de otros desarrolladores (por ejemplo, Qwen o Llama en variantes de 7-8 B orientadas a tool calling), por lo que no se pueden aportar datos objetivos de esos modelos.

## Limitaciones y advertencias

- El ajuste esta orientado a ingles y multilingue, pero la evaluacion reportada se centra en tareas de tool calling en ingles; el rendimiento en otros idiomas no esta cuantificado.
- Riesgo de alucinacion en argumentos de herramientas y en generacion de SQL, especialmente fuera de las distribuciones evaluadas (PrismMCP-Test muestra un 55,51 %, notablemente inferior al 74,77 % de la media in-distribution).
- Los benchmarks son autoinformados por el autor del modelo; no se han verificado de forma independiente en la informacion disponible.
- El contexto maximo nativo no se documenta; el valor de 16.384 tokens aparece solo como ejemplo de configuracion de llama-server.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base google/gemma-4-e4b-it, ya que la model card lo describe como Apache-2.0 sin mas detalle.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion muy limitado, sin garantias de mantenimiento.
- Las cuantizaciones GGUF introducen perdida de precision; para maxima fidelidad en argumentos de herramientas se recomienda Q8_0 o el BF16 del repo base.
- No se documentan sesgos especificos ni evaluaciones de seguridad del ajuste.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismAgent-v2-GGUF
- Modelo base (BF16 y benchmarks completos): https://huggingface.co/flintglass/Gemma-4-E4B-PrismAgent-v2
- Coleccion de cuantizaciones GGUF de Flintglass: https://huggingface.co/collections/flintglass/flintglass-gguf-quantizations-llamacpp-ollama-6b0df222b79effee35bee9a6
- Modelo original de Google: google/gemma-4-e4b-it (referenciado en la model card; enlace directo no disponible en la informacion proporcionada)
