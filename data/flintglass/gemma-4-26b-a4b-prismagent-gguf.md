# flintglass/Gemma-4-26B-A4B-PrismAgent-GGUF

## Resumen

Flintglass Gemma-4-26B-A4B-PrismAgent es un ajuste fino de tipo agente sobre el modelo Google Gemma-4 26B-A4B-IT, una arquitectura Mixture of Experts (MoE) con 25.233.142.046 parametros totales y aproximadamente 4B parametros activos por token. Lo desarrolla Flintglass Labs y esta especializado en tool calling, function calling y orquestacion de herramientas mediante el protocolo MCP (Model Context Protocol). La version documentada aqui es la cuantizacion GGUF publicada para su uso con llama.cpp y Ollama.

El modelo parte de la base oficial de Google (licencia Apache-2.0) y se ha refinado para tareas de agente multi-paso, con mejoras declaradas por el autor de +3,12 puntos en una macro de cuatro suites de evaluacion sobre 5.377 tareas, y reducciones de tokens de hasta el 44% en BFCL Live. Su interes practico radica en combinar el rendimiento de un modelo de 26B con la velocidad de inferencia de un modelo de 4B activos, lo que permite desplegarlo en hardware de consumo con cuantizaciones Q4_K_M de 16 GB.

Esta ficha cubre la variante GGUF (Q4_K_M y Q5_K_M), pensada para servidores locales compatibles con la API de OpenAI mediante `llama-server` o para ejecucion directa con Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) |
| Parametros totales | 25.233.142.046 |
| Parametros activos | ~4B (denominacion A4B) |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `--ctx-size 16384`) |
| Tipos de cuantizacion | Q4_K_M (16 GB), Q5_K_M (18 GB) |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-26b-a4b-it`, un transformer con capas de mezcla de expertos que activa aproximadamente 4B parametros por token sobre un total de 25,2B. Esta configuracion MoE permite obtener la calidad de un modelo de mayor tamano a un coste de computo cercano al de un modelo de 4B, lo que se traduce en velocidades de decodificacion mas altas y menor huella de memoria en inferencia.

El ajuste fino de Flintglass Labs se orienta a comportamiento de agente: tool calling, function calling y cadenas multi-paso con MCP. El autor reporta mejoras sobre el modelo base en suites de evaluacion de agentes (macro de cuatro suites, BFCL Live, Live-SQLite y PrismMCP-Test), incluyendo reduccion del numero de tokens consumidos en tareas de tool use. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se especifican innovaciones de atencion o decodificacion mas alla de la propia arquitectura MoE.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Tool calling y function calling estructurado, con soporte de plantillas Jinja en llama.cpp (`--jinja`).
- Orquestacion de agentes multi-paso y encadenamiento de herramientas mediante MCP.
- Ejecucion de tareas con bases de datos SQLite (evaluado en Live-SQLite con 82,00%).
- Razonamiento orientado a agentes y seleccion de herramientas (BFCL Live 79,18%).
- Capacidades multilingues segun la model card, aunque el enfasis declarado es el ingles.
- Compatibilidad con endpoints estilo OpenAI a traves de `llama-server`.

## Casos de uso

- Agente de atencion al cliente con herramientas: el modelo puede decidir que API invocar (consultas de pedidos, devoluciones, estado de cuenta) gracias a su entrenamiento en function calling y su soporte de MCP, manteniendo conversaciones multi-turno.
- Automatizacion de flujos con MCP: integracion como planificador central en un servidor MCP que expone varias herramientas (ficheros, busqueda, bases de datos) y requiere seleccionar y encadenar llamadas de forma fiable.
- Asistente de consulta sobre bases de datos: generar y ejecutar SQL sobre SQLite en tareas de analisis, apoyado en el rendimiento declarado en Live-SQLite (82,00%).
- Despliegue local en estaciones de trabajo: con la cuantizacion Q4_K_M (16 GB) cabe en equipos con 24-32 GB de RAM o Apple Silicon, lo que permite prototipar agentes sin GPU dedicada de datacenter.
- Backend de agentes en pipelines de CI/CD: servir el modelo con `llama-server` en modo compatible con OpenAI para que herramientas internas lo consuman como endpoint estandar.
- Evaluacion y experimentacion de agentes: usar las suites reportadas (BFCL Live, PrismMCP-Test) como referencia para comparar configuraciones de prompting y plantillas de herramientas.
- Prototipado rapido con Ollama: ejecutar `ollama run hf.co/...` para validar flujos de tool calling antes de invertir en infraestructura.

## Benchmarks y rendimiento

Datos reportados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Resultado | Comparacion con base |
|---|---|---|
| Macro 4 suites (5.377 tareas) | 77,35% | +3,12 pts |
| PrismMCP-Test (OOD) | 55,94% | +9,96 pts, -34% tokens |
| BFCL Live | 79,18% | +1,12 pts, -44% tokens |
| Live-SQLite | 82,00% | +2,60 pts |

No se han publicado en la informacion disponible resultados de benchmarks clasicos como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/RAM estimada: 16 GB para Q4_K_M, 18 GB para Q5_K_M.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB (RTX 3090, RTX 4090) para Q4_K_M, y en equipos Apple Silicon con memoria unificada de 24-32 GB.
- GPU de datacenter (A100, H100) no necesarias, aunque permiten mayor contexto y concurrencia.
- Despliegue: llama.cpp (`llama-server`), Ollama, y cualquier runtime compatible con GGUF.
- Contexto de ejemplo en el quickstart: 16.384 tokens (`--ctx-size 16384`).
- Latencia y throughput: no disponibles de forma numerica; el autor destaca velocidad de "4B activos".

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismAgent (este) | 25,2B | ~4B | no disponible | Apache-2.0 | GGUF |
| Gemma-4-26B-A4B-IT (base) | 25,2B | ~4B | no disponible | Apache-2.0 | safetensors/GGUF |
| Alternativas de agentes de ~7-8B densos | ~7-8B | ~7-8B | no disponible | variable | GGUF |

No se dispone en la informacion proporcionada de cifras comparativas verificables frente a otros modelos de agentes; la comparacion con el modelo base se limita a las diferencias reportadas en la seccion de benchmarks.

## Limitaciones y advertencias

- Los benchmarks son reportados por el autor y no han sido verificados de forma independiente.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en cadenas de herramientas largas.
- El enfasis linguistico declarado es el ingles; el rendimiento en castellano no esta cuantificado.
- La longitud de contexto real no se especifica en la model card; el ejemplo usa 16.384 tokens.
- Aunque la licencia es Apache-2.0, conviene revisar los terminos del modelo base de Google antes de uso comercial.
- El ajuste fino esta orientado a agentes; para tareas generativas generales puede no superar al modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion de la comunidad es practicamente nula.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismAgent-GGUF
- Modelo base ajustado (BF16): https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismAgent
- Coleccion de cuantizaciones GGUF de Flintglass: https://huggingface.co/collections/flintglass/flintglass-gguf-quantizations-llamacpp-ollama-6b0df222b79effee35bee9a6
