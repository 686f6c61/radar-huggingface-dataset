# karwin7664/VX-DeepSeek-V4.1-Flash-1214-Shared

## Resumen

VX-DeepSeek-V4.1-Flash-1214-Shared es un repositorio de pesos auxiliares ("sidecar") publicados por el usuario karwin7664 para el modelo DeepSeek-V4.1-Flash-1214, tanto en su variante base como en la version sin censura `OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored`. No es un modelo autonomo: contiene unicamente los tensores de memoria condicional Engram y del codificador de vision, que el runtime VoltaXceed carga junto a los pesos principales cuantizados en formato VTQ.

El repositorio se justifica porque la variante sin censura solo modifica 70 tensores densos del backbone (`layers.0..39.attn.wo_b` y `layers.10..39.ffn.shared_experts.w2`), de modo que los pesos Engram y Vision son identicos bit a bit (SHA-256) a los del modelo base original. Esto permite compartir un unico conjunto de pesos auxiliares entre ambas variantes, reduciendo la duplicacion de descargas y almacenamiento.

La relevancia actual es de nicho: esta orientado a despliegues en GPUs Volta (sm_70, V100) mediante el runtime VoltaXceed, un ecosistema experimental y poco extendido. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el modelo base referenciado no dispone de informacion publica verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con memoria condicional Engram (layers 1 y 14) y codificador de vision ViT de 32 capas con Aligner 3x3 |
| Parametros totales | 202.758.161.784 (metadatos del Hub para el modelo completo; el sidecar contiene solo Engram + Vision) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Engram en FP8 E4M3 con escalas UE8M0 y tablas hash I32/I64 precalculadas; Vision en BF16 sin perdida; pesos principales en VTQ/GGUF |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (dos ficheros: Engram FP8 de 188,83 GiB y Vision BF16 de 925,6 MiB) |

## Arquitectura y entrenamiento

El sidecar expone dos componentes del modelo DeepSeek-V4.1-Flash-1214. Por un lado, las tablas de memoria condicional Engram ubicadas en las capas 1 y 14, almacenadas en FP8 E4M3 con escalas UE8M0 y tablas hash I32/I64 precalculadas para recuperacion determinista. Por otro, el modulo de vision: un ViT de 32 capas seguido de un Aligner 3x3 y los tokens delimitadores de imagen, almacenado en BF16 sin perdida.

No se dispone de informacion sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, tecnicas de alineamiento como RLHF o DPO). La model card solo documenta que la variante `OpenUncensored` modifica 70 tensores densos del backbone, lo que sugiere un ajuste quirurgico sobre el modelo original en lugar de un reentrenamiento completo. Tampoco se documentan innovaciones tecnicas adicionales mas alla del mecanismo Engram de memoria condicional.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base DeepSeek-V4.1-Flash-1214, sin documentacion especifica en este repositorio.
- Procesamiento de imagenes: el sidecar incluye un ViT de 32 capas con Aligner 3x3 y tokens delimitadores de imagen, lo que habilita entrada multimodal de imagenes cuando se combina con los pesos principales.
- Memoria condicional Engram: recuperacion de memoria mediante tablas hash precalculadas en las capas 1 y 14.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento con etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue multimodal en GPUs Volta: el sidecar Vision BF16 permite anadir entrada de imagenes a un modelo DeepSeek-V4.1-Flash-1214 cuantizado en VTQ sobre V100 (sm_70), un caso de uso especifico del runtime VoltaXceed.
- Reutilizacion de pesos entre variantes base y sin censura: al ser los tensores Engram y Vision identicos bit a bit en ambas variantes, un mismo directorio de sidecar sirve para desplegar cualquiera de las dos sin duplicar 189 GiB de descarga.
- Recuperacion de memoria condicional en produccion: las tablas Engram FP8 con hashes precalculados permiten consultas deterministas de memoria sin recalcular indices en tiempo de ejecucion.
- Investigacion sobre mecanismos Engram: el repositorio aislado de las tablas Engram permite estudiar este mecanismo de memoria condicional sin cargar el backbone completo de 202.000 millones de parametros.
- Evaluacion de tecnicas de cuantizacion FP8 E4M3 con escalas UE8M0: el fichero Engram sirve como caso de estudio de cuantizacion sin perdida en un componente de memoria de gran tamano.
- Reproduccion de despliegues con el runtime VoltaXceed: el flujo documentado (`hf download` al directorio del modelo VTQ) permite reconstruir un entorno de inferencia completo en hardware Volta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para el sidecar: aproximadamente 188,83 GiB para el fichero Engram FP8 y 925,6 MiB para el Vision BF16. El sidecar por si solo no ejecuta inferencia; requiere ademas los pesos principales VTQ del modelo completo (203,7 GB de repositorio en total).
- GPU recomendadas: el repositorio esta etiquetado explicitamente para `sm_70` y `v100`, es decir, NVIDIA Volta (V100 de 16 o 32 GB). No hay datos sobre soporte en A100, H100 o RTX 4090.
- GPU de consumo: no disponible; el tamano del modelo completo (202.758.161.784 parametros) descarta en la practica su ejecucion en GPUs de consumo sin cuantizacion agresiva no documentada.
- Opciones de despliegue: runtime VoltaXceed (repositorio GitHub `wjsghk7664/VoltaXceed`), que carga los ficheros GGUF del sidecar desde el directorio del modelo VTQ. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado modelos comparables en la informacion proporcionada; el repositorio es un sidecar especifico para el runtime VoltaXceed y no un modelo autonomo con alternativas directas documentadas.

## Limitaciones y advertencias

- El repositorio no es un modelo ejecutable por si mismo: sin los pesos principales VTQ de DeepSeek-V4.1-Flash-1214 no puede realizar inferencia.
- Dependencia de un runtime experimental (VoltaXceed) con soporte limitado a `sm_70`/V100; no hay evidencia de compatibilidad con otros backends.
- El modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` y la variante `OpenUncensored` no tienen informacion publica verificable en los datos proporcionados; no se pueden confirmar sus capacidades reales.
- La etiqueta `OpenUncensored` implica que la variante asociada elimina filtros de seguridad; su uso en produccion requiere evaluacion propia de riesgos y politicas de contenido.
- No hay datos de sesgos, tasas de alucinacion, cobertura idiomatica ni longitud de contexto.
- Repositorio sin descargas ni likes en el momento de la consulta; no hay evidencia de uso en produccion ni validacion comunitaria.
- La licencia MIT se aplica al sidecar, pero no se documenta si los pesos del modelo base tienen condiciones adicionales que prevalezcan.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/VX-DeepSeek-V4.1-Flash-1214-Shared
- Runtime VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Modelo base (referenciado): deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante sin censura (referenciada): OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
