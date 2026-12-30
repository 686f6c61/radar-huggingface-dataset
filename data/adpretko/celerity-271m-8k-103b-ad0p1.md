# adpretko/celerity-271m-8k-103b-ad0p1

## Resumen

Celerity 271M 8K es un modelo de lenguaje experimental publicado por el usuario adpretko en Hugging Face, identificado como `adpretko/celerity-271m-8k-103b-ad0p1`. Por su nomenclatura, corresponde a un checkpoint de 271 millones de parámetros con una longitud máxima de secuencia de 8.000 tokens, entrenado sobre un dataset de 103.000 millones de tokens. La model card lo describe como un experimento de entrenamiento (`cp_271_msl8k_103b/ad_0.1_cbcore2.6.0`) y no como un modelo de producción.

El repositorio tiene un tamaño de 0,5 GB, coherente con pesos en bfloat16 de un modelo de 271M de parámetros, e incluye código personalizado (`custom_code`), lo que obliga a cargarlo con `trust_remote_code=True`. La model card también indica que debe usarse `model.eval()` para inferencia y remite a un archivo `training_provenance.json` para detalles del entrenamiento.

Su relevancia es limitada y de carácter experimental: no hay pipeline declarado, ni licencia, ni idiomas documentados, y el repositorio registra cero descargas y cero likes en el momento de la consulta. Es un artefacto de investigación útil para reproducir experimentos de entrenamiento, no una base recomendada para despliegues en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (deducido de la nomenclatura Celerity; no detallada en la model card) |
| Parametros totales | 271M (segun el nombre del modelo) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 8K (8.000 tokens, segun el nombre del modelo) |
| Tipos de cuantizacion | bfloat16 para inferencia (unico formato mencionado); no disponible para otros formatos |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Pesos convertidos a bfloat16 (formato de archivo no especificado); requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni los detalles de los datos de entrenamiento. La información disponible se limita a la nomenclatura del experimento: `cp_271_msl8k_103b/ad_0.1_cbcore2.6.0`. De ella se deduce un modelo de 271 millones de parámetros, longitud máxima de secuencia de 8K y un dataset de 103.000 millones de tokens. La referencia "corrected 103B dataset" sugiere que se entrenó con una versión corregida de un corpus de 103B de tokens.

El entrenamiento utiliza "AD 0.1", y la model card indica que los valores ILD denotan probabilidades máximas de dropout. El checkpoint final es `checkpoint_13773.mdl` y la revisión del conversor es `0e3d5d375695293479df9d2a3717f05f71a345b4`. No se documentan técnicas como RLHF, DPO, decodificación especulativa ni atención lineal, y los detalles completos se remiten a `training_provenance.json`, no incluido en la información proporcionada.

## Capacidades

- Generación de texto autoregresiva (capacidad básica presumible en un modelo de lenguaje de este tipo; no documentada explícitamente).
- Contexto de hasta 8K tokens, según la nomenclatura del modelo.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües.
- No se documentan capacidades especiales (visión, audio, modo thinking, etc.).
- Requiere ejecución con código personalizado (`trust_remote_code=True`) y `model.eval()` para inferencia.

## Casos de uso

- Reproducción de experimentos de entrenamiento: el repositorio incluye el checkpoint final y referencias a la procedencia del entrenamiento (`training_provenance.json`), lo que permite replicar o auditar el pipeline de entrenamiento en un entorno de investigación.
- Estudio de dinámicas de dropout en modelos pequeños: la model card explicita valores ILD como probabilidades máximas de dropout, por lo que el checkpoint sirve para analizar el efecto de esa configuración en un modelo de 271M.
- Pruebas de infraestructura de inferencia con código personalizado: al requerir `trust_remote_code=True`, puede usarse para validar pipelines de carga de modelos con `custom_code` en entornos de desarrollo.
- Evaluación académica de modelos compactos con contexto de 8K: útil como línea base en comparativas de modelos pequeños entrenados con corpus de 103B de tokens.
- Experimentos de fine-tuning sobre checkpoints intermedios: el checkpoint `checkpoint_13773.mdl` puede servir como punto de partida para estudiar transferencia en modelos de 271M.
- Docencia y formación: un modelo de 0,5 GB en bfloat16 es manejable en hardware modesto para demostrar conceptos de carga, inferencia y evaluación de LLMs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en bfloat16 solo para los pesos (tamaño del repositorio), más memoria para el contexto de 8K y activaciones; la cifra exacta no está disponible.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos 1-2 GB de VRAM libre debería ser suficiente, pero no hay datos oficiales.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna (por ejemplo, series RTX 30/40), aunque no hay confirmación del autor.
- Opciones de despliegue: no se documentan; el requisito de `trust_remote_code=True` y `custom_code` limita la compatibilidad con frameworks estándar como vLLM, llama.cpp, Ollama o TGI, que no están confirmados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| adpretko/celerity-271m-8k-103b-ad0p1 | 271M | 8K | No disponible | Hugging Face, 0 descargas | Experimental, requiere `trust_remote_code` |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No se dispone de datos de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al no especificarse la composición del dataset de 103B de tokens, no es posible evaluar sesgos.
- Riesgo de alucinación: no evaluado; no hay benchmarks ni evaluaciones publicadas.
- Limitaciones de contexto o idioma: contexto de 8K según la nomenclatura; los idiomas soportados no están documentados.
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede asumir uso comercial permitido.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor del repositorio; debe revisarse antes de usarlo en producción.
- Modelo experimental con cero descargas y cero likes en el momento de la consulta; no hay evidencia de validación por la comunidad.
- El pipeline no está declarado, lo que puede dificultar su integración con herramientas estándar de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-271m-8k-103b-ad0p1
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
