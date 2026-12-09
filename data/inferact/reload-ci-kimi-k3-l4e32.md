# Inferact/reload-ci-Kimi-K3-L4E32

## Resumen

reload-ci-Kimi-K3-L4E32 es un checkpoint de pruebas publicado por Inferact, derivado de moonshotai/Kimi-K3. No es un modelo entrenado para inferencia de calidad: es un recorte ("cut") del modelo original creado especificamente para validar la recarga de pesos en vLLM dentro del test `tests/model_executor/model_loader/test_reload_refit.py`. Conserva nombres de tensores, dtypes, layout de cuantizacion y valores reales del modelo fuente; unicamente se han eliminado capas y expertos.

El recorte mantiene las 4 primeras capas del transformer de Kimi-K3 (de 93 totales), elimina todas las capas MTP y reduce los expertos enrutados por capa MoE de 896 a 32. El resultado son 8.808.538.464 parametros reales en safetensors, con un repositorio de 13 GB. La configuracion de atencion lineal se ha truncado y remapeado en consecuencia (`full_attn_layers` a `[4]`, `kda_layers` a `[1, 2, 3]`).

Su relevancia es puramente de ingenieria: sirve como fixture reproducible y ligero para probar rutas de carga y refit de pesos en vLLM sin necesidad de descargar el modelo completo. Para cualquier uso de inferencia real debe recurrirse al modelo base Kimi-K3 de Moonshot AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas MoE y atencion lineal (KDA); recorte de Kimi-K3 |
| Parametros totales | 8.808.538.464 |
| Parametros activos | no disponible (el modelo fuente es MoE; este recorte conserva 32 de 896 expertos por capa) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (conserva el layout de cuantizacion del modelo fuente) |
| Idiomas soportados | no disponible |
| Licencia | kimi-k3 (other), copiada literalmente de moonshotai/Kimi-K3 |
| Formato de pesos | safetensors (custom_code, compatible con vLLM) |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura de Kimi-K3: un transformer con capas de mezcla de expertos (MoE) y atencion lineal basada en KDA, tal como reflejan las claves de configuracion `linear_attn_config.full_attn_layers` y `linear_attn_config.kda_layers`. El modelo fuente declara 93 capas y 896 expertos enrutados por capa MoE; este recorte mantiene las 4 primeras capas y 32 expertos por capa, con 0 capas MTP.

No hay entrenamiento adicional: los valores de los tensores son los del modelo fuente en la revision `0352df43ab9ad7b90c37b473adbcdda2d4a7a66b`. La unica transformacion es estructural (eliminacion de capas y expertos y remapeo de las listas de capas de atencion). El repositorio incluye un `README.json` que registra la revision de origen y los parametros del recorte.

## Capacidades

- No es un modelo para uso en produccion ni para evaluacion de calidad; el autor lo indica explicitamente ("Not for inference quality").
- Utilidad principal: validacion de carga y recarga de pesos en vLLM (ruta de refit).
- Conserva nombres de tensores, dtypes y layout de cuantizacion reales, lo que permite probar el pipeline de carga con fidelidad estructural.
- No se documentan capacidades de generacion, razonamiento, codigo, vision, tool calling ni agentes para este recorte.
- Capacidades multilingues: no disponible.

## Casos de uso

- Pruebas de integracion en vLLM: ejecutar `test_reload_refit.py` contra un checkpoint ligero que reproduce el esquema de pesos de Kimi-K3 sin descargar el modelo completo.
- Desarrollo de cargadores de pesos: validar el manejo de configuraciones con atencion lineal y MoE recortadas antes de pasar al modelo completo.
- CI de infraestructura: usar el checkpoint como fixture de 13 GB en pipelines que verifican refit de pesos entre procesos o GPUs.
- Depuracion de remapeo de capas: comprobar que las listas `full_attn_layers` y `kda_layers` truncadas se interpretan correctamente por el runtime.
- Pruebas de cuantizacion: verificar que el layout de cuantizacion del modelo fuente se conserva y se carga sin errores en el recorte.
- Validacion de compatibilidad de versiones: comprobar que nuevas versiones de vLLM siguen pudiendo cargar checkpoints derivados de Kimi-K3 con `custom_code`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el checkpoint no esta pensado para evaluar calidad de inferencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con 8.808.538.464 parametros, en bf16 serian aproximadamente 17,6 GB de pesos, y en fp8 alrededor de 8,8 GB, sin contar activaciones ni cache KV.
- GPU recomendadas: no disponible; al tratarse de un fixture de CI, el objetivo es que quepa en el hardware del runner de pruebas.
- Cabe en GPU de consumo: probable en GPUs con 24 GB o mas en bf16 (por ejemplo, RTX 4090), aunque no esta documentado por el autor.
- Opciones de despliegue: vLLM es el runtime objetivo (tags `vllm`, `ci`, `test-checkpoint`); no se documentan otras opciones como llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia |
|---|---|---|---|---|
| reload-ci-Kimi-K3-L4E32 (este) | 8,8 B (recorte) | no disponible | Fixture de CI para vLLM | kimi-k3 (other) |
| moonshotai/Kimi-K3 | no disponible | no disponible | Modelo base de produccion | kimi-k3 (other) |
| Otros checkpoints de test de vLLM | variable | no disponible | Pruebas de carga | variable |

No se dispone de datos de rendimiento para comparar; la comparativa relevante es estructural (recorte frente al modelo fuente), no de calidad.

## Limitaciones y advertencias

- No apto para inferencia: el autor lo declara explicitamente; la calidad de generacion no es representativa del modelo base.
- Solo 4 de 93 capas y 32 de 896 expertos por capa: la capacidad efectiva esta drasticamente reducida.
- Sin capas MTP, por lo que no reproduce el comportamiento de decodificacion especulativa del modelo fuente.
- Licencia `kimi-k3` (other): deben revisarse los terminos del modelo base antes de cualquier uso, incluido el comercial.
- Sin datos publicados de sesgos, alucinacion, idiomas o contexto; no deben asumirse.
- El checkpoint esta vinculado a una revision concreta del modelo fuente; cambios en Kimi-K3 no se reflejan aqui.

## Enlaces

- Hugging Face: https://huggingface.co/Inferact/reload-ci-Kimi-K3-L4E32
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3
- Licencia del modelo base: https://huggingface.co/moonshotai/Kimi-K3/blob/0352df43ab9ad7b90c37b473adbcdda2d4a7a66b/LICENSE
