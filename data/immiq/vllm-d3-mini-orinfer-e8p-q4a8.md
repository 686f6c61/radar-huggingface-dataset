# immiq/vllm-d3-mini-Orinfer-E8P-Q4A8

## Resumen

`vllm-d3-mini-Orinfer-E8P-Q4A8` es una version cuantizada del modelo `vllm-sr/d3-mini`, publicado por el usuario `immiq`. Se trata de un modelo de decision multimodal de tipo "system-one": en lugar de generar texto libre, evalua un estado (texto e imagenes opcionales) contra una serie de preguntas tipadas (`choice`, `noul`, `score`, `permutation_average`) y devuelve respuestas estructuradas. Su backbone es `Qwen/Qwen3.5-4B` combinado con un codificador de vision `qwen3_5_vision` y una cabeza de lectura de decision de 255 vias denominada `d3-code-readout-v1`.

La relevancia de esta publicacion es fundamentalmente de despliegue: esta empaquetada especificamente para **Jetson AGX Orin 64GB (CUDA SM87)** mediante el runtime propietario **Orinfer v0.5.5**, con cuantizacion mixta residual E8P Q4A8 y un consumo de memoria GPU de 2,46 GB en datos de solo lectura (3,24 GiB de asignacion total). El modelo esta disenado para ejecutarse sin generacion de texto, sin cache KV persistente y con reutilizacion de caracteristicas visuales entre peticiones, lo que reduce drasticamente la latencia frente a un pipeline generativo convencional.

La ficha se centra en lo que el autor documenta; muchos datos habituales (idiomas, parametros activos, benchmarks estandar) no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone transformer `Qwen/Qwen3.5-4B` + vision `qwen3_5_vision` + cabeza de decision de 255 vias (`d3-code-readout-v1`); atencion no causal completa sin cache KV persistente |
| Parametros totales | 4.539.265.536 (~4,54 mil millones), segun el recuento de pesos GPU registrados en la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens; capacidad de vision: 8.192 patches |
| Tipos de cuantizacion | E8P Q4A8 en dos etapas (coeficientes `[4, 1]`, rotacion signed-block128, beam-8) para proyecciones lineales de backbone y vision; W8A8 para proyecciones de salida de atencion y GDN; FP16/FP32 para layer norms y constantes; FP32 exacto para la cabeza de readout de 255 vias |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (5 shards, 2,46 GB / 2,29 GiB) con `config.json`, tokenizer, `decision_config.json` y `cache/model.json`; el paquete de ejecucion CUDA SM87 (cubins, bindings y codigo fuente) se distribuye por separado desde GitHub Releases |

## Arquitectura y entrenamiento

El modelo combina un backbone de lenguaje `Qwen/Qwen3.5-4B` con un codificador de vision `qwen3_5_vision` y una cabeza de lectura de decision de 255 vias (`orinfer.decision.readout.weight`, `[255, 2560]` en FP32 exacto). No es un modelo generativo: implementa la API tipada `/v1/systemone` con cuatro tipos de pregunta (`choice`, `noul`, `score`, `permutation_average`). La ejecucion usa CUDA Graphs empaquetados para multiples secuencias (`CudaGraphMode::Full`), reutilizacion de caracteristicas visuales en una sola pasada, cache LRU con clave SHA256 de caracteristicas de imagen entre peticiones, deduplicacion de prefijo compartido en capas causales 0-2 y atencion completa no causal sin cache KV persistente. El estado GDN compartido en FP32 se pone a cero en cada evaluacion.

La cuantizacion se aplica en dos etapas sobre los pesos BF16 originales: E8P Q4 residual con coeficientes `[4, 1]`, rotacion signed-block128 y codificacion beam-8, combinada con computo de activaciones INT8 (`int8_projection_swiz` para lotes grandes). Los tensores sensibles conservan una politica de precision mixta: proyecciones lineales de backbone y vision en E8P Q4A8 (`U32` empaquetado + escalas `F16`, con `in_proj_qkv_z` y `gate_up_proj` fusionados), proyecciones de salida de atencion y GDN en W8A8, layer norms y constantes de merger/rotary en FP16/FP32, y la cabeza de readout en FP32. La semilla de cuantizacion es `20261002`. El autor no documenta en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO o fases de alineacion.

## Capacidades

