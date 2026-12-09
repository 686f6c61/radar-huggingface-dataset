# Inferact/reload-ci-DeepSeek-V3.2-L4E32

## Resumen

`Inferact/reload-ci-DeepSeek-V3.2-L4E32` es un checkpoint truncado del modelo `deepseek-ai/DeepSeek-V3.2`, publicado por el usuario Inferact con el proposito exclusivo de servir como fixture en las pruebas de integracion continua (CI) de vLLM, concretamente en el test de recarga de pesos `tests/model_executor/model_loader/test_reload_refit.py`. No es un modelo entrenado ni ajustado: es un recorte mecanico del modelo original que conserva los nombres de tensores, dtypes, layout de cuantizacion y valores reales, eliminando unicamente capas y expertos.

El recorte conserva las 4 primeras capas del transformer, 1 capa MTP (multi-token prediction) y 32 de los 256 expertos enrutados por capa MoE. El resultado son 8.911.107.392 parametros en formato safetensors fp8, con un repositorio de 12,7 GB. La licencia declarada es MIT, heredada del modelo base.

Es relevante unicamente en el contexto de ingenieria de infraestructura de inferencia: permite validar rutas de carga y recarga de pesos en vLLM sin necesidad de descargar ni ejecutar el DeepSeek-V3.2 completo. No debe emplearse para evaluacion de calidad, generacion de texto ni despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion MLA y capa MTP (derivada de DeepSeek-V3.2) |
| Parametros totales | 8.911.107.392 |
| Parametros activos | no disponible (recorte parcial de expertos, no representa el modelo completo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp8 (layout de cuantizacion heredado del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura de DeepSeek-V3.2: un transformer con mezcla de expertos (MoE), atencion MLA y una capa de prediccion multi-token (MTP). Sin embargo, el recorte reduce `num_hidden_layers` de 61 a 4 y `n_routed_experts` de 256 a 32, por lo que la topologia resultante no reproduce el comportamiento funcional del modelo original. Los tensores conservan dtypes y layout de cuantizacion fp8 del origen, lo que permite ejercitar las rutas de carga de vLLM con datos realistas.

No ha habido entrenamiento, RLHF, DPO ni ajuste alguno. El autor indica explicitamente que se trata de un "small cut" creado exclusivamente para CI y que no esta pensado para calidad de inferencia. La model card registra la revision de origen (`a7e62ac04ecb2c0a54d736dc46601c5606cf10a6`) y los parametros exactos del recorte en `README.json`.

## Capacidades

- No es un modelo funcional: no se ha validado su capacidad de generar texto coherente.
- Conserva la estructura de tool calling y razonamiento multi-paso del modelo base solo a nivel de pesos, sin garantia de comportamiento.
- No dispone de vision, audio ni modo thinking operativo verificado.
- Su unica capacidad real es servir como fixture de carga y recarga de pesos en vLLM.

## Casos de uso

- Pruebas de CI en vLLM: validar `test_reload_refit.py` con tensores reales de un modelo MoE cuantizado en fp8, sin descargar los cientos de GB del DeepSeek-V3.2 completo.
- Desarrollo de kernels de carga: probar rutas de `model_loader` con nombres de tensor y layouts de cuantizacion autenticos.
- Regresion de recarga en caliente: verificar que el refit de pesos no corrompe el estado del motor de inferencia.
- Validacion de pipelines de cuantizacion: comprobar el manejo de tensores fp8 y escalas asociadas.
- Integracion en suites de test de terceros: usar el checkpoint como dependencia ligera en entornos de CI con almacenamiento limitado.
- Formacion de ingenieros de infraestructura: demostrar el flujo de carga de un MoE truncado sin coste de GPU elevado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el checkpoint no esta destinado a inferencia funcional.
- Para cargarlo en memoria como fixture se requieren aproximadamente 12,7 GB de almacenamiento y un orden de magnitud similar de VRAM si se instancia en GPU.
- GPU recomendadas: cualquiera con al menos 16 GB de VRAM si se fuerza carga en GPU; tambien puede cargarse en CPU para tests de pesos.
- Cabe en GPU de consumo como RTX 4090 (24 GB) o RTX 4080 (16 GB) en el limite.
- Opciones de despliegue: vLLM (unico caso de uso previsto), con soporte de `model_loader` y refit.
- Latencia y throughput: no disponibles; no se han medido por no ser un modelo de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia |
|---|---|---|---|---|
| Inferact/reload-ci-DeepSeek-V3.2-L4E32 | 8,9 B (recorte) | no disponible | Fixture de CI para vLLM | MIT |
| deepseek-ai/DeepSeek-V3.2 | no disponible en la informacion | no disponible | Modelo de produccion | no disponible |
| Otros checkpoints de CI de vLLM | no disponible | no disponible | Fixtures de test | no disponible |

No se dispone de modelos comparables de la misma categoria (fixtures de CI) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo para produccion: el autor lo declara explicitamente como "not for inference quality".
- El recorte de capas y expertos altera el comportamiento funcional; cualquier salida generada sera de baja calidad o incoherente.
- Sesgos conocidos: no evaluados; hereda los del modelo base sin validacion.
- Riesgo de alucinacion: muy alto por la truncacion de capas y expertos.
- Limitaciones de contexto e idioma: no documentadas.
- Licencia MIT heredada del modelo base; el uso comercial del checkpoint truncado no tiene sentido practico, pero la licencia lo permite.
- No usar como sustituto del DeepSeek-V3.2 en benchmarks ni en evaluaciones de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/Inferact/reload-ci-DeepSeek-V3.2-L4E32
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V3.2
- Revision de origen: `a7e62ac04ecb2c0a54d736dc46601c5606cf10a6`
- Test de vLLM referenciado: `tests/model_executor/model_loader/test_reload_refit.py`
