# immiq/DeepSeek-V4.1-Flash-1017-Orinfer-A2-W4A8

## Resumen

DeepSeek-V4.1-Flash-1017-Orinfer-A2-W4A8 es una distribucion cuantizada del modelo DeepSeek-V4.1-Flash-1017 de DeepSeek, publicada por el usuario immiq bajo licencia MIT. No se trata de un modelo entrenado desde cero, sino de un empaquetado de pesos cuantizados a W4A8 (pesos de 4 bits, activaciones de 8 bits) especificamente calibrado y dispuesto para su ejecucion nativa sobre aceleradores Ascend 910B mediante el motor de inferencia Orinfer v0.5.1. El modelo base es un transformer MoE de gran escala con capacidades multimodales (texto, vision) y modo de razonamiento.

La relevancia de esta ficha radica en que documenta una ruta de despliegue alternativa al ecosistema NVIDIA: pesos organizados en formato FRACTAL_NZ, tablas Engram residentes en host y decodificacion especulativa paralela DSpark, todo ello orientado a servir un contexto de 512K tokens sobre 8 tarjetas Ascend 910B3 en TP8. El repositorio ocupa 1.202,9 GB y contiene 205 shards safetensors (508,41 GiB), de los cuales unos 206 GiB corresponden a tablas Engram alojadas en memoria host.

Con 534.157.673.840 parametros totales (unos 534 mil millones), el modelo se situa en la categoria de MoE de gran tamano, aunque la model card no desglosa los parametros activos por token. Esta distribucion esta pensada para equipos con infraestructura Ascend y no para consumo general: requiere el paquete de ejecucion Orinfer v0.5.1 y CANN 9.2 sobre Linux aarch64.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (deepseek_v41) con vision, modo thinking y decodificacion especulativa DSpark |
| Parametros totales | 534.157.673.840 |
| Parametros activos | no disponible |
| Longitud de contexto | 524.288 tokens (512K) |
| Tipos de cuantizacion | W4A8 (SmoothQuant + Hessian-GPTQ en pesos W4; INT8 en capas L15/L39 y DSpark); BF16 en proyecciones KV de L02/L08/L14/L20 |
| Idiomas soportados | zh, en |
| Licencia | MIT |
| Formato de pesos | safetensors (205 shards, 508,41 GiB; layout Ascend Transposed-NZ y FRACTAL_NZ) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 40 capas, segun se deduce de la descripcion de la cuantizacion por capas (SmoothQuant en las 40 capas, GPTQ en 38 capas de expertos enrutados). Incorpora un modulo de vision con router `ffn.gate.bias_vl`, un cabezal de decodificacion especulativa DSpark con capas draft L40-L42 y tablas Engram alojadas en host. La distribucion cuantizada aplica calibracion de activaciones sobre 262.144 tokens con Hessian-GPTQ por bloques en orden de activacion, mas Gauss-Seidel CD=1 en un subconjunto de capas (L00, L02-L05, L07, L37-L38). Las capas L15 y L39 y el modulo DSpark se mantienen en INT8 sin perdida, y las proyecciones KV de cuatro capas permanecen en BF16.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset, ni si hubo fases de RLHF o DPO. La model card de esta distribucion se centra exclusivamente en el proceso de cuantizacion, el empaquetado de pesos y los resultados de rendimiento sobre hardware Ascend, no en el entrenamiento del modelo original. La innovacion tecnica destacable es el uso de decodificacion especulativa paralela DSpark con tres capas draft cuantizadas a INT8 en layout FRACTAL_NZ transpuesto, junto con un codec YaRN FP32 de 128 vias para extender el contexto hasta 512K.

## Capacidades

- Generacion de texto conversacional en chino e ingles.
- Modo de razonamiento (thinking) con etiquetas think, segun la model card.
- Llamada a funciones DSML (function tools) para integracion con herramientas externas.
- Vision de imagen unica y multi-imagen.
- Razonamiento multi-paso y uso como agente.
- Decodificacion especulativa DSpark para acelerar la generacion.
- Contexto largo de hasta 524.288 tokens con rechazo limpio (HTTP 400) de peticiones que lo exceden.

## Casos de uso

- Analisis de documentos extensos: con 512K tokens de contexto, el modelo puede ingerir informes completos, expedientes o bases de codigo de gran tamano en una sola peticion, con recall exacto verificado en pruebas NIAH a profundidades de hasta 492K tokens.
- Atencion al cliente multi-turno: la ventana de contexto permite mantener historiales de conversacion muy largos y compartir prefijos entre peticiones concurrentes mediante paginacion VMM, reduciendo el coste de prefill en sesiones repetidas.
- Procesamiento por lotes de alta concurrencia: la envolvente de concurrencia documentada (hasta 32 peticiones activas a 64K, 14-15 a 364K) lo hace apto para servir cargas batch sobre 8 tarjetas Ascend 910B3.
- Asistente de codigo con herramientas: el soporte de DSML function tools permite integrarlo en pipelines que consulten APIs, ejecuten tests o consulten repositorios.
- Analisis de imagenes en flujos documentales: la vision multi-imagen habilita tareas de extraccion de informacion de capturas, diagramas o documentos escaneados combinadas con razonamiento textual.
- Investigacion sobre cuantizacion en Ascend: el repositorio sirve como referencia reproducible para estudiar tecnicas SmoothQuant, GPTQ por bloques y layouts FRACTAL_NZ en hardware Ascend, con registros de benchmark publicados.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de despliegue y calidad de cuantizacion, no benchmarks academicos estandar (MMLU, HumanEval, GSM8K). Se presentan a continuacion las metricas publicadas en la model card.

