# goodmai/flung-8b-PV-MACaQ-4bit-Affine-MLX

## Resumen

`goodmai/flung-8b-PV-MACaQ-4bit-Affine-MLX` es un checkpoint cuantizado en formato MLX del modelo base `black-forest-labs/flung-8b`, publicado por el usuario `goodmai` para su ejecucion en Apple Silicon mediante el runtime `goodmai/basalt`. Se trata de una cuantizacion de 4 bits (tanto en capas densas como en expertos) aplicada con la tecnica propietaria PV-MACaQ, que emplea `group_size=64` y `hadamard_block=64` para reducir el error de cuantizacion, consiguiendo una SQNR media de 21,69 dB sobre 136 modulos.

El checkpoint ocupa 9,22 GB en disco y esta pensado para inferencia local en equipos con chips Apple (M-series), donde MLX aprovecha la memoria unificada. La relevancia actual reside en que permite ejecutar un modelo de 8B parametros en hardware de consumo Apple sin salir del ecosistema nativo, con servidores compatibles con APIs OpenAI, Anthropic y MCP a traves de Basalt.

La informacion disponible sobre el modelo base es muy limitada: no se publican datos de licencia, idiomas, arquitectura detallada ni benchmarks en la model card. Esta ficha documenta exclusivamente lo verificable a partir de los metadatos y el README proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base `black-forest-labs/flung-8b`; la cuantizacion PV-MACaQ menciona "expertos" y "densas", lo que sugiere arquitectura MoE, sin confirmar) |
| Parametros totales | No disponible (el nombre indica 8B, dato no verificado en la informacion) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits en expertos y 4 bits en capas densas; `group_size=64`, `hadamard_block=64` (PV-MACaQ Affine) |
| Idiomas soportados | No disponible |
| Licencia | No disponible (el README indica que cada repositorio de modelo lleva su propia licencia de pesos) |
| Formato de pesos | MLX safetensors (`library_name: mlx`, tags `safetensors`, `mlx`) |

Datos adicionales verificables: tamano del repositorio 9,2 GB; SQNR media de 21,69 dB sobre 136 modulos PV-MACaQ; 59 descargas; 0 likes; creado el 2026-12-11 y actualizado el 2026-12-22.

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base `black-forest-labs/flung-8b` ni sobre su proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). La model card del checkpoint cuantizado no incluye estos datos.

La unica informacion tecnica relevante es el esquema de cuantizacion: PV-MACaQ con precision de 4 bits en expertos y capas densas, `group_size=64` y `hadamard_block=64`. El uso de bloques de Hadamard sugiere una rotacion ortogonal previa a la cuantizacion para reducir valores atipicos y mejorar la fidelidad de reconstruccion, lo que se refleja en la SQNR media reportada de 21,69 dB. La mencion a "expertos" indica que el modelo base probablemente emplea una arquitectura de mezcla de expertos (MoE), aunque no se confirma en la documentacion disponible.

## Capacidades

No se documentan capacidades especificas del modelo en la informacion proporcionada. A partir de los metadatos y del runtime asociado se puede afirmar lo siguiente:

- Inferencia local en Apple Silicon mediante MLX (requiere el runtime Basalt, Swift 6.4 / MLX).
- Exposicion de API compatible con OpenAI (`/v1/*`), Anthropic (`/v1/messages`) y MCP (`basalt serve --mcp`).
- Generacion de texto: asumible por tratarse de un modelo de lenguaje, aunque no se detallan tareas concretas.
- Soporte de tool calling, agentes, razonamiento multi-paso, vision, audio o modo thinking: no disponible en la informacion.

## Casos de uso

- Asistente local en macOS: desplegar el modelo con `basalt serve --model goodmai/flung-8b-PV-MACaQ-4bit-Affine-MLX --rest` para servir peticiones en local a traves de la API compatible con OpenAI, sin enviar datos a la nube.
- Integracion con clientes Anthropic: al exponer `/v1/messages`, puede conectarse a herramientas que esperan el formato de la API de Anthropic sin adaptadores adicionales.
- Orquestacion de agentes via MCP: el flag `--mcp` permite exponer el modelo como servidor MCP para que otros agentes o IDEs lo invoquen como herramienta.
- Prototipado en portatiles Apple: con 9,22 GB de pesos en 4 bits, cabe en equipos con memoria unificada de 16 GB o superior, facilitando pruebas de modelos de 8B sin GPU dedicada.
- Investigacion sobre cuantizacion: el checkpoint sirve como referencia para evaluar el impacto de PV-MACaQ (SQNR 21,69 dB) frente a otras tecnicas de cuantizacion de 4 bits en MLX.
- Entornos con requisitos de privacidad: al ejecutarse completamente en local en Apple Silicon, es adecuado para prototipos donde no se permite enviar prompts a servicios externos.
- Evaluacion comparativa de runtimes: util para comparar el rendimiento de Basalt frente a llama.cpp u Ollama en el mismo hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato cuantitativo de calidad es la SQNR media de 21,69 dB sobre 136 modulos PV-MACaQ, que mide la fidelidad de la cuantizacion respecto al modelo original, no el rendimiento en tareas.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint pesa 9,22 GB; se recomienda al menos 16 GB de memoria unificada en Apple Silicon para dejar margen a la cache KV y al runtime.
- GPU recomendadas: chips Apple M-series (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No esta disenado para GPU NVIDIA o AMD, ya que usa MLX.
- Cabe en GPU de consumo: si, en equipos Apple con 16 GB o mas de memoria unificada.
- Opciones de despliegue: Basalt v0.23.0 (`basalt serve --model ... --rest` y `--mcp`), runtime Swift 6.4 / MLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparativa rigurosa. Como referencia estructural, el checkpoint deriva de `black-forest-labs/flung-8b` (8B parametros segun el nombre) y compite en el nicho de modelos cuantizados para Apple Silicon, pero no se dispone de cifras de alternativas en esta busqueda.

## Limitaciones y advertencias

- Licencia no disponible: el README advierte explicitamente de que cada repositorio de modelo lleva su propia licencia de pesos; antes de uso comercial debe verificarse la licencia de `black-forest-labs/flung-8b`.
- Sin datos de idiomas: no se puede confirmar soporte de castellano ni de otros idiomas.
- Sin benchmarks: no hay evidencia publicada de calidad en tareas de razonamiento, codigo o matematicas.
- Dependencia de ecosistema: requiere Apple Silicon y el runtime Basalt; no es portable a GPU NVIDIA/AMD sin reconversion.
- Cuantizacion de 4 bits: la SQNR de 21,69 dB implica una perdida de fidelidad respecto al modelo original que puede afectar a tareas sensibles.
- Modelo poco validado: 59 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no disponibles.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse el tamano real a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/flung-8b-PV-MACaQ-4bit-Affine-MLX
- Modelo base: https://huggingface.co/black-forest-labs/flung-8b
- Basalt v0.23.0 (GitHub): https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Agent Index (`llms.txt`): https://bas-alt.vercel.app/llms.txt
- ModelScope Index: https://www.modelscope.ai/models/goodmai/Basalt
- 1-Click Launcher: https://goodmai-run-with-basalt.static.hf.space/
