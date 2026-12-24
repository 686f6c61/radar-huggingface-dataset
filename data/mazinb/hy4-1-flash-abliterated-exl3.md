# mazinb/Hy4.1-flash-Abliterated-EXL3

## Resumen

Hy4.1-flash-Abliterated-EXL3 es un repositorio de Hugging Face creado por el usuario mazinb que anuncia una cuantizacion EXL3 (formato de ExLlamaV3) del modelo Hy4.1-flash-Abliterated, a su vez una version "abliterated" (sin mecanismos de rechazo) del modelo multimodal tencent/Hy4.1-flash. El pipeline declarado es image-text-to-text y los tags indican arquitectura MoE multimodal con capacidad de procesar imagen y texto. El modelo base pertenece a la familia Hunyuan (referencias "hunyuan", "hy_v4_flash") y se distribuye bajo la licencia Tencent Hy License.

En el momento de redactar esta ficha el repositorio no contiene pesos: la model card indica explicitamente "Coming soon. No weights have been uploaded yet." y el contador de descargas y likes es 0. Esto significa que el modelo no es utilizable hoy y que todos los detalles de cuantizacion (bitrate en bpw, tamano, metricas de reconstruccion) estan pendientes de publicacion por el autor.

Es relevante como elemento de seguimiento para quienes necesitan una variante sin filtros de rechazo de un MoE multimodal para evaluacion, red-teaming e investigacion local, pero no debe considerarse un modelo listo para produccion ni para benchmarking hasta que se suban los pesos y se confirmen los ajustes de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text) segun tags del repositorio; detalles no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 (ExLlamaV3); bitrate en bpw no disponible |
| Idiomas soportados | no disponible |
| Licencia | Tencent Hy License (licencia "other", enlazada en la model card) |
| Formato de pesos | EXL3 (pesos cuantizados para ExLlamaV3); aun no subidos |

## Arquitectura y entrenamiento

Los metadatos describen un modelo de mezcla de expertos (MoE) con capacidad multimodal, derivado de tencent/Hy4.1-flash y posteriormente modificado mediante una tecnica de "abliteration" (eliminacion o reduccion de las direcciones de rechazo en los pesos). Sobre esa variante BF16 el autor aplica una cuantizacion EXL3 para servir el modelo con la libreria ExLlamaV3, orientada a inferencia local de alta eficiencia con GPUs NVIDIA.

No se dispone de informacion sobre el numero de parametros, el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si el modelo original empleo RLHF, DPO u otras tecnicas de alineamiento. Tampoco se han publicado detalles sobre innovaciones tecnicas especificas (por ejemplo, decodificacion especulativa o atencion lineal). La model card solo menciona que se publicaran instrucciones verificadas de servicio multi-GPU y doble DGX Spark junto con los pesos.

## Capacidades

- Generacion de texto y procesamiento multimodal de imagen y texto (pipeline image-text-to-text), segun los tags del repositorio.
- Razonamiento y generacion de codigo: no confirmado para esta variante cuantizada; heredado por diseno del modelo base pero sin datos publicados.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas figura como no disponible).
- Variante "uncensored / abliterated": la model card advierte que, una vez publicada, podra generar contenido que la version original rechazaria.

## Casos de uso

- Red-teaming y evaluacion de seguridad: la model card indica explicitamente que la variante abliterated esta pensada para investigacion, evaluacion, red-teaming y experimentacion local; se usaria para medir como cambia el comportamiento de rechazo respecto al modelo base.
- Investigacion sobre abliteration: comparar respuestas del modelo base tencent/Hy4.1-flash, la variante BF16 abliterated y esta cuantizacion EXL3 para estudiar el impacto de la cuantizacion sobre las capacidades eliminadas.
- Servicio local en GPUs de consumo: EXL3 permite cargar modelos grandes en memorias de 24 GB o menores (pendiente de confirmar el bpw y el tamano real); util para prototipado sin coste de API.
- Experimentos academicos de evaluacion multimodal: siempre que la cuantizacion preserve la calidad de la entrada de imagen, podria emplearse en tareas de descripcion o pregunta-respuesta sobre imagenes en entornos aislados.
- Test de regresion de cuantizacion: comparar el modelo EXL3 con la fuente BF16 para cuantificar la perdida de calidad en benchmarks propios.
- Reproducibilidad de seguridad: mantener una copia local sin filtros para auditar el comportamiento del modelo original frente a prompts adversarios, en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; depende del bpw final de la cuantizacion EXL3 y del tamano del modelo base, ambos sin publicar.
- GPU recomendadas: el autor menciona instrucciones de servicio multi-GPU y doble DGX Spark, lo que sugiere que el modelo completo no entra en una unica GPU de gran formato; no se detallan modelos concretos.
- GPU de consumo: no confirmado; ExLlamaV3 admite tarjetas RTX, pero la viabilidad depende de la memoria final del checkpoint.
- Opciones de despliegue: ExLlamaV3 (libreria declarada). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Estado |
|---|---|---|---|---|---|
| Hy4.1-flash-Abliterated-EXL3 (mazinb) | no disponible | no disponible | Si (image-text-to-text) | Tencent Hy License | Pesos pendientes |
| mazinb/Hy4.1-flash-Abliterated (base BF16) | no disponible | no disponible | Si | Tencent Hy License | Referenciado como modelo base |
| tencent/Hy4.1-flash | no disponible | no disponible | Si (según tags del repositorio derivado) | Tencent Hy License | Modelo original |

No se dispone de datos comparativos de rendimiento ni de alternativas publicadas verificables en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos en el momento de la consulta; cualquier uso productivo es imposible hoy.
- La variante es "uncensored / abliterated": puede generar contenido que el modelo original rechazaria; la responsabilidad legal y etica recae en el usuario, segun la propia model card.
- La licencia Tencent Hy License ("other") impone condiciones que deben revisarse antes de cualquier uso comercial; no se ha confirmado si permite redistribucion o uso derivado.
- La cuantizacion EXL3 puede degradar la calidad respecto al BF16 de origen; no hay metricas de reconstruccion publicadas.
- No se conoce el numero de parametros ni el contexto, por lo que no es posible planificar requisitos de hardware con fiabilidad.
- Riesgo de alucinacion no evaluado; sin benchmarks publicados.
- Idioma y cobertura linguistica no disponibles.
- No hay informacion sobre sesgos conocidos del modelo base ni sobre la eficacia real del proceso de abliteration.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mazinb/Hy4.1-flash-Abliterated-EXL3
- Modelo base BF16: https://huggingface.co/mazinb/Hy4.1-flash-Abliterated
- Modelo original de Tencent: https://huggingface.co/tencent/Hy4.1-flash
- Licencia Tencent Hy: https://huggingface.co/tencent/Hy4.1-flash/blob/main/LICENSE
