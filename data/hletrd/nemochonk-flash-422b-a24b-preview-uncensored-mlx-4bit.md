# hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit es una cuantizacion en 4 bits (formato MXFP4) para MLX de un modelo multimodal image-text-to-text derivado del checkpoint base `mistralai/NemoChonk-Flash-422B-A24B-Preview`, publicado por el usuario `hletrd`. El modelo está orientado a ejecucion en Apple Silicon mediante la libreria MLX y ha sido modificado con la tecnica de "abliteration" para retirar las capas de rechazo, de modo que se etiqueta como "uncensored".

El identificador sugiere una arquitectura tipo Mixture of Experts (MoE) con aproximadamente 422.000 millones de parametros totales y unos 24.000 millones activos por token, aunque el recuento de parametros del Hub no esta verificado y, segun la informacion disponible, no debe inferirse el tamano de pesos ni la VRAM a partir de el. El repo ocupa 236,6 GB.

La relevancia actual es doble: por un lado, permite ejecutar localmente en hardware Apple una familia de modelos de gran tamano en formato cuantizado de 4 bits; por otro, el componente "uncensored" interesa a investigadores que quieren estudiar el comportamiento de modelos alineados frente a modelos con las capas de seguridad retiradas. El acceso esta restringido: requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text); tag de arquitectura `mistral_large5` |
| Parametros totales | ~422B segun el identificador del repo; recuento sin verificar |
| Parametros activos | ~24B segun el identificador del repo; recuento sin verificar |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP4 (4 bits) para MLX |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (tag `other`) |
| Formato de pesos | safetensors (libreria MLX) |
| Repo | 236,6 GB |
| Pipeline | image-text-to-text |
| Acceso | Restringido (gated), requiere aceptar condiciones |
| Descargas / likes | 107 / 1 |

## Arquitectura y entrenamiento

El modelo se presenta como una cuantizacion MLX en FP4 del checkpoint base `mistralai/NemoChonk-Flash-422B-A24B-Preview`. El tag `mistral_large5` apunta a una arquitectura de la familia Mistral de gran escala, y el sufijo `A24B` del identificador sugiere un diseño Mixture of Experts con unos 24.000 millones de parametros activos sobre un total de alrededor de 422.000 millones. La descripcion del pipeline (`image-text-to-text`) indica que el modelo es multimodal y acepta imagenes junto con texto.

Por lo que respecta al entrenamiento original, la informacion disponible en la ficha del Hub no documenta numero de tokens, composicion del dataset, ni si hubo RLHF o DPO. Si se indica que la variante ha sido sometida a abliteration ("uncensored" / "abliterated"), una tecnica de post-procesado de pesos que anula las direcciones de activacion responsables del rechazo, y que los pesos han sido cuantizados a 4 bits en formato MXFP4 para la libreria MLX. No se publican detalles sobre la metodologia de abliteration aplicada ni sobre la calibracion de la cuantizacion.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text): descripcion, razonamiento y respuesta sobre imagenes.
- Razonamiento y resolucion de problemas en lenguaje natural.
- Generacion de codigo y tareas de programacion (capacidad inferida de la arquitectura base; no documentada explicitamente).
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte para agentes o razonamiento multi-paso en la informacion disponible.
- Capacidades multilingues: no disponibles (no se listan idiomas).
- Comportamiento "sin censura": al haberse aplicado abliteration, el modelo no aplica las capas de rechazo tipicas del modelo base.

## Casos de uso

- Ejecucion local en Apple Silicon: el modelo esta cuantizado especificamente en MXFP4 para MLX, de modo que puede cargarse en un Mac con memoria unificada amplia para prototipar inferencias con un modelo de grandes dimensiones sin depender de GPU NVIDIA.
- Análisis de documentos con imagenes: al ser image-text-to-text, puede extraer informacion de capturas, diagramas o paginas escaneadas y responder preguntas sobre ellas en el mismo flujo.
- Investigacion sobre alineacion y seguridad: la version abliterada permite comparar respuestas frente al modelo base alineado para estudiar los efectos de la retirada de capas de rechazo en el comportamiento.
- Prototipado de asistentes conversacionales con contexto multimodal: util para validar productos donde el usuario adjunta imagenes y espera respuesta textual en un entorno local.
- Evaluacion de cuantizacion 4 bits en MoE de gran escala: sirve para medir degradacion de calidad frente a pesos completos y para estudiar el coste en memoria de un MoE de ~422B totales con ~24B activos.
- Generacion de codigo asistida en estaciones de trabajo Apple: al no requerir infraestructura de servidor, encaja en entornos de desarrollo individuales donde se quiere privacidad de datos.
- Experimentos de generacion de texto creativo sin filtros, para estudios de estilometria o generacion abierta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Los pesos del repo suman 236,6 GB en cuantizacion 4 bits; no se ha publicado una estimacion oficial de VRAM o de memoria unificada para inferencia. Como referencia conceptual, ejecutar un modelo de 236,6 GB de pesos requiere una maquina con memoria unificada o agregada por encima de esa cifra, mas el margen de la cache de contexto.
- No se indican GPU recomendadas en la informacion disponible.
- Viabilidad en GPU de consumo: un modelo de este tamano en 4 bits excede la memoria de GPUs de consumo habituales como la RTX 4090 (24 GB); no puede ejecutarse en una sola de ellas segun el tamano de pesos del repo.
- Opciones de despliegue: la libreria declarada es `mlx`, por lo que la ruta natural es MLX en Apple Silicon. No se indican soportes para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit | ~422B totales / ~24B activos (sin verificar) | No disponible | MXFP4 4 bits | mistral-5-ecosystem-open-weight-license | Acceso restringido |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (base) | ~422B totales / ~24B activos (segun identificador) | No disponible | Pesos originales (no especificado) | Licencia del modelo base | No indicada |
| Otros modelos de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La cuantizacion a 4 bits (MXFP4) introduce perdida de precision frente a los pesos originales; no se publica evaluacion del degradado de calidad.
- La abliteration elimina las capas de rechazo: el modelo puede producir contenido que el modelo base evitaria. Esto traslada al usuario la responsabilidad de filtrado y moderacion en produccion.
- Riesgo de alucinacion: al no haber benchmarks publicados, no se puede cuantificar su fiabilidad factual.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; no hay garantia de cobertura multilingue.
- Limitaciones de contexto: la longitud de contexto no esta publicada.
- Licencia: `mistral-5-ecosystem-open-weight-license` con etiqueta `other`; no se detallan las restricciones para uso comercial en la informacion disponible y es necesario revisar el texto de la licencia antes de explotarlo comercialmente.
- Acceso restringido (gated): requiere aceptar condiciones en el Hub antes de descargar.
- El recuento de parametros no esta verificado y el tamano del repo (236,6 GB) no debe usarse para inferir VRAM sin calcular margen de contexto.
- Solo se declara soporte para la libreria MLX; no hay configuracion publicada para otros motores de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
