# elismasilva/qwen_image_2.1_custom_blocks

## Resumen

`elismasilva/qwen_image_2.1_custom_blocks` es un conjunto de bloques personalizados de Diffusers (etapas modulares) para el modelo de generacion de imagenes a partir de texto Qwen-Image 2.1, publicado por el usuario elismasilva bajo licencia Apache-2.0. No es un modelo de pesos nuevo, sino una reempaquetacion en etapas independientes (`text_encoder`, `prepare`, `denoise`, `decode`) construidas sobre `ModularPipelineBlocks` de Diffusers, en lugar de un envoltorio alrededor de `QwenImage21Pipeline`.

El paquete incluye dos conjuntos de bloques: `QwenImage21Blocks` para el checkpoint base (25 pasos por defecto, salvo que los sigmas guardados lo sobreescriban) y `QwenImage21TurboBlocks` para el checkpoint Turbo, que exige sigmas guardados o explicitos. La propuesta practica es permitir la limpieza por fases de componentes (offload y liberacion de memoria entre etapas) y el control independiente de cada fase del pipeline de difusion, manteniendo los forwards nativos de Diffusers/Transformers.

Es relevante ahora porque el ecosistema Diffusers esta migrando a pipelines modulares y este tipo de bloques permite integrar Qwen-Image 2.1 en entornos con VRAM limitada o en arquitecturas de ejecucion personalizadas, sin modificar las clases instaladas de Diffusers. El VAE utilizado es `AutoencoderKLQwenImage21`, sin parche externo de strip-decoder.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusion de texto a imagen (Qwen-Image 2.1) expuesto como bloques modulares de Diffusers |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Codigo Python (`*.py`) y `modular_config.json`; pesos del checkpoint Qwen-Image 2.1 referenciados, no incluidos en el repositorio |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado desde cero, sino codigo de orquestacion. Expone etapas independientes del pipeline de difusion: `text_encoder` (codificacion del prompt), `prepare` (preparacion de condicionamiento, latentes y timesteps), `denoise` (bucle de eliminacion de ruido) y `decode` (decodificacion VAE a imagen). Los componentes conservan sus forwards nativos de Diffusers/Transformers y el VAE es `AutoencoderKLQwenImage21`.

Detalles tecnicos destacados de la model card: la guia libre de clasificador (CFG) se configura a traves de `ClassifierFreeGuidance`, sin el antiguo reescalado de norma de Qwen; las caches KV son locales a cada llamada y separadas para las pasadas condicional y no condicional; las salidas del encoder son por prompt y la etapa de preparacion las expande por imagen generada. Con runtimes de offload personalizados hay que pasar `execution_device` a las llamadas de encoder y preparacion, ya que los pesos residentes en CPU no identifican el dispositivo de computo. El bloque opcional `QwenImage21ImageVAE` conserva el decodificador nativo por defecto, con la eliminacion de cache de un solo fotograma y el aliasing residual como opt-in explicitos. El padding directo sigue siendo experimental. No se proporcionan datos de entrenamiento, numero de tokens ni proceso de RLHF/DPO.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) mediante el pipeline Qwen-Image 2.1.
- Ejecucion en dos variantes: base (`QwenImage21Blocks`, 25 pasos por defecto) y Turbo (`QwenImage21TurboBlocks`, requiere sigmas guardados o explicitos).
- Etapas independientes y reutilizables para limpieza de componentes por fases (phase-staged component cleanup) y gestion de memoria.
- CFG configurable via `ClassifierFreeGuidance`.
- Caches KV separadas para pasadas condicional y no condicional.
- Soporte de offload personalizado mediante el parametro `execution_device`.
- Decodificador VAE opcional con optimizaciones opt-in (eliminacion de cache de un fotograma, aliasing residual).
- No incluye edicion de imagen ni condicionamiento por imagen en este flujo inicial.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues.

## Casos de uso

