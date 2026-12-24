# AgenticJones/Muse-Glimmer-1.5-30B-MLX-8bit

## Resumen

Muse-Glimmer-1.5-30B-MLX-8bit es una cuantizacion en 8 bits del modelo multimodal Muse-Glimmer-1.5-30B de Meta Superintelligence Labs, publicada por el usuario AgenticJones y orientada especificamente a Apple Silicon mediante la libreria MLX. El modelo base es un vision-language model que acepta texto, imagenes y video como entrada y genera texto como salida, con arquitectura `MuseGlimmerForConditionalGeneration` (`model_type: muse_glimmer`).

Esta version cuantizada reduce el peso original en BF16 a 8 bits con tamano de grupo 64 y modo affine, generando un repositorio de 33,47 GB repartido en 7 shards de pesos. El objetivo es hacer viable la inferencia local del modelo de 30B en equipos con memoria unificada de Apple, donde las versiones en precision completa resultarian demasiado pesadas.

Su relevancia actual radica en que permite ejecutar un modelo multimodal de 30B en Macs con Apple Silicon usando MLX-VLM u oMLX, manteniendo la licencia Apache 2.0 del modelo base. La informacion publicada no incluye detalles sobre el entrenamiento, los idiomas soportados ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MuseGlimmerForConditionalGeneration (`model_type: muse_glimmer`), vision-language |
| Parametros totales | 30B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits, group size 64, modo affine (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 7 shards, 33,47 GB en total |

## Arquitectura y entrenamiento

El modelo base es un vision-language model desarrollado por Meta Superintelligence Labs que procesa entradas multimodales (texto, imagenes y video) y produce texto. La arquitectura declarada en la configuracion es `MuseGlimmerForConditionalGeneration` con `model_type: muse_glimmer`. No se dispone de informacion sobre el numero de capas, dimensiones internas, mecanismo de atencion ni si emplea alguna innovacion como atencion lineal o decodificacion especulativa.

Respecto al entrenamiento, la informacion disponible no detalla el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Esta version concreta no ha sido reentrenada: es una conversion cuantizada del modelo base en BF16 realizada con `mlx_vlm convert` (mlx-vlm 0.8.1), aplicando cuantizacion de 8 bits con group size 64 y modo affine.

## Capacidades

- Generacion de texto a partir de entradas de texto, imagenes y video (pipeline `image-text-to-text`).
- Comprension de imagenes: descripcion, respuesta a preguntas visuales y analisis de contenido grafico.
- Procesamiento de video como entrada multimodal.
- Conversacion multi-turno (etiqueta `conversational`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Descripcion y etiquetado automatico de imagenes en local: el modelo puede generar descripciones textuales de imagenes directamente en un Mac con Apple Silicon mediante MLX-VLM, sin enviar datos a servicios en la nube, lo que resulta adecuado para flujos con requisitos de privacidad.
- Analisis de video para resumenes: al aceptar video como entrada, puede emplearse para generar resumenes o descripciones de clips en aplicaciones de archivo y catalogacion de contenido audiovisual.
- Asistentes conversacionales con entrada visual: integrado en una aplicacion de chat local, permite conversaciones multi-turno donde el usuario adjunta imagenes y el modelo responde en texto.
- Prototipado de aplicaciones vision-language en macOS: gracias a la cuantizacion MLX de 8 bits, desarrolladores pueden probar pipelines multimodal en equipos de sobremesa Apple antes de desplegar en infraestructura mayor.
- Accesibilidad: generacion de descripciones textuales de imagenes y video para personas con discapacidad visual, ejecutandose de forma local en el dispositivo.
- Documentacion tecnica con capturas: extraccion de informacion de capturas de pantalla o diagramas en herramientas internas de documentacion, con la ventaja de no requerir conexion externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 33,47 GB en pesos cuantizados a 8 bits; la inferencia requiere ademas memoria para el contexto y las activaciones, por lo que se necesita un equipo con memoria unificada holgada (el dato exacto de memoria total necesaria no esta disponible).
- GPU recomendadas: hardware Apple Silicon con MLX; no se especifican modelos concretos de chip en la informacion disponible.
- Compatibilidad con GPU consumer: no aplica para CUDA; el modelo esta orientado exclusivamente a Apple Silicon (etiqueta `apple-silicon`).
- Opciones de despliegue: MLX-VLM (`mlx_vlm.generate`) y oMLX en Apple Silicon. Se requiere una version de MLX / mlx-vlm que soporte la arquitectura `muse_glimmer`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Plataforma |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-MLX-8bit | 30B (no verificado) | no disponible | MLX 8-bit | Apache 2.0 | Apple Silicon |
| Muse-Glimmer-1.5-30B (base) | 30B | no disponible | BF16 | Apache 2.0 | Multiplataforma |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa disponible es con el modelo base en BF16, del que esta version es una cuantizacion. No se dispone de informacion sobre modelos alternativos de la misma categoria para establecer una comparativa adicional.

## Limitaciones y advertencias

- Al ser una cuantizacion a 8 bits, es previsible una perdida de precision respecto al modelo base en BF16, aunque no se han publicado evaluaciones que la cuantifiquen.
- Riesgo de alucinacion inherente a los modelos generativos; no hay datos especificos publicados para este modelo.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no se puede garantizar el rendimiento en castellano ni en otros idiomas.
- Longitud de contexto: no disponible.
- Restricciones de licencia: Apache 2.0, con el mismo regimen que el modelo base; deben consultarse la LICENSE y la USAGE_POLICY del modelo base para detalles adicionales de uso.
- Dependencia de runtime: requiere una build de MLX / mlx-vlm compatible con `muse_glimmer`; versiones anteriores no podran cargar el modelo.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- El modelo esta restringido a Apple Silicon, lo que limita su despliegue en infraestructura CUDA o en servidores Linux convencionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AgenticJones/Muse-Glimmer-1.5-30B-MLX-8bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Guia de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Licencia del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/LICENSE
- Politica de uso del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/USAGE_POLICY.md
- MLX-VLM: https://github.com/Blaizzy/mlx-vlm
