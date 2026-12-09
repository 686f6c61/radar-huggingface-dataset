# Inferact/reload-ci-GLM-5.3-NVFP4-L4E16

## Resumen

reload-ci-GLM-5.3-NVFP4-L4E16 es un checkpoint de pruebas publicado por Inferact, derivado de nvidia/GLM-5.3-NVFP4. No es un modelo pensado para inferencia de calidad: se trata de un recorte deliberado del modelo original para validar el flujo de recarga de pesos en vLLM (concretamente el test `tests/model_executor/model_loader/test_reload_refit.py`). Conserva únicamente las 4 primeras capas, 1 capa MTP y 16 de los 256 expertos enrutados por capa MoE, manteniendo nombres de tensor, dtypes, disposición de cuantización y valores reales del modelo fuente.

El modelo base pertenece a la familia GLM-5.3 de Z.AI, distribuida en formato NVFP4 (cuantización de 4 bits en punto flotante para NVIDIA) y con arquitectura `glm_moe_dsa`, que combina mezcla de expertos con atención dispersa tipo DeepSeek. Este recorte hereda esa estructura, pero con el número de capas y expertos reducido drásticamente, lo que da un total de 4.804.478.496 parámetros en safetensors y un repositorio de 8,1 GB.

Su relevancia es puramente de ingeniería: sirve para que los mantenedores de vLLM verifiquen que la carga, el refit y la recarga de pesos de un checkpoint NVFP4 con expertos enrutados y atención dispersa funcionan correctamente sin necesidad de descargar ni ejecutar el modelo completo. Cualquier uso más allá de CI (evaluación de calidad, despliegue en producción) carece de sentido con este artefacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | glm_moe_dsa (transformer MoE con atención dispersa tipo DeepSeek) |
| Parametros totales | 4.804.478.496 (recorte; el modelo fuente es mucho mayor) |
| Parametros activos | no disponible (16 de 256 expertos enrutados por capa en el recorte) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (formato del checkpoint); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | glm-5.3 (GLM-5.3 License de Z.AI; la model card del origen también lista nvidia-open-model-license) |
| Formato de pesos | safetensors (con configuración de cuantización modelopt) |

## Arquitectura y entrenamiento

El checkpoint es un recorte del modelo nvidia/GLM-5.3-NVFP4 en la revisión `e3b8f9f2fad29727dfa95e766c5cac18ea1414bf`. La arquitectura declarada es `glm_moe_dsa`: un transformer con mezcla de expertos y atención dispersa (denominada `deepseek_sparse_attention` en la configuración por capa). El recorte conserva las 4 primeras capas, 1 capa MTP (multi-token prediction) y 16 de los 256 expertos enrutados por capa MoE. Las listas por capa de `indexer_types`, `layer_types` y `mlp_layer_types` se han truncado y remapeado a las capas conservadas, y `num_hidden_layers` pasa de 78 a 4 y `n_routed_experts` de 256 a 16.

No se ha realizado ningún entrenamiento adicional: los valores, dtypes y la disposición de cuantización NVFP4 provienen íntegramente del modelo fuente. La configuración de cuantización se ha podado para incluir únicamente las capas conservadas. El repositorio incluye un `README.json` que registra la revisión de origen y los parámetros del recorte. No hay información disponible sobre el dataset de entrenamiento, el número de tokens, ni sobre fases de RLHF o DPO del modelo original.

## Capacidades

- No es un modelo destinado a inferencia de calidad; la model card indica explícitamente "Not for inference quality".
- Conserva la estructura de pesos, dtypes y cuantización NVFP4 del modelo fuente, útil para validar cargadores de pesos.
- Soporta el flujo de recarga y refit de pesos en vLLM (caso de uso principal del checkpoint).
- Incluye una capa MTP, lo que permite probar rutas de decodificación especulativa en el cargador.
- Mantiene expertos enrutados (16 de 256), lo que permite ejercitar la lógica de enrutamiento MoE en pruebas.
- Capacidades de generación, razonamiento, código, matemáticas, visión, tool calling o multilingüismo: no disponibles ni evaluables con este recorte.

## Casos de uso

