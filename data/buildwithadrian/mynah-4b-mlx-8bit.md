# BuildWithAdrian/Mynah-4B-MLX-8bit

## Resumen

Mynah-4B-MLX-8bit es una cuantizacion de 8 bits del modelo Mynah-4B, un modelo de lenguaje de 4.205.751.296 parametros afinado especificamente para redactar publicaciones, respuestas y citas para X (Twitter) con un estilo que resulte humano. Lo desarrolla BuildWithAdrian y esta empaquetado en formato MLX para su ejecucion nativa en Macs con Apple Silicon. Se distribuye bajo licencia Apache 2.0, heredada de su base Qwen3.5-4B.

El modelo resuelve un problema muy concreto: generar texto para redes sociales que no delate su origen artificial y que se limite estrictamente a los hechos que el usuario proporciona. Para ello incorpora un verificador (checker) opcional que detecta y bloquea hechos inventados, y se ha evaluado con un juez ciego que intenta distinguir los textos generados de publicaciones reales. Segun la model card, en ese test el juez identifica como IA el 56,5% de las publicaciones generadas, frente al 54,9% del modelo completo en bf16, lo que situa la calidad de escritura practicamente al mismo nivel que la version sin cuantizar.

La relevancia de esta version concreta esta en el empaquetado: ocupa 4,5 GB en disco y unos 4,8 GB en memoria durante la escritura, lo que permite ejecutarlo en un Mac con 16 GB de RAM sin GPU dedicada. Es, por tanto, una opcion de despliegue local para tareas de redaccion asistida en un nicho muy delimitado, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B); detalles internos no disponibles |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); existe una variante de 4 bits (Mynah-4B-MLX-4bit) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de indicar que el modelo base es Qwen3.5-4B y que esta version es una cuantizacion de 8 bits realizada con MLX. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO durante el afinado. Tampoco se documenta ninguna innovacion arquitectonica propia; el valor anadido esta en el afinado de comportamiento y en el sistema de verificacion de hechos que acompana al modelo.

El unico dato tecnico de entrenamiento que si aparece es de naturaleza evaluativa: las pruebas se realizaron con peticiones de cuentas que nunca aparecieron en el entrenamiento, lo que sugiere un conjunto de datos construido a partir de publicaciones reales de X. El modelo se distribuye con instrucciones de muestreo concretas (temperatura 1.0, top-p 0.95, top-k 0, min-p 0, sin penalizacion por repeticion), lo que indica que el comportamiento esperado depende fuertemente de esa configuracion.

## Capacidades

- Generacion de publicaciones nuevas para X a partir de una peticion y un conjunto de hechos proporcionados por el usuario.
- Generacion de respuestas (replies) a publicaciones existentes, que el usuario presenta precedidas de `> `.
- Generacion de citas (quote posts) sobre publicaciones ajenas.
- Imitacion de voz: si se le facilitan entre 5 y 10 publicaciones de ejemplo de una persona, adapta el estilo.
- Restriccion factual: el prompt del sistema le prohibe introducir nombres, handles, enlaces o cifras que no aparezcan en la entrada del usuario.
- Verificador de hechos opcional que reduce a 0% los hechos inventados en las pruebas reportadas.
- No se documentan capacidades de tool calling, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Redaccion de publicaciones para fundadores y equipos de producto: el modelo convierte una idea y unos datos concretos ("dejamos las dailies hace 3 meses, equipo de 6, entregamos mas rapido") en una publicacion con tono natural, sin inventar metricas que el usuario no haya dado.
- Gestion de respuestas en cuentas corporativas: dado un tuit y una postura, genera una respuesta breve y coherente con la voz de la marca, usando los ejemplos de estilo que se le pasen.
- Quote posts con criterio editorial: permite citar una publicacion ajena anadiendo un comentario propio, manteniendo el formato y evitando atribuciones erroneas gracias al checker.
- Asistente de escritura integrado en LM Studio: un usuario individual puede cargarlo en un Mac de 16 GB y usarlo como herramienta de redaccion diaria sin conexion a servicios externos.
- Servidor local para aplicaciones: `mlx_lm.server` expone una API compatible con OpenAI en el puerto 8080, lo que permite integrarlo en herramientas internas de gestion de contenido sin depender de la nube.
- Integracion via MCP: la documentacion menciona un servidor MCP, lo que abre la puerta a conectarlo como herramienta de redaccion dentro de asistentes compatibles.
- Generacion de borradores en lote para revision humana: el flujo con checker (hasta tres borradores antes de devolver un error 422) encaja en un pipeline donde un editor revisa el resultado final.

## Benchmarks y rendimiento

