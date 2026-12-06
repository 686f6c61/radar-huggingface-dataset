# flintglass/Gemma-4-31B-PrismAgent-GGUF

## Resumen

Flintglass Gemma-4-31B-PrismAgent es un ajuste fino de `google/gemma-4-31b-it` desarrollado por Flintglass Labs, especializado en tool calling, function calling y uso de agentes con el protocolo MCP (Model Context Protocol). El modelo parte de la base instructiva de Google Gemma 4 de 31B (30.697.345.596 parametros reales segun safetensors) y se distribuye bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

La version documentada aqui es la cuantizacion GGUF publicada por el mismo autor para su uso con llama.cpp y Ollama, con dos variantes disponibles: Q4_K_M (18 GB) y Q5_K_M (21 GB). El modelo esta disenado para entornos de agentes donde la precision en la generacion de JSON, la seleccion de herramientas y las cadenas multi-paso son criticas, y el autor reporta mejoras medibles frente al modelo base en cuatro suites de evaluacion agregadas.

Su relevancia actual reside en que combina un tamano manejable (31B) con un enfoque especifico en tool use y MCP, un area donde muchos modelos genericos rinden por debajo de lo esperado en produccion. El autor declara un 79,15% de macro media en 5.377 tareas, con mejoras de hasta 16,70 puntos en pruebas fuera de distribucion y una reduccion del 36% en tokens generados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-31b-it); detalles internos no disponibles |
| Parametros totales | 30.697.345.596 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de quickstart usa `--ctx-size 16384` |
| Tipos de cuantizacion | Q4_K_M (18 GB), Q5_K_M (21 GB) |
| Idiomas soportados | en, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors para el modelo base BF16) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del instructivo `google/gemma-4-31b-it` de Google, por lo que hereda la arquitectura transformer de la familia Gemma 4. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens utilizados ni si se emplearon tecnicas de RLHF o DPO; unicamente se indica que el ajuste esta orientado a tool calling, function calling y agentes MCP.

La innovacion principal declarada es el enfoque de entrenamiento sobre tareas de agente: el autor reporta una mejora de 5,72 puntos en la macro media de cuatro suites (5.377 tareas) respecto al modelo base, y mejoras especificas de 2,96 puntos en BFCL Live, 4,40 puntos en Live-SQLite y 16,70 puntos en el conjunto fuera de distribucion PrismMCP-Test. Tambien se menciona una reduccion del 36% en tokens generados, lo que sugiere una optimizacion de la verbosidad en las respuestas de agente. No se especifican detalles sobre decodificacion especulativa, atencion lineal ni otras innovaciones arquitectonicas.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Tool calling y function calling nativo, con soporte para el protocolo MCP.
- Generacion de JSON conforme a esquema (el autor reporta 94,80% en JSON-Schema).
- Razonamiento multi-paso orientado a agentes.
- Ejecucion de tareas sobre bases de datos SQLite (83,50% en Live-SQLite).
- Capacidades multilingues (etiqueta `multilingual`), aunque el idioma principal declarado es ingles.
- Compatible con servidores OpenAI-compatible via `llama-server` y con Ollama.

## Casos de uso

- Agentes MCP en produccion: el modelo esta entrenado especificamente para el protocolo MCP, por lo que puede integrarse como cerebro de un agente que invoca servidores MCP para acceder a herramientas externas, con la ventaja de reducir tokens generados un 36% segun el autor.
- Automatizacion de consultas a bases de datos: con un 83,50% en Live-SQLite, es adecuado para pipelines que traducen lenguaje natural a SQL y ejecutan consultas sobre SQLite en entornos de analitica interna.
- Integracion en pipelines CI/CD con function calling: la alta precision en JSON-Schema (94,80%) permite usarlo para generar payloads estructurados que alimenten APIs o scripts de despliegue sin post-procesado fragil.
- Atencion al cliente con herramientas: su capacidad de tool calling permite conectarlo a sistemas de ticketing, CRM o busqueda interna para resolver consultas que requieren acciones, no solo texto.
- Despliegue local en estaciones de trabajo: la cuantizacion Q4_K_M (18 GB) cabe en GPUs consumer de 24 GB o en Apple Silicon con memoria unificada de 24-32 GB, lo que facilita prototipado sin infraestructura cloud.
- Evaluacion de agentes y benchmarking interno: las suites reportadas (BFCL Live, PrismMCP-Test, Live-SQLite, JSON-Schema) sirven como referencia para comparar el rendimiento de agentes propios frente a este modelo.

## Benchmarks y rendimiento

| Benchmark | Resultado | Diferencia vs base | Notas |
|---|---:|---:|---|
| Macro 4 suites (5.377 tareas) | 79,15% | +5,72 pts | Media agregada |
| PrismMCP-Test (OOD) | 57,78% | +16,70 pts | 5 de 5 aciertos; -36% tokens |
| BFCL Live | 80,52% | +2,96 pts | -36% tokens |
| Live-SQLite | 83,50% | +4,40 pts | — |
| JSON-Schema | 94,80% | no disponible | — |

Los datos proceden de la model card del autor; no se han verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada: 18 GB para Q4_K_M, 21 GB para Q5_K_M (mas overhead de contexto y KV cache).
- GPU recomendadas: A100 40/80 GB, H100, L40S, RTX 4090 (24 GB) para Q4_K_M; RTX A6000 (48 GB) o GPUs de 32 GB o mas para Q5_K_M.
- Cabe en GPU consumer: si, RTX 4090 (24 GB) con Q4_K_M; en Apple Silicon con memoria unificada de 24-32 GB.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja`), Ollama (`ollama run hf.co/...`), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles; el autor solo indica una reduccion del 36% en tokens generados en tareas de agente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flintglass Gemma-4-31B-PrismAgent | 30,7B | no disponible | Tool calling / MCP | Apache-2.0 | GGUF en HF |
| google/gemma-4-31b-it (base) | ~31B | no disponible | Instructivo general | Gemma terms (no disponible en esta ficha) | HF |
| Alternativas de 30-34B para agentes | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con modelos de la misma categoria distintos del base.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluaciones de seguridad; se desconoce el comportamiento en dominios sensibles.
- Riesgo de alucinacion inherente a modelos de 31B; las cifras de benchmarks no garantizan fiabilidad en produccion sin validacion propia.
- El idioma principal declarado es ingles; el rendimiento en castellano no esta medido.
- La longitud de contexto no se especifica en la model card; el ejemplo de quickstart usa 16.384 tokens, pero no se confirma el maximo soportado.
- Los benchmarks son declarados por el autor y no se han verificado de forma independiente; el modelo tiene 0 descargas y 0 likes en el momento de la ficha.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base `google/gemma-4-31b-it` antes de un despliegue comercial.
- Las cuantizaciones GGUF pueden degradar ligeramente la precision en tareas de agente respecto al BF16; el autor no reporta metricas por cuantizacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-31B-PrismAgent-GGUF
- Modelo base BF16 y benchmarks completos: https://huggingface.co/flintglass/Gemma-4-31B-PrismAgent
- Modelo original de Google: https://huggingface.co/google/gemma-4-31b-it
- Coleccion de cuantizaciones Flintglass: https://huggingface.co/collections/flintglass/flintglass-gguf-quantizations-llamacpp-ollama-6b0df222b79effee35bee9a6
