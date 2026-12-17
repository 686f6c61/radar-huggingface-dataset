# immiq/vllm-d3-mini-Orinfer-E8P-Q4A8

## Resumen

vllm-d3-mini-Orinfer-E8P-Q4A8 es una version cuantizada del modelo vllm-sr/d3-mini, publicado por el usuario immiq. El modelo base combina un backbone Qwen/Qwen3.5-4B con un codificador de vision qwen3_5_vision y una cabeza de decision de 255 clases denominada d3-code-readout-v1. No es un modelo generativo de texto al uso: implementa una API de decision tipada (`/v1/systemone`) con operaciones `choice`, `noul`, `score` y `permutation_average`, pensada para clasificacion zero-shot y enrutamiento de decisiones sobre texto e imagenes.

La version publicada esta optimizada para NVIDIA Jetson AGX Orin de 64 GB con CUDA SM87 y se despliega mediante Orinfer v0.5.4, un runtime propio distribuido como CLI en Rust para aarch64 junto con un paquete de ejecucion CUDA. La cuantizacion es mixta en dos etapas: E8P Q4 con coeficientes [4, 1] para las proyecciones lineales del backbone y de vision, W8A8 para las proyecciones de salida de atencion y GDN, y FP32 exacto para la cabeza de decision de 255 vias.

Su relevancia radica en el enfoque: en lugar de generar texto, ejecuta decisiones estructuradas en una sola pasada, reutilizando las caracteristicas de vision entre todas las preguntas de una peticion, sin cache KV persistente y con una latencia de decenas de milisegundos en hardware de borde. El repositorio ocupa 2,5 GB en cinco shards de safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Qwen3.5-4B (transformer con atencion no causal completa y GDN) + codificador de vision qwen3_5_vision + cabeza de decision de 255 vias |
| Parametros totales | 4.539.265.536 parametros registrados en GPU (aproximadamente 4.332 bits por parametro) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 8.192 tokens; capacidad de vision de 8.192 patches |
| Tipos de cuantizacion | E8P Q4A8 en dos etapas con coeficientes [4, 1] y rotacion signed-block128; W8A8 en proyecciones de salida; FP16/FP32 en layer norms y constantes; FP32 exacto en la cabeza de decision |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (pesos); el software Orinfer y su paquete de ejecucion usan LGPL-3.0-or-later |
| Formato de pesos | safetensors (5 shards, 2,46 GB / 2,29 GiB) mas configuracion HF, tokenizador, `decision_config.json` y `cache/model.json` |

## Arquitectura y entrenamiento

El modelo parte de vllm-sr/d3-mini, cuyo backbone es Qwen/Qwen3.5-4B con un codificador de vision qwen3_5_vision y una cabeza de lectura de decision de 255 clases (d3-code-readout-v1). La inferencia emplea atencion no causal completa sin cache KV persistente: en su lugar se usa un unico estado scratch GDN en FP32 que se pone a cero en cada evaluacion. Las imagenes se codifican una sola vez por peticion y las caracteristicas resultantes se reutilizan en GPU para todas las preguntas de esa peticion.

La cuantizacion se aplica en dos etapas sobre los pesos BF16 originales: codificacion residual E8P Q4 con coeficientes [4, 1], rotacion signed-block128 y beam-8, combinada con computo de activaciones en INT8. Las proyecciones lineales del backbone y de vision usan E8P Q4A8 (empaquetado U32 con escalas F16); las proyecciones de salida de atencion y GDN usan W8A8 en `runtime.safetensors`; las layer norms y las constantes del merger y rotary de vision se mantienen en FP16/FP32; y la cabeza de decision de 255 vias (`orinfer.decision.readout.weight`, forma [255, 2560]) se conserva en FP32 exacto en `readout.safetensors`. La semilla de cuantizacion es 20261002. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion zero-shot y decision estructurada mediante la API `/v1/systemone`, con cuatro tipos de operacion: `choice` (seleccion entre criterios), `noul` (pregunta booleana), `score` (puntuacion ordinal sobre criterios) y `permutation_average`.
- Procesamiento multimodal: admite imagenes en base64 mediante el array `images` de la peticion, con reutilizacion de caracteristicas de vision entre todas las preguntas de una misma peticion.
- Evaluacion multi-pregunta en una sola pasada: una peticion puede contener varias preguntas sobre el mismo estado, compartiendo la codificacion de entrada.
- Sin generacion de texto: el modelo no produce texto libre, solo decisiones tipadas, lo que elimina el coste de decodificacion autoregresiva.
- Capacidad de vision de hasta 8.192 patches y contexto de 8.192 tokens.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Enrutamiento de tickets de soporte: con una peticion `choice` sobre criterios como devoluciones, facturacion o soporte tecnico, el modelo clasifica el estado de la conversacion en una sola pasada de 61 ms (texto) o 160 ms (imagen 512x512) en Jetson AGX Orin, lo que permite triaje en tiempo real en sistemas de atencion al cliente.
- Extraccion de condiciones booleanas en formularios: la operacion `noul` responde preguntas como "tiene el cliente un recibo" sobre el estado textual, util para validacion automatizada de solicitudes sin necesidad de un LLM generativo.
- Priorizacion por urgencia: la operacion `score` con criterios ordinales ("Routine", "Soon", "Today") asigna un nivel de urgencia a cada solicitud, adecuada para colas de trabajo que requieren ordenacion rapida y determinista.
- Inspeccion visual en el borde: con 8.192 patches de capacidad de vision y reutilizacion de caracteristicas, el modelo puede clasificar imagenes de producto, documentos o incidencias en dispositivos Jetson sin conexion a la nube, con latencias de 160 ms por pregunta individual.
- Procesamiento por lotes de decisiones: la medicion de 12 preguntas en 2.321,9 ms indica que el modelo es adecuado para pipelines que evaluan muchas preguntas sobre un mismo estado, como auditoria de conversaciones o analisis de registros.
- Clasificacion zero-shot de documentos: la cabeza de 255 clases permite mapear entradas a categorias predefinidas sin reentrenamiento, util en sistemas de archivado o moderacion con taxonomias cambiantes.
- Evaluacion comparativa de opciones: la operacion `permutation_average` permite ordenar alternativas, aplicable a sistemas de recomendacion o seleccion de respuestas candidatas en pipelines de generacion aumentada.

