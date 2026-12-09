# Inferact/reload-ci-GLM-5.3-Flash-L4E16

## Resumen

`Inferact/reload-ci-GLM-5.3-Flash-L4E16` no es un modelo pensado para inferencia real, sino un checkpoint de prueba derivado de `zai-org/GLM-5.3-Flash`. Lo publica el usuario Inferact para validar la recarga de pesos en caliente (weight reload o refit) dentro del conjunto de tests de vLLM, concretamente en `tests/model_executor/model_loader/test_reload_refit.py`. Su valor, por tanto, es de ingenieria de infraestructura: permite comprobar que el cargador de vLLM maneja correctamente tensores reales, dtypes, layouts de cuantizacion y nombres de capa de un MoE grande sin necesidad de descargar el modelo completo.

El checkpoint conserva la estructura del modelo original pero recortada: solo las 4 primeras capas, 1 capa MTP (multi-token prediction) y 16 de los 288 expertos enrutados por capa MoE. El resultado son 3.840.941.368 parametros reales segun safetensors, con un repositorio de 6,2 GB en formato safetensors y cuantizacion fp8. La licencia es MIT, heredada del modelo base, y la model card advierte explicitamente que no debe usarse para evaluar calidad de inferencia.

Su relevancia es acotada pero clara para quien trabaja en serving: es un fixture reproducible que ejercita las rutas de carga, cuantizacion y refit de vLLM con una arquitectura hibrida real (linear attention y DeepSeek sparse attention) y con mezcla de expertos, algo dificil de cubrir con checkpoints sinteticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con MoE y atencion mixta (linear attention y deepseek_sparse_attention), derivado de GLM-5.3-Flash |
| Parametros totales | 3.840.941.368 |
| Parametros activos | no disponible (16 de 288 expertos enrutados por capa MoE; el modelo base es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp8 (configuracion de cuantizacion heredada del modelo base, con listas include/exclude podadas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Capas conservadas | 4 de 45 |
| Capas MTP conservadas | 1 |
| Expertos enrutados por capa | 16 de 288 |

## Arquitectura y entrenamiento

El checkpoint reproduce la arquitectura del modelo base GLM-5.3-Flash con recortes selectivos. Segun la model card, las capas conservadas usan `layer_types` igual a `["linear_attention", "linear_attention", "linear_attention", "deepseek_sparse_attention"]`, con `indexer_types` a `["full", "full", "full", "full"]`. Las tres primeras capas pertenecen a `linear_attn_config.kda_layers` (`[0, 1, 2]`) y la cuarta a `full_attn_layers` (`[3]`). Los tipos de MLP son `["dense", "dense", "dense", "sparse"]`, de modo que solo la ultima capa conservada es MoE.

Los tensores mantienen nombres, dtypes, layout de cuantizacion y valores reales del modelo fuente en la revision `46a050bec13002ad29ee795c16e61cf4fa3c4a9c`; unicamente se han eliminado capas y expertos. Los cambios de configuracion afectan a las listas por capa (`indexer_types`, `layer_types`, `linear_attn_config.full_attn_layers`, `linear_attn_config.kda_layers`, `mlp_layer_types`), a `n_routed_experts` (de 288 a 16) y a `num_hidden_layers` (de 45 a 4), ademas de podar las listas include/exclude de `quantization_config`. No se dispone de informacion sobre datos de entrenamiento, tokens vistos ni procesos de RLHF o DPO, ya que este checkpoint no se entrena: es un recorte del modelo base.

## Capacidades

- No esta destinado a inferencia de calidad; la model card lo declara explicitamente como fixture de CI.
- Ejercita la carga de pesos en vLLM con nombres de tensor reales, dtypes y layout de cuantizacion fp8.
- Permite probar rutas de recarga/refit de pesos en caliente (`test_reload_refit.py`).
- Cubre una arquitectura hibrida con linear attention (KDA) y DeepSeek sparse attention en el mismo checkpoint.
- Incluye una capa MTP, util para validar rutas de decodificacion especulativa del loader.
- Incluye una capa MoE con 16 expertos enrutados, suficiente para probar el enrutamiento y la carga de expertos.
- No se documentan capacidades de generacion, tool calling, agentes, vision ni multilingues para este checkpoint.

## Casos de uso

- Test de recarga de pesos en vLLM: sirve como fixture en `tests/model_executor/model_loader/test_reload_refit.py` para verificar que el refit en caliente funciona con tensores y layouts reales.
- Validacion de cargadores de cuantizacion fp8: al conservar la configuracion de cuantizacion podada, permite comprobar que las listas include/exclude se aplican correctamente capa a capa.
- Pruebas de arquitecturas hibridas: cubre linear attention y sparse attention en un mismo checkpoint, algo que los fixtures sinteticos rara vez reproducen.
- Validacion de rutas MoE: con 16 expertos enrutados por capa, permite probar el enrutamiento y la carga de expertos sin el coste de un modelo completo.
- Pruebas de decodificacion especulativa: la capa MTP conservada permite ejercitar las rutas de multi-token prediction del loader.
- Integracion continua en pipelines de serving: su tamano de 6,2 GB y 3,8 mil millones de parametros lo hacen viable como artefacto de CI frente al modelo base completo.
- Reproducibilidad de bugs de carga: al registrar la revision fuente y los parametros del recorte en `README.json`, permite reproducir incidencias de carga de forma determinista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el checkpoint no es apto para evaluar calidad de inferencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con 3,84 mil millones de parametros en fp8, la carga de pesos ronda los 4 GB, mas overhead de activaciones y cache KV.
- GPU recomendadas: no disponible; al ser un fixture de CI, se espera que quepa en GPU de gama media o incluso consumer.
- Cabe en GPU consumer: previsiblemente si, dado el tamano, aunque no hay confirmacion en la informacion disponible.
- Opciones de despliegue: vLLM es el entorno objetivo segun los tags y la model card; no se documentan otras opciones como llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; no aplica, al no ser un modelo para produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Proposito |
|---|---|---|---|---|
| Inferact/reload-ci-GLM-5.3-Flash-L4E16 | 3.840.941.368 | no disponible | MIT | Fixture de CI para recarga de pesos en vLLM |
| zai-org/GLM-5.3-Flash | no disponible | no disponible | no disponible | Modelo base completo |
| Otros checkpoints de CI de vLLM | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre checkpoints equivalentes de otros proyectos para establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- No es apto para inferencia: la model card advierte que no debe usarse para evaluar calidad.
- Solo conserva 4 de 45 capas y 16 de 288 expertos, por lo que la salida no representa al modelo base.
- La configuracion esta modificada (listas por capa truncadas y remapeadas); no debe tomarse como referencia de la arquitectura completa.
- No hay informacion sobre sesgos, alucinacion o limitaciones idiomaticas, al no ser un modelo de proposito general.
- La licencia es MIT, heredada del modelo base, pero conviene verificar las condiciones del modelo fuente para usos derivados.
- Depende de la revision concreta `46a050bec13002ad29ee795c16e61cf4fa3c4a9c` del modelo base; cambios en el loader de vLLM pueden invalidar el fixture.
- Sin descargas ni likes en el momento de la consulta, lo que sugiere un uso interno y poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Inferact/reload-ci-GLM-5.3-Flash-L4E16
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Revision del modelo base: `46a050bec13002ad29ee795c16e61cf4fa3c4a9c`
- Test de vLLM referenciado: `tests/model_executor/model_loader/test_reload_refit.py` (repositorio de vLLM)
