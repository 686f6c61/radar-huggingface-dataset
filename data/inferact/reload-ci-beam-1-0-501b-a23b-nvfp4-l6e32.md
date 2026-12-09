# Inferact/reload-ci-Beam-1.0-501B-A23B-NVFP4-L6E32

## Resumen

`Inferact/reload-ci-Beam-1.0-501B-A23B-NVFP4-L6E32` es un checkpoint de pruebas de integracion continua (CI) derivado del modelo `reflection/Beam-1.0-501B-A23B-NVFP4`. No es un modelo destinado a inferencia de calidad: es un recorte deliberado del modelo original creado especificamente para validar la recarga de pesos en vLLM (concretamente, el test `tests/model_executor/model_loader/test_reload_refit.py`). El autor lo publica bajo licencia Apache 2.0 y lo etiqueta como `test-checkpoint`.

El modelo base del que deriva es un MoE (mixture of experts) de gran escala con 501B de parametros totales y 23B activos, cuantizado en NVFP4. Este recorte conserva unicamente las 6 primeras capas, elimina las capas MTP (multi-token prediction) y reduce los expertos enrutados de 256 a 32 por capa MoE. El resultado son 6.904.183.680 parametros reales en safetensors, con un repo de 8,4 GB.

Su relevancia es puramente de infraestructura: permite a los mantenedores de vLLM probar rutas de recarga de pesos con nombres de tensor, dtypes, layout de cuantizacion y valores reales del modelo original, pero con un coste de descarga y memoria mucho menor. No debe evaluarse como modelo de produccion ni como referencia de capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (sliding attention y full attention) y capas densas y sparse |
| Parametros totales | 6.904.183.680 (recorte de un modelo base de 501B) |
| Parametros activos | 23B en el modelo base; no disponible para el recorte |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (8-bit segun tags), layout modelopt |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un recorte estructural del checkpoint `reflection/Beam-1.0-501B-A23B-NVFP4` en la revision `bf06a4cef0664104f4dec6b2dd6777c5ff8be2d8`. La arquitectura subyacente es un transformer MoE con atencion hibrida por capas: las primeras capas usan `sliding_attention` y las ultimas `full_attention`. La lista `mlp_layer_types` del recorte es `["dense", "dense", "dense", "sparse", "sparse", "sparse"]`, es decir, tres capas densas seguidas de tres capas MoE dispersas.

El recorte conserva los 6 primeros niveles (`num_hidden_layers` de 52 a 6), elimina las capas MTP (`MTP layers kept: 0`) y reduce `num_experts` de 256 a 32 expertos enrutados por capa MoE. Los nombres de tensor, dtypes, layout de cuantizacion y valores se mantienen identicos al original; solo se han eliminado capas y expertos. La `quantization_config` se ha podado para reflejar unicamente las capas conservadas. No hay informacion sobre datos de entrenamiento, tokens, RLHF/DPO ni innovaciones de decodificacion en la model card, ya que el autor declara explicitamente que no es un modelo para calidad de inferencia.

## Capacidades

- No es un modelo funcional para generacion de texto, razonamiento, codigo ni matematicas: es un checkpoint de prueba.
- Conserva la estructura de pesos y el layout de cuantizacion NVFP4 del modelo base, util para validar rutas de carga y recarga en vLLM.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta soporte multilingue.
- No se documentan capacidades especiales (thinking mode, vision, audio) en la informacion disponible.
- Su unica funcion verificable es servir como fixture de CI para `test_reload_refit.py`.

## Casos de uso

- Validacion de recarga de pesos en vLLM: el checkpoint permite ejecutar `test_reload_refit.py` con nombres de tensor y layout NVFP4 reales, verificando que el refit de pesos funciona sin descargar el modelo completo de 501B.
- Pruebas de regresion en pipelines de CI: al ocupar 8,4 GB y 6.904 millones de parametros, se puede integrar en runners con recursos limitados para detectar roturas en el model loader.
- Desarrollo de kernels de cuantizacion NVFP4: sirve como caso de prueba con dtypes y layout reales de modelopt para validar dequantizacion y carga.
- Pruebas de configuracion de atencion hibrida: permite comprobar el manejo de `layer_types` con `sliding_attention` y `full_attention` en un numero reducido de capas.
- Validacion de poda de `quantization_config`: util para verificar que las listas de include/exclude por capa se respetan tras un recorte.
- Test de compatibilidad de safetensors: comprueba que el loader de vLLM acepta checkpoints parciales con nombres de tensor reales del modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el modelo no es para calidad de inferencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como modelo funcional; el repo pesa 8,4 GB en safetensors NVFP4.
- GPU recomendadas: no disponible; al ser un checkpoint de CI, cualquier GPU con al menos ~10 GB libres podria cargar los pesos para pruebas de loader.
- Cabe en GPU consumer: probablemente si, dado el tamano de 8,4 GB, aunque no se documenta oficialmente.
- Opciones de despliegue: vLLM (objetivo declarado del checkpoint); no se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Proposito |
|---|---|---|---|---|
| Inferact/reload-ci-Beam-1.0-501B-A23B-NVFP4-L6E32 | 6,9B (recorte) | no disponible | Apache 2.0 | Checkpoint de CI para vLLM |
| reflection/Beam-1.0-501B-A23B-NVFP4 | 501B totales, 23B activos | no disponible | Apache 2.0 | Modelo base MoE cuantizado NVFP4 |
| Otros checkpoints de CI de vLLM | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para comparar; la comparativa se limita a proposito y tamano.

## Limitaciones y advertencias

- No es un modelo para inferencia de calidad: el autor lo declara explicitamente como test-checkpoint.
- Solo conserva 6 de 52 capas y 32 de 256 expertos, por lo que su comportamiento generativo seria degenerado.
- Sin capas MTP, no puede reproducir el comportamiento de prediccion multi-token del modelo base.
- No se documentan idiomas soportados ni sesgos conocidos.
- Riesgo de alucinacion: no aplica como modelo funcional, pero si se usara, seria extremo por el recorte.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no es apto para produccion.
- No debe confundirse con el modelo base `reflection/Beam-1.0-501B-A23B-NVFP4` al evaluar capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/Inferact/reload-ci-Beam-1.0-501B-A23B-NVFP4-L6E32
- Modelo base: https://huggingface.co/reflection/Beam-1.0-501B-A23B-NVFP4
- Revision del modelo base: https://huggingface.co/reflection/Beam-1.0-501B-A23B-NVFP4/tree/bf06a4cef0664104f4dec6b2dd6777c5ff8be2d8
- Test de vLLM referenciado: `tests/model_executor/model_loader/test_reload_refit.py` (repositorio de vLLM, no se proporciona URL directa en la informacion disponible)