## Benchmarks y rendimiento

Rendimiento medido en Jetson AGX Orin 64 GB (CUDA SM87) el 2026-12-16 con Orinfer v0.5.4:

| Metrica | Resultado |
|---|---|
| Carga en frio en GPU (2,46 GB de pesos + 2,20 GB de workspace) | 0,94 s (4,66 GB de pico residente) |
| Decision de texto con una pregunta (~110 tokens) | 61 ms |
| Decision de texto con varias preguntas, mediana (4 preguntas) | 323,9 ms |
| Decision con imagen 512x512 y una pregunta | 160 ms |
| Decision multimodal con varias preguntas, mediana | 601,8 ms |
| Lote de 12 preguntas | 2.321,9 ms |
| Paridad con BF16 oficial (4 casos de texto y multimodal) | Conteos de tokens exactos (111 / 314 / 742 / 978), `choice = 1/1`, MAE de probabilidad = 0,00751 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 2,46 GB de pesos en GPU mas 2,20 GB de workspace, con un pico residente medido de 4,66 GB durante la carga en frio.
- GPU objetivo: NVIDIA Jetson AGX Orin 64 GB con CUDA SM87. El paquete de ejecucion distribuido esta compilado especificamente para SM87 (arquitectura aarch64), por lo que no es portable a otras GPU sin recompilacion.
- No se documenta compatibilidad con GPU de consumo (RTX 4090, etc.) ni con GPU de centro de datos (A100, H100); el binario y el paquete de ejecucion son para aarch64 y SM87.
- Despliegue: exclusivamente mediante Orinfer v0.5.4, con CLI en Rust para aarch64, ya sea por descarga directa (`orinfer serve`) o mediante `orinfer pull` con el paquete de ejecucion alojado en GitHub Releases. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 61 ms por decision de texto de una pregunta, 323,9 ms de mediana para 4 preguntas de texto, 160 ms para una pregunta con imagen 512x512 y 2.321,9 ms para un lote de 12 preguntas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (modelos de decision tipada o clasificadores zero-shot multimodales cuantizados para Jetson). El unico punto de referencia es el modelo base vllm-sr/d3-mini en BF16, frente al cual esta version mantiene paridad exacta en conteos de tokens y una MAE de probabilidad de 0,00751, con un peso de 2,46 GB.

## Limitaciones y advertencias

- El modelo no genera texto: solo produce decisiones tipadas. No es adecuado para tareas de generacion, resumen o conversacion libre.
- El despliegue esta restringido a Jetson AGX Orin 64 GB con CUDA SM87 y aarch64 mediante Orinfer v0.5.4; no hay soporte documentado para otras plataformas.
- El paquete de ejecucion CUDA se distribuye por separado en GitHub Releases y su digest debe coincidir con el descriptor del repositorio; una version incompatible de Orinfer o del paquete impedira la ejecucion.
- La licencia de los pesos es Apache-2.0, pero el software Orinfer y el paquete de ejecucion usan LGPL-3.0-or-later, lo que introduce obligaciones adicionales para uso comercial y redistribucion.
- No se dispone de informacion sobre sesgos, idiomas soportados ni datos de entrenamiento, por lo que no se puede evaluar su comportamiento fuera del dominio previsto.
- El contexto maximo es de 8.192 tokens y la capacidad de vision de 8.192 patches; entradas mas largas requeriran truncado o troceado.
- El modelo no tiene cache KV persistente entre evaluaciones: cada peticion parte de un estado GDN en cero, lo que impide mantener estado conversacional entre llamadas.
- Riesgo de alucinacion no evaluado en la informacion disponible; al tratarse de una cabeza de clasificacion, el riesgo se traslada a errores de clasificacion en clases ambiguas.

## Enlaces

- Hugging Face: https://huggingface.co/immiq/vllm-d3-mini-Orinfer-E8P-Q4A8
- Modelo base: https://huggingface.co/vllm-sr/d3-mini
- Orinfer v0.5.4 (release): https://github.com/iMMIQ/orinfer/releases/tag/v0.5.4
- Repositorio Orinfer: https://github.com/iMMIQ/orinfer
- Model card en chino: README_zh.md (en el repositorio)
- Upstream card: UPSTREAM_README.md (en el repositorio)
