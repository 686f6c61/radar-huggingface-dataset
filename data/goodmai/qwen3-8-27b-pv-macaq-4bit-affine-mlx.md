# goodmai/Qwen3.8-27B-PV-MACaQ-4bit-Affine-MLX

## Resumen

Qwen3.8-27B-PV-MACaQ-4bit-Affine-MLX es una cuantizacion en 4 bits del modelo Qwen/Qwen3.8-27B realizada por el usuario goodmai, publicada en Hugging Face el 20 de noviembre de 2026. La cuantizacion emplea una tecnica propia denominada PV-MACaQ (rotacion Walsh-Hadamard por bloques de 64, pre_scale optimo y pulido con clip/V-step) y se distribuye en formato MLX para Apple Silicon. El modelo base es un modelo de 27.000 millones de parametros de la familia Qwen3.8, con soporte multimodal (incluye modulos de vision).

El objetivo practico es permitir la ejecucion de un modelo de 27B en Macs de Apple Silicon con 24 GB de memoria unificada, algo inviable con los pesos en BF16. El repositorio ocupa 16,1 GB distribuido en 4 shards, y el autor reporta una mejora de SQNR medio respecto a la cuantizacion RTN de 4 bits de 20,61 dB a 21,59 dB (reduccion del error cuadratico medio del 19,5%). La ficha se dirige a desarrolladores que evaluan opciones locales de inferencia en macOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8) con modulos de vision; cuantizacion MLX 4-bit affine PV-MACaQ |
| Parametros totales | 27.000 millones (segun nombre del modelo base Qwen/Qwen3.8-27B; recuento no verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit affine PV-MACaQ (bloque g64, H64 Walsh-Hadamard) en backbone, embed_tokens y lm_head; BF16 en vision, norms y conv1d |
| Idiomas soportados | No disponible |
| Licencia | No disponible (el autor remite a la licencia de los pesos del repositorio base) |
| Formato de pesos | safetensors (MLX), 4 shards, 16,06 GB |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del Qwen/Qwen3.8-27B, aplicada a partir de la version de 8 bits de mlx-community (mlx-community/Qwen3.8-27B-8bit). La tecnica PV-MACaQ combina una rotacion Walsh-Hadamard por bloques de 64 elementos y dimension H=64 con un `pre_scale` optimo por bloque y un paso de pulido con clip/V-step. Se cuantizaron 496 modulos 4-bit affine PV-MACaQ g64 H64 en el backbone, mas 2 modulos 4-bit affine g64 (embed_tokens y lm_head); otros 686 modulos (vision, norms, conv1d) se mantienen en BF16.

No se dispone de informacion sobre los datos de entrenamiento del modelo base, el numero de tokens, la composicion del dataset ni si se aplico RLHF o DPO. Tampoco se detallan innovaciones de inferencia como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en pipeline text-generation, orientado a conversacion.
- Incluye modulos de vision en BF16, lo que apunta a capacidad de comprension de imagenes en el modelo base; el detalle de tareas de vision no esta documentado en la ficha.
- Soporte de funcionamiento local en Apple Silicon via MLX/Basalt, con API compatible OpenAI (`/v1/*`), Anthropic (`/v1/messages`) y MCP (`basalt serve --mcp`).
- Servidor local con soporte de MCP y cache de prompt configurable (`--kv-bits 4`, `--prompt-cache-mb 0`).
- No se documentan capacidades especificas de tool calling, agentes, modo razonamiento o multilingue; no disponibles.

## Casos de uso

- Asistente conversacional local en Mac de 24 GB: el modelo cabe en memoria unificada en 16 GB, permitiendo ejecutar un 27B sin GPU dedicada a traves de `basalt serve`.
- Integracion con clientes que hablan el protocolo OpenAI o Anthropic: el servidor Basalt expone `/v1/*` y `/v1/messages`, de modo que aplicaciones existentes pueden conectarse cambiando la URL base.
- Orquestacion de herramientas via MCP: `basalt serve --mcp` permite conectar el modelo a servidores MCP para flujos de agentes locales.
- Prototipado y evaluacion de tecnicas de cuantizacion: la ficha reporta SQNR y MSE frente a RTN, util para comparar esquemas 4-bit en MLX.
- Procesamiento de documentos con imagenes en local: la preservacion de los modulos de vision en BF16 permite tareas multimodales sin subir datos a servicios en la nube.
- Uso educativo o de investigacion en entornos sin acceso a GPU NVIDIA: la cuantizacion MLX habilita experimentos con un 27B en hardware de consumo Apple.
- Despliegue de chat interno con control de datos: el servidor corre en local con cache de prompt gestionable, util para politicas de privacidad estrictas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

| Metrica | RTN 4-bit | PV-MACaQ 4-bit |
|---|---|---|
| SQNR medio (vs 8-bit) | 20,61 dB | 21,59 dB |
| MSE | Referencia | -19,5% |

## Requisitos de hardware

- VRAM/memoria unificada estimada: alrededor de 16,1 GB para los pesos en 4 bits, con margen adicional para KV cache y overhead; el autor lo indica para Macs Apple Silicon de 24 GB.
- GPU recomendadas: Apple Silicon con 24 GB o mas de memoria unificada (M-series). No se indican recomendaciones para A100, H100 ni RTX 4090.
- Cabe en Macs de 24 GB; no se confirma compatibilidad con GPUs de consumo NVIDIA.
- Opciones de despliegue: Basalt (Swift 6.4 / MLX), lanzado con `basalt serve --model goodmai/Qwen3.8-27B-PV-MACaQ-4bit-Affine-MLX --kv-bits 4 --prompt-cache-mb 0 --wired-limit --rest`. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| goodmai/Qwen3.8-27B-PV-MACaQ-4bit-Affine-MLX | 27B (no verificado) | No disponible | No disponible | MLX 4-bit, 16,06 GB | Cuantizacion PV-MACaQ 4-bit |
| mlx-community/Qwen3.8-27B-8bit | 27B | No disponible | No disponible | MLX 8-bit | Origen de la cuantizacion, mayor tamano |
| Qwen/Qwen3.8-27B | 27B | No disponible | No disponible | safetensors | Modelo base original |

## Limitaciones y advertencias

- La cuantizacion 4-bit degrada la fidelidad numerica respecto a 8-bit: SQNR medio de 21,59 dB frente a 20,61 dB de RTN, pero por debajo de una representacion de mayor precision.
- La licencia de los pesos no esta declarada en la ficha del repositorio; el autor remite a la licencia del modelo base. Verificar antes de uso comercial.
- El recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.
- No se documentan idiomas soportados, longitud de contexto, sesgos ni tasas de alucinacion.
- Dependencia de Basalt y de MLX limita el despliegue a Apple Silicon; no se documentan alternativas para GPU NVIDIA.
- El formato MLX safetensors no es directamente portable a otros runtimes (llama.cpp, vLLM).
- Repositorio con apenas 46 descargas y 0 likes; madurez de la publicacion y soporte limitados.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/Qwen3.8-27B-PV-MACaQ-4bit-Affine-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Version 8-bit de origen: https://huggingface.co/mlx-community/Qwen3.8-27B-8bit
- Repositorio Basalt: https://github.com/goodmai/basalt
- Release Basalt v0.23.0: https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Agent Index (llms.txt): https://bas-alt.vercel.app/llms.txt
- ModelScope Index: https://www.modelscope.ai/models/goodmai/Basalt
- 1-Click Launcher: https://goodmai-run-with-basalt.static.hf.space/
