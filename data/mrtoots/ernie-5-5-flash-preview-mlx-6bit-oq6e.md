# mrtoots/ERNIE-5.5-Flash-Preview-mlx-6Bit-oQ6e

## Resumen

ERNIE 5.5 Flash Preview es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Baidu, con 280.000 millones de parametros totales y 14.000 millones activos por token. Esta ficha describe la conversion comunitaria a formato MLX publicada por el usuario mrtoots, que parte de los pesos oficiales en FP8 de Baidu y aplica una cuantizacion mixta de 6 bits (oQ6e) orientada a ejecucion en hardware Apple Silicon con memoria unificada. La relevancia de esta publicacion es practica: permite ejecutar un MoE de 280B en un Mac Studio de 192 GiB mediante capas cargadas de forma secuencial, algo imposible con los pesos originales en FP8 dentro de esa misma maquina.

La conversion emplea oMLX 0.8.5 para calibrar y refinar los expertos enrutados, exportando 45 shards de safetensors MLX con 2.281 tensores. Se han omitido los pesos opcionales del modelo draft DSpark/MTP para reducir el tamano. El resultado ocupa 231,27 GB (215,39 GiB) en disco. La licencia del modelo base es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Es importante subrayar que esta es una cuantizacion comunitaria no oficial: el autor documenta unicamente una prueba de humo (un calculo aritmetico simple con thinking desactivado) y no ha validado conversaciones completas en memoria, contextos largos ni integracion con LM Studio o Unsloth Studio. La ficha, por tanto, debe leerse como una evaluacion del artefacto de cuantizacion y de las capacidades declaradas del modelo base, no como una validacion exhaustiva de esta build concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (ERNIE 5.5), 42 capas MoE |
| Parametros totales | 280.000 millones |
| Parametros activos | 14.000 millones por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ6e mixta: 6 bits afines en expertos enrutados (group size 64), 471 modulos MXFP8 (group size 32) y tensores en coma flotante |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (45 shards, 2.281 tensores) |
| Tamano del repositorio | 126,4 GB (metadatos HF); descarga completa 231,27 GB / 215,39 GiB segun el autor |
| Modelo base | baidu/ERNIE-5.5-Flash-Preview-FP8 (revision be26a1d08b6153aed72a047e8690e1df2d02843b) |
| Libreria | mlx / omlx |
| Thinking mode | Disponible en el modelo base; el autor lo desactiva en su prueba |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts de 42 capas MoE, 280B de parametros totales y 14B activos por token. Baidu no detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se especifica la longitud de contexto nativa ni innovaciones de atencion (linear attention, decodificacion especulativa, etc.) mas alla de la existencia de un modelo draft opcional denominado DSpark/MTP, que el autor de esta conversion ha omitido deliberadamente.

La innovacion tecnica relevante de esta publicacion es el proceso de cuantizacion. oMLX 0.8.5 realizo la calibracion con muestras multilingues y de codigo propias (128 secuencias de 512 tokens), alcanzando una cobertura del 99,73% de las entradas de proyeccion de expertos (64.338 de 64.512); las 174 restantes recibieron pesos de importancia uniformes. Se refinaron los 126 tensores de proyeccion de expertos enrutados distribuidos en las 42 capas MoE. La configuracion exportada incluye ajustes de cuantizacion por modulo en el archivo config.json. El autor empleo un cargador de capas personalizado para medir sensibilidad y refinar directamente desde FP8 en un M2 Ultra con 192 GiB de memoria unificada.

## Capacidades

- Generacion de texto en ingles y chino, los dos idiomas declarados en la model card.
- Razonamiento y calculo aritmetico basico: el autor verifico una suma simple (17 + 25 = 42) con thinking desactivado.
- Modo thinking disponible en el modelo base, controlable por configuracion; el autor recomienda desactivarlo en esta build para sus pruebas iniciales.
- Capacidades de codigo y matematicas propias del modelo base, aunque no se documentan resultados especificos en la informacion disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible en la informacion proporcionada.
- Tokenizer con codigo Python personalizado, lo que exige revisar los archivos incluidos antes de habilitar Trust Remote Code.

## Casos de uso

