# DewTechAI/Huihui-gemma-4-E2B-it-abliterated

## Resumen

Huihui-gemma-4-E2B-it-abliterated es una variante "abliterated" (sin mecanismos de rechazo) del modelo google/gemma-4-E2B-it, publicada por el usuario DewTechAI en Hugging Face. La model card original corresponde a huihui-ai, que aplica la tecnica de abliteracion para eliminar las direcciones de rechazo del modelo base sin reentrenarlo. El pipeline declarado es `any-to-any` y la arquitectura es Gemma 4, con aproximadamente 5.123 millones de parametros segun los metadatos del Hub.

El modelo conserva las capacidades multimodales del base (image-text-to-text) y dispone de modo de razonamiento con etiquetas think, tanto en modo thinking como no-thinking, ambos abliterados. Es relevante para investigadores que necesitan evaluar el comportamiento de modelos sin filtros de seguridad, aunque el propio autor advierte que no es apto para produccion ni para audiencias generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (transformer multimodal, any-to-any) |
| Parametros totales | 5.123.178.051 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato safetensors; version Ollama disponible) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (enlace a licencia Gemma 4) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de google/gemma-4-E2B-it mediante abliteracion, una tecnica que identifica y elimina las direcciones de activacion asociadas a los rechazos del modelo sin necesidad de reentrenamiento completo. Segun la model card, la implementacion es un proof-of-concept basado en el repositorio remove-refusals-with-transformers, sin usar TransformerLens. Las primeras 10 capas no han sido abliteradas, lo que puede provocar rechazos residuales en algunos casos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. Tampoco se documentan innovaciones tecnicas adicionales mas alla de la propia abliteracion y el soporte de modo thinking del modelo original.

## Capacidades

- Generacion de texto y razonamiento con modo thinking (etiquetas think) y modo no-thinking, ambos abliterados.
- Capacidades multimodales image-text-to-text y pipeline any-to-any.
- Generacion de codigo y matematicas (heredadas del modelo base Gemma 4, no verificadas en esta variante).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Salida sin filtros de seguridad en la mayoria de capas (primeras 10 capas sin abliterar).

## Casos de uso

- Investigacion sobre seguridad y alineacion: evaluar como se comporta un modelo Gemma 4 sin mecanismos de rechazo para estudiar sesgos, jailbreaks y robustez de filtros.
- Red teaming controlado: generar respuestas adversarias en entornos aislados para probar sistemas de moderacion y clasificadores de contenido.
- Analisis de abliteracion: comparar la variante con el modelo base google/gemma-4-E2B-it para medir el impacto de la tecnica en calidad, coherencia y tasas de rechazo.
- Experimentos academicos de interpretabilidad: estudiar las direcciones de rechazo y su efecto en las primeras 10 capas no abliteradas.
- Pruebas de pipelines multimodales any-to-any en laboratorio: validar integracion con transformers y Ollama en entornos de desarrollo.
- Evaluacion de despliegue local con Ollama: usar `ollama run huihui_ai/gemma-4-abliterated:e2b` para pruebas rapidas en maquinas de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; con ~5.123 millones de parametros en safetensors (10,3 GB de repo), la inferencia en fp16 requeriria aproximadamente 10-11 GB de VRAM, y en cuantizacion 4-bit alrededor de 3-4 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU consumer: no confirmada; por tamano, cabria en GPUs con 12 GB o mas en fp16 y en GPUs de 6-8 GB con cuantizacion (estimacion).
- Opciones de despliegue: transformers (libreria declarada), Ollama (version latest, modelo `huihui_ai/gemma-4-abliterated:e2b`), endpoints compatibles segun tags del Hub.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DewTechAI/Huihui-gemma-4-E2B-it-abliterated | 5.123.178.051 | no disponible | apache-2.0 | Variante abliterated, any-to-any |
| google/gemma-4-E2B-it | no disponible | no disponible | licencia Gemma 4 | Modelo base con filtros de seguridad |
| huihui_ai/gemma-4-abliterated:e2b (Ollama) | no disponible | no disponible | no disponible | Misma variante empaquetada para Ollama |

No se dispone de datos de rendimiento para establecer comparativas cuantitativas con alternativas de la misma categoria.

## Limitaciones y advertencias

- Riesgo de salidas sensibles o controvertidas: el filtrado de seguridad esta significativamente reducido.
- No apto para todas las audiencias: las salidas pueden ser inapropiadas para entornos publicos, usuarios menores o aplicaciones con requisitos de seguridad.
- Responsabilidad legal y etica: el usuario debe asegurar el cumplimiento de leyes locales y estandares eticos.
- Uso recomendado solo para investigacion, pruebas o entornos controlados; se desaconseja su uso directo en produccion o aplicaciones comerciales publicas.
- Se recomienda monitorizacion en tiempo real y revision manual de las salidas.
- Sin garantias de seguridad por defecto: el autor declara no asumir responsabilidad por las consecuencias de su uso.
- Las primeras 10 capas no estan abliteradas, por lo que pueden aparecer rechazos residuales.
- Sesgos conocidos, riesgo de alucinacion y limitaciones de contexto o idioma: no disponibles en la informacion proporcionada.
- Restricciones de licencia: la model card enlaza a la licencia Gemma 4, aunque el campo license declara apache-2.0; conviene revisar ambas antes de un uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/DewTechAI/Huihui-gemma-4-E2B-it-abliterated
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio de abliteracion: https://github.com/Sumandora/remove-refusals-with-transformers
- Ollama: https://ollama.com/huihui_ai/gemma-4-abliterated:e2b
- Releases de Ollama: https://github.com/ollama/ollama/releases/
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Ko-fi del autor: https://ko-fi.com/huihuiai
