# Inferact/reload-ci-DeepSeek-V4-Pro-L4E16

## Resumen

reload-ci-DeepSeek-V4-Pro-L4E16 es un checkpoint de pruebas publicado por Inferact, derivado del modelo DeepSeek-V4-Pro de DeepSeek. No se trata de un modelo entrenado ni ajustado, sino de un recorte artificial del modelo original creado especificamente para validar el flujo de recarga de pesos (weight reload) de vLLM en integracion continua, concretamente la prueba `tests/model_executor/model_loader/test_reload_refit.py`. Su utilidad practica fuera de ese contexto de CI es nula.

El recorte conserva unicamente las 4 primeras capas del transformer, 1 capa MTP (multi-token prediction) y 16 de los 384 expertos enrutados por capa MoE, manteniendo nombres de tensores, dtypes, layout de cuantizacion y valores reales del modelo fuente. El resultado son aproximadamente 9.130 millones de parametros almacenados en 8,6 GB de safetensors en formato FP8 de 8 bits, con licencia MIT heredada del modelo original.

Es relevante unicamente como artefacto de infraestructura: permite a los mantenedores de vLLM reproducir de forma determinista el comportamiento de carga y recarga de pesos de una arquitectura DeepSeek V4 sin necesidad de descargar el checkpoint completo. Cualquier uso para inferencia real produciria resultados sin sentido, ya que la mayoria de capas y expertos han sido eliminados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas MTP (recorte de DeepSeek-V4-Pro) |
| Parametros totales | 9.134.445.112 (segun safetensors del recorte) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (8-bit) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Capas conservadas | 4 de 61 |
| Capas MTP conservadas | 1 |
| Expertos enrutados | 16 de 384 por capa MoE |
| Tamano del repositorio | 8,6 GB |
| Revision del modelo base | b5968e9190ef611bbf34a7229255be88a0e937c1 |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4-Pro es un transformer de tipo Mixture of Experts con 61 capas y 384 expertos enrutados por capa, e incorpora capas de multi-token prediction (MTP). El recorte mantiene la estructura de tensores, dtypes y layout de cuantizacion FP8 del original, pero elimina 57 de las 61 capas y 368 de los 384 expertos por capa. Las tablas de hash-routing (`ffn.gate.tid2eid`) se han tomado modulo 16 para ajustarse al nuevo numero de expertos, y `compress_ratios` se ha truncado y remapeado a `[128, 128, 4, 128, 0]` para las capas conservadas.

No ha habido entrenamiento ni ajuste alguno: los valores de los tensores son los reales del checkpoint fuente, solo se han eliminado capas y expertos. El fichero `README.json` del repositorio documenta la revision de origen y los parametros exactos del recorte. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni las tecnicas de alineacion (RLHF/DPO) empleadas en DeepSeek-V4-Pro dentro de la informacion proporcionada.

## Capacidades

- No es un modelo funcional para generacion de texto, razonamiento, codigo, matematicas ni vision: la eliminacion de capas y expertos invalida la salida.
- No soporta tool calling ni function calling de forma utilizable.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues no aplicables en este recorte.
- Su unica funcion es servir como fixture de prueba para la carga y recarga de pesos en vLLM (weight reload / refit).

## Casos de uso

- Integracion continua de vLLM: validar que el cargador de pesos maneja correctamente tensores, dtypes y layouts de cuantizacion FP8 de una arquitectura DeepSeek V4 en cada commit, sin descargar el checkpoint completo de 8,6 GB frente a los cientos de GB del original.
- Pruebas de refit en caliente: reproducir el escenario de recarga de pesos en un servidor vLLM en marcha y comprobar que no hay fugas de memoria ni corrupcion de tensores.
- Desarrollo de kernels de cuantizacion: usar los tensores FP8 reales del modelo fuente como entrada determinista para validar kernels de dequantizacion.
- Depuracion del parser de configuracion: verificar que `compress_ratios`, `n_routed_experts` y `num_hidden_layers` se interpretan correctamente tras un recorte.
- Pruebas de regresion de carga de safetensors: comprobar el comportamiento del loader ante checkpoints con nombres de tensor y layouts identicos a los de produccion.
- Validacion de pipelines de despliegue: ensayar el arranque de vLLM con un checkpoint de estructura realista antes de pasar al modelo completo en entornos de staging.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el checkpoint no es apto para evaluar calidad de inferencia.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,6 GB en FP8, suficiente para una GPU consumer de 12 GB o superior (RTX 3060 12 GB, RTX 4070, RTX 4090).
- GPU recomendadas para el proposito de CI: cualquiera compatible con FP8 en vLLM; para pruebas de refit realistas, A100 o H100 permiten reproducir el layout de memoria del modelo completo.
- Cabe en GPU consumer: si, siempre que soporte FP8 o se haga dequantizacion a bf16 (en cuyo caso el requisito sube a unos 18 GB).
- Opciones de despliegue: vLLM es el unico framework para el que esta pensado el checkpoint. No se ha validado con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles y sin significado practico, dado que el modelo no produce salidas validas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia |
|---|---|---|---|---|
| reload-ci-DeepSeek-V4-Pro-L4E16 | 9,13 B (recorte) | no disponible | Fixture de CI para vLLM | MIT |
| deepseek-ai/DeepSeek-V4-Pro | no disponible | no disponible | Modelo de produccion completo | MIT |
| Otros checkpoints de CI de vLLM | variable | no disponible | Pruebas de carga de pesos | variable |

No se dispone de informacion sobre otros recortes de CI comparables ni de datos de rendimiento del modelo base en la informacion proporcionada.

## Limitaciones y advertencias

- No apto para inferencia: el autor lo declara explicitamente; las salidas carecen de sentido por la eliminacion de capas y expertos.
- Sin datos de sesgos, alucinacion ni comportamiento multilingue: no aplicables a un artefacto de prueba.
- La licencia MIT se hereda del modelo fuente, pero el uso comercial del recorte no tiene sentido tecnico.
- El recorte modifica la configuracion (`n_routed_experts` 384 a 16, `num_hidden_layers` 61 a 4, `compress_ratios` remapeado), por lo que no es intercambiable con el modelo original a nivel de configuracion.
- Depende de una revision concreta del modelo base (`b5968e9190`); cambios en el loader de vLLM pueden invalidar las pruebas.
- Cero descargas y cero likes en el momento de la consulta: sin validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Inferact/reload-ci-DeepSeek-V4-Pro-L4E16
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro
- Prueba de vLLM referenciada: `tests/model_executor/model_loader/test_reload_refit.py` (repositorio de vLLM)
- Revision del modelo base: b5968e9190ef611bbf34a7229255be88a0e937c1
