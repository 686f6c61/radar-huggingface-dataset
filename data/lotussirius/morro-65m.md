# LotusSirius/morro-65m

## Resumen

Morro-65m es un modelo de lenguaje publicado en Hugging Face por el usuario LotusSirius el 17 de diciembre de 2026. Por su identificador y su nomenclatura, se trata de un modelo de aproximadamente 65 millones de parametros, lo que lo situa en la categoria de modelos pequenos utilizables en hardware de consumo. La model card no proporciona informacion sobre arquitectura, datos de entrenamiento ni resultados de evaluacion.

El modelo esta distribuido bajo una licencia propietaria denominada lotus-sirius-proprietary-license y su acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face antes de poder descargar los pesos. Los metadatos indican soporte para finlandes (fi), sueco (sv) e ingles (en), lo que sugiere un enfoque en lenguas nordicas ademas del ingles, aunque no se detalla el nivel de cobertura ni la calidad por idioma.

Su relevancia actual es limitada pero puede resultar interesante para quienes busquen modelos ligeros multilingues en finlandes y sueco, un nicho poco cubierto por los modelos pequenos habituales. La ausencia de documentacion tecnica y de benchmarks obliga a evaluarlo empiricamente antes de cualquier uso en produccion. El conteo de descargas es 0 y acumula 2 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | aproximadamente 65 millones (inferido del identificador) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | finlandes, sueco, ingles (segun tags) |
| Licencia | lotus-sirius-proprietary-license |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo en los metadatos disponibles. El identificador "65m" sugiere un tamano de aproximadamente 65 millones de parametros, compatible con arquitecturas transformer pequenas, pero no se confirma el tipo de arquitectura, el numero de capas, la dimension del modelo ni si emplea tecnicas como atencion lineal o mezcla de expertos.

Tampoco hay datos sobre el corpus de entrenamiento (numero de tokens, composicion, proporciones por idioma), la existencia de fases de ajuste fino supervisado, RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa. Toda esta informacion figura como no disponible.

## Capacidades

- Generacion de texto en finlandes, sueco e ingles segun los tags del repositorio.
- Razonamiento, codigo, matematicas y otras capacidades: no confirmadas por falta de documentacion.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas a los tres idiomas indicados en los tags.
- Capacidades especiales (modo de razonamiento, vision, audio): no disponible.

## Casos de uso

- Procesamiento de texto en finlandes y sueco: el modelo puede emplearse para tareas basicas de generacion o clasificacion en lenguas nordicas, donde los modelos de 65 millones de parametros especializados son escasos. Requiere validacion previa con datos propios.
- Prototipado en local: por su tamano reducido, encaja en entornos de desarrollo con recursos limitados para experimentar con generacion de texto en ingles y lenguas nordicas.
- Clasificacion de documentos cortos: con ajuste fino, podria aplicarse a tareas de etiquetado de textos breves en los tres idiomas declarados.
- Filtrado y moderacion preliminar: util como primera capa de clasificacion en pipelines que despues derivan a modelos mayores.
- Investigacion linguistica comparada: permite estudiar el comportamiento de modelos pequenos en finlandes frente a sueco e ingles, siempre que se disponga de permisos de acceso.
- Educacion y demostraciones: adecuado para ilustrar conceptos de inferencia de modelos pequenos en charlas o talleres, sin necesidad de GPU de gran memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con 65 millones de parametros, en precision FP16 ocuparia en torno a 130 MB de pesos, y en cuantizacion de 4 bits alrededor de 35-40 MB, mas memoria para el contexto y el estado de la cache KV. Estas cifras son estimaciones orientativas basadas en el tamano declarado en el identificador, no en datos publicados.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM deberia poder ejecutarlo en precision completa por su tamano. No hay recomendaciones publicadas.
- Cabe en GPU de consumo: previsiblemente si, incluso en iGPUs y CPUs modernas, dado el tamano.
- Opciones de despliegue: no disponibles oficialmente. Al no conocerse el formato de pesos, no se puede confirmar compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Morro-65m | ~65 M | no disponible | propietaria (lotus-sirius-proprietary-license) | gated en Hugging Face |
| GPT-2 small | 124 M | 1024 tokens | MIT | abierta |
| DistilGPT-2 | 82 M | 1024 tokens | MIT | abierta |
| TinyLlama-1.1B | 1,1 B | 2048 tokens | Apache 2.0 | abierta |

No se dispone de resultados de evaluacion de Morro-65m, por lo que la comparacion se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: no se describen arquitectura, datos de entrenamiento ni evaluacion, lo que impide valorar su calidad con rigor.
- Acceso restringido: los pesos estan en modo gated y requieren aceptar condiciones en Hugging Face.
- Licencia propietaria: la lotus-sirius-proprietary-license debe revisarse antes de cualquier uso comercial o redistribucion; las restricciones concretas no estan detalladas en la informacion disponible.
- Riesgo de alucinacion: no evaluado; en un modelo de este tamano es previsible una tasa alta de errores facticos, aunque no hay datos que lo confirmen.
- Cobertura idiomatica no verificada: los tags indican finlandes, sueco e ingles, pero no se especifica el volumen de entrenamiento por idioma ni el rendimiento real en cada uno.
- Sin garantias para produccion: no hay benchmarks, ni ficha de impacto, ni auditoria de sesgos publicada.

## Enlaces

- Hugging Face: https://huggingface.co/LotusSirius/morro-65m
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
