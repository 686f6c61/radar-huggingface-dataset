# goodmai/cellgemma-e4b-PV-MACaQ-4bit-Affine-MLX

## Resumen

`goodmai/cellgemma-e4b-PV-MACaQ-4bit-Affine-MLX` es un checkpoint cuantizado en formato MLX del modelo base `google/cellgemma-e4b`, publicado por el usuario goodmai. Se trata de una conversión de pesos orientada a ejecución local en Apple Silicon, generada con el toolkit `basalt` del mismo autor y la técnica de cuantización PV-MACaQ (4 bits en expertos y en capas densas, con `group_size=64` y `hadamard_block=64`).

El interés del checkpoint es práctico: permite ejecutar en hardware Apple Silicon una versión de 6,23 GB del modelo base, con una calidad de cuantización documentada mediante una SQNR media de 21,65 dB sobre 343 módulos PV-MACaQ. La model card no aporta información sobre arquitectura interna, datos de entrenamiento, benchmarks ni licencia de los pesos.

La relevancia es limitada y de nicho: el repositorio acumula 52 descargas y 0 likes, y su utilidad depende de disponer del runtime Basalt o de MLX en macOS con chip de la serie M. No hay evidencia publicada de rendimiento comparativo frente a otras cuantizaciones del mismo modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tag `gemma4_text` en el modelo base) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit en expertos y 4-bit en capas densas (`group_size=64`, `hadamard_block=64`), formato MLX affine |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card indica que cada repositorio de modelo lleva su propia licencia de pesos) |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |
| Tamano del checkpoint | 6,23 GB (tamano del repo en Hugging Face: 7,2 GB) |
| Modelo base | google/cellgemma-e4b |
| Metrica de cuantizacion | SQNR media de 21,65 dB en 343 modulos PV-MACaQ |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base `google/cellgemma-e4b` en la documentacion proporcionada. El tag `gemma4_text` sugiere que deriva de la familia Gemma 4 en su variante de texto, y la nomenclatura "e4b" apunta a una configuracion de tipo mixture-of-experts, pero no hay confirmacion explicita en la informacion disponible. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica documentada corresponde a la cuantizacion: el checkpoint aplica PV-MACaQ con 4 bits tanto en los modulos de expertos como en las capas densas, usando un tamano de grupo de 64 y bloques Hadamard de 64. El autor reporta una SQNR media de 21,65 dB medida sobre 343 modulos, lo que da una referencia objetiva del error de cuantizacion introducido. El proceso se realiza con el toolkit `basalt` (v0.23.0), desarrollado en Swift 6.4 sobre MLX para Apple Silicon.

## Capacidades

- Generacion de texto en el modelo base (capacidades concretas no documentadas en la model card).
- Ejecucion local en Apple Silicon mediante MLX y el runtime Basalt.
- Servidor compatible con la API de OpenAI (`/v1/*`), la API de Anthropic (`/v1/messages`) y MCP (`basalt serve --mcp`).
- Soporte de tool calling y agentes a traves de la capa de servidor Basalt (no se documentan capacidades nativas del modelo).
- Capacidades multilingues: no disponibles.
- Modo de razonamiento extendido, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con chip de la serie M: el checkpoint de 6,23 GB en 4 bits esta pensado para ejecutarse en memoria unificada de Apple Silicon mediante MLX, sin necesidad de GPU dedicada ni de conexion a la nube.
- Sustitucion de API en desarrollo: el servidor Basalt expone endpoints compatibles con OpenAI y Anthropic, por lo que se puede apuntar un cliente existente a `localhost` y probar flujos de agentes sin cambiar el codigo de integracion.
- Prototipado de agentes con MCP: el flag `--mcp` permite conectar herramientas externas mediante Model Context Protocol, util para validar pipelines de agentes en local antes de desplegarlos.
- Evaluacion de cuantizacion: con una SQNR media documentada de 21,65 dB, el checkpoint sirve como referencia para comparar tecnicas de cuantizacion (PV-MACaQ frente a otras) sobre el mismo modelo base.
- Procesamiento de datos sensibles en local: al ejecutarse integramente en el equipo del usuario, es adecuado para tareas donde no se permite enviar texto a servicios externos.
- Pruebas de integracion continua en runners macOS: el formato MLX y el servidor REST permiten levantar el modelo en un runner con Apple Silicon para tests de humo de aplicaciones que consumen APIs de LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es la SQNR media de cuantizacion (21,65 dB sobre 343 modulos PV-MACaQ), que mide fidelidad de pesos, no calidad de generacion.

## Requisitos de hardware

- VRAM/memoria unificada: el checkpoint ocupa 6,23 GB en disco; en inferencia se necesita memoria adicional para el contexto y el runtime, por lo que conviene disponer de al menos 16 GB de memoria unificada en Apple Silicon.
- GPU: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No hay soporte documentado para GPU NVIDIA o AMD.
- GPU de consumo: cabe en Mac con 16 GB o mas de memoria unificada; no aplica a RTX 4090 ni similares porque el formato es MLX.
- Despliegue: runtime Basalt (`basalt serve --model goodmai/cellgemma-e4b-PV-MACaQ-4bit-Affine-MLX --rest`), con soporte de OpenAI, Anthropic y MCP. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| goodmai/cellgemma-e4b-PV-MACaQ-4bit-Affine-MLX | no disponible | no disponible | 4-bit MLX affine (PV-MACaQ) | no disponible | Apple Silicon (MLX/Basalt) |
| google/cellgemma-e4b (base) | no disponible | no disponible | pesos originales | no disponible | multiplataforma |
| Otras cuantizaciones MLX del mismo base | no disponible | no disponible | no disponible | no disponible | Apple Silicon |

No se dispone de datos suficientes para comparar parametros, contexto o rendimiento frente a alternativas concretas.

## Limitaciones y advertencias

- La licencia de los pesos no esta indicada en el repositorio; la model card remite a la licencia del modelo base, que tampoco se detalla en la informacion disponible. Antes de un uso comercial hay que verificar la licencia de `google/cellgemma-e4b`.
- La cuantizacion a 4 bits introduce error respecto al modelo base; la SQNR media de 21,65 dB cuantifica ese error, pero no se han publicado evaluaciones de calidad de generacion tras la cuantizacion.
- El checkpoint solo es ejecutable en Apple Silicon con MLX; no hay pesos GGUF ni safetensors estandar para otras plataformas.
- El repositorio tiene 52 descargas y 0 likes, sin evidencia de uso en produccion ni de validacion independiente.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto efectiva.
- El recuento de parametros no esta verificado y no debe usarse para inferir el tamano real del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/goodmai/cellgemma-e4b-PV-MACaQ-4bit-Affine-MLX
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Basalt v0.23.0 (GitHub): https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Agent Index (`llms.txt`): https://bas-alt.vercel.app/llms.txt
- ModelScope Index (`goodmai/Basalt`): https://www.modelscope.ai/models/goodmai/Basalt
- 1-Click Launcher: https://goodmai-run-with-basalt.static.hf.space/
