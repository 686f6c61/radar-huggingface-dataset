# han669/Tweet-Writer-LFM3-1.7B-GGUF

## Resumen

Tweet Writer LFM3 1.7B es un modelo de generacion de texto en ingles especializado en redactar publicaciones para X/Twitter a partir de notas en bruto, desarrollado por el usuario han669 como fine-tuning de LiquidAI/LFM3-1.7B. Resuelve un problema acotado: convertir apuntes desordenados en un unico post conciso o en una reaccion de cita (quote tweet), con enfasis en observaciones personales, contratiempos y opiniones.

El modelo tiene 1,73 mil millones de parametros y se distribuye principalmente como GGUF Q4_K_M de 1,10 GB para llama.cpp, con soporte tambien de safetensors y transformers. Su relevancia radica en el perfil de recursos: en la prueba de CPU del autor consume 1,81 GiB de pico de memoria y genera un post en 0,64 segundos, lo que lo situa como opcion de escritura local y privada en maquinas de baja memoria.

Existe una revision v1.1 (diciembre de 2026) con prompts y ajustes propios, que segun el autor mejora la fidelidad factual frente a v1.0 y reduce el numero de errores marcados por el juez factual en reacciones de cita. Para maxima calidad de escritura el propio autor remite a Tweet Writer v2.1 Nanbeige 4.3 3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM3-1.7B; etiquetas del repo indican "liquid") |
| Parametros totales | 1,73 mil millones |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (1,10 GB); pesos safetensors en el repo base/fine-tune |
| Idiomas soportados | ingles (en) |
| Licencia | LFM Open License v1.0 (license: other); ver umbral de uso comercial |
| Formato de pesos | safetensors, GGUF (llama.cpp) |

Datos adicionales del repositorio: tamano del repo 2,3 GB, 175 descargas, 1 like, creado el 2026-12-21 y actualizado el 2026-12-26. El recuento de parametros aparece como no verificado en la informacion de Hugging Face.

## Arquitectura y entrenamiento

No se dispone de detalles tecnicos de la arquitectura interna del modelo base en la informacion proporcionada: la model card no describe el tipo de transformer, atencion lineal, SSM ni esquema hibrido, aunque las etiquetas del repositorio mencionan "liquid" y "lfm3". Tampoco se detalla la longitud de contexto ni la composicion del dataset de preentrenamiento de LiquidAI/LFM3-1.7B.

El fine-tuning de han669 es un LoRA (etiqueta "lora" en el repo) sobre LiquidAI/LFM3-1.7B, orientado a la tarea concreta de escribir un post de X o una reaccion de cita. El dataset declarado es poseljacob/tweet-human-vs-ai-v5. No se documenta el numero de tokens de entrenamiento, la mezcla de datos ni si se emplearon tecnicas de RLHF o DPO. La model card adjunta dos referencias de arXiv (2308.08998 y 2308.06259) asociadas al repositorio, sin explicitar su papel en el entrenamiento.

La revision v1.1 introduce prompts y ajustes propios distintos de los de v1.0, documentados en integration.json, y su propia evaluacion en study/december-2026.md.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a un unico post conciso de X/Twitter.
- Redaccion de quote tweets (reacciones de cita) a partir de un formato de prompt especifico descrito en la model card.
- Reescritura de notas en bruto: convierte apuntes informales en texto publicable manteniendo la intencion.
- Buen comportamiento declarado en observaciones personales, contratiempos y opiniones.
- Ejecucion local y offline tras la descarga, con licencia y pesos publicos.
- Compatible con endpoints y con la libreria transformers; soporte de llama.cpp para GGUF.
- No se documentan capacidades de tool calling, function calling, uso de agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento extendido. No se menciona etiquetas think en la informacion disponible.
- Capacidad multilingue limitada al ingles; no hay soporte declarado de otros idiomas.

## Casos de uso

