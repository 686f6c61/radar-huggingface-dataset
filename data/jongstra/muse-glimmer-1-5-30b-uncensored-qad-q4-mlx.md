# jongstra/Muse-Glimmer-1.5-30B-Uncensored-QAD-Q4-MLX

## Resumen

Muse Glimmer 1.5 30B Uncensored QAD Q4 MLX es una cuantizacion de 4 bits en formato MLX de un checkpoint de 30.000 millones de parametros con capacidad de vision, orientado a la inferencia local en Apple Silicon (M1, M2 y superiores). El modelo lo publica el usuario jongstra en Hugging Face y deriva de dos trabajos previos: la cuantizacion QAD INT4 con vision de Shiftedx y el ajuste sin censura de OpenUncensored. El resultado fusiona la edicion Uncensored directamente sobre los pesos cuantizados, sin necesidad de adaptadores LoRA.

La relevancia practica del checkpoint esta en su combinacion de razonamiento configurable por niveles (low, medium, high y xhigh), soporte multimodal de imagen y texto, tool calling y decodificacion especulativa optativa mediante un asistente DFlash2 de 4 bits separado (1,71 GB) que acelera la generacion en oMLX. Con ese asistente, el autor mide entre 33,5 y 43,8 tokens/s en un Mac Studio M2 Ultra, con picos de 62,1 tokens/s en prompts cortos.

