# jasminemo/GeoAAC-GR00T-N1.5-LIBERO

## Resumen

GeoAAC-GR00T-N1.5-LIBERO es un checkpoint de inferencia empaquetado por el usuario jasminemo para reproducir la parte experimental del articulo "GeoAAC: Geometry-Based Adaptive Action Chunking from Denoising Trajectories in VLA Policies" (arXiv:2609.20776). No es un modelo entrenado desde cero ni una variante nueva de politica: contiene los pesos de la politica base GR00T N1.5 de NVIDIA, identificados como `checkpoint-769140`, exportados para el benchmark de robotica manipulativa LIBERO. El modelo resuelve el problema de seleccionar dinamicamente el horizonte de ejecucion de una politica VLA (vision-language-action) sin introducir pesos aprendidos adicionales.

La relevancia del artefacto es doble. Por un lado, permite a la comunidad reproducir el metodo GeoAAC, que elige el horizonte de ejecucion a partir de una unica generacion de la politica usando la geometria de las trayectorias de denoising. Por otro, sirve como ejemplo de empaquetado reproducible de un checkpoint de robotica con manifiesto de artefactos, digests y metadatos de normalizacion conservados.

Arquitectura de politica VLA con flow matching (GR00T N1.5), 2.724.163.520 parametros reales segun los safetensors, licencia NVIDIA Model License y solo idioma ingles. El repositorio ocupa 7,6 GB y esta pensado exclusivamente para inferencia en simulacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica VLA (vision-language-action) GR00T N1.5 con flow matching para generacion de trayectorias de accion |
| Parametros totales | 2.724.163.520 (segun safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo solo incluye safetensors sin cuantizar) |
| Idiomas soportados | en (ingles) |
| Licencia | nvidia-model-license (license: other) |
| Formato de pesos | safetensors (2 shards originales + index), config.json y experiment_cfg/metadata.json |
| Tamano del repo | 7,6 GB (payload de inferencia: 7.586.191.636 bytes en 5 ficheros) |
| Checkpoint de origen | `checkpoint-769140` de GR00T N1.5 sobre LIBERO |
| Politica base | nvidia/GR00T-N1.5-3B |
| Pipeline | robotics |
| Uso previsto | solo inferencia |

## Arquitectura y entrenamiento

El modelo es una politica VLA basada en GR00T N1.5, que combina un codificador visual-lenguaje con un cabezal de generacion de acciones mediante flow matching. En lugar de predecir directamente una secuencia de acciones, el modelo aprende a transportar ruido hacia trayectorias de accion a traves de un proceso de denoising condicionado por la observacion y la instruccion en lenguaje natural. El checkpoint exportado corresponde al identificador `checkpoint-769140` del recurso GR00T LIBERO existente, con metadatos que indican el embodiment `new_embodiment`.

Este repositorio no documenta el entrenamiento original: no se especifican numero de tokens, composicion del dataset, ni si hubo RLHF o DPO. La model card indica explicitamente que el export no es un nuevo entrenamiento ni una nueva evaluacion de benchmark, y que la vinculacion con la ejecucion final del articulo aun se esta verificando contra los registros de experimentos archivados. La innovacion tecnica de GeoAAC no reside en los pesos, sino en el codigo de inferencia: selecciona el horizonte de ejecucion a partir de una unica generacion de la politica, usando una ponderacion de progreso de punto medio `s * (1-s)**2` normalizada a media uno (ecuacion 4 del articulo). Las implementaciones historicas V3 que usaban `1-s` no corresponden al valor por defecto del articulo. Los pesos no se modifican por este release.

## Capacidades