- Publicacion personal en X: el modelo recibe notas breves y devuelve un post listo para publicar en menos de un segundo en CPU, adecuado para usuarios que escriben borradores desde el movil o el portatil.
- Sistemas de gestion de contenido para pequenos equipos: integrado en un script o CLI con llama.cpp, permite convertir un fichero de notas en una cola de borradores revisables antes de publicar.
- Generacion de quote tweets: con el formato de prompt documentado, produce una reaccion al contenido citado; util para cuentas que comentan noticias o publicaciones de terceros.
- Maquinas con recursos muy limitados: con 1,10 GB de descarga y 1,81 GiB de pico en CPU, funciona en portatiles sin GPU y en contenedores de memoria reducida donde un modelo de 3B o 4B no cabe con holgura.
- Automatizacion de borradores en lote: la latencia baja (0,64 s por post en la prueba de CPU) permite procesar cientos de notas en minutos para generar variantes y elegir la mejor.
- Prototipos de asistentes de escritura local y privado: al ejecutarse offline, sirve en escenarios donde los borradores no deben salir de la maquina del usuario.
- Filtro o preprocesado de contenido: uso como primera pasada para normalizar notas internas en frases publicables antes de pasarlas a un modelo mayor para edicion fina.

## Benchmarks y rendimiento

El autor publica comparativas propias basadas en jueces y puntuacion relativa, no en benchmarks estandar como MMLU, HumanEval o GSM8K. Los datos disponibles se refieren a v1.0 y v1.1:

| Prueba | Resultado publicado |
|---|---|
| v1.1 vs v1.0 en 90 notas nuevas | 65,6% de los puntos a favor de v1.1 |
| v1.1 vs Qwen 3.5 4B Tweet Writer en 90 notas nuevas | 65,8% de los puntos |
| v1.1 vs v1.0 en 30 reacciones de cita | juez factual marca 1 error en v1.1 frente a 8 en v1.0 |
| v1.1 vs v1.0 en 71 ejemplos publicos | 55,3% de los puntos (compatible con empate); errores marcados bajan de 34 a 6 |
| v1.1 vs Nanbeige v2.1 en 71 ejemplos publicos | 39,1% |
| v1.1 vs Inkling en 71 ejemplos publicos | 39,4% |
| v1.0 vs Qwen 3.5 4B Tweet Writer en 200 prompts ficticios nuevos | 69,0% (intervalo 63,0%–74,8%); 22 errores de sentido frente a 55, 1 post roto frente a 9 |
| v1.0 vs Qwen 3.5 4B Tweet Writer en 71 prompts publicos v5 | 28,2% |
| v1.0 vs Inkling-2-Mini-tweet-v5 en 71 prompts compartidos | 26,1% |
| Prueba CPU (v1.0) | 1,10 GB de descarga, 1,81 GiB de pico, 0,64 s por post |
| Prueba CPU Nanbeige v2.1 | 2,57 GB de descarga, 4,11 GiB de pico, 3,48 s por post |

El propio autor advierte que la ventaja frente a Qwen sobre prompts ficticios es real pero estrecha, y que en los prompts publicos v5 el modelo pierde claramente frente a Qwen e Inkling.

## Requisitos de hardware

- Inferencia en CPU: viable; la prueba del autor registra 1,81 GiB de pico de memoria y 0,64 s por post con el GGUF Q4_K_M de 1,10 GB.
- VRAM estimada: no disponible en la informacion proporcionada; con una cuantizacion Q4_K_M de 1,10 GB el modelo puedes cargarse completo en GPUs consumer de gama baja (4 GB o 6 GB) siempre que el runtime lo permita, aunque no hay mediciones publicadas.
- GPUs recomendadas: no disponibles; el autor no publica pruebas en GPU.
- Despliegue: llama.cpp (formato principal), transformers con safetensors, endpoints compatibles; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 0,64 s por post en la prueba CPU de referencia; no hay datos de tokens por segundo ni de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relativo publicado | Licencia | Formato |
|---|---|---|---|---|---|
| Tweet Writer LFM3 1.7B (este) | 1,73B | no disponible | 69,0% vs Qwen en 200 prompts ficticios; 28,2% en 71 publicos | LFM Open License v1.0 | GGUF, safetensors |
| Tweet Writer v2.1 Nanbeige 4.3 3B | 3B (aprox., segun nombre) | no disponible | 39,1% para LFM3 v1.1 frente a Nanbeige en 71 ejemplos publicos; 2,57 GB y 3,48 s en CPU | no disponible | GGUF |
| distil-qwen3.5-4b-tweet-writer | 4B (aprox., segun nombre) | no disponible | 69,0% a favor de LFM3 en 200 ficticios; 28,2% en 71 publicos | no disponible | GGUF |
| Inkling-2-Mini-tweet-v5 | no disponible | no disponible | 26,1% para LFM3 en 71 prompts compartidos | no disponible | no disponible |

