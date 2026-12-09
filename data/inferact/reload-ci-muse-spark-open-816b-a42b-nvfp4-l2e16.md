# Inferact/reload-ci-Muse-Spark-Open-816B-A42B-NVFP4-L2E16

## Resumen

El repositorio `Inferact/reload-ci-Muse-Spark-Open-816B-A42B-NVFP4-L2E16` no es un modelo destinado a inferencia, sino un *checkpoint de prueba* (test-checkpoint) derivado del modelo `meta-models/Muse-Spark-Open-816B-A42B-NVFP4`. Lo publica el usuario Inferact con el propósito explícito de validar la recarga de pesos (weight-reload) en la infraestructura de integración continua (CI) de vLLM, concretamente en el test `tests/model_executor/model_loader/test_reload_refit.py`. La model card indica literalmente "Not for inference quality", por lo que no debe emplearse para generar respuestas ni evaluar capacidades.

Se trata de un recorte ("cut") del modelo original que conserva únicamente las 2 primeras capas, 0 capas MTP y 16 de los 256 expertos enrutados por capa MoE. Los nombres de tensores, dtypes, disposición de cuantización y valores son reales del modelo fuente; solo se han eliminado capas y expertos. El resultado es un artefacto de 13,9 GB con 7.537.738.784 parámetros reales en safetensors, muy por debajo de los 816B que sugiere el nombre del modelo base.

Su relevancia es puramente de ingeniería: permite a los mantenedores de vLLM probar rutas de recarga de pesos y refit con la estructura real de un modelo MoE cuantizado en NVFP4, sin necesidad de descargar el checkpoint completo de 816B. Para desarrolladores e investigadores que evalúan modelos, este repositorio debe ignorarse como candidato de uso; el modelo de interés real es el base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (derivada de Muse-Spark-Open; 2 capas conservadas, atención sliding/full alternada) |
| Parametros totales | 7.537.738.784 (recorte; el base declara 816B en el nombre) |
| Parametros activos | no disponible (el base es A42B según nombre; el recorte no define activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (config de cuantización del modelo base, con listas include/exclude podadas) |
| Idiomas soportados | no disponible |
| Licencia | muse-model-license (other; incluye Usage Policy en Exhibit A) |
| Formato de pesos | safetensors (repo de 13,9 GB) |

## Arquitectura y entrenamiento

El artefacto hereda la arquitectura del modelo base `Muse-Spark-Open-816B-A42B-NVFP4`: un transformer con mezcla de expertos (MoE) de 62 capas en el original, con 256 expertos enrutados por capa y tipos de capa alternados entre `sliding_attention` y `full_attention`. La configuración del recorte conserva solo las 2 primeras capas, con `layer_rope_theta` remapeado a `[500000.0, 0]`, `layer_types` a `["sliding_attention", "full_attention"]` y `mlp_layer_types` a `["sparse", "sparse"]`. El número de expertos locales se reduce de 256 a 16.

No se ha realizado entrenamiento adicional: el recorte preserva nombres de tensores, dtypes, disposición de cuantización NVFP4 y valores reales del modelo fuente. La única modificación es la eliminación de capas y expertos, junto con el podado de las listas include/exclude de `quantization_config` para que coincidan con las capas conservadas. El archivo `README.json` registra la revisión fuente (`75271573ed1e94a216d2e69a988c3354a4b69208`) y los parámetros del recorte. No hay información sobre datos de entrenamiento, número de tokens, RLHF/DPO ni innovaciones técnicas del modelo base en la información proporcionada.

## Capacidades

- No es un modelo para inferencia: la model card indica explícitamente "Not for inference quality".
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas ni visión.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües (idiomas: no disponibles).
- No se documenta modo thinking, visión ni audio.
- Su función real es servir como fixture de CI para probar la recarga de pesos en vLLM con estructura MoE cuantizada en NVFP4.

## Casos de uso

- Pruebas de recarga de pesos en vLLM: el checkpoint alimenta `tests/model_executor/model_loader/test_reload_refit.py` para verificar que el cargador de modelos puede recargar y refitear pesos con la estructura real de un MoE NVFP4 sin descargar el modelo completo.
- Validación de pipelines de cuantización NVFP4: al conservar la disposición de cuantización del modelo fuente, permite comprobar que las rutas de deserialización y las listas include/exclude se comportan correctamente tras un recorte.
- Desarrollo de herramientas de inspección de checkpoints: sirve para probar utilidades que leen `config.json`, `README.json` y safetensors con capas y expertos parciales.
- Integración continua de infraestructura de inferencia: reduce el coste de almacenamiento y descarga (13,9 GB frente al modelo completo) en runners de CI que necesitan un artefacto representativo.
- Pruebas de compatibilidad de kernels MoE: permite ejercitar kernels de expertos enrutados con 16 expertos en lugar de 256, validando rutas de indexación y enrutamiento.
- Reproducción de incidencias de carga: al registrar la revisión fuente y los parámetros del recorte, facilita reproducir bugs de carga reportados contra el modelo base con un artefacto manejable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card descarta explícitamente su uso para evaluar calidad de inferencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el artefacto no está pensado para inferencia.
- Tamaño en disco: 13,9 GB (repo completo en safetensors).
- GPU recomendadas: no disponible para inferencia; para las pruebas de CI de vLLM se requiere una GPU compatible con NVFP4 (arquitecturas Blackwell o posteriores, según la información disponible).
- ¿Cabe en GPU de consumo? No disponible; el formato NVFP4 limita la compatibilidad a hardware con soporte nativo.
- Opciones de despliegue: vLLM (uso previsto como fixture de CI); no se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Proposito |
|---|---|---|---|---|
| Inferact/reload-ci-Muse-Spark-Open-816B-A42B-NVFP4-L2E16 | 7,54B (recorte de 816B) | no disponible | muse-model-license | Fixture de CI para recarga de pesos en vLLM |
| meta-models/Muse-Spark-Open-816B-A42B-NVFP4 | 816B (A42B) | no disponible | muse-model-license | Modelo base MoE cuantizado NVFP4 |
| Otros modelos de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- No debe usarse para inferencia: la model card lo declara explícitamente y el recorte elimina 60 de 62 capas y 240 de 256 expertos por capa.
- Los parámetros reales (7,54B) no coinciden con los que sugiere el nombre (816B); confundirlos puede llevar a estimaciones de hardware erróneas.
- El contexto, los idiomas y el rendimiento no están documentados; no es posible evaluar su comportamiento lingüístico.
- Riesgo de alucinación: no evaluable, ya que no es un modelo funcional para generación.
- Licencia `muse-model-license` (other): incluye una Usage Policy (Exhibit A) que debe cumplirse; es necesario revisar `LICENSE.md` y `USE_POLICY.md` antes de cualquier uso, incluido el comercial.
- Compatibilidad de hardware limitada por NVFP4; no funcionará en GPUs sin soporte para ese formato.
- Las listas include/exclude de cuantización están podadas al recorte, por lo que no son representativas del modelo completo.
- No usar como referencia de calidad ni para comparativas de rendimiento entre modelos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Inferact/reload-ci-Muse-Spark-Open-816B-A42B-NVFP4-L2E16
- Modelo base: https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B-NVFP4
- Licencia del modelo base: https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B-NVFP4/blob/75271573ed1e94a216d2e69a988c3354a4b69208/LICENSE.md
- Revisión fuente del recorte: 75271573ed1e94a216d2e69a988c3354a4b69208
- Test de vLLM referenciado: `tests/model_executor/model_loader/test_reload_refit.py` (repositorio de vLLM)
