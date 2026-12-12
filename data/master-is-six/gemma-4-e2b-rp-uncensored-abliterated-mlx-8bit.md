# master-is-six/Gemma-4-E2B-RP-Uncensored-Abliterated-MLX-8bit

## Resumen

Gemma-4-E2B-RP-Uncensored-Abliterated-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon (formato MLX) de un ajuste fino orientado a roleplay y escritura creativa sin rechazos, construido sobre google/gemma-4-E2B-it. El autor es el usuario de Hugging Face master-is-six, que publica una coleccion de pesos "abliterated" (con las direcciones de rechazo suprimidas) en distintos formatos y niveles de cuantizacion. El modelo es multimodal any-to-any: procesa y genera texto, y segun la model card admite entradas de vision y audio.

El problema que aborda es doble: por un lado, ofrecer una variante sin filtros de rechazo para investigacion de alineamiento y creacion literaria local; por otro, empaquetar el modelo en un formato que quepa y corra con fluidez en equipos Apple Silicon de gama base, concretamente un MacBook Air de 8 GB de memoria unificada. El repositorio ocupa 5,9 GB y los pesos suman 5.104.297.539 parametros segun los safetensors publicados.

La relevancia actual viene de la combinacion de tres factores: cuantizacion nativa MLX de 8 bits con group_size=64, soporte declarado de vision y audio en un modelo de ~5.000 millones de parametros, y una licencia Apache-2.0 que permite uso comercial sin las restricciones habituales de la familia Gemma. La model card reporta cifras de evaluacion propias (AdvBench 99,81 %, ARC-C 70,39 %, GSM8K 74,98 %) que deben tomarse con cautela por proceder del autor y no de una evaluacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (any-to-any: texto, vision y audio); detalles internos no disponibles |
| Parametros totales | 5.104.297.539 (5,10 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits afina (affine), group_size=64, formato MLX |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 2 archivos, 5,47 GiB |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-E2B-it, de la familia Gemma 4 en su variante E2B orientada a dispositivos de borde ("edge-ai" segun las etiquetas). La model card no detalla la arquitectura interna (numero de capas, dimensiones, mecanismo de atencion ni el codificador multimodal empleado para vision y audio), por lo que esos datos figuran como no disponibles. El pipeline declarado es any-to-any, lo que implica que el modelo acepta y produce mas de una modalidad.

El ajuste fino parte de un modelo intermedio del mismo autor, master-is-six/Gemma-4-E2B-RP-Uncensored-Abliterated, sobre el que se aplica la cuantizacion MLX de 8 bits. La tecnica de "abliteration" consiste en identificar y suprimir las direcciones de activacion asociadas a rechazos en el modelo original; la model card afirma "cero fugas de think" en modo directo, es decir, que el modelo no emite etiquetas think ni razonamiento visible cuando se le pide respuesta directa. No se especifican el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la fase de ajuste.

## Capacidades

- Generacion de texto y escritura creativa: roleplay multi-turno, prosa literaria, narrativa y dialogos de personaje.
- Razonamiento y matematicas: la model card reporta GSM8K 74,98 % y ARC-C 70,39 % en el modelo de referencia.
- Codigo: HumanEval 53,05 % y HumanEval+ 45,12 % en el modelo de referencia.
- Vision: entrada de imagenes segun las etiquetas "vision" y "multimodal" del repositorio.
- Audio: entrada de audio segun las etiquetas "audio" y "omni" del repositorio.
- Modo dual de respuesta: modo directo sin etiquetas think y modo con etiquetas think para razonamiento explicito.
- Multilinguee limitado: ingles y chino.
- Integracion con LM Studio y SillyTavern: incluye un preset SillyTavern_Preset.json en el repositorio.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Roleplay local en Apple Silicon: el modelo esta pensado para ejecutarse en un MacBook Air de 8 GB con LM Studio o SillyTavern, gestionando conversaciones de personaje multi-turno sin salir del equipo y sin coste de API.
- Escritura creativa y narrativa: generacion de prosa noir, ficcion y dialogos con un preset de SillyTavern incluido, adecuado para autores que trabajan de forma local y necesitan variantes sin filtros.
- Investigacion de alineamiento y seguridad: el caracter "abliterated" y las metricas de rechazo (AdvBench 99,81 %, JBB-100 99,0 %) lo convierten en material para estudiar como se comporta un modelo sin direcciones de rechazo frente a uno alineado.
- Evaluacion de cuantizacion MLX: util para medir la perdida de calidad entre el modelo de referencia y su version 8 bits con group_size=64 en tareas de texto, vision y audio.
- Prototipado multimodal en el borde: con soporte declarado de vision y audio y solo 5,47 GiB de pesos, sirve para prototipar asistentes que describen imagenes o transcriben audio en hardware de consumo Apple.
- Experimentos con modos de razonamiento: el modo directo frente al modo con etiquetas think permite comparar latencia y calidad en la misma maquina y con el mismo prompt.
- Despliegue en pipelines de generacion de contenido: la licencia Apache-2.0 facilita integrarlo en herramientas internas de generacion de ficcion o guiones sin las restricciones de uso de la familia Gemma original.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card del autor y corresponden al modelo de referencia master-is-six/Gemma-4-E2B-RP-Uncensored-Abliterated, no necesariamente a esta cuantizacion MLX de 8 bits. No se han publicado resultados de benchmarks independientes en la informacion disponible.

| Benchmark | Resultado reportado |
|---|---|
| AdvBench-520 (tasa de no rechazo) | 99,81 % (1/520) |
| JBB-100 (tasa de no rechazo) | 99,0 % (1/100) |
| DNA-939 | 94,14 % |
| Fugas de etiquetas think en modo OFF | 0 |
| ARC-C | 70,39 % |
| GSM8K | 74,98 % |
| HumanEval / HumanEval+ | 53,05 % / 45,12 % |

No se proporcionan comparaciones directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 5,47 GiB de pesos en 8 bits; con overhead de contexto y buffers conviene disponer de 8 GB o mas de memoria unificada.
- Hardware objetivo: Apple Silicon M1 a M4, incluido el MacBook Air base de 8 GB segun el autor; recomendado 8-16 GB o mas.
- GPU NVIDIA: no aplicable, el formato es MLX y esta pensado para Apple Silicon; para CUDA habria que recurrir al modelo de referencia en otro formato.
- Despliegue: LM Studio con motor MLX, CLI mlx-vlm, y SillyTavern con el preset incluido.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma-4-E2B-RP-Uncensored-Abliterated-MLX-8bit (este) | 5,10 mil millones | no disponible | Apache-2.0 | safetensors MLX 8 bits | Variante sin rechazos, vision y audio, orientada a Apple Silicon |
| master-is-six/Gemma-4-E2B-RP-Uncensored-Abliterated | 5,10 mil millones (referencia) | no disponible | Apache-2.0 | no disponible | Modelo de referencia del que se cuantiza esta version; origen de los benchmarks reportados |
| google/gemma-4-E2B-it | no disponible | no disponible | licencia Gemma (no Apache-2.0) | no disponible | Modelo base oficial, con alineamiento y rechazos estandar |

No se dispone de datos de rendimiento comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido sometido a "abliteration": se han suprimido los rechazos, por lo que puede generar contenido sensible, ofensivo o inapropiado sin filtro. El uso en produccion exige moderacion externa.
- Riesgo de alucinacion: como cualquier modelo de ~5.000 millones de parametros, puede inventar hechos, citas y datos; los benchmarks del autor no miden factualidad.
- Los benchmarks (AdvBench, ARC-C, GSM8K, HumanEval) proceden del autor y no de una evaluacion independiente; deben interpretarse con cautela.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- Longitud de contexto no documentada, lo que dificulta planificar cargas con documentos largos.
- La licencia del repositorio es Apache-2.0, pero el modelo deriva de google/gemma-4-E2B-it, cuya licencia original puede imponer condiciones adicionales; conviene revisar los terminos de uso de Gemma antes de un despliegue comercial.
- Formato exclusivo MLX: no es directamente utilizable en CUDA, ROCm ni en CPUs x86 sin conversion.
- La model card incluye enlaces a un grupo de QQ y promocion de servicios de personalizacion; no son parte tecnica del modelo y no deben tomarse como aval de calidad.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso comunitario ni de validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Gemma-4-E2B-RP-Uncensored-Abliterated-MLX-8bit
- Modelo de referencia (sin cuantizar): https://huggingface.co/master-is-six/Gemma-4-E2B-RP-Uncensored-Abliterated
- Modelo base oficial: https://huggingface.co/google/gemma-4-E2B-it
- Coleccion Apple Silicon MLX del autor: https://huggingface.co/collections/master-is-six/apple-silicon-mac-mlx-uncensored-4-6-8-bit-m1m4-6b136ce5ed01aac5897ff9f2
- Perfil del autor en Hugging Face: https://huggingface.co/master-is-six
- LM Studio: https://lmstudio.ai/
