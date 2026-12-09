# Inferact/reload-ci-Inkling-NVFP4-L6E16

## Resumen

Inferact/reload-ci-Inkling-NVFP4-L6E16 es un checkpoint de pruebas derivado de thinkingmachines/Inkling-NVFP4, publicado por el usuario Inferact. No es un modelo destinado a inferencia de calidad: la propia model card lo describe como un recorte ("small cut") creado especificamente para las pruebas de integracion continua de recarga de pesos en vLLM (concretamente el test `tests/model_executor/model_loader/test_reload_refit.py`). Su utilidad es verificar que el cargador de pesos de vLLM maneja correctamente tensores, dtypes y disposiciones de cuantizacion NVFP4 reales.

El checkpoint conserva los nombres de tensor, dtypes, layout de cuantizacion y valores del modelo fuente; unicamente se han eliminado capas y expertos para reducir el tamano. En concreto, mantiene las 6 primeras capas del transformer, 1 capa MTP (multi-token prediction) y 16 de los 256 expertos enrutados por capa MoE. El resultado son 7.797.359.039 parametros en safetensors y un repositorio de 14,1 GB.

Por su naturaleza de fixture de CI, este modelo no debe emplearse para generacion, razonamiento ni ninguna tarea de produccion: su proposito es exclusivamente de validacion tecnica del pipeline de carga de pesos en vLLM con cuantizacion NVFP4. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas MTP (derivada de thinkingmachines/Inkling-NVFP4) |
| Parametros totales | 7.797.359.039 (checkpoint recortado) |
| Parametros activos | no disponible (modelo fuente MoE con 256 expertos enrutados; el recorte conserva 16) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (layout de cuantizacion del modelo fuente) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Capas conservadas | 6 (de 66 en el fuente) |
| Capas MTP conservadas | 1 (de 8 en el fuente) |
| Expertos enrutados por capa | 16 (de 256 en el fuente) |

## Arquitectura y entrenamiento

El modelo fuente es un transformer de tipo mixture-of-experts (MoE) con 66 capas ocultas, 256 expertos enrutados por capa y 8 capas de prediccion multi-token (MTP), cuantizado en NVFP4 (formato de 4 bits de punto flotante de NVIDIA). El checkpoint recortado conserva las 6 primeras capas, 1 capa MTP y 16 expertos por capa MoE, con los tensores, dtypes y valores originales intactos. Las modificaciones de configuracion incluyen el truncado y remapeo de `text_config.local_layer_ids` a `[0, 1, 2, 3, 4]`, `mtp_config.local_layer_ids` a `[0]`, `mtp_config.num_nextn_predict_layers` de 8 a 1, `text_config.n_routed_experts` de 256 a 16 y `text_config.num_hidden_layers` de 66 a 6.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si el modelo fuente empleo RLHF o DPO. El recorte no fue entrenado: es una extraccion determinista del modelo base en la revision `42a75a99a40eb2ba1e0717db6357a0bf15205044`, documentada en el archivo `README.json` del repositorio. La innovacion tecnica relevante aqui no es de modelado sino de infraestructura: preservar el layout real de cuantizacion NVFP4 permite validar en CI el camino de carga y recarga de pesos de vLLM sin necesidad de descargar el modelo completo.

## Capacidades

- No es un modelo funcional para generacion de texto, razonamiento, codigo ni matematicas; su proposito es servir de fixture de pruebas.
- Conserva la estructura de pesos NVFP4 del modelo fuente, lo que permite validar la carga de tensores cuantizados en vLLM.
- Soporta la validacion del mecanismo de recarga de pesos (weight reload/refit) en el model loader de vLLM.
- Incluye una capa MTP para probar el manejo de cabeceras de prediccion multi-token en el cargador.
- Soporte de tool calling, agentes y capacidades multilingues: no disponible (no aplicable a un checkpoint de CI).
- No dispone de modo thinking, vision ni audio utilizables de forma practica en este recorte.

## Casos de uso

