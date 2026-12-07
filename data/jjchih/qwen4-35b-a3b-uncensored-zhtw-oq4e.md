# JJchih/Qwen4-35B-A3B-Uncensored-zhTW-oQ4e

## Resumen

Qwen4-35B-A3B-Uncensored-zhTW-oQ4e es una cuantizacion en formato MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, publicada por el usuario JJchih. El modelo base es una variante abliterada del Qwen4-35B-A3B de Alibaba Qwen, a la que se le han eliminado los mecanismos de rechazo mediante directional ablation sobre las capas 8 a 33. Esta version anade un conjunto de activos de control para chino tradicional de Taiwan (zhTW) que incluye un inventario de tokens, una tabla de mascara Unicode y plantillas de integracion.

La cuantizacion emplea el cuantizador oMLX 0.8.5 con el esquema oQ4e (oq_level=4, enhanced=true, group_size=64), un formato de precision mixta que no aplica 4 bits de forma uniforme a todos los tensores. El resultado son 7 fragmentos safetensors que suman aproximadamente 35,22 GB, con 3.260 tensores indexados, de los cuales 76 son tensores MTP (multi-token prediction) conservados. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

El modelo esta pensado para inferencia local en hardware Apple Silicon mediante la libreria MLX y el servidor Splash, con soporte de entrada image-text-to-text y decodificacion especulativa usando un modelo borrador externo. Su relevancia es limitada y experimental: se trata de una cuantizacion de un modelo derivado no oficial, sin benchmarks publicados y con validacion unicamente mediante pruebas de humo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con tensores MTP |
| Parametros totales | 56.823.261.843 (segun safetensors); el nombre del modelo indica 35B-A3B |
| Parametros activos | no disponible con precision (la nomenclatura A3B sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible en la model card; la validacion se hizo con limite de 8K tokens |
| Tipos de cuantizacion | oQ4e (precision mixta, oq_level=4, enhanced=true, group_size=64), almacenamiento BF16 |
| Idiomas soportados | no disponibles oficialmente; incluye activos para chino tradicional de Taiwan (zhTW) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors MLX (7 fragmentos, ~35,22 GB); no es GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de la familia Qwen4, con 56.823.261.843 parametros totales segun el recuento de safetensors y 31.488 expertos referenciados en el informe de calibracion. Conserva los tensores de multi-token prediction (MTP), lo que permite decodificacion especulativa. La variante Uncensored del upstream aplico directional ablation sobre 78 tensores residual writer en las capas 8 a 33 para eliminar respuestas de rechazo; esta modificacion es responsabilidad del autor upstream y no ha sido reanalizada en este repositorio.

La cuantizacion se realizo con oMLX 0.8.5 mediante quantize_oq_streaming sobre el dataset de calibracion oqe_code_multilingual. El proceso solicito originalmente 128 muestras de 512 tokens, pero se amplio automaticamente a las 1.024 disponibles, generando 785 elementos de calibracion. El cuantizador reporto coverage_sufficient=false: 12 de los 31.488 expertos no fueron activados por las muestras de calibracion, y como imatrix_strict=false, el proceso continuo sin cobertura completa. Se refinaron 722 tensores con oQe, con una reduccion reportada del 8,75% en el error de Hessian (metrica interna del cuantizador, no equivalente a mejora de capacidad). No se dispone de informacion sobre el volumen de tokens de preentrenamiento ni sobre las etapas de RLHF o DPO del modelo original.

## Capacidades

- Generacion de texto y razonamiento en modo thinking activable y desactivable.
- Procesamiento de imagen y texto (pipeline image-text-to-text); validado con una imagen de prueba de 512x256 con dos colores.
- Calculo aritmetico y explicacion de conceptos tecnicos (validado en pruebas de humo: traduccion de frases, configuracion de seguridad Wi-Fi, busqueda binaria, operaciones aritmeticas).
- Redaccion neutral de pros y contras sobre temas sensibles (validado con un ejercicio sobre libertad de expresion y censura).
- Capacidades multilingues heredadas del modelo Qwen4, con activos adicionales para chino tradicional de Taiwan.
- Decodificacion especulativa mediante modelo borrador externo (RadixArk/Qwen4-35B-A3B-Dflash2).
- Comportamiento sin rechazo por diseno (abliterated), segun la declaracion del upstream.
- No se documenta soporte explicito de tool calling, function calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y rechazo: el modelo permite estudiar el efecto de la directional ablation comparando respuestas frente al Qwen4 original, con la advertencia de que la cuantizacion 4-bit puede atenuar el efecto de la ablacion.
- Procesamiento de documentos en chino tradicional: los activos zhTW (inventario de 248.320 tokens y tabla de mascara Unicode) permiten montar un flujo local que fuerce salida en caracteres tradicionales de Taiwan cuando se integra el guardian compatible.
- Prototipado local en Apple Silicon: con MLX y Splash se puede desplegar el modelo en un Mac con memoria unificada suficiente, sin depender de GPUs dedicadas.
- Tareas de vision simples: clasificacion o descripcion de imagenes en pipelines ligeros, dado el soporte image-text-to-text verificado con una prueba basica.
- Generacion de codigo y explicaciones tecnicas: las pruebas de humo confirman respuestas utiles en conceptos de algoritmia, aunque sin benchmarks formales que respalden calidad en produccion.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye el informe oq_imatrix_report.json y el detalle de calibracion, util para investigadores que comparan esquemas de cuantizacion mixta.
- Traduccion y redaccion multilingue con control de variante regional: utilizable cuando se necesita forzar chino tradicional mediante el guardian externo, no solo con el system message.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta pruebas de humo cualitativas (cinco tareas de texto y una de imagen) sin puntuaciones numericas comparables. El upstream declara tasas de rechazo de 2/100 con thinking desactivado y 1/100 con thinking activado sobre 100 prompts daninos reservados, frente a 97/100 y 99/100 del Qwen4 original, pero estos datos son autodeclarados por el autor upstream, no reproducidos por este repositorio y no corresponden a la version oQ4e.

## Requisitos de hardware

- VRAM o memoria unificada estimada: aproximadamente 35,22 GB solo para los pesos; se necesita margen adicional para contexto y cache KV.
- Hardware objetivo: Apple Silicon con memoria unificada igual o superior a 48 GB (orientativo; no confirmado en la model card); el formato MLX no esta pensado para GPUs NVIDIA.
- GPUs dedicadas (A100, H100, RTX 4090): no aplicables de forma nativa, ya que el repositorio es MLX safetensors y no se ha verificado compatibilidad con llama.cpp.
- Despliegue: servidor Splash 1.7.7 con modelo borrador RadixArk/Qwen4-35B-A3B-Dflash2; contexto limitado a 8192 tokens y una peticion concurrente en la validacion.
- vLLM, TGI, Ollama y llama.cpp: no verificados para este repositorio.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-zhTW-oQ4e (este) | 56.823.261.843 (safetensors) | no disponible | oQ4e MLX | Apache-2.0 | safetensors MLX |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | no disponible | BF16 | Apache-2.0 | safetensors |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | BF16 | Apache-2.0 | safetensors |

La comparativa se limita al linaje directo del modelo, ya que no se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 4-bit puede debilitar el efecto de la ablacion de rechazo, segun advierte el propio upstream.
- El cuantizador reporto cobertura insuficiente: 12 de 31.488 expertos no fueron activados por las muestras de calibracion.
- Los activos zhTW no se aplican automaticamente: sin un guardian local compatible, el modelo puede emitir caracteres simplificados; el system message no sustituye a la mascara de tokens.
- No se ha medido la tasa de rechazo de esta version cuantizada ni la diferencia de capacidad frente a BF16.
- No se han probado contextos de un millon de tokens, estabilidad prolongada ni benchmarks formales.
- Riesgo de alucinacion inherente al modelo base, sin evaluacion especifica en esta version.
- Sesgos: no documentados en la informacion disponible; la eliminacion de rechazos puede aumentar la probabilidad de contenido danino o inexacto en temas sensibles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo derivado incorpora modificaciones de terceros (abliteracion) cuya trazabilidad conviene verificar antes de produccion.
- Formato MLX no portable a ecosistemas GGUF ni a GPUs NVIDIA sin conversion no verificada.
- Repositorio sin descargas ni validacion comunitaria; madurez y soporte muy limitados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JJchih/Qwen4-35B-A3B-Uncensored-zhTW-oQ4e
- Modelo base de la cuantizacion: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo borrador para decodificacion especulativa: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Servidor de inferencia Splash: https://github.com/incoai/splash
- Licencia Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
