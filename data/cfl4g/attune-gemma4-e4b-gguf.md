# cfl4g/attune-gemma4-e4b-gguf

## Resumen

Attune Gemma 4 E4B es un ajuste fino mediante LoRA de `google/gemma-4-E4B-it`, destilado a partir de Gemma 4 31B, orientado a tareas de inteligencia de reuniones. Lo desarrolla cfl4g para Attune, una aplicacion local de grabacion y transcripcion en vivo para macOS. El modelo ejecuta la sintesis posterior a la reunion (extraccion de resultados, resumenes y titulos) en ingles y danes sobre Apple Silicon con una huella de memoria de aproximadamente 5,6 GB.

El problema que resuelve es concreto: convertir transcripciones de reuniones en salidas estructuradas (decisiones, acciones con responsables y fechas, preguntas abiertas, riesgos) con citas de pasajes en formato `{P1}`, ademas de resumenes en varios formatos y titulos concisos. Al estar cuantizado a GGUF Q4_0 y Q4_K_M, esta pensado para inferencia local con llama.cpp, no para despliegues en servidor de gran escala.

La relevancia actual reside en su enfoque de destilacion desde un modelo mayor (Gemma 4 31B) con un segundo pase critico que verifica el anclaje al transcript y la fluidez en ambos idiomas, y en que su evaluacion se hace sobre un split de validacion a nivel de reunion para evitar fugas de pasajes entre entrenamiento y validacion. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que se trata de un artefacto muy reciente y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Gemma 4 E4B), ajuste fino LoRA |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configuracion recomendada en `llama-server`) |
| Tipos de cuantizacion | Q4_0 (imatrix), Q4_K_M (imatrix); pesos fusionados convertidos a BF16 GGUF antes de cuantizar |
| Idiomas soportados | en, da |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it` y se entrena con supervised fine-tuning LoRA en BF16 sobre los tokens del asistente exclusivamente (`r=16`, `alpha=32`), enmascarando los tokens de sistema y de usuario con `-100`. Los ejemplos de entrenamiento se destilaron de Gemma 4 31B en cuantizacion Q4_K_M, eliminando el razonamiento interno del profesor antes del SFT y aplicando un segundo pase critico que comprueba el anclaje al transcript, la validez de las citas `{P1}` y la fluidez en ingles y danes.

El dataset v2 cubre 49 reuniones validadas en ingles y danes (196 registros SFT sobre llamadas de ventas, reuniones de equipo generales y 1:1), dividido a nivel de reunion para que los pasajes no se filtren entre train y validacion. Los pesos fusionados se convierten a GGUF BF16, se calibran con una importance matrix (imatrix) y se cuantizan a Q4_0 y Q4_K_M. La model card no detalla el numero total de tokens de entrenamiento ni la composicion exacta del dataset mas alla de la tipologia de reuniones.

## Capacidades

- Extraccion estructurada de resultados de reunion: decisiones, action items con responsables y fechas de vencimiento, preguntas abiertas, riesgos e items personalizados por tipo de reunion, con citas de pasajes `{P1}`.
- Generacion de resumenes en cuatro modos: Standard, Brief, Detailed y formato personalizado en markdown, anclados al transcript y a las notas del usuario.
- Generacion de titulos de reunion concisos y en el mismo idioma que la reunion.
- Soporte bilingue limitado a ingles y danes, con validacion explicita de fluidez en ambos.
- Salida JSON valida para resultados estructurados (verificado al 100% en el fixture `en-sales-call`).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Resumen posterior a reunion en una app de escritorio: el modelo procesa el transcript completo y genera un resumen Standard, Brief o Detailed en markdown; su ventana de 32.768 tokens permite cubrir reuniones largas sin truncar en la mayoria de casos.
- Extraccion de action items con responsables y fechas: sobre el transcript, produce JSON estructurado con los compromisos adquiridos, lo que permite volcarlos directamente a un gestor de tareas.
- Deteccion de decisiones y riesgos: identifica y cita con `{P1}` el pasaje exacto que respalda cada decision o riesgo, lo que facilita la revision humana y reduce el riesgo de afirmaciones sin respaldo.
- Generacion de titulos automaticos: asigna a cada reunion un titulo conciso en el idioma de la transcripcion, util para organizar un historial de reuniones.
- Reuniones de ventas: el fixture `en-sales-call` valida el 100% de JSON de resultados, encabezados de resumen y citas, lo que lo hace adecuado para extraer objeciones, siguientes pasos y compromisos comerciales.
- Reuniones 1:1 y de equipo en danes: el ajuste cubre explicitamente estos tipos de reunion en danes, por lo que sirve para equipos nordicos que necesitan sintesis local sin enviar transcripciones a la nube.
- Procesamiento local en Apple Silicon: con una huella de unos 5,6 GB, se puede ejecutar en un portatil macOS manteniendo las transcripciones en el dispositivo, lo que encaja en escenarios con requisitos de privacidad.

## Benchmarks y rendimiento

Evaluacion v2 con cuantizacion Q4_0 sobre split de validacion retenido (28 ejemplos en 7 reuniones EN y DA no vistas):

| Metrica | Baseline | v2 (Q4_0) |
|---|---|---|
| val_loss | 0.8969 | 0.4086 |
| Perplexity | 2.452 | 1.505 |
| outcomes (loss) | no disponible | 0.2089 |
| summary_brief (loss) | no disponible | 0.5401 |
| summary_standard (loss) | no disponible | 0.5962 |
| summary_detailed (loss) | no disponible | 0.6104 |
| title (loss) | no disponible | 0.2389 |

Fixture retenido `en-sales-call`: 100% de JSON de resultados valido, 100% de encabezados de resumen, 100% de validez de citas `{P1}`, 0 fugas de nombres de participantes y 100% de titulo valido. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 5,6 GB en ejecucion segun la model card; los ficheros Q4_0 y Q4_K_M pesan 5,16 GB y 5,30 GB respectivamente.
- GPU recomendadas: no se especifican GPU de datacenter; el caso de uso declarado es Apple Silicon (macOS) con llama.cpp.
- Compatibilidad con GPU de consumo: por tamano (unos 5,6 GB) cabe en GPUs de consumo con 8 GB o mas de VRAM, aunque la model card no lo valida explicitamente.
- Opciones de despliegue: llama.cpp mediante `llama-server` con la configuracion recomendada (`-c 32768 -fa on -ctk q8_0 -ctv q8_0 --cache-ram 256 --ctx-checkpoints 8`); el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI. No se documenta soporte de vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Attune Gemma 4 E4B (este) | 7.463.013.674 | 32.768 | Sintesis de reuniones EN/DA, GGUF local | Gemma Terms of Use | Hugging Face (GGUF) |
| google/gemma-4-E4B-it (base) | no disponible | no disponible | Modelo generalista instruct | Gemma Terms of Use | Hugging Face |
| Gemma 4 31B (profesor de destilacion) | no disponible | no disponible | Modelo generalista de mayor tamano | Gemma Terms of Use | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a alternativas de la misma categoria en la informacion proporcionada; la comparativa se limita a la relacion con el modelo base y el profesor de destilacion.

## Limitaciones y advertencias

- El modelo esta especializado en sintesis de reuniones; su rendimiento en tareas generales de texto, codigo o matematicas no esta evaluado y probablemente sea inferior al del modelo base.
- Soporte limitado a ingles y danes; no se garantiza calidad en otros idiomas.
- Riesgo de alucinacion en la extraccion de resultados: aunque se validan citas `{P1}`, el modelo puede generar afirmaciones no respaldadas por el transcript en reuniones fuera de la distribucion de entrenamiento.
- El dataset de entrenamiento es pequeno (49 reuniones, 196 registros SFT), lo que limita la generalizacion a tipos de reunion y dominios no cubiertos (ventas, equipo general y 1:1).
- Licencia Gemma Terms of Use: impone restricciones de uso comercial y obligaciones de atribucion; revisar antes de integrar en un producto.
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines que requieran function calling.
- Repositorio con 0 descargas y 0 likes: sin validacion externa de la comunidad, tratar como artefacto experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cfl4g/attune-gemma4-e4b-gguf
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio de la aplicacion Attune: https://github.com/cfl4g/attune