- Pruebas de integración continua en vLLM: el checkpoint se usa en `tests/model_executor/model_loader/test_reload_refit.py` para verificar que la carga y recarga de pesos NVFP4 funciona sin descargar el modelo completo.
- Validación de cargadores de pesos cuantizados: permite comprobar que el loader interpreta correctamente la configuración modelopt y los nombres de tensor reales del modelo fuente.
- Pruebas de refit en caliente: sirve para simular la sustitución de pesos en un servidor vLLM en marcha con un artefacto de tamaño manejable (8,1 GB).
- Verificación de enrutamiento MoE: al conservar 16 expertos, permite probar la lógica de selección de expertos y el remapeo de índices tras un recorte.
- Pruebas de decodificación especulativa: la capa MTP conservada permite ejercitar las rutas de multi-token prediction del motor de inferencia.
- Desarrollo de herramientas de inspección de checkpoints: útil para construir o depurar utilidades que lean safetensors con cuantización NVFP4 y estructuras MoE dispersas.
- Reproducción de incidencias: al ser un recorte pequeño y determinista, facilita reproducir bugs del cargador reportados con el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que el checkpoint no está pensado para evaluar calidad de inferencia.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 8,1 GB en safetensors; en NVFP4 la huella en memoria es del orden de esa cifra más overhead de activaciones y caché KV, aunque no se dispone de mediciones publicadas.
- GPU recomendadas: no disponible. El formato NVFP4 requiere hardware NVIDIA con soporte de cuantización de 4 bits en punto flotante (generaciones recientes); no se especifican modelos concretos.
- ¿Cabe en GPU de consumo? No disponible con datos verificados; por tamaño de pesos (8,1 GB) cabría teóricamente en GPUs con 12-16 GB, pero el soporte de NVFP4 en esas tarjetas no está confirmado en la información disponible.
- Opciones de despliegue: vLLM (motor para el que se diseñó el checkpoint); otros motores no disponibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| reload-ci-GLM-5.3-NVFP4-L4E16 | 4.804.478.496 (recorte) | no disponible | glm-5.3 | Hugging Face (Inferact) | Checkpoint de CI, no apto para inferencia de calidad |
| nvidia/GLM-5.3-NVFP4 | no disponible en la información | no disponible | glm-5.3 / nvidia-open-model-license | Hugging Face (NVIDIA) | Modelo fuente completo, 78 capas y 256 expertos por capa |
| Otros recortes de CI de la familia GLM | no disponible | no disponible | glm-5.3 | no disponible | No se dispone de datos de alternativas comparables |

## Limitaciones y advertencias

- No es un modelo para producción ni para evaluar calidad: la model card lo declara explícitamente como checkpoint de CI.
- El recorte elimina 74 de las 78 capas y 240 de los 256 expertos por capa, por lo que su comportamiento generativo no representa al modelo fuente.
- Riesgo de alucinación: no evaluable con este recorte; no se han publicado métricas.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles.
- Licencia: se distribuye bajo la GLM-5.3 License de Z.AI, copiada literalmente del modelo fuente; la metadata del origen también lista nvidia-open-model-license. Es responsabilidad del usuario verificar las condiciones de uso comercial en el archivo LICENSE.
- El formato NVFP4 limita la portabilidad a hardware y motores que soporten esa cuantización.
- Las listas por capa de la configuración han sido truncadas y remapeadas, de modo que herramientas que asuman la configuración del modelo completo pueden fallar.
- No debe usarse como sustituto del modelo base en benchmarks ni en comparativas de rendimiento.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/Inferact/reload-ci-GLM-5.3-NVFP4-L4E16
- Modelo base: https://huggingface.co/nvidia/GLM-5.3-NVFP4
- Revisión del modelo base: https://huggingface.co/nvidia/GLM-5.3-NVFP4/tree/e3b8f9f2fad29727dfa95e766c5cac18ea1414bf
- Licencia del modelo base: https://huggingface.co/nvidia/GLM-5.3-NVFP4/blob/e3b8f9f2fad29727dfa95e766c5cac18ea1414bf/LICENSE
- Test de vLLM referenciado: `tests/model_executor/model_loader/test_reload_refit.py` (repositorio de vLLM, sin URL directa en la información disponible)
- Papers, blogs y demos adicionales: no disponibles en la información proporcionada.
