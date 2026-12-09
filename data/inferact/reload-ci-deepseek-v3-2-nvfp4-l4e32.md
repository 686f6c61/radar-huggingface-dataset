# Inferact/reload-ci-DeepSeek-V3.2-NVFP4-L4E32

## Resumen

`Inferact/reload-ci-DeepSeek-V3.2-NVFP4-L4E32` es un checkpoint reducido (cut) derivado de `nvidia/DeepSeek-V3.2-NVFP4`, publicado por el usuario Inferact. No es un modelo entrenado ni ajustado para producir respuestas de calidad: es un artefacto de pruebas de integracion continua (CI) para vLLM, concretamente para el test de recarga de pesos `tests/model_executor/model_loader/test_reload_refit.py`. Su proposito es validar el flujo de recarga y refit de pesos cuantizados en NVFP4 dentro del cargador de modelos de vLLM.

El checkpoint conserva los nombres de tensor, dtypes, layout de cuantizacion y valores reales del modelo origen; unicamente se han eliminado capas y expertos para reducir el tamano. Se mantienen las 4 primeras capas, 1 capa MTP y 32 de los 256 expertos enrutados por capa MoE. El resultado son aproximadamente 7.550 millones de parametros (7,55 B) en un repositorio de 13,3 GB, con licencia MIT.

Es relevante exclusivamente para desarrolladores que trabajen en el mantenimiento de vLLM o en pipelines de CI que necesiten validar la carga de checkpoints NVFP4 sin descargar el modelo completo de DeepSeek-V3.2. No debe emplearse para inferencia real, evaluacion de calidad ni despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con MoE (deepseek_v32), derivado de DeepSeek-V3.2; incluye capa MTP |
| Parametros totales | 7.549.531.456 (7,55 B) |
| Parametros activos | No disponible (el modelo origen es MoE; este cut conserva 32 de 256 expertos por capa, pero no se publica el computo activo) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (formato del checkpoint); no se documentan otras variantes |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 13,3 GB) |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura `deepseek_v32` del modelo base `nvidia/DeepSeek-V3.2-NVFP4`, un transformer con capas de mezcla de expertos (MoE) y capas MTP (multi-token prediction). El cut conserva las 4 primeras capas del modelo original (que tenia 61) y 1 capa MTP, y reduce los expertos enrutados de 256 a 32 por capa MoE. Los cambios de configuracion declarados son `n_routed_experts: 256 -> 32` y `num_hidden_layers: 61 -> 4`.

No ha habido entrenamiento ni ajuste fino adicional: los tensores conservan dtypes, layout de cuantizacion NVFP4 y valores del modelo origen, referenciado en la revision `7c0f62c6da1da0c81c6e097010cc55854d206812`. El fichero `README.json` del repositorio registra la revision de origen y los parametros del cut. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) en la informacion proporcionada.

## Capacidades

- No es un modelo funcional para generacion de texto: el autor indica explicitamente "Not for inference quality".
- Sirve como fixture para validar la recarga de pesos (`reload`/`refit`) en el model loader de vLLM con cuantizacion NVFP4.
- Conserva nombres de tensor y layout reales, por lo que permite comprobar la compatibilidad de mapeos de pesos y dtypes.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio.
- No se documentan capacidades multilingues.

## Casos de uso

- CI de vLLM para recarga de pesos: ejecutar `test_reload_refit.py` contra un checkpoint NVFP4 real de menor tamano, verificando que el flujo de refit funciona sin descargar el modelo completo.
- Validacion de mapeos de pesos: comprobar que el cargador resuelve correctamente nombres de tensor y dtypes del formato NVFP4 antes de probar con el checkpoint completo.
- Pruebas de regresion en cambios del model loader: detectar roturas en la carga de checkpoints MoE cuantizados en pipelines de integracion continua.
- Desarrollo local de utilidades de conversion o inspeccion de safetensors NVFP4 con un artefacto manejable de 13,3 GB.
- Pruebas de humo de despliegue en entornos con VRAM limitada, donde cargar el DeepSeek-V3.2 completo no es viable.
- Verificacion de compatibilidad de versiones de vLLM frente a un checkpoint concreto, sin coste de almacenamiento del modelo origen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara que el checkpoint no esta pensado para evaluar calidad de inferencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con 7,55 B de parametros en NVFP4 (4 bits), el peso ronda los 3,8 GB teoricos, aunque el repositorio ocupa 13,3 GB y pueden existir tensores auxiliares y de cuantizacion que incrementen el consumo real.
- GPU recomendadas: no disponible; el formato NVFP4 requiere soporte de hardware compatible (generaciones recientes de GPU NVIDIA) para aprovechar la cuantizacion.
- GPU de consumo: no confirmado; por tamano podria caber en GPU de consumo con suficiente VRAM, pero no hay datos oficiales.
- Despliegue: orientado a vLLM (tag `vllm`); no se documentan otras opciones como llama.cpp u Ollama.
- Latencia y throughput: no disponibles; el checkpoint no esta destinado a inferencia de calidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Proposito |
|---|---|---|---|---|
| Inferact/reload-ci-DeepSeek-V3.2-NVFP4-L4E32 | 7,55 B (cut) | No disponible | MIT | Fixture de CI para recarga de pesos en vLLM |
| nvidia/DeepSeek-V3.2-NVFP4 | No disponible (modelo completo) | No disponible | No disponible en la informacion | Modelo base cuantizado en NVFP4 |
| deepseek-ai/DeepSeek-V3.2 | No disponible | No disponible | MIT (segun la model card) | Modelo original de DeepSeek |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa funcional con alternativas de la misma categoria.

## Limitaciones y advertencias

- No apto para inferencia: el autor advierte que no debe usarse para evaluar calidad de respuestas.
- Modelo truncado: solo 4 de 61 capas y 32 de 256 expertos; las capacidades del modelo original no se preservan.
- Sin datos de sesgos, alucinacion o comportamiento multilingue, al no ser un modelo funcional.
- Licencia MIT heredada de los pesos upstream (deepseek-ai/DeepSeek-V3.2); el repositorio NVFP4 de origen no incluye fichero de licencia.
- Uso comercial: la licencia MIT lo permitiria tecnicamente, pero el artefacto no tiene valor productivo como modelo.
- Sin descargas ni likes en el momento de la consulta; sin garantias de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Inferact/reload-ci-DeepSeek-V3.2-NVFP4-L4E32
- Modelo base: https://huggingface.co/nvidia/DeepSeek-V3.2-NVFP4
- Repositorio upstream de pesos: deepseek-ai/DeepSeek-V3.2 (referenciado en la model card)