- Clasificacion zero-shot mediante preguntas tipadas: `choice` (elegir entre criterios), `noul` (si/no), `score` (puntuacion sobre una escala de criterios) y `permutation_average` (promedio sobre permutaciones).
- Evaluacion multimodal: acepta imagenes en un array `images` de nivel superior como data URLs base64, con reutilizacion de caracteristicas visuales entre preguntas de una misma peticion y cache entre peticiones.
- Decision estructurada sobre estados textuales: disenado para enrutado, comprobacion de condiciones y puntuacion de urgencia sin generar texto.
- Ejecucion de multiples preguntas por peticion sobre el mismo estado, reutilizando la codificacion visual y el prefijo causal.
- API HTTP compatible con `/v1/systemone` servida por Orinfer; no se documenta soporte de tool calling ni function calling.
- No se documentan capacidades de generacion de texto, razonamiento multi-paso generativo, codigo ni matematicas, ni un modo de pensamiento explicito.

## Casos de uso

- Enrutado de tickets de soporte: el modelo evalua el texto del ticket y las imagenes adjuntas contra criterios (`returns`, `billing`, `technical`) y devuelve la etiqueta de equipo responsable. Es adecuado porque la API `choice` evita generar texto y reduce latencia en un flujo de triaje de alto volumen.
- Verificacion de condiciones en flujos de atencion al cliente: preguntas `noul` como "tiene el cliente un recibo" sobre el estado de la conversacion, con imagenes opcionales del pedido o del producto. La cabeza de decision de 255 vias y el contexto de 8.192 tokens permiten incluir el historial completo del caso.
- Puntuacion de urgencia o prioridad: preguntas `score` con criterios ordenados (`Routine`, `Soon`, `Today`) para asignar prioridad sin generacion de texto, util en colas de soporte y sistemas de despacho.
- Clasificacion multimodal en el borde: despliegue en Jetson AGX Orin 64GB con 3,24 GiB de asignacion GPU total, apto para dispositivos embebidos que necesitan evaluar imagenes y texto localmente sin conexion a la nube.
- Filtrado y moderacion de contenido: evaluacion de estados contra criterios de politica mediante preguntas tipadas, con reutilizacion de caracteristicas visuales cuando varias imagenes acompanan a la misma peticion.
- Deduplicacion y normalizacion de solicitudes: uso de `permutation_average` para obtener una respuesta robusta al orden de los criterios, util cuando el orden de las opciones no debe sesgar la decision.
- Enrutado de agentes en pipelines multi-herramienta: el modelo actua como "system-one" que decide la siguiente accion o ruta antes de invocar un modelo generativo mayor, reduciendo coste y latencia en la capa de orquestacion.

## Benchmarks y rendimiento

La model card incluye una comparativa end-to-end HTTP medida el 2026-12-17 en Jetson AGX Orin 64GB (CUDA SM87) sobre un conjunto congelado de 11 casos de `/v1/systemone` (`tools/bench/decision.py`, `seed=20261002`, 2 calentamientos + 5 repeticiones medidas, mediana de latencia). El sistema de referencia es vLLM 0.30.0 W4A16 (Marlin) con `OpenTensorLab/d3-mini-W4A16-AutoRound` (`int4`, `group_size=32`, `sym`, 248 capas lineales de lenguaje). En la informacion proporcionada la tabla de resultados queda truncada, por lo que no se incluyen cifras numericas de latencia ni throughput.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 2,46 GB de datos GPU de solo lectura (escalas, constantes derivadas y excepciones de precision incluidas) mas 1,02 GB de workspace scratch aliasado, para una asignacion GPU total de 3,24 GiB (frente a 4,34 GiB en v0.5.4).
- GPU objetivo: Jetson AGX Orin 64GB con CUDA SM87. El paquete de ejecucion Schema 3 (cubins, bindings y fuente) es especifico de SM87 y se distribuye por separado desde GitHub Releases de Orinfer v0.5.5.
- No se documenta compatibilidad con GPUs de escritorio (A100, H100, RTX 4090) ni con GPUs consumer; el runtime Orinfer y el paquete de ejecucion estan atados a `aarch64` y SM87.
- Despliegue: CLI Rust `orinfer` para `aarch64` (instalacion directa con `orinfer package install` y `orinfer serve`, o `orinfer pull hf://...`), con NVIDIA CUDA Driver. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: la model card referencia una comparativa frente a vLLM 0.30.0 W4A16, pero las cifras no estan disponibles en la informacion proporcionada. El autor destaca ausencia de generacion de texto, cache KV persistente de 0 bytes y reutilizacion de caracteristicas visuales como mecanismos de reduccion de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `immiq/vllm-d3-mini-Orinfer-E8P-Q4A8` | ~4,54 mil millones | 8.192 tokens | Decision multimodal tipada, cuantizacion E8P Q4A8, runtime Orinfer SM87 | Apache 2.0 | Hugging Face + GitHub Releases (Orinfer v0.5.5) |
| `vllm-sr/d3-mini` (modelo base) | No disponible | No disponible | Modelo de decision multimodal sin cuantizar | No disponible | Hugging Face |
| `OpenTensorLab/d3-mini-W4A16-AutoRound` | No disponible | No disponible | Mismo modelo base cuantizado a W4A16 AutoRound para vLLM 0.30.0 (Marlin) | No disponible | Hugging Face |
| `Qwen/Qwen3.5-4B` (backbone) | ~4B (familia) | No disponible | Modelo de lenguaje generativo | No disponible | Hugging Face |