- Generacion de imagenes en produccion con VRAM limitada: usar las etapas `text_encoder`, `prepare`, `denoise` y `decode` de forma secuencial permite descargar el text encoder antes de cargar el UNet/DiT y el VAE, reduciendo el pico de memoria frente a un pipeline monolitico.
- Integracion en pipelines de Diffusers modulares: los bloques se cargan con `ModularPipelineBlocks.from_pretrained(..., trust_remote_code=True)` y se combinan con otras etapas modulares, lo que facilita construir flujos personalizados sin reescribir el pipeline completo.
- Inferencia Turbo de baja latencia: `QwenImage21TurboBlocks` con los sigmas guardados del checkpoint permite generar imagenes con menos pasos, adecuado para prototipado rapido o servicios interactivos.
- Runtimes de offload personalizados: en entornos con GPU de memoria reducida y CPU como almacenamiento, pasar `execution_device` explicitamente permite controlar donde se ejecuta cada etapa sin depender de la heuristica de Diffusers.
- Evaluacion y benchmarking reproducible: al fijar la revision del commit SHA en `snapshot_download` y separar las etapas, se pueden medir tiempos y memoria por fase (encoder, denoise, decode) de forma aislada.
- Investigacion sobre decodificacion VAE: el bloque opcional `QwenImage21ImageVAE` permite activar experimentalmente la eliminacion de cache de un solo fotograma y el aliasing residual para estudiar su efecto en calidad y velocidad sin modificar las clases instaladas de Diffusers.
- Despliegue en Windows y Linux: la model card referencia generaciones del checkpoint base registradas en el host de ejemplos DDO para ambas plataformas, lo que sirve como referencia de paridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a los benchmarks del host DDO (`docs/benchmarks/qwen-image-21.md`), pero no se incluyen cifras en la informacion proporcionada. Tampoco se documentan contratos de aceptacion para formas arbitrarias, Turbo en CUDA ni edicion de imagen.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El diseno por etapas y el soporte de offload permiten reducir el pico de memoria, pero no se publican cifras concretas.
- GPU recomendadas: no disponible. La model card no especifica GPU objetivo.
- Compatibilidad con GPU de consumo: no disponible. La model card indica que no hay aceptacion documentada para Turbo en CUDA.
- Opciones de despliegue: Diffusers con `ModularPipelineBlocks` (requiere una build actual de Diffusers que incluya las clases de componente de Qwen-Image 2.1); runtime DDO opcional; offload personalizado con `execution_device`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparaciones con otros modelos o pipelines.

## Limitaciones y advertencias

- No es un modelo de pesos: es codigo de orquestacion que depende del checkpoint Qwen-Image 2.1 y de una build reciente de Diffusers con las clases de componente de Qwen-Image 2.1.
- Requiere `trust_remote_code=True` para cargar el codigo, lo que implica ejecutar codigo del autor; se recomienda fijar la revision a un commit SHA para reproducibilidad.
- Edicion de imagen y condicionamiento por imagen quedan fuera del flujo inicial.
- `QwenImage21TurboBlocks` exige sigmas guardados o explicitos; sustituir el schedule por un numero de pasos del modelo base no es valido.
- El padding directo es experimental.
- Las optimizaciones del VAE (eliminacion de cache de un solo fotograma, aliasing residual) son opt-in y no modifican las clases instaladas de Diffusers.
- La model card advierte que las prereleases experimentales y las cargas de trabajo seleccionadas no establecen soporte universal.
- No hay aceptacion documentada para formas arbitrarias, Turbo en CUDA ni edicion de imagen.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma en la informacion disponible.
- La licencia del repositorio es Apache-2.0 y se retienen los avisos de copyright y licencia de Diffusers; no se incluye ningun helper GPL.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/elismasilva/qwen_image_2.1_custom_blocks
- Host de ejemplos DDO: https://github.com/DEVAIEXP/ddo-examples
- Guia de usuario: https://github.com/DEVAIEXP/ddo-examples/blob/main/docs/user/qwen-image-21.md
- Benchmarks del modelo: https://github.com/DEVAIEXP/ddo-examples/blob/main/docs/benchmarks/qwen-image-21.md
- Arbol de benchmarks: https://github.com/DEVAIEXP/ddo-examples/tree/main/docs/benchmarks