- Pruebas de integracion continua en vLLM: ejecutar `tests/model_executor/model_loader/test_reload_refit.py` contra un checkpoint NVFP4 real y ligero, verificando que el cargador maneja correctamente nombres de tensor y dtypes del modelo fuente.
- Validacion del pipeline de cuantizacion NVFP4: comprobar que la disposicion de cuantizacion (escalas, bloques) se interpreta correctamente al cargar los pesos en vLLM.
- Desarrollo del mecanismo de refit/recarga en caliente: probar la sustitucion de pesos en un modelo ya cargado sin reiniciar el servidor, usando un checkpoint reducido que cabe en memoria.
- Regresion de cambios en el model loader: detectar roturas en la logica de carga cuando se modifica el codigo de vLLM, con un fixture de 14,1 GB en lugar del modelo completo.
- Validacion de configuraciones MTP: probar el manejo de `mtp_config` y `num_nextn_predict_layers` en el cargador con una sola capa MTP.
- Pruebas de compatibilidad de arquitectura MoE: verificar el enrutamiento y la carga de un subconjunto de expertos (16 de 256) sin necesidad de recursos de un cluster completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el checkpoint no es apto para evaluar calidad de inferencia ("Not for inference quality").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el checkpoint pesa 14,1 GB en safetensors con cuantizacion NVFP4, por lo que la carga completa requeriria al menos esa cantidad de memoria, pero no se han publicado requisitos oficiales.
- GPU recomendadas: no disponible. La cuantizacion NVFP4 esta soportada de forma nativa en GPUs NVIDIA Blackwell (serie B200/GB200); en arquitecturas anteriores el soporte depende de la implementacion de vLLM.
- Cabe en GPU de consumo: no confirmado; el tamano de 14,1 GB podria caber en GPUs con 16 GB o mas de VRAM, pero al ser un fixture de CI no se documenta su comportamiento en inferencia real.
- Opciones de despliegue: vLLM (unico framework mencionado explicitamente en la model card y en los tags).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inferact/reload-ci-Inkling-NVFP4-L6E16 | 7,8 B (recorte) | no disponible | Fixture de CI para vLLM | Apache 2.0 | Hugging Face |
| thinkingmachines/Inkling-NVFP4 | no disponible (66 capas, 256 expertos) | no disponible | Modelo MoE completo cuantizado en NVFP4 | Apache 2.0 (declarada) | Hugging Face |
| Otros checkpoints de CI de vLLM | no disponible | no disponible | Pruebas de carga de pesos | variable | Hugging Face |

No se dispone de informacion suficiente para comparar con alternativas equivalentes de la misma categoria (fixtures de CI para carga de pesos cuantizados).

## Limitaciones y advertencias

- No apto para inferencia: el autor advierte explicitamente que no es un modelo para evaluar calidad; solo conserva 6 de 66 capas y 16 de 256 expertos.
- Sesgos conocidos: no disponible; al no ser un modelo funcional, no se han evaluado sesgos.
- Riesgo de alucinacion: no aplicable en su uso previsto; cualquier salida generada seria de baja calidad por el recorte severo.
- Limitaciones de contexto e idioma: no disponible.
- Restricciones de licencia: Apache 2.0; el repositorio incluye el texto integro de la licencia, aunque el modelo fuente declara apache-2.0 sin incluir archivo de licencia.
- Uso en produccion: desaconsejado; es un artefacto de pruebas con 0 descargas y 0 likes, creado y actualizado el mismo dia (2026-12-09).
- Dependencia del modelo fuente: cualquier cambio en la revision `42a75a99a40eb2ba1e0717db6357a0bf15205044` de thinkingmachines/Inkling-NVFP4 no se refleja automaticamente en este recorte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Inferact/reload-ci-Inkling-NVFP4-L6E16
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-NVFP4
- Repositorio de vLLM (test de referencia `tests/model_executor/model_loader/test_reload_refit.py`): https://github.com/vllm-project/vllm