La comparativa se limita a variantes del mismo modelo base y al backbone; no se dispone de datos de benchmarks ni de especificaciones completas de las alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en decision: no genera texto libre ni se documenta soporte de tool calling, razonamiento generativo o codigo. No debe usarse como sustituto de un LLM conversacional.
- Acoplamiento fuerte al runtime: el paquete de ejecucion CUDA SM87 y el CLI `aarch64` de Orinfer v0.5.5 son necesarios; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI. El descriptor fija layouts fisicos de tensores y el digest del paquete de ejecucion (`79ca8715afdcad81d7e9fd292738bde2b449189e1a91f34005ea17baeb9546b3`), por lo que cualquier cambio de runtime exige un paquete compatible.
- Hardware restringido: disenado para Jetson AGX Orin 64GB (SM87); no se documenta funcionamiento en GPUs de escritorio ni consumer.
- Contexto limitado a 8.192 tokens y 8.192 patches de vision; estados o conversaciones mas largos requieren truncado o segmentacion.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingue ni comportamiento fuera del idioma de entrenamiento del backbone.
- Riesgo de alucinacion en las respuestas de decision: al ser una cabeza de clasificacion sobre un backbone de lenguaje, las etiquetas pueden ser incorrectas ante estados ambiguos; se recomienda validacion y umbrales de confianza en produccion.
- Sesgos del backbone `Qwen/Qwen3.5-4B` no documentados en la informacion proporcionada; heredados potencialmente por el modelo cuantizado.
- Licencia Apache 2.0 permite uso comercial, pero el runtime Orinfer y el paquete de ejecucion se distribuyen desde GitHub Releases con sus propias condiciones, no detalladas en la informacion disponible.
- La cuantizacion E8P Q4A8 introduce error numerico respecto al BF16 original; la cabeza de readout se mantiene en FP32 exacto, pero las proyecciones lineales cuantizadas pueden degradar la precision en casos limite.
- Repositorio con muy baja adopcion (35 descargas, 1 like en el momento de la consulta) y fecha de creacion 2026-12-17; no hay evidencia de uso en produccion ni de mantenimiento a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/immiq/vllm-d3-mini-Orinfer-E8P-Q4A8
- Modelo base: https://huggingface.co/vllm-sr/d3-mini
- Backbone: https://huggingface.co/Qwen/Qwen3.5-4B
- Orinfer v0.5.5 (release): https://github.com/iMMIQ/orinfer/releases/tag/v0.5.5
- Paquete de ejecucion SM87: https://github.com/iMMIQ/orinfer/releases/download/v0.5.5/orinfer-exec-qwen35-decision-4b-a8-sm87-v0.5.5.tar.xz
- CLI Orinfer aarch64: https://github.com/iMMIQ/orinfer/releases/download/v0.5.5/orinfer-v0.5.5-linux-aarch64.tar.xz
- Sumas SHA256: https://github.com/iMMIQ/orinfer/releases/download/v0.5.5/SHA256SUMS
- Referencia de comparativa W4A16: https://huggingface.co/OpenTensorLab/d3-mini-W4A16-AutoRound
