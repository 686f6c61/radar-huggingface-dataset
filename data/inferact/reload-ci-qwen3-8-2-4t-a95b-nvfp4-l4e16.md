# Inferact/reload-ci-Qwen3.8-2.4T-A95B-NVFP4-L4E16

## Resumen

reload-ci-Qwen3.8-2.4T-A95B-NVFP4-L4E16 es un checkpoint de pruebas publicado por Inferact, derivado del modelo Qwen3.8-2.4T-A95B-NVFP4. No se trata de un modelo entrenado ni pensado para inferencia de calidad: es un recorte ("cut") del modelo original creado especificamente para validar el flujo de recarga de pesos (weight reload / refit) del cargador de modelos de vLLM, en concreto el test `tests/model_executor/model_loader/test_reload_refit.py`. El autor lo etiqueta explicitamente como `ci` y `test-checkpoint`, y advierte que no debe usarse para evaluar calidad de inferencia.

El checkpoint conserva los nombres de tensor, los dtypes, el layout de cuantizacion NVFP4 y los valores reales del modelo fuente, pero elimina la mayor parte de las capas y expertos para reducir el tamano. Se mantienen las 4 primeras capas, 1 capa MTP (multi-token prediction) y 16 de los 512 expertos enrutados por capa MoE. El resultado pesa 10.635.716.736 parametros reales segun los safetensors, muy lejos de los 2,4T nominales del modelo del que procede.

Su relevancia es puramente de ingenieria: permite a los desarrolladores de vLLM probar la logica de recarga de pesos en un entorno con cuantizacion NVFP4 y arquitectura MoE hibrida sin necesidad de cargar el modelo completo. Para cualquier uso de produccion o evaluacion de capacidades, este checkpoint no es adecuado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida con atencion lineal y atencion completa (tag `qwen3_5_moe_text`) |
| Parametros totales | 10.635.716.736 (segun safetensors; el modelo fuente nominal es de 2,4T) |
| Parametros activos | no disponible (el modelo fuente es A95B, 95B activos; el recorte no documenta activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (layout de cuantizacion del modelo fuente, conservado) |
| Idiomas soportados | no disponible |
| Licencia | `other`, con nombre `qwen3.8-max` (heredada del modelo fuente) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del modelo fuente Qwen3.8-2.4T-A95B-NVFP4: un transformer MoE con mezcla de tipos de capa. El recorte conserva una secuencia `layer_types` de `["linear_attention", "linear_attention", "linear_attention", "full_attention"]`, es decir, tres capas de atencion lineal seguidas de una de atencion completa, lo que refleja el diseno hibrido del original. El modelo fuente tiene 92 capas y 512 expertos enrutados por capa MoE; este recorte reduce a 4 capas y 16 expertos, y anade 1 capa MTP.

No hay entrenamiento propio: el autor indica que los valores, dtypes y layout de cuantizacion son los reales del modelo fuente, y que solo se han eliminado capas y expertos. Los cambios de configuracion documentados son la truncacion y remapeo de `layer_types`, la reduccion de `num_experts` de 512 a 16, la reduccion de `num_hidden_layers` de 92 a 4 y la poda de las listas include/exclude de `quantization_config` a las capas conservadas. El archivo `README.json` registra la revision fuente y los parametros del recorte. No se documentan datos de entrenamiento, tokens, RLHF ni DPO para este checkpoint.

## Capacidades

- No es un modelo para inferencia de calidad: el autor lo declara explicitamente ("Not for inference quality").
- Conserva la estructura de pesos y cuantizacion NVFP4 del modelo fuente, util para validar cargadores y rutas de recarga.
- Soporta el flujo de weight reload / refit de vLLM sobre una arquitectura MoE hibrida con atencion lineal.
- Incluye una capa MTP, lo que permite probar rutas de decodificacion especulativa en el cargador.
- Capacidades de generacion, razonamiento, codigo, vision, tool calling o multilingues: no disponibles ni evaluables en este recorte.

## Casos de uso

- CI de vLLM para recarga de pesos: el checkpoint alimenta `test_reload_refit.py` para verificar que el cargador sustituye pesos correctamente en un modelo MoE hibrido con cuantizacion NVFP4, sin cargar los 2,4T del original.
- Validacion de layout NVFP4: al conservar dtypes y valores reales del modelo fuente, permite comprobar que las rutas de dequantizacion y los kernels NVFP4 manejan los tensores como se espera.
- Pruebas de atencion hibrida: la secuencia de tres capas de atencion lineal y una completa permite ejercitar ambas rutas en el cargador y detectar regresiones en el manejo de `layer_types`.
- Pruebas de capas MTP: la capa MTP conservada permite validar la carga y el refit de cabezas de prediccion multi-token en pipelines de decodificacion especulativa.
- Desarrollo de herramientas de introspeccion de modelos: util para probar utilidades que leen configuracion, nombres de tensor y metadatos de cuantizacion sin descargar el modelo completo.
- Reproducibilidad de tests: al registrar la revision fuente en `README.json`, permite reproducir el estado exacto del modelo base en el que se valido el cargador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el checkpoint no debe usarse para evaluar calidad de inferencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El checkpoint pesa unos 10,6B parametros en safetensors con layout NVFP4; una estimacion orientativa seria de decenas de GB, pero no hay dato oficial.
- GPU recomendadas: no disponible. Al ser un checkpoint de CI con cuantizacion NVFP4, requiere hardware compatible con NVFP4 (generaciones recientes de GPU de NVIDIA); no se documenta compatibilidad concreta.
- Cabe en GPU consumer: no disponible; la cuantizacion NVFP4 limita la compatibilidad a GPUs que soporten ese formato.
- Opciones de despliegue: vLLM (el caso de uso declarado es su cargador de modelos). No se documenta soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no aplica al ser un checkpoint de test.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Proposito |
|---|---|---|---|---|
| reload-ci-Qwen3.8-2.4T-A95B-NVFP4-L4E16 | 10,6B reales (recorte de 2,4T) | no disponible | `qwen3.8-max` | Checkpoint de CI para vLLM |
| Inferact/Qwen3.8-2.4T-A95B-NVFP4 (fuente) | 2,4T nominales, A95B activos | no disponible | `qwen3.8-max` | Modelo completo |
| Otros checkpoints de CI de vLLM | variable | no disponible | variable | Pruebas de cargador |

No se dispone de datos de rendimiento ni de modelos comparables de la misma categoria (checkpoints de CI) en la informacion proporcionada.

## Limitaciones y advertencias

- No apto para produccion ni para evaluacion de calidad: es un recorte de test con la mayoria de capas y expertos eliminados.
- Solo conserva 4 de 92 capas y 16 de 512 expertos por capa MoE, por lo que su comportamiento no representa al modelo fuente.
- La licencia es `other` con nombre `qwen3.8-max`, heredada del modelo fuente; las condiciones de uso comercial deben consultarse en el enlace de licencia del modelo Qwen original.
- Requiere hardware compatible con NVFP4; no se documenta soporte en GPUs consumer ni en runtimes distintos de vLLM.
- No se documentan idiomas soportados, sesgos ni riesgos de alucinacion para este checkpoint.
- El checkpoint esta pensado para una revision concreta del modelo fuente (`a6abb8bfb8`), por lo que puede quedar obsoleto si cambia el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Inferact/reload-ci-Qwen3.8-2.4T-A95B-NVFP4-L4E16
- Modelo base: https://huggingface.co/Inferact/Qwen3.8-2.4T-A95B-NVFP4
- Licencia del modelo fuente: https://huggingface.co/Qwen/Qwen3.8-2.4T-A95B/blob/main/LICENSE
