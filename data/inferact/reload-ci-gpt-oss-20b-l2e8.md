# Inferact/reload-ci-gpt-oss-20b-L2E8

## Resumen

`Inferact/reload-ci-gpt-oss-20b-L2E8` no es un modelo entrenado, sino un checkpoint de prueba derivado de `openai/gpt-oss-20b`. El autor (Inferact) lo ha construido recortando el modelo original para usarlo exclusivamente en las pruebas de integración continua (CI) de vLLM, concretamente en el test de recarga de pesos `tests/model_executor/model_loader/test_reload_refit.py`. La model card lo declara explicitamente: "Not for inference quality".

El recorte conserva solo las dos primeras capas del transformer original, elimina las capas MTP (multi-token prediction) y reduce los expertos enrutados de cada capa MoE de 32 a 8. Aun asi, mantiene los nombres de tensor, dtypes, layout de cuantizacion y valores reales del modelo fuente, de modo que el pipeline de carga de vLLM se ejercita con estructuras y tipos de datos fieles al original, pero con un coste de memoria y tiempo de carga mucho menor.

Con 1.609.697.104 parametros reales en safetensors y un repositorio de 2,7 GB, este checkpoint es relevante unicamente para ingenieros que mantienen el model loader de vLLM o que necesitan validar flujos de refit/recarga de pesos sin descargar ni cargar el `gpt-oss-20b` completo. No debe emplearse para generar texto, evaluar calidad ni desplegar en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE derivado de `openai/gpt-oss-20b` (recorte: 2 capas, 8 de 32 expertos enrutados por capa MoE) |
| Parametros totales | 1.609.697.104 |
| Parametros activos | no disponible (el modelo fuente es MoE; el recorte no documenta el reparto activo) |
| Longitud de contexto | no disponible (el recorte no redefine la ventana de contexto) |
| Tipos de cuantizacion | mxfp4 (layout de cuantizacion del modelo fuente preservado) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con `LICENSE` y `USAGE_POLICY` copiados literalmente de `openai/gpt-oss-20b`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del `openai/gpt-oss-20b`: un transformer con capas de atencion de tipo `sliding_attention` y `full_attention` y capas MoE con expertos enrutados. El autor ha aplicado un recorte estructural documentado en la model card: `num_hidden_layers` pasa de 24 a 2, `num_local_experts` pasa de 32 a 8 y la lista `layer_types` se trunca y remapea a `["sliding_attention", "full_attention"]`. Las capas MTP se eliminan por completo (0 conservadas).

No hay entrenamiento ni ajuste fino: los tensores conservan nombres, dtypes, layout de cuantizacion mxfp4 y valores reales del modelo fuente en la revision `6cee5e81ee83917806bbde320786a8fb61efebee`. El fichero `README.json` del repositorio registra la revision de origen y los parametros del recorte. La innovacion tecnica, por tanto, no esta en el modelo sino en el procedimiento de poda: reducir el coste de las pruebas de CI manteniendo la fidelidad estructural necesaria para validar el cargador de pesos de vLLM.

## Capacidades

- No es un modelo funcional para inferencia: la model card indica explicitamente que no sirve para calidad de inferencia.
- Sirve como fixture de test para el cargador de pesos de vLLM (`test_reload_refit.py`).
- Permite validar la recarga/refit de pesos con nombres de tensor, dtypes y layout mxfp4 reales del modelo fuente.
- Ejercita la logica de carga de capas `sliding_attention` y `full_attention` en un modelo MoE.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, tool calling, agentes ni multilingues.
- No se documenta modo thinking ni ninguna capacidad especial mas alla de su uso como checkpoint de prueba.

## Casos de uso

- CI del model loader de vLLM: ejecutar `tests/model_executor/model_loader/test_reload_refit.py` en cada PR sin descargar el `gpt-oss-20b` completo, reduciendo tiempo y ancho de banda.
- Validacion de refit de pesos en pipelines de serving: comprobar que el flujo de recarga de pesos funciona con el layout mxfp4 y los nombres de tensor reales antes de aplicarlo al modelo completo.
- Pruebas de regresion de cuantizacion: verificar que el cargador interpreta correctamente el layout mxfp4 del modelo fuente usando un checkpoint de 2,7 GB en lugar de decenas de GB.
- Desarrollo del soporte MoE en vLLM: probar la carga de capas con expertos enrutados (8 de 32) en un entorno de test acotado.
- Validacion de configuraciones de atencion hibrida: ejercitar el remapeo de `layer_types` con capas `sliding_attention` y `full_attention` en un modelo minimo.
- Reproducibilidad de tests: fijar una revision concreta del modelo fuente (`6cee5e81ee`) para que los tests de CI sean deterministas y auditables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara explicitamente que el checkpoint no es apto para evaluar calidad de inferencia.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 2,7 GB en safetensors; con layout mxfp4 la huella de pesos es del orden de unos pocos GB, muy por debajo del modelo fuente.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM deberia poder cargar los pesos para las pruebas de CI; no se documentan requisitos oficiales.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas tipo RTX 3060/4060 o superiores, aunque no hay datos oficiales.
- Opciones de despliegue: vLLM es el unico destino documentado (CI del model loader). No se documenta soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al no ser un modelo para inferencia, estas metricas carecen de sentido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inferact/reload-ci-gpt-oss-20b-L2E8 | 1.609.697.104 | no disponible | Fixture de CI para vLLM | apache-2.0 | Hugging Face |
| openai/gpt-oss-20b | no disponible en esta ficha | no disponible | Modelo MoE de proposito general | apache-2.0 | Hugging Face |
| Otros checkpoints de test de vLLM | no disponible | no disponible | Fixtures de CI | variable | no disponible |

La comparativa directa con modelos de la misma categoria (checkpoints de prueba para CI) no esta disponible en la informacion proporcionada; el unico referente claro es el modelo fuente del que deriva.

## Limitaciones y advertencias

- No apto para inferencia: la model card lo declara explicitamente; la calidad de generacion sera inexistente o degenerada al conservar solo 2 capas.
- Recorte estructural severo: 2 de 24 capas y 8 de 32 expertos por capa MoE; cualquier evaluacion de capacidades sobre este checkpoint es invalida.
- Sin datos de sesgos ni alucinacion: al no ser un modelo funcional, no aplican, pero tampoco se documentan.
- Licencia: apache-2.0, con `LICENSE` y `USAGE_POLICY` copiados literalmente de `openai/gpt-oss-20b`; conviene revisar el `USAGE_POLICY` del modelo fuente antes de cualquier uso.
- Uso previsto restringido a CI/test: no desplegar en produccion ni presentar como modelo de proposito general.
- Idiomas y contexto no documentados en el recorte.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Inferact/reload-ci-gpt-oss-20b-L2E8
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Revision del modelo fuente: `6cee5e81ee83917806bbde320786a8fb61efebee` en `openai/gpt-oss-20b`
- Test de vLLM referenciado: `tests/model_executor/model_loader/test_reload_refit.py` (repositorio de vLLM)