El repositorio ocupa 18,2 GB (16,53 GB en pesos de 4 bits) y se publica bajo licencia Apache 2.0, con la etiqueta experimental. La model card advierte de que el modelo lleva etiqueta de uncensored, lo que implica que las salvaguardas de rechazo del modelo base han sido atenuadas o eliminadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen-texto), familia muse_glimmer; detalles internos no disponibles |
| Parametros totales | 30B (segun el nombre del checkpoint; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (mencionado como limite alcanzado en una prueba del autor) |
| Tipos de cuantizacion | INT4 QAD (quantization-aware distillation), 4 bits |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors para MLX (mlx), 4 bits empaquetados |

## Arquitectura y entrenamiento

Se trata de un checkpoint multimodal imagen-texto de 30B de la familia Muse Glimmer, convertido al formato MLX para ejecucion nativa en Apple Silicon. Los pesos derivan de la cuantizacion QAD (quantization-aware distillation) INT4 con vision de Shiftedx, sobre la que se ha fusionado el ajuste Uncensored de OpenUncensored. No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

Como innovaciones tecnicas destacadas, el modelo expone un parametro de esfuerzo de razonamiento con cuatro niveles (low, medium, high y xhigh, siendo xhigh el valor por defecto del template de chat) seleccionable por peticion mediante `chat_template_kwargs.reasoning_effort`. Ademas admite decodificacion especulativa DFlash2, que requiere un modelo borrador 4-bit separado de 1,71 GB y que en oMLX 0.8.7 eleva la generacion de 35,1 a 62,1 tokens/s en prompts cortos y de 33,5 a 43,8 tokens/s en prompts de 4.031 tokens. El template de chat se actualizo el 22 de diciembre de 2026 para corregir llamadas a herramientas con nombre duplicado (de 7 de 57 respuestas afectadas a 0 de 59).

## Capacidades

- Generacion de texto y razonamiento multi-paso con niveles de esfuerzo configurables (low, medium, high, xhigh).
- Comprension de imagenes junto a texto (pipeline image-text-to-text, soporte mlx-vlm).
- Generacion y edicion de codigo, con resultados del autor en evaluaciones de programacion multiturno.
- Tool calling y function calling, con correcciones aplicadas en el template de chat.
- Mantenimiento de conversaciones multiturno orientadas a agentes y escenarios de herramientas simuladas.
- Decodificacion especulativa opcional via asistente DFlash2 en oMLX.
- Comportamiento sin censura (filtros de rechazo atenuados por el ajuste Uncensored).
- Cumplimiento de instrucciones con esfuerzo de razonamiento ajustable por peticion sin recargar pesos.

## Casos de uso

- Asistente de programacion local en Mac: el modelo resuelve peticiones de codigo y problemas dificiles de programacion con xhigh como nivel recomendado, ejecutandose en Apple Silicon sin GPU dedicada gracias al formato MLX 4 bits.
- Analisis de documentos con imagenes: al aceptar entradas imagen-texto, puede extraer informacion de capturas, diagramas o documentos escaneados en flujos de trabajo ofimaticos locales.
- Agentes con herramientas en escritorio: el soporte de tool calling y multi-step permite automatizar tareas como ejecucion de comandos o lectura de archivos, aunque las pruebas del autor son simuladas.
- Prototipado de aplicaciones de vision por computadora: con mlx-vlm, sirve como modelo de referencia para pipelines de descripcion de imagenes o preguntas visuales en local.
- Investigacion sobre modelos sin censura: idoneo para estudiar diferencias de comportamiento entre versiones alineadas y no alineadas manteniendo la misma base cuantizada.
- Privacidad de datos en entornos sanitararios o legales: la inferencia 100% local en Apple Silicon evita enviar informacion sensible a servicios en la nube.
- Evaluacion de decodificacion especulativa: la combinacion target 4-bit mas draft DFlash2 4-bit permite medir ganancias de velocidad en hardware de consumo.

## Benchmarks y rendimiento

El autor no publica cifras de benchmarks estandar (MMLU, HumanEval, GSM8K u otros). Los unicos datos disponibles son evaluaciones internas:

| Prueba | Resultado |
|---|---|
| Evaluacion de programacion multiturno, 9 etapas | high y xhigh superan las 9 etapas; 7 peticiones independientes y 3 escenarios de herramientas simulados aprobados |
| Tiempo total de esa evaluacion (M2 Ultra) | 30 min con high; 34 min 47 s con xhigh |
| 4 problemas de programacion dificiles, 2 intentos cada uno | xhigh: 8 de 8 aprobados en 1 h 37 min; high: 4 de 8 en 1 h 52 min |
| Generacion con DFlash2 + FP16 (M2 Ultra, Q4 original) | 62,1 tokens/s en prompt corto (frente a 35,1 sin asistente); 43,8 tokens/s en prompt de 4.031 tokens (frente a 33,5) |
| Llamadas a herramientas con nombre duplicado | 7 de 57 respuestas con el template antiguo; 0 de 59 con el actualizado |

Las pruebas de velocidad usaron temperatura 1.0, top-p 0.95 y top-k 64, en ensayos fijos de 256 tokens con tres repeticiones. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Inferencia orientada a Apple Silicon con 16,53 GB de pesos en 4 bits; se necesita memoria unificada suficiente para pesos, KV cache del contexto (hasta 65.536 tokens) y activaciones.
- El asistente DFlash2 anade 1,71 GB adicionales si se activa la decodificacion especulativa.
- Hardware de referencia del autor: Mac Studio con M2 Ultra; tambien se mencionan ajustes para M1 y M2 (activaciones FP16 recomendadas en oMLX).
- No se indica compatibilidad con GPU NVIDIA ni CUDA; el formato es MLX, no GGUF ni safetensors estandar de transformers.
- Despliegue: oMLX 0.8.7 (aplicacion nativa con gestor de modelos, descargador y ajustes de aceleracion DFlash); libreria mlx-vlm. No hay informacion sobre vLLM, llama.cpp ni Ollama para este checkpoint.
- Rendimiento medido: entre 33,5 y 62,1 tokens/s segun el asistente DFlash2 y la longitud del prompt en M2 Ultra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| jongstra/Muse-Glimmer-1.5-30B-Uncensored-QAD-Q4-MLX | 30B | 65.536 tokens | apache-2.0 | MLX 4 bits, 18,2 GB |
| Shiftedx/Muse-Glimmer-1.5-30B-QAD-INT4-Vision-MLX | 30B | no disponible | no disponible | MLX 4 bits |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B | no disponible | apache-2.0 (segun el repositorio citado) | safetensors sin cuantizar, segun la etiqueta base_model |
| kaisers/Muse-Glimmer-1.5-30B-DFlash2-MLX-4bit | asistente (draft) | no aplica | no disponible | MLX 4 bits, 1,71 GB |

No se dispone de resultados de benchmarks comparativos entre estas variantes; las diferencias documentadas se limitan al formato, la cuantizacion y la inclusion del ajuste Uncensored.

## Limitaciones y advertencias

- Etiqueta experimental: el propio autor la incluye, por lo que no se recomienda para despliegues criticos sin validacion previa.
- Sin datos publicados sobre sesgos, composicion del dataset de entrenamiento ni idiomas soportados.
- La variante Uncensored reduce los mecanismos de rechazo del modelo base; puede generar contenido inapropiado en entornos de produccion, especialmente en aplicaciones orientadas al publico.
- Riesgo de alucinacion caracteristico de modelos de este tamano; no hay evaluaciones de fidelidad divulgadas.
- El template de chat antiguo producia llamadas a herramientas con nombres duplicados en una proporcion significativa de respuestas (7 de 57); es imprescindible actualizar `chat_template.jinja`.
- Un intento con nivel high agoto los 65.536 tokens de contexto sin devolver codigo en una prueba del autor, lo que indica riesgo de bucles en peticiones complejas.
- Los informes de rendimiento proceden de una sola configuracion de hardware (M2 Ultra); las cifras de velocidad varian segun maquina y carga.
- Aunque la licencia es Apache 2.0, las condiciones efectivas pueden verse afectadas por los modelos de los que deriva; no se documentan restricciones adicionales.
- No se especifica compatibilidad fuera de Apple Silicon ni con servidores CUDA.

## Enlaces

- Hugging Face: https://huggingface.co/jongstra/Muse-Glimmer-1.5-30B-Uncensored-QAD-Q4-MLX
- Modelo base cuantizado: https://huggingface.co/Shiftedx/Muse-Glimmer-1.5-30B-QAD-INT4-Vision-MLX
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Asistente DFlash2 4-bit: https://huggingface.co/kaisers/Muse-Glimmer-1.5-30B-DFlash2-MLX-4bit
- Revision fijada del asistente: https://huggingface.co/kaisers/Muse-Glimmer-1.5-30B-DFlash2-MLX-4bit/tree/5cff2e6493d8983b9d8510efc8163f3bd4696238
- Resultados y limitaciones (BENCHMARKS.md, en el repositorio del modelo)
- Ajustes opcionales de benchmark (omlx-settings.json, en el repositorio del modelo)
