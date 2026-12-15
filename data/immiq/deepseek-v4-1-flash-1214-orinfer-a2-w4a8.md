# immiq/DeepSeek-V4.1-Flash-1214-Orinfer-A2-W4A8

## Resumen

DeepSeek-V4.1-Flash-1214-Orinfer-A2-W4A8 es una cuantizacion W4A8 del modelo DeepSeek-V4.1-Flash-1214 (deepseek-ai), publicada por el usuario immiq, pensada exclusivamente para ejecucion en hardware Huawei Ascend 910B con el runtime Orinfer (TP8, CANN 9.2, Linux aarch64). No es un modelo nuevo: es un paquete de pesos cuantizados y calibrados que reproduce el modelo base con cuantizacion W4A8 en el backbone MoE (40 capas) y proteccion INT8 en capas sensibles, manteniendo una ventana de contexto de 512K tokens (524.288).

La relevancia de esta ficha es que documenta una ruta de despliegue muy especifica: inferencia de un modelo MoE de gran tamano sobre aceleradores Ascend 910B en lugar de GPUs NVIDIA, con soporte de texto, modo thinking, herramientas DSML, vision multi-imagen y decodificacion especulativa DSpark. El repositorio ocupa 621,6 GB y contiene 205 shards safetensors (508,39 GiB, 6205 tensores).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas MoE, segun la model card) con modulo de vision ViT/Aligner y cabezas DSpark (mtp.0/1/2) |
| Parametros totales | no disponible (el recuento de parametros de HF no esta verificado; no se infiere tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | 524.288 tokens (512K) |
| Tipos de cuantizacion | W4A8 (SmoothQuant + GPTQ en backbone), INT8 FRACTAL_NZ en capas L36 y L39, BF16 en proyecciones KV de L02/L08/L14/L20, BF16 en vision, INT8 en host Engram y DSpark |
| Idiomas soportados | zh, en |
| Licencia | MIT (pesos); Orinfer LGPL-3.0-or-later |
| Formato de pesos | safetensors (205 shards, 508,39 GiB) + archivo de ejecucion `tar.xz` |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 40 capas con expertos compartidos y enrutamiento por capa; la model card describe cuantizacion sobre `q_norm`, `attn_norm`, `shared_experts` (TP8), `ffn_norm` con compuerta W4A8 y SwiGLU por experto. La cuantizacion se calibro con SmoothQuant sobre un corpus multi-dominio de 262.144 tokens (256 x 1024, disjunto de evaluacion) y GPTQ con Hessian bloqueada en orden de activacion y escalas H-optimas en L05, L06, L07, L16, L17, L18, L37 y L38. Ademas se aplico una auditoria de sensibilidad de impacto residual sobre las 40 capas para proteger L36 y L39 en INT8 `FRACTAL_NZ` y mantener proyecciones KV en BF16 en L02, L08, L14 y L20.

No se dispone de informacion sobre el entrenamiento original del modelo base (tokens, composicion del dataset, RLHF/DPO). En el paquete cuantizado destacan: colocacion balanceada de expertos EP8 mediante LPT + 2-opt (desbalance medio 1,227 -> 1,000; maximo 1,409 -> 1,000), refresco completo de host Engram (96 shards, `i8-f32-g32-v1`, rel L2 = 0,005217), DSpark con expertos enrutados INT8 `transposed_nz` y pesos mHC/gate embebidos, y vision en BF16 con certificacion offline de rango FP16 (max_v = 16,26 < 65504). No hay herencia de pesos legacy 1017: el refresco es del 100%.

## Capacidades

- Generacion de texto conversacional en chino e ingles.
- Modo thinking (etiquetas think) segun la model card.
- Llamada a herramientas mediante DSML tools.
- Vision: soporte de una o varias imagenes por peticion (ViT/Aligner en BF16).
- Decodificacion especulativa DSpark (cabezas mtp.0/1/2) con `--mtp-drafts auto`.
- Cache de prefijo y offload de KV configurables (`--prefix-cache-mib`, `--kv-offload-mib`).
- Razonamiento multi-paso y agentes: no confirmado explicitamente en la informacion disponible.
- Capacidades de codigo y matematicas: no disponibles como datos especificos.

## Casos de uso

- Despliegue en infraestructura Ascend 910B: el paquete incluye un archivo de ejecucion (`orinfer-exec-deepseek-v41-flash-1214-w4a8-ascend910b.tar.xz`) y comandos `orinfer package install`, `validate-model` y `serve`, lo que permite poner en marcha el modelo en un nodo TP8 con CANN 9.2 sin recompilar.
- Analisis de documentos largos en chino e ingles: la ventana de 512K tokens permite procesar informes, contratos o expedientes completos en una sola peticion, con cache de prefijo para reutilizar contexto entre consultas.
- Asistentes conversacionales multilingues zh/en: el modelo base y las etiquetas de idioma lo orientan a conversacion en esos dos idiomas; el modo thinking ayuda en respuestas que requieren razonamiento previo.
- Procesamiento de imagenes en flujos documentales: la rama de vision multi-imagen permite extraer informacion de capturas, formularios o diagramas dentro de una conversacion de texto.
- Orquestacion con herramientas: el soporte DSML tools permite integrar el modelo en pipelines donde debe invocar funciones externas (consultas a bases de datos, APIs internas) de forma estructurada.
- Aceleracion de inferencia con decodificacion especulativa: las cabezas DSpark y la opcion `--max-speculative-tokens` permiten reducir latencia en generacion autoregresiva sobre el mismo hardware.
- Escenarios de soberania tecnologica o entornos sin GPUs NVIDIA: al ejecutarse sobre Ascend 910B con Orinfer, encaja en despliegues con requisitos de proveedor o de ubicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Huawei Ascend 910B en configuracion TP8 (8 aceleradores), CANN 9.2, Linux aarch64, glibc 2.34 o superior.
- Almacenamiento: repositorio de 621,6 GB; pesos safetensors de 508,39 GiB en 205 shards.
- Memoria host: la configuracion de ejemplo reserva `ORINFER_A2_HOST_TABLE_MIB=212000` (unos 207 GiB), `ORINFER_VISION_CACHE_MIB=1024` y `--kv-offload-mib 262144` (256 GiB de offload de KV).
- VRAM en GPU consumer: no aplica; el paquete es especifico de Ascend 910B y no se documenta ejecucion en GPUs NVIDIA ni en consumer.
- Despliegue: exclusivamente mediante Orinfer (`bin/orinfer serve`) con el archivo de ejecucion incluido; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Orinfer-A2-W4A8 (este) | no disponible (MoE, 40 capas) | 524.288 | Ascend 910B TP8 | MIT (pesos) | Hugging Face, 0 descargas |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible en la informacion | no disponible | MIT | Hugging Face (referenciado como base) |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | MIT | no disponible |

No se dispone de datos de rendimiento ni de otros paquetes comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete esta atado a Ascend 910B, CANN 9.2 y Orinfer; no es portable a GPUs NVIDIA ni a otros runtimes sin reconversion.
- Solo se declaran los idiomas zh y en; el rendimiento en castellano no esta documentado.
- La cuantizacion W4A8 introduce perdida numerica frente al modelo base; la model card no publica evaluaciones de calidad comparativas.
- La licencia MIT de los pesos no cubre Orinfer, que es LGPL-3.0-or-later, por lo que el uso comercial del runtime tiene obligaciones adicionales.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia publica de uso en produccion.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser un modelo cuantizado y de gran tamano, conviene validar salidas en aplicaciones criticas.
- El despliegue requiere configuracion de variables HCCL y reservas de memoria host muy elevadas (212 GiB para tablas de host), lo que exige nodos con RAM abundante.
- El recuento de parametros de Hugging Face no esta verificado y no debe usarse para estimar VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/immiq/DeepSeek-V4.1-Flash-1214-Orinfer-A2-W4A8
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Documentacion upstream preservada en el repo: `SOURCE-README.md`
- Archivo de ejecucion: `execution/orinfer-exec-deepseek-v41-flash-1214-w4a8-ascend910b.tar.xz` (sha256 09483a4089a950ffd11cb4ad518415cdfe5e628d32424ebec6fabe51775e42a4)
- Paquete de ejecucion 512K: sha256 b79570cfe7494158e0e32eec3f676d8c21ce04f2eb883157d8c506dd185fd3a3
