# IteraCompute/TinyNX-1.0-145M-MXFP4

## Resumen

TinyNX-1.0-145M-MXFP4 es una cuantizacion en formato MXFP4 (mediante la libreria `compressed-tensors`) del modelo base TinyNX/TinyNX-1.0-145M, publicado por IteraCompute. Se trata de un modelo de generacion de texto de tipo "edge", disenado para ejecutarse en dispositivos con muy pocos recursos (cualquier GPU o dispositivo CPU de borde), con un peso de artefacto de 0,14 GiB frente a los 0,54 GiB del checkpoint BF16 original, una reduccion del 73,6%.

El modelo esta orientado a casos ultra-compactos de IA en el borde, con soporte declarado para los idiomas ingles y chino, y se distribuye bajo licencia Apache-2.0. La cuantizacion preserva en BF16/FP32 las capas sensibles (embeddings y todas las normalizaciones del mixer, FFN y final), mientras que 112 matrices lineales se empaquetan en MXFP4.

Su relevancia actual reside en que permite desplegar un modelo de 145 millones de parametros en entornos sin GPU dedicada, manteniendo una fidelidad de reconstruccion de pesos medida (SQNR medio de 19,006 dB) y compatibilidad con `vLLM` y el ecosistema `compressed-tensors`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformador tipo `tinynx` (según el modelo base; sin detalle completo de la arquitectura en la informacion disponible) |
| Parametros totales | 145M (según nomenclatura del modelo; recuento de parametros sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP4 (W4A4 / W4A16) via `compressed-tensors`; modulos sensibles en BF16/FP32 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (y `compressed-tensors`; 1 shard) |

## Arquitectura y entrenamiento

El modelo base es TinyNX/TinyNX-1.0-145M, un checkpoint edge de 145 millones de parametros con arquitectura denominada `tinynx` en la model card. No se proporcionan en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni tecnicas de alineacion como RLHF o DPO.

La innovacion destacable de esta version es la cuantizacion arquitectura-consciente: se aplica MXFP4 a 112 matrices lineales (0,06 GiB empaquetado) y se preserva la precision nativa BF16/FP32 en modulos sensibles (0,08 GiB), incluyendo embeddings (`embed_tokens`) y todas las normalizaciones del mixer, FFN y final. La reconstruccion de pesos se verifico off-line con un SQNR medio de 19,006 dB (minimo 18,64 dB) y sin valores NaN/Inf. No se declara evaluacion a nivel de tarea mas alla del modelo upstream.

## Capacidades

- Generacion de texto en ingles y chino.
- Ejecucion en dispositivos de borde (GPU o CPU) gracias al tamano reducido (0,14 GiB).
- Integracion con `vLLM` y el ecosistema `compressed-tensors`.
- Compatibilidad con `transformers` y pesos en `safetensors`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision o audio en la informacion disponible.

## Casos de uso

- Asistentes locales en dispositivos de borde: el modelo puede ejecutarse en CPU o GPU de baja capacidad (0,14 GiB) para generacion de texto basica sin conexion a la nube.
- Prototipado rapido en portatiles sin GPU: util para desarrollar pipelines de generacion de texto en entornos limitados antes de escalar a modelos mayores.
- Clasificacion y etiquetado de texto ligero en ingles y chino: tareas de resumen corto o etiquetado en entornos con restricciones de memoria.
- Integracion en aplicaciones de escritorio (como el assistant IteraBot referenciado por el autor): generacion de texto local-first con baja huella de memoria.
- Inferencia en microcontroladores o placas embebidas con GPU integrada: casos de automatizacion industrial o domotica con texto generado localmente.
- Evaluacion comparativa de tecnicas de cuantizacion MXFP4: referencia practica para investigadores que analizan la degradacion de modelos compactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El `model-index` del autor contiene una entrada sin resultados (`results: []`). Como metrica de fidelidad de la cuantizacion se reporta un SQNR medio de 19,006 dB (minimo 18,64 dB), equivalente a un RMSE del 11,21%, y la ausencia de valores NaN/Inf.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,14 GiB para el artefacto cuantizado (frente a 0,54 GiB en BF16), segun la model card.
- GPU recomendadas: cualquier GPU o dispositivo CPU edge, segun el autor.
- Cabe en cualquier GPU de consumo (incluso GPUs integradas) y en CPU.
- Opciones de despliegue: `transformers`, `vLLM` (compatible con `compressed-tensors`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyNX-1.0-145M-MXFP4 | 145M (sin verificar) | No disponible | SQNR 19,006 dB (cuantizacion) | Apache-2.0 | Hugging Face |
| TinyNX/TinyNX-1.0-145M (BF16) | 145M (sin verificar) | No disponible | Referencia BF16 | Apache-2.0 | Hugging Face |
| TinyNX-1.0-145M-NVFP4 | 145M (sin verificar) | No disponible | No disponible | Apache-2.0 | Hugging Face |
| Alternativas edge compactas (p. ej. modelos <200M) | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No se han publicado evaluaciones a nivel de tarea; el autor indica que no se afirma superioridad de precision mas alla del modelo upstream y recomienda evaluar en el hardware destino antes de produccion.
- La cuantizacion introduce ruido de reconstruccion (RMSE del 11,21%); puede degradar tareas sensibles a precision.
- Solo se soportan ingles y chino; el rendimiento en otros idiomas no esta disponible.
- La longitud de contexto no esta documentada, lo que limita planificar usos multi-turno largos.
- El recuento de parametros (145M) procede de la nomenclatura y no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir del mismo.
- No se documentan capacidades de tool calling, agentes o vision; un uso en esos escenarios no esta respaldado.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.
- Apache-2.0 permite uso comercial, pero el ecosistema del autor (API, IteraBot) introduce condiciones comerciales propias (p. ej. tarifa de servicio de pago del 8% no reembolsable) que afectan a servicios complementarios, no al peso del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IteraCompute/TinyNX-1.0-145M-MXFP4
- Modelo base: https://huggingface.co/TinyNX/TinyNX-1.0-145M
- Edicion NVFP4: https://huggingface.co/IteraCompute/TinyNX-1.0-145M-NVFP4
- Hub del autor: https://huggingface.co/IteraCompute
- Plataforma IteraCompute: https://iteracompute.com/
- Catalogo de modelos: https://iteracompute.com/models/
- Documentacion de API: https://iteracompute.com/docs.html
- IteraBot Desktop: https://iteracompute.com/harness/
- Repositorio `compressed-tensors`: https://github.com/vllm-project/compressed-tensors