- Evaluacion de modelos MoE de gran escala en hardware Apple Silicon: la cuantizacion permite cargar un modelo de 280B por capas en un Mac Studio de 192 GiB, algo inviable con los pesos FP8 originales. Adecuado para laboratorios de investigacion que quieran estudiar el comportamiento de un MoE grande sin acceso a clusters de GPU.
- Prototipado local de asistentes bilingues ingles-chino: el modelo cubre ambos idiomas de forma nativa, lo que sirve para validar flujos de traduccion o atencion al cliente en esos mercados antes de desplegar en infraestructura de produccion.
- Pruebas de integracion con oMLX: dado que el autor recomienda empezar con contexto corto y una sola conversacion simultanea, el artefacto es util para validar la implementacion de ERNIE en oMLX y detectar problemas de carga o de tokenizer.
- Investigacion sobre cuantizacion mixta: el repositorio incluye el informe de calibracion (oq_imatrix_report.json) y la configuracion por modulo, lo que permite estudiar el impacto de oQ6e frente a FP8 en un MoE con expertos enrutados.
- Generacion de codigo en entornos con requisitos de privacidad: al ejecutarse localmente, el modelo evita enviar codigo a APIs externas, siempre que se validen previamente sus capacidades reales con pruebas propias.
- Experimentacion academica con modelos de Baidu: la licencia Apache 2.0 facilita su uso en proyectos de investigacion y publicaciones sin restricciones de redistribucion.
- Base para futuras conversiones (GGUF, otras precisiones): la documentacion del proceso de calibracion y refinamiento sirve de referencia a otros autores que quieran producir variantes del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor remite a la model card oficial de Baidu para los datos de rendimiento del modelo base y unicamente documenta una prueba de humo cualitativa (respuesta correcta a una suma simple con thinking desactivado). No se dispone de cifras de MMLU, HumanEval, GSM8K ni de latencia o throughput medidos para esta cuantizacion.

## Requisitos de hardware

- VRAM/memoria unificada: el autor indica que el modelo esta pensado para un Mac Studio de 256 GB; el suyo, con 192 GiB, funciona mediante un cargador personalizado que procesa una capa a la vez. Hay que reservar espacio para macOS, el runtime y la cache KV.
- GPU recomendadas: no disponibles para esta build MLX. El modelo base en FP8 requiere infraestructura de GPU de datacenter (A100/H100) no especificada en la informacion.
- Compatibilidad con GPU de consumo: no confirmada. El formato MLX esta orientado a Apple Silicon; no se documenta soporte para RTX 4090 ni otras GPU consumer.
- Opciones de despliegue: oMLX (recomendado por el autor, version con soporte para ERNIE 5.5), con MTP desactivado y contexto corto inicial. LM Studio y Unsloth Studio no han sido probados por el autor.
- Latencia y throughput: no disponibles. El autor no ha realizado pruebas de conversacion completa en memoria ni de contextos largos.
- Almacenamiento: 231,27 GB (215,39 GiB) para la descarga completa de los 45 shards.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ERNIE 5.5 Flash Preview (esta conversion MLX oQ6e) | 280B | 14B | no disponible | Apache 2.0 | Hugging Face, formato MLX |
| ERNIE 5.5 Flash Preview FP8 (original de Baidu) | 280B | 14B | no disponible | Apache 2.0 | Hugging Face, formato FP8 |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento ni de especificaciones de modelos comparables de la misma categoria, por lo que la comparativa cuantitativa queda pendiente.

## Limitaciones y advertencias

- Cuantizacion no oficial: se trata de una conversion comunitaria; Baidu no la ha validado. Los resultados pueden diferir de los del modelo base en FP8.
- Validacion minima: el autor solo ha comprobado la carga de pesos y la generacion de una respuesta aritmetica simple. No hay pruebas de conversaciones multi-turno, contextos largos ni tareas complejas.
- Contexto no documentado: se desconoce la longitud de contexto nativa y el impacto de la cuantizacion en contextos largos; el autor recomienda empezar con contexto corto.
- Idiomas limitados: solo ingles y chino estan declarados; el rendimiento en castellano no esta evaluado.
- Trust Remote Code: el tokenizer incluye codigo Python personalizado; es imprescindible revisarlo antes de habilitar la ejecucion remota.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; deben asumirse los riesgos habituales de los modelos de lenguaje de gran escala.
- Requisitos de memoria elevados: 215,39 GiB de pesos en disco y una memoria unificada muy alta para inferencia; no cabe en configuraciones consumer convencionales.
- Pesos omitidos: la build excluye DSpark/MTP, por lo que no se puede usar decodificacion especulativa con este artefacto.
- Fecha de publicacion: los metadatos indican creacion en diciembre de 2026, lo que conviene verificar antes de citar el modelo en produccion.

## Enlaces

- Repositorio de esta conversion: https://huggingface.co/mrtoots/ERNIE-5.5-Flash-Preview-mlx-6Bit-oQ6e
- Modelo base (Baidu): https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Pesos FP8 oficiales: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview-FP8
- Revision FP8 utilizada: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview-FP8/tree/be26a1d08b6153aed72a047e8690e1df2d02843b
- Proyecto oMLX: https://github.com/jundot/omlx
- Organizacion de Baidu en Hugging Face: https://huggingface.co/baidu