Los datos de la model card son evaluaciones propias del autor, no benchmarks academicos estandar. El juez compara la publicacion real con la generada y elige cual cree que escribio una IA; un 50% indica que no distingue.

| Metrica | Posts (500) | Replies (500) | Quote posts (200) |
|---|---|---|---|
| Juez identifica la real como IA: esta build | 56,5% | 53,1% | 56,3% |
| Juez identifica la real como IA: modelo completo bf16 | 54,9% | 54,1% | 63,3% |
| Hechos inventados, primer borrador: esta build | 1,6% | 3,0% | 4,0% |
| Hechos inventados, primer borrador: modelo completo bf16 | 1,4% | 1,8% | 0,5% |
| Hechos inventados con checker: esta build | 0% | 0% | 0% |
| Peticiones con 3 borradores fallidos (error 422) | 0,2% | 0,0% | 1,5% |
| Marcado por 2 de 3 detectores de IA: esta build | 1,4% | 2,0% | 3,0% |
| Texto sin sentido (auditoria): esta build | 2,6% | 0,8% | 0,5% |
| Texto sin sentido (auditoria): modelo completo bf16 | 3,8% | 1,6% | 0,5% |

El autor advierte que las diferencias entre la version de 8 bits y el modelo completo estan dentro del ruido estadistico (aproximadamente ±4 puntos con 500 peticiones y ±7 con 200). El 4,0% de hechos inventados en quote posts se atribuye a una muestra desfavorable: tres ejecuciones adicionales de 200 quote posts dieron 3,0% para esta build y 2,2% para el modelo completo.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Memoria: 4,5 GB en disco y aproximadamente 4,8 GB en uso durante la escritura; el autor recomienda Macs con 16 GB o mas.
- Para Macs de 8 GB existe la variante Mynah-4B-MLX-4bit.
- Hardware objetivo: Apple Silicon (MLX). No se documenta soporte para GPU NVIDIA ni CUDA.
- Despliegue: `mlx-lm` (CLI `mlx_lm.generate` y servidor `mlx_lm.server` con API compatible con OpenAI en el puerto 8080) y LM Studio (buscando el modelo en Discover).
- Configuracion obligatoria: temperatura 1.0, top-p 0.95, top-k 0, min-p 0, sin penalizacion por repeticion. El servidor arranca con temperatura 0 por defecto, lo que produce siempre la misma publicacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| Mynah-4B-MLX-8bit | 4,2 B | no disponible | Apache 2.0 | MLX safetensors | Redaccion para X con control factual |
| Mynah-4B (bf16) | 4,2 B | no disponible | Apache 2.0 | safetensors | Version completa sin cuantizar del mismo modelo |
| Mynah-4B-MLX-4bit | 4,2 B | no disponible | Apache 2.0 | MLX safetensors | Misma tarea, para Macs de 8 GB |
| Qwen3.5-4B | 4 B | no disponible | Apache 2.0 | safetensors | Modelo base de proposito general |

No se dispone de informacion sobre otros modelos especializados en redaccion para redes sociales con los que establecer una comparacion directa.

## Limitaciones y advertencias

- El modelo solo esta entrenado y evaluado en ingles; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Esta disenado exclusivamente para publicaciones de X; su uso como modelo de proposito general, para codigo o para razonamiento no esta soportado ni evaluado.
- Riesgo de alucinacion: sin el checker, el primer borrador introduce hechos inventados en el 1,6% de los posts, el 3,0% de las respuestas y hasta el 4,0% de los quote posts. El checker los reduce a 0% en las pruebas, pero anade latencia y puede devolver error 422 tras tres intentos fallidos (hasta 1,5% en quote posts).
- Un 1,4-3,0% de las salidas son marcadas por 2 de 3 detectores de IA, y un 0,5-2,6% resultan incoherentes segun la auditoria del autor.
- La temperatura por defecto del servidor es 0, lo que genera siempre el mismo texto; hay que configurarla explicitamente.
- La licencia Apache 2.0 permite uso comercial, pero el autor restringe explicitamente el uso para cuentas falsas o para inundar respuestas; conviene revisar esas condiciones antes de integrarlo en un producto.
- No hay informacion sobre sesgos demograficos o culturales, longitud de contexto ni comportamiento fuera del dominio de X.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BuildWithAdrian/Mynah-4B-MLX-8bit
- Modelo base: https://huggingface.co/BuildWithAdrian/Mynah-4B
- Variante de 4 bits: https://huggingface.co/BuildWithAdrian/Mynah-4B-MLX-4bit
- Documentacion de uso, checker y API/MCP: https://huggingface.co/BuildWithAdrian/Mynah-4B/blob/main/docs/USAGE.md