Las cifras comparativas provienen de las evaluaciones del propio autor de este repositorio, con jueces automaticos y conjuntos de prompts parcialmente usados durante el desarrollo; deben interpretarse con cautela.

## Limitaciones y advertencias

- Solo escribe en ingles; no hay soporte multilingue declarado.
- Riesgo de alucinacion factual: el juez factual del autor detecto errores en reacciones de cita (8 en v1.0 y 1 en v1.1 sobre 30 casos), lo que exige revision humana antes de publicar.
- Tendencia a permanecer cerca del texto de entrada: en 90 notas nuevas, 67 borradores de v1.1 quedaron proximos a la redaccion original, lo que limita la reescritura creativa.
- Rendimiento inferior a Qwen e Inkling en los 71 prompts publicos v5, con solo 28,2% y 26,1% de los puntos respectivamente.
- El conjunto publico de ejemplos informo del desarrollo, por lo que las puntuaciones sobre esos datos estan sesgadas al alza.
- Licencia LFM Open License v1.0 con umbral de uso comercial: hay que verificar las condiciones antes de desplegarlo en producto.
- Contexto maximo no documentado: no se recomienda para entradas largas ni conversaciones multi-turno extendidas.
- No hay soporte documentado de tool calling ni de agentes, por lo que no es adecuado como capa de orquestacion.
- El fine-tune se apoya en un dataset especifico de tweets; los sesgos de ese dataset se trasladan al modelo.
- El recuento de parametros aparece sin verificar en la informacion de Hugging Face.
- Existen dos versiones (v1.0 y v1.1) con prompts y ajustes distintos; mezclarlos puede degradar los resultados.
- No se publican pruebas en GPU ni benchmarks estandar, lo que dificulta la comparacion objetiva con otros modelos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/han669/Tweet-Writer-LFM3-1.7B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/f72dfe953f534820b0cbbbff63b003fd2d43ced5/LICENSE
- Repositorio de la revision v1.1: https://huggingface.co/han669/Tweet-Writer-LFM3-1.7B-v1.1-GGUF
- Descarga GGUF v1.1: https://huggingface.co/han669/Tweet-Writer-LFM3-1.7B-v1.1-GGUF/resolve/main/v1.1/Tweet-Writer-LFM3-1.7B-v1.1.Q4_K_M.gguf
- Descarga GGUF v1.0: https://huggingface.co/han669/Tweet-Writer-LFM3-1.7B-v1.1-GGUF/resolve/main/Tweet-Writer-LFM3-1.7B.Q4_K_M.gguf
- Benchmarks diciembre 2026: https://huggingface.co/han669/Tweet-Writer-LFM3-1.7B-v1.1-GGUF/tree/main/study
- Modelo alternativo de mayor calidad: https://huggingface.co/han669/Tweet-Writer-v2.1-Nanbeige4.3-3B-GGUF
- Alternativa Qwen: https://huggingface.co/mradermacher/distil-qwen3.5-4b-tweet-writer-GGUF
- Alternativa Inkling: https://huggingface.co/poseljacob/Inkling-2-Mini-tweet-v5
- Dataset declarado: https://huggingface.co/datasets/poseljacob/tweet-human-vs-ai-v5