| Metrica | v0.4.6 (262K) | v0.5.0 (262K) | v0.5.1 (512K) |
|---|---:|---:|---:|
| Ventana de contexto | 262.144 | 262.144 | 524.288 |
| HBM libre en reposo | 7,35 GiB/tarjeta | 11,57 GiB/tarjeta | 11,94 GiB/tarjeta |
| Mini-Weka 240s (c=16) | 130 peticiones | 250/249/250 | 250 peticiones (0 errores) |
| Tiempo de calentamiento | 99,44 s | 46,47 s | 46,57 s |
| Tokens prefill/decode | — / 22.656 | 5.272.621 / 41.728 | 5.302.652 / 42.215 |
| Tasa de acierto ACL Graph | 99,5% | 99,2% | 99,75% |
| NLL en 1.556 posiciones | — | 1,6751 | 1,6690 |
| KL medio vs. MXFP4+FP8 | 0,01992 | — | 0,0232 |
| Prefill batch b8 | — | 19.086 tok/s | 20.619 tok/s |

Pruebas adicionales de la v0.5.1: NIAH multi-profundidad con 517.929 tokens de prompt y needles en 15K, 217K, 341K y 492K logra 4/4 de recall exacto con prefill en frio de 19,10 s (27.111 tok/s) y 2,62 s con prefijo caliente. En estres de 16 peticiones concurrentes, un prefijo compartido de 414K se resuelve en 5,98 s (16/16), y 16 peticiones no compartidas de ~364K (5,83M tokens) en 186,09 s con 31.308 tok/s agregados y 0 errores.

No se han publicado resultados de benchmarks academicos estandar en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: 8x Ascend 910B3 en TP8 con CANN 9.2, Linux aarch64 y glibc 2.34 o superior.
- HBM: 11,94 GiB libres por tarjeta en reposo tras cargar 435 grafos ACL; 10,44 GiB netos de KV HBM por tarjeta.
- Memoria host: aproximadamente 206 GiB para tablas Engram residentes en host, mas espacio para los shards restantes (total 508,41 GiB de pesos).
- No cabe en GPU de consumo: no hay soporte documentado para RTX 4090 ni para CUDA; el layout es especifico de Ascend (Transposed-NZ y FRACTAL_NZ).
- Motor de despliegue: exclusivamente Orinfer v0.5.1 (release con hash 9bb04efb5b91ba8fa3296e7d45a8360baf92d184), con paquete de ejecucion `orinfer-exec-deepseek-v41-flash-1017-w4a8-ascend910b-v0.5.1.tar.xz`.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido: 20.619 tok/s de prefill en batch b8 y 31.308 tok/s agregados en estres de 16 peticiones concurrentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-Orinfer-A2-W4A8 (este) | 534,16 B | 512K | MIT | Ascend 910B | Hugging Face, 2.296 descargas |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base referenciado) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con modelos alternativos de la misma categoria en parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Idiomas limitados a chino e ingles; no hay soporte documentado de castellano ni de otras lenguas.
- La licencia MIT aplica a esta distribucion, pero conviene verificar la licencia del modelo base DeepSeek-V4.1-Flash-1017 antes de uso comercial, ya que la model card no la detalla.
- Dependencia total del motor Orinfer v0.5.1 y del hardware Ascend 910B; no es portable a CUDA ni a GPU de consumo.
- La calidad de la cuantizacion W4A8 se ha medido contra la version oficial MXFP4+FP8 con un KL medio de 0,0232 y un argmax del 95,50%, lo que implica una degradacion pequena pero no nula respecto al modelo sin cuantizar.
- El repositorio ocupa 1.202,9 GB; el despliegue requiere almacenamiento y ancho de banda considerables, ademas de ~206 GiB de memoria host para las tablas Engram.
- Riesgo de alucinacion inherente al modelo base; no se documentan evaluaciones de sesgo ni de seguridad en la informacion disponible.
- La actualizacion de v0.5.0 a v0.5.1 no requiere re-descarga de pesos (205 shards identicos byte a byte), pero si instalar el paquete de ejecucion v0.5.1 y actualizar metadatos.
- El contexto maximo se rechaza limpiamente con HTTP 400 por encima de 524.288 tokens, pero la envolvente de concurrencia se reduce drasticamente a contexto completo (10-11 peticiones activas a 512K).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/immiq/DeepSeek-V4.1-Flash-1017-Orinfer-A2-W4A8
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Release de Orinfer v0.5.1: https://github.com/iMMIQ/orinfer/releases/tag/v0.5.1
- Repositorio Orinfer: https://github.com/iMMIQ/orinfer
- Registro de benchmarks v0.5.0: benchmarks/a2-v0.5.0-acceptance-20261202.json (referenciado en el repositorio de Hugging Face)
