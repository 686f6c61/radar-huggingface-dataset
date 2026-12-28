# FarabiLabs/Swift-Qwen4-35B-A3B-NVFP4

## Resumen

Swift-Qwen4-35B-A3B-NVFP4 es una cuantizacion a 4 bits en formato NVFP4 del modelo Swift-Qwen4-35B-A3B, un fine-tune de Qwen4-35B-A3B realizado por UkisAI y publicado en cuantizacion por FarabiLabs de forma independiente. El modelo es multimodal (texto e imagen) y esta disenado para ejecutarse en GPU NVIDIA Blackwell, en particular en equipos DGX Spark con GB10, mediante vLLM.

Su propuesta principal es reducir el tiempo de espera del usuario: segun las mediciones del autor en una GB10, una respuesta tipica tarda 5,6 s frente a 6,7 s de la variante NVFP4 del Qwen4 original, manteniendo una velocidad de escritura practicamente identica (46 frente a 47 tokens/s con un usuario) y una precision estadisticamente equivalente en matematicas, conocimiento general, arabe y decisiones de back-office. El repositorio ocupa 46,9 GB, frente a 60,2 GB de la version oficial en FP8.

Es relevante porque muestra un empaquetado NVFP4 + ModelOpt listo para vLLM con decodificacion especulativa (MTP) y parser de razonamiento de Qwen4, lo que permite desplegar un MoE de ~35B parametros totales en una maquina de 128 GB de memoria unificada con un consumo de VRAM de pesos de 24,8 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (familia Qwen4, tag `qwen4_moe`) con soporte multimodal image-text-to-text |
| Parametros totales | 35B segun denominacion del modelo (recuento sin verificar) |
| Parametros activos | 3B (A3B, segun denominacion del modelo) |
| Longitud de contexto | 40.960 tokens en la configuracion recomendada de vLLM (`--max-model-len 40960`) |
| Tipos de cuantizacion | NVFP4 (4 bits) generado con ModelOpt; KV cache en FP8 |
| Idiomas soportados | Multilingue (el autor reporta pruebas especificas en arabe y en ingles); lista completa de idiomas no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, cuantizados en NVFP4 para vLLM |
| Modelo base | ukisai/Swift-Qwen4-35B-A3B (relacion: quantized) |
| Dataset citado | nvidia/Nemotron-Post-Training-Dataset-v1 |
| Tamano del repositorio | 46,9 GB |
| Ecosistema de inferencia | vLLM (imagen `vllm/vllm-openai:qwen4` o superior) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de un fine-tune sobre Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos por token. La cuantizacion la realizo FarabiLabs de forma independiente usando ModelOpt de NVIDIA, con el formato NVFP4 (bloques de 4 bits) y una cache KV en FP8. El pipeline declarado es `image-text-to-text`, por lo que el modelo procesa texto e imagenes dentro de la misma interfaz de chat.

La innovacion de la familia Swift, heredada del modelo base, es un ajuste que reduce el esfuerzo de razonamiento antes de responder: las respuestas son mas cortas (mediana de 337 tokens frente a 382 del Qwen4 FP8 oficial) sin perdida significativa de precision en las pruebas del autor. La configuracion de inferencia recomendada activa decodificacion especulativa basada en MTP (`method: mtp`, 3 tokens especulativos, `index_share_for_mtp_iteration: true`), un parser de razonamiento especifico de Qwen4 y un nivel de esfuerzo de razonamiento configurable (`off`, `low`, `high`, `xhigh`).