- Generacion de trayectorias de accion para robotica manipulativa a partir de observaciones visuales e instrucciones en lenguaje natural.
- Control de horizonte de ejecucion adaptativo mediante el metodo GeoAAC, sin pesos adicionales.
- Compatibilidad con el loader de politicas GR00T N1.5 y la configuracion de embodiment correspondiente.
- Conservacion de estadisticas de normalizacion y definiciones de modalidad en `experiment_cfg/metadata.json`.
- Evaluacion en simulacion sobre el benchmark LIBERO.
- Inferencia solo en ingles (segun la etiqueta de idioma del repo).
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Reproduccion de resultados de investigacion: cargar el checkpoint con el loader de GR00T N1.5 y ejecutar la politica sobre tareas LIBERO para comparar horizontes fijos frente a la seleccion adaptativa de GeoAAC.
- Estudio del horizonte de ejecucion en politicas VLA: usar el mismo conjunto de pesos para experimentar con distintas estrategias de chunking sin reentrenar, ya que GeoAAC y el horizonte fijo comparten pesos.
- Desarrollo de pipelines de evaluacion en simulacion: integrar el checkpoint en un bucle de evaluacion robotica que mida tasas de exito por tarea LIBERO manteniendo las estadisticas de normalizacion originales.
- Verificacion de artefactos y trazabilidad: emplear `artifact_manifest.json` y los digests para auditar la procedencia de los pesos en entornos de investigacion reproducibles.
- Base para experimentos de adaptacion de embodiment: partir de los metadatos de `new_embodiment` para probar configuraciones de datos de embodiment alternativas con el loader de GR00T.
- Docencia y formacion en robotica con VLA: utilizar un checkpoint de tamano moderado (2.72B parametros) sobre un benchmark estandar para ilustrar el flujo completo de una politica vision-lenguaje-accion en simulacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el export no constituye una nueva evaluacion de benchmark y que la vinculacion con la ejecucion final del articulo sigue en verificacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2.724.163.520 parametros en safetensors sin cuantizar, el payload de pesos ronda los 5,4 GB en precision de 16 bits, mas el estado del codificador visual y los buffers de inferencia.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado; por tamano de pesos seria viable en GPUs con al menos 8-12 GB de VRAM, pero el requisito real depende del codificador visual y del pipeline GR00T N1.5, que no se detalla.
- Opciones de despliegue: loader de politicas GR00T N1.5 con la configuracion de embodiment correspondiente; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GeoAAC-GR00T-N1.5-LIBERO | 2,72B | no disponible | Politica VLA para LIBERO | nvidia-model-license | Hugging Face (22 descargas) |
| nvidia/GR00T-N1.5-3B | no disponible (politica base de 3B) | no disponible | Politica VLA general | NVIDIA Model License | Hugging Face |
| OpenPI (politicas tipo pi0) | no disponible | no disponible | Politica VLA | no disponible | Repositorio OpenPI |

La comparativa se limita a la politica base y a la familia OpenPI mencionada en la model card; no se dispone de datos de rendimiento comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo inferencia: no incluye estado del optimizador, logs de entrenamiento ni fragmentos de descarga.
- No es un modelo nuevo ni un reentrenamiento; es un export del checkpoint `checkpoint-769140` de GR00T N1.5 sobre LIBERO.
- La model card no confirma que una reevaluacion reciente haya reproducido la tasa de exito del articulo.
- Solo idioma ingles segun la etiqueta del repositorio.
- Licencia NVIDIA Model License con terminos de terceros aplicables de forma independiente (NVIDIA, OpenPI, Gemma y activos del benchmark); el mirror no relicencia estos componentes.
- Uso comercial sujeto a los terminos de la licencia NVIDIA y de los componentes upstream; revisar el fichero LICENSE antes de cualquier despliegue.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible; al tratarse de una politica de accion, el fallo se manifiesta como trayectorias incorrectas en simulacion.
- La seleccion de horizonte GeoAAC depende del codigo de inferencia; usar la ponderacion `1-s` de implementaciones V3 historicas no reproduce el comportamiento por defecto del articulo.
- Preservar `experiment_cfg/metadata.json` y las estadisticas de normalizacion es obligatorio para un comportamiento correcto.

## Enlaces

- Hugging Face: https://huggingface.co/jasminemo/GeoAAC-GR00T-N1.5-LIBERO
- Articulo GeoAAC: https://arxiv.org/abs/2609.20776
- Politica base: https://huggingface.co/nvidia/GR00T-N1.5-3B
- Licencia: https://huggingface.co/jasminemo/GeoAAC-GR00T-N1.5-LIBERO/blob/main/LICENSE
