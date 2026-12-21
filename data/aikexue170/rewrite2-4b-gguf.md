# aikexue170/rewrite2-4b-gguf

## Resumen

Rewrite2 4B es un modelo de generacion de texto de 4.205 millones de parametros, publicado por el usuario aikexue170 en Hugging Face en formato GGUF (Q8_0 y Q4_K_M) y basado en Qwen/Qwen3.5-4B. Se trata de un ajuste fino mediante LoRA (r = 32, alpha = 64) sobre 25.647 ejemplos de un conjunto de datos de reescritura de novelas en chino (V12.5), orientado especificamente a la tarea de reescritura de texto narrativo.

El modelo es una version ligera y experimental de la segunda generacion de la familia Rewrite, archivada como referencia historica; el propio autor recomienda utilizar la generacion posterior rewrite4-flash. Su proposito es reescribir fragmentos de novela en chino manteniendo el significado pero variando la expresion, con una salida comprimida de aproximadamente 0,6 a 0,9 veces la longitud del texto original, sin modo de razonamiento.

Es relevante para desarrolladores que necesiten un modelo pequeno, desplegable en GPU de consumo, especializado en tareas de reescritura editorial en chino y con licencia Apache 2.0 permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.5-4B, ajuste LoRA) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (configuracion recomendada en el ejemplo de despliegue) |
| Tipos de cuantizacion | GGUF Q8_0 y Q4_K_M; tambien BF16, FP8 W8A8 y NVFP4 en repositorios hermanos |
| Idiomas soportados | zh (chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); BF16, FP8 y NVFP4 en repositorios relacionados |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura transformer de Qwen/Qwen3.5-4B y se ajusta mediante LoRA con rango r = 32 y alpha = 64 sobre un conjunto de datos de reescritura de novelas en chino denominado V12.5, compuesto por 25.647 ejemplos. El entrenamiento se realizo con una unica plantilla de mensaje de usuario y una plantilla fija con etiquetas think vacias, de modo que el modelo genera directamente el texto reescrito sin activar razonamiento explicito.

La especializacion es estricta: el modelo solo realiza reescritura, no ampliacion de texto, y produce salidas mas cortas que la entrada (entre el 60 % y el 90 % de la longitud original). No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron tecnicas de RLHF o DPO en esta version.

## Capacidades

- Generacion de texto en chino orientada a reescritura de narrativa (novelas).
- Reescritura con compresion controlada: la salida ocupa aproximadamente 0,6 a 0,9 veces la longitud del texto de entrada.
- Capacidad de procesar fragmentos de 500 a 1.200 caracteres chinos por peticion; se recomienda dividir textos de mas de 1.500 caracteres.
- Funcionamiento sin modo de razonamiento: la plantilla fija etiquetas think vacias y el modelo responde directamente.
- Compatibilidad con la API de chat de llama.cpp (endpoints compatibles con OpenAI), segun las etiquetas del repositorio.
- No soporta ampliacion de texto, tool calling, agentes, vision ni audio segun la informacion disponible.

## Casos de uso

