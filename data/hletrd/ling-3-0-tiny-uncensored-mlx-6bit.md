# hletrd/Ling-3.0-tiny-Uncensored-MLX-6bit

## Resumen

Ling-3.0-tiny-Uncensored-MLX-6bit es una derivacion cuantizada de Ling-3.0-tiny, el modelo de lenguaje de inclusionAI que emplea una arquitectura hibrida combinando capas de estado espacial y mezcla de expertos (MoE). Esta variante, publicada por el usuario hletrd, aplica una cuantizacion de 6 bits en formato MLX, el formato nativo de Apple Silicon, y ha sido sometida a un proceso de "abliteration" para eliminar o reducir los mecanismos de rechazo y censura del modelo original.

El modelo esta pensado para inferencia local en equipos con chip Apple Silicon (serie M), donde MLX ofrece un rendimiento optimizado respecto a otros backends. La ficha tiene un enfoque practico: desarrolladores que desean ejecutar un modelo conversacional sin restricciones de contenido en Macs, integrable como libreria Python.

El repositorio tiene un tamano de 6,7 GB y la licencia MIT del modelo base se mantiene. El acceso es restringido (gated), de modo que es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bailing hybrid con MoE (bailing_hybrid, moe) |
| Parametros totales | No disponible (el recuento del repositorio no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6-bit MLX (safetensors) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | MLX safetensors (cuantizacion de 6 bits) |

Notas: la libreria de inferencia es `mlx` y el pipeline es `text-generation`. El modelo requiere codigo personalizado (`custom_code`) por su arquitectura `bailing_hybrid`. Los pesos ocupan 6,7 GB en el repositorio.

## Arquitectura y entrenamiento

El modelo base inclusionAI/Ling-3.0-tiny emplea una arquitectura hibrida etiquetada como `bailing_hybrid` con componentes de mezcla de expertos (MoE). No se ha publicado informacion detallada en esta ficha sobre el numero de capas, la dimension de los expertos, la ventana de contexto efectiva ni la composicion del dataset de entrenamiento. Tampoco hay datos sobre si el modelo base paso por fases de RLHF, DPO o similares.

La variante aqui descrita anade dos modificaciones sobre el modelo base: (1) una cuantizacion post-entrenamiento a 6 bits en formato MLX, orientada a reducir el uso de memoria en Apple Silicon manteniendo una precision mayor que la de 4 bits; y (2) un proceso de abliteration (modificacion de los pesos para neutralizar las direcciones responsables del rechazo) que da lugar a la version "Uncensored". No hay informacion disponible sobre el metodo exacto de abliteration aplicado, el calibrado de la cuantizacion ni las metricas de perdida o degradacion de calidad resultantes.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y respuesta a instrucciones en modo chat.
- Generacion y analisis de codigo (heredado del modelo base; sin evaluacion publicada en esta ficha).
- Capacidades multilingues: no disponibles (no se especifican los idiomas soportados).
- Comportamiento sin filtros de rechazo ("uncensored"): el modelo tiende a responder ante peticiones que otros modelos alineados rechazarian.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Modo de razonamiento explicito (thinking): no disponible.
- Vision ni audio: no disponible.

## Casos de uso

- Prototipado local en Mac: ejecutar el modelo via MLX en un portatil con Apple Silicon (por ejemplo, M2/M3 con 16 GB o mas de memoria unificada) para pruebas de conversacion offline sin dependencia de la nube.
- Investigacion sobre alineacion y abliteration: usar la variante "uncensored" como objeto de estudio para comparar el comportamiento del modelo base frente a la version sin rechazos.
- Generacion creativa sin restricciones editoriales: escribir ficcion, dialogos o guiones donde el modelo base aplicaria filtros de contenido, usando la ventana de contexto que permita la arquitectura base (no especificada en la ficha).
- Herramientas internas de asistente personal: integracion en scripts Python con `mlx` o `mlx-lm` para tareas de resumen, redaccion y Q&A en local, sin enviar datos a terceros.
- Evaluacion comparativa de cuantizaciones: medir la degradacion de calidad de 6-bit MLX frente al modelo base en tareas de generacion y razonamiento.
- Docencia y demostraciones tecnicas: mostrar en un aula o taller como compilar e inferir modelos MoE hibridos en Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el repositorio ocupa 6,7 GB, por lo que la inferencia en 6 bits requiere aproximadamente 7 GB de memoria mas overhead de MLX; se recomienda al menos 16 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: chips de Apple Silicon (M1, M2, M3, M4 y derivados Pro/Max/Ultra). No es compatible de forma nativa con NVIDIA (MLX es un framework de Apple).
- GPU de consumo: si cabe en Macs base con 16 GB o mas; no aplicable a RTX 4090 ni similares sin conversion a GGUF.
- Opciones de despliegue: `mlx-lm` en Python, integracion con LM Studio (si soporta MLX), y conversiones a GGUF/llama.cpp por la comunidad (no incluidas en el repo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| hletrd/Ling-3.0-tiny-Uncensored-MLX-6bit | No disponible | No disponible | MIT | Gated en HF | 6-bit MLX, uncensored, Apple Silicon |
| inclusionAI/Ling-3.0-tiny | No disponible | No disponible | no disponible | Base model | Version original alineada |
| Otros 6-bit MLX uncensored | No disponible | No disponible | Variable | Comunidad | Sin datos especificos |

No se dispone de modelos comparables concretos con datos publicados en esta informacion. Los datos marcados como "no disponible" reflejan la falta de informacion en la ficha.

## Limitaciones y advertencias

- Modelo "uncensored": la abliteration puede reducir los filtros de seguridad y aumentar la probabilidad de generar contenido danino, ofensivo o inapropiado; no se recomienda su uso en productos publicos sin una capa de moderacion adicional.
- Sesgos: no hay informacion sobre la composicion del dataset ni evaluaciones de sesgo; es probable que hereden los del modelo base.
- Riesgo de alucinacion: como cualquier modelo generativo de este tamano, puede inventar hechos; no se han publicado evaluaciones especificas.
- Rendimiento multilingue: no confirmado, dado que no se especifican los idiomas soportados.
- Licencia MIT: permite uso comercial, pero el acceso esta restringido (gated) y puede requerir aceptar condiciones adicionales en Hugging Face; verificar los terminos exactos antes de desplegar.
- Compatibilidad: MLX solo funciona en Apple Silicon; no se puede ejecutar en NVIDIA de forma directa sin conversion.
- Calidad de cuantizacion: 6 bits es mas preciso que 4 bits, pero sigue siendo una aproximacion; no hay metricas publicadas de perdida frente al modelo original.
- No usar en entornos criticos (medico, legal, financiero) sin validacion humana.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Documentacion de MLX: https://github.com/ml-explore/mlx
- `mlx-lm`: https://github.com/ml-explore/mlx-lm