Los datos de entrenamiento del fine-tune original (composicion del dataset, numero de tokens, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. El unico conjunto de datos citado en la metadatos es `nvidia/Nemotron-Post-Training-Dataset-v1`, sin detalle de como se utilizo.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable mediante `reasoning_effort` (`off`, `low`, `high`, `xhigh`).
- Comprension de imagenes y texto (pipeline image-text-to-text), es decir, entrada multimodal.
- Razonamiento matematico: 96,0% en GSM8K (subconjunto de 200 preguntas) segun el autor.
- Conocimiento general: 81,1% en MMLU-Pro (subconjunto de 280 preguntas).
- Conocimiento en arabe: 80,5% en ArabicMMLU (subconjunto de 200 preguntas).
- Soporte de tool calling / function calling mediante `--tool-call-parser qwen4 --enable-auto-tool-choice` (flags de la receta de vLLM; el autor indica que no lo ha probado).
- Toma de decisiones sobre documentos de politica: clasificacion de casos claros y derivacion de casos ambiguos a un responsable.
- Capacidades multilingues: el autor menciona ingles y arabe en las pruebas; la lista completa de idiomas no esta disponible.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con hasta 40.960 tokens de contexto, lo que permite mantener el historial completo de una incidencia y las politicas relevantes en la misma ventana. El autor muestra un ejemplo de aplicacion de politica de devoluciones.
- Tramitacion de back-office: lectura de politicas escritas y resolucion de reembolsos, disputas de tarjeta, deducciones y facturas de proveedor, derivando los casos ambiguos a un responsable. En las pruebas del autor obtuvo 98,2% de acierto conjunto en 386 casos.
- Primer filtro en revision documental con imagen: al aceptar imagen y texto, puede extraer datos de documentos escaneados o fotografias antes de pasar el caso por reglas de negocio.
- Generacion de codigo asistida en entornos con GPU Blackwell: con tool calling habilitado en vLLM puede integrarse en flujos de agente que invocan funciones externas, aunque el autor no ha validado esta ruta.
- Servicio de inferencia multiusuario en una DGX Spark: con la configuracion recomendada, vLLM reservo entre 0,95 y 1,16 millones de tokens de cache KV, suficiente para atender cargas concurrentes en un equipo con 128 GB de memoria unificada.
- Analisis de conocimiento en arabe: 80,5% en ArabicMMLU lo hace util para tareas de clasificacion y respuesta en ese idioma, superior en las pruebas del autor al resto de variantes comparadas.
- Copiloto local con baja latencia: para un usuario unico en GB10, el tiempo mediano de respuesta es de 5,6 s frente a 6,7 s de la variante NVFP4 del Qwen4 original, con 46 tokens/s de escritura.

## Benchmarks y rendimiento

Los resultados proceden de las mediciones publicadas por FarabiLabs. La precision se evalua sobre 680 preguntas con pensamiento en nivel `high`; la velocidad se mide en una sola GB10.

| Metrica | Qwen4 FP8 (oficial) | Qwen4-35B-A3B-NVFP4 | Swift-Qwen4-35B-A3B-NVFP4 |
|---|---|---|---|
| Matematicas: GSM8K (200) | 96,5% | 97,0% | 96,0% |
| Conocimiento: MMLU-Pro (280) | 85,0% | 82,5% | 81,1% |
| Conocimiento en arabe: ArabicMMLU (200) | 83,5% | 77,5% | 80,5% |
| Longitud mediana de respuesta (tokens) | 382 | 393 | 337 |
| Espera mediana con 1 usuario | no medido | 6,7 s | 5,6 s |
| Velocidad de escritura con 1 usuario | no medido | 47 tok/s | 46 tok/s |
| Velocidad de escritura con 16 usuarios | no medido | 285 tok/s | 288 tok/s |

Prueba propia de back-office (casos inventados de una empresa ficticia, pensamiento en `high`):

| Metrica | Qwen4 FP8 (oficial) | Qwen4-35B-A3B-NVFP4 | Swift-Qwen4-35B-A3B-NVFP4 |
|---|---|---|---|
| Casos claros resueltos correctamente (312) | 310 | 312 | 308 |
| Casos de responsable derivados (74) | 71 | 69 | 71 |
| Total conjunto (386) | 98,7% | 98,7% | 98,2% |
| Tokens medianos por caso | 590 | 561 | 446 |
| Tiempo por caso, 16 en paralelo | no comparable | 4,6 s | 3,8 s |

El autor indica que ninguna de las diferencias de precision frente a las otras dos variantes es estadisticamente significativa al tamano de muestra usado; la mayor diferencia (89,8% frente a 87,3% agrupando matematicas y conocimiento, p = 0,058) es la del Qwen4 FP8. No se han publicado resultados de benchmarks completos (MMLU completo, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM para pesos: 24,8 GiB segun el autor; una tarjeta de 24 GB no es suficiente porque falta espacio para el contexto.
- Memoria de sistema: vLLM mantiene una tabla de busqueda de 20,5 GB en memoria de sistema en lugar de en la GPU. En una GB10 ambos consumos salen de los 128 GB unificados.
- Disco: 47 GB.
- Hardware validado: exclusivamente NVIDIA GB10 (DGX Spark). El autor no ha probado una tarjeta grafica discreta separada ni otros modelos de GPU Blackwell.
- GPU recomendadas: GB10 (unico entorno probado). Al estar en formato NVFP4, requiere GPU con soporte de FP4 en Blackwell; no hay datos de compatibilidad con H100, A100 ni RTX 4090 en la informacion disponible. Cabe en consumer GPU: no disponible como dato verificado; la propia model card advierte que una tarjeta de 24 GB no basta.
- Opciones de despliegue: vLLM con la imagen `vllm/vllm-openai:qwen4` o un build posterior que soporte Qwen4. La model card no menciona llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: tiempo mediano de 5,6 s por respuesta con 1 usuario; 46 tokens/s con 1 usuario y 288 tokens/s con 16 usuarios en GB10. Tiempo de arranque del servidor inferior a 4 minutos sin contar la descarga.
- Cache KV concurrente: con la configuracion recomendada (`--gpu-memory-utilization 0.75`, `--kv-cache-dtype fp8`, `--max-model-len 40960`) cabe entre 0,95 y 1,16 millones de tokens de conversacion, con variacion entre arranques.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (GSM8K / MMLU-Pro) | Licencia | Formato y acceso |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-NVFP4 (este) | 35B totales / 3B activos (denominacion) | 40.960 tokens en la config recomendada | 96,0% / 81,1% | Apache 2.0 | NVFP4, safetensors; 46,9 GB |
| Qwen4-35B-A3B-NVFP4 | 35B / 3B (denominacion) | no disponible | 97,0% / 82,5% | Apache 2.0 (familia Qwen4) | NVFP4; autor FarabiLabs |
| Qwen4 FP8 (oficial) | 35B / 3B (denominacion) | no disponible | 96,5% / 85,0% | Apache 2.0 (familia Qwen4) | FP8; 60,2 GB segun el autor |
| Swift-Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | Modelo base sin cuantizar |

La ventaja de esta variante frente a la NVFP4 del Qwen4 original es la reduccion de latencia y de tokens generados (5,6 s frente a 6,7 s; 337 frente a 393 tokens medianos), con un rendimiento en MMLU-Pro ligeramente inferior (81,1% frente a 82,5%). Frente a la version oficial en FP8 la penalizacion en conocimiento general es mayor (81,1% frente a 85,0%) y la ventaja esta en el tamano del despliegue (46,9 GB frente a 60,2 GB). No se dispone de datos de otros modelos de la misma categoria para comparar en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no hay informacion sobre evaluaciones de sesgo en la documentacion disponible.
- Riesgo de alucinacion: en la prueba de back-office el modelo cometio 7 errores sobre 386 casos; tres consistieron en aprobar creditos de entre 390 y 1240 dolares que debian llegar a un responsable, y uno en pagar una reclamacion fuera de plazo. No es apropiado para decisiones economicas sin revision humana.
- Deriva de cuantizacion: la precision en MMLU-Pro baja de 85,0% (FP8 oficial) a 81,1%, y en GSM8K de 96,5% a 96,0%. El autor senala que la brecha conjunta frente al FP8 (89,8% frente a 87,3%, p = 0,058) esta cerca de la significacion estadistica, por lo que conviene validar en el dominio propio antes de sustituir un FP8.
- Idiomas: la lista de idiomas soportados no esta disponible; las unicas evidencias de evaluacion son en ingles y arabe. El conocimiento en arabe cae respecto al FP8 oficial (80,5% frente a 83,5%).
- Hardware: solo esta verificado en GB10 con vLLM. No hay garantia de funcionamiento en otras GPU ni en stacks distintos de vLLM. El formato NVFP4 limita las plataformas compatibles.
- Funcionalidades no verificadas: el soporte de tool calling se documenta con flags de la receta de vLLM pero el autor indica explicitamente que no lo ha probado.
- Configuracion de razonamiento: UkisAI recomienda `xhigh`, pero FarabiLabs observo que en sus casos de back-office generaba casi el doble de tokens sin mejorar el resultado. El valor recomendado por el publicador es `high`.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de la licencia y de los terminos de Qwen4 y del modelo base `ukisai/Swift-Qwen4-35B-A3B`, cuya licencia no se detalla.
- Recuento de parametros sin verificar: la model card y los metadatos no verifican el numero real de parametros; las cifras 35B y 3B proceden de la denominacion del modelo.
- Despliegue: la configuracion recomendada consume el 75% de la memoria de GPU y necesita una tabla de 20,5 GB en memoria de sistema, lo que reduce el margen disponible para otras cargas en la misma maquina.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FarabiLabs/Swift-Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Variante NVFP4 del Qwen4 original: https://huggingface.co/FarabiLabs/Qwen4-35B-A3B-NVFP4
- Receta de vLLM para Qwen4-35B-A3B: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B
- Dataset citado: `nvidia/Nemotron-Post-Training-Dataset-v1`
- Autor: FarabiLabs (organizacion en Hugging Face; repositorio del perfil no disponible en la informacion proporcionada)