- Reescritura editorial de capitulos de novela en chino: el modelo permite reformular parrafos de 500 a 1.200 caracteres con variaciones de estilo, util para autores que necesitan revisar o diversificar su prosa sin cambiar el contenido argumental.
- Generacion de variantes de un mismo pasaje: al fijar una temperatura de 0,7 y top_p de 0,9 se pueden producir distintas versiones de un fragmento para elegir la mejor en un flujo editorial.
- Preprocesado de textos para evitar duplicados: en plataformas de publicacion de ficcion, reescribir resumenes o extractos para generar descripciones alternativas de una misma obra.
- Asistencia a traductores o localizadores: como paso intermedio para reformular borradores en chino antes de una revision humana, reduciendo la longitud del texto de forma controlada.
- Procesos por lotes en servidores modestos: al ocupar aproximadamente 4,0 GB de VRAM en Q4_K_M y 5,7 GB en Q8_0, puede ejecutarse en GPU de consumo para tareas de reescritura masiva de documentos narrativos.
- Prototipado e investigacion sobre ajuste fino especializado: sirve como referencia para estudiar el efecto de LoRA sobre un modelo base de 4B en una tarea concreta de dominio, dado que el autor documenta los hiperparametros y el tamano del dataset.
- Integracion en pipelines con la API compatible de OpenAI: mediante llama-server con la opcion `--jinja`, se puede conectar un cliente OpenAI estandar para enviar instruccion y texto, tal como muestra el ejemplo de la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,7 GB con Q8_0 (archivo de 4,48 GB) y aproximadamente 4,0 GB con Q4_K_M (archivo de 2,71 GB), segun las mediciones indicadas por el autor.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para Q8_0 o 4 GB para Q4_K_M; el despliegue de referencia usa `-ngl 99` para descargar todas las capas en GPU.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (8/16 GB) o RTX 4090 (24 GB) con margen amplio; en tarjetas de 4 GB solo cabria Q4_K_M en condiciones ajustadas.
- Opciones de despliegue: llama.cpp mediante `llama-server` con `--jinja` obligatorio, `-c 4096`, `--parallel 1` y `--repeat-penalty 1.08`; el repositorio tambien ofrece BF16, FP8 W8A8 y NVFP4 para otros runtimes.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rewrite2 4B (este) | 4.205.751.296 | 4.096 tokens (config. recomendada) | Reescritura de novela en chino | Apache 2.0 | GGUF, BF16, FP8, NVFP4 |
| Qwen/Qwen3.5-4B (base) | no disponible | no disponible | Modelo generalista | no disponible en la informacion | Hugging Face |
| rewrite4-flash (generacion posterior del mismo autor) | no disponible | no disponible | Reescritura, version con RL | no disponible en la informacion | Coleccion en Hugging Face |

El modelo base Qwen3.5-4B es de proposito general y no esta especializado en reescritura; rewrite4-flash es la version recomendada por el propio autor frente a esta, que se presenta como archivo historico.

## Limitaciones y advertencias

- Modelo archivado como referencia historica: el autor recomienda explicitamente usar rewrite4-flash en su lugar.
- Solo soporta chino (etiqueta de idioma zh); no hay evidencia de rendimiento en otros idiomas.
- Solo realiza reescritura, no ampliacion; la salida es mas corta que la entrada (0,6 a 0,9 veces), lo que puede no ser adecuado si se espera mantener la longitud.
- Requiere activar repetition_penalty (1,08) y limitar max_tokens a 1200-1600 para evitar bucles de repeticion.
- El despliegue exige la opcion `--jinja` en llama.cpp; sin ella la plantilla de chat no se aplica correctamente.
- Entrenado con una unica plantilla de usuario y etiquetas think vacias: no debe activarse el modo de razonamiento ni anadirse mensajes de sistema.
- Fragmentos superiores a 1.500 caracteres chinos deben dividirse; el contexto recomendado es de 4.096 tokens.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni de fidelidad; al ser un ajuste LoRA sobre 25.647 ejemplos, la generalizacion fuera del dominio de novela no esta garantizada.
- Licencia Apache 2.0: permite uso comercial, pero el autor indica que no se use para fines ilegales o contrarios a la normativa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/aikexue170/rewrite2-4b-gguf
- Repositorio BF16: https://huggingface.co/beileng/rewrite2-4b-bf16
- Repositorio FP8: https://huggingface.co/beileng/rewrite2-4b-fp8
- Repositorio NVFP4: https://huggingface.co/beileng/rewrite2-4b-nvfp4
- Coleccion Rewrite2: https://huggingface.co/collections/beileng/rewrite2-6addc8ba5cf87498190c1ed5
- Coleccion rewrite4-flash (recomendada por el autor): https://huggingface.co/collections/beileng/rewrite4-flashbrpo-6b266c8c240dc30859539fbe
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
