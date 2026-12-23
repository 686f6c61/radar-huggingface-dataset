# goodmai/Nanbeige4.3-3B-PV-MACaQ-4bit-Affine-MLX

## Resumen

Nanbeige4.3-3B-PV-MACaQ-4bit-Affine-MLX es una cuantizacion de 4 bits en formato MLX del modelo base Nanbeige/Nanbeige4.3-3B, publicada por el usuario goodmai. El checkpoint esta disenado especificamente para ejecutarse en Apple Silicon mediante el stack Basalt (Swift 6.4 / MLX), una herramienta que expone endpoints compatibles con OpenAI, Anthropic y MCP.

La relevancia de esta publicacion reside en su metodo de cuantizacion: PV-MACaQ con 4 bits para expertos y capas densas, `group_size=64` y `hadamard_block=64`, con un SQNR medio de 21,67 dB medido sobre 154 modulos PV-MACaQ. El checkpoint ocupa 2,60 GB en disco, lo que lo hace viable en equipos Mac con memoria unificada moderada.

No obstante, la informacion disponible es muy limitada: no se documentan la arquitectura del modelo base, el contexto, los idiomas, la licencia ni los datos de entrenamiento. Esta ficha refleja unicamente lo verificable en la model card y los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Nanbeige4.3-3B; cuantizacion MLX con modulos PV-MACaQ) |
| Parametros totales | no disponible (el nombre del modelo base sugiere 3B, sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (expertos y densas), `group_size=64`, `hadamard_block=64`, afin (Affine) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card indica que cada repositorio lleva su propia licencia de pesos) |
| Formato de pesos | safetensors (MLX), 2,60 GB en el repositorio |
| Libreria | mlx |
| SQNR medio | 21,67 dB sobre 154 modulos PV-MACaQ |
| Modelo base | Nanbeige/Nanbeige4.3-3B |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base Nanbeige4.3-3B ni sobre su proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO). La model card unicamente describe el proceso de cuantizacion aplicado: PV-MACaQ en 4 bits para expertos y capas densas, con `group_size=64` y `hadamard_block=64`, lo que sugiere el uso de transformadas de Hadamard por bloques para reducir el error de cuantizacion.

El resultado reportado es un SQNR medio de 21,67 dB evaluado sobre 154 modulos PV-MACaQ, y un tamano total de checkpoint de 2,60 GB. No se detalla el metodo de calibracion ni los datos utilizados para la cuantizacion.

## Capacidades

- Generacion de texto: no disponible (no se documentan capacidades especificas del modelo base).
- Razonamiento, codigo y matematicas: no disponible.
- Soporte de tool calling / function calling: no documentado en el modelo; el servidor Basalt expone endpoints compatibles con OpenAI y Anthropic, pero no se confirma que el modelo tenga entrenamiento especifico para tool calling.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.
- Integracion con MCP: el servidor Basalt soporta MCP (`basalt serve --mcp`), aunque esto es una capacidad del servidor, no del modelo.

## Casos de uso

- Inferencia local en Mac Apple Silicon: el checkpoint esta pensado para ejecutarse con Basalt en equipos Mac, permitiendo servir el modelo sin GPU dedicada gracias al backend MLX y a un tamano de 2,60 GB.
- Servidor local compatible con OpenAI: mediante `basalt serve --model ... --rest` se expone una API `/v1/*` que permite integrar el modelo en aplicaciones existentes que ya usan el formato OpenAI.
- Integracion con clientes Anthropic: el endpoint `/v1/messages` permite conectar herramientas y SDKs disenados para la API de Anthropic sin cambiar el codigo cliente.
- Orquestacion de agentes via MCP: el modo `basalt serve --mcp` habilita la exposicion del modelo como servidor MCP, util para integrarlo en flujos de agentes que consumen herramientas mediante dicho protocolo.
- Prototipado y pruebas en portatil: al ocupar 2,60 GB, el modelo puede cargarse en Mac con memoria unificada moderada para experimentar con prompts y evaluar la calidad de la cuantizacion PV-MACaQ.
- Evaluacion de metodos de cuantizacion: el SQNR de 21,67 dB sobre 154 modulos permite comparar PV-MACaQ frente a otras tecnicas de cuantizacion 4-bit en MLX sobre el mismo modelo base.
- Despliegue en entornos con restricciones de red: al ejecutarse en local, evita el envio de datos a APIs externas, adecuado para entornos con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es el SQNR medio de 21,67 dB sobre 154 modulos PV-MACaQ, que mide la fidelidad de la cuantizacion respecto al modelo original, no la calidad de las respuestas.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint pesa 2,60 GB; se requiere memoria adicional para el runtime MLX, KV cache y overhead del servidor. No se proporcionan cifras oficiales.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con MLX. No se mencionan GPU NVIDIA ni AMD.
- Compatibilidad con GPU de consumo: si, en equipos Mac con memoria unificada suficiente para cargar 2,60 GB de pesos mas el overhead de inferencia. No se especifica el minimo exacto.
- Opciones de despliegue: Basalt (v0.23.0) con `basalt serve`, que expone endpoints OpenAI (`/v1/*`), Anthropic (`/v1/messages`) y MCP (`--mcp`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion suficiente para comparar este checkpoint con alternativas concretas. El modelo base Nanbeige/Nanbeige4.3-3B no aparece documentado en la informacion proporcionada, y no se conocen otros checkpoints MLX PV-MACaQ del mismo modelo base con datos publicados. No disponible.

## Limitaciones y advertencias

- Informacion muy escasa: no se documentan arquitectura, contexto, idiomas, licencia ni datos de entrenamiento del modelo base.
- Licencia no disponible: la model card advierte de que cada repositorio lleva su propia licencia de pesos; antes de uso comercial es imprescindible consultar la licencia del modelo base Nanbeige/Nanbeige4.3-3B.
- Cuantizacion con perdida: el SQNR medio de 21,67 dB implica una degradacion respecto al modelo original; no se han publicado evaluaciones de calidad de generacion tras la cuantizacion.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos: no documentados.
- Restriccion de plataforma: el checkpoint esta en formato MLX y depende de Basalt; no es directamente utilizable en entornos NVIDIA ni con stacks como vLLM o llama.cpp.
- Popularidad muy baja: 63 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria.
- Parametros sin verificar: Hugging Face advierte de que el recuento de parametros no esta verificado; el tamano "3B" procede del nombre del modelo base y no debe tomarse como dato confirmado.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/Nanbeige4.3-3B-PV-MACaQ-4bit-Affine-MLX
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Basalt v0.23.0 (GitHub): https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Agent Index (llms.txt): https://bas-alt.vercel.app/llms.txt
- ModelScope Index: https://www.modelscope.ai/models/goodmai/Basalt
- 1-Click Launcher: https://goodmai-run-with-basalt.static.hf.space/
