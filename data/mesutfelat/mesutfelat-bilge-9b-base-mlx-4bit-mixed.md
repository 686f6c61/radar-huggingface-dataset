# mesutfelat/mesutfelat-Bilge-9B-base-MLX-4bit-mixed

## Resumen

mesutfelat-Bilge-9B-base-MLX-4bit-mixed es una cuantizacion comunitaria del modelo base Bilge-9B-base, desarrollado originalmente por TUBITAK BILGEM (el centro de investigacion en informatica y matematicas del consejo cientifico y tecnologico de Turquia). El autor de esta conversion, que se identifica como arquitecto de IA en Nokia a titulo personal, ha adaptado los pesos originales al formato MLX de Apple para su ejecucion en silicio de Apple (M-series) con cuantizacion mixta de 4 bits. No es una version oficial ni ha sido validada por TUBITAK.

El modelo subyacente es un transformer de tipo Qwen3 con 9.031.693.312 parametros (aproximadamente 9B), preentrenado para completado de texto y sin plantilla de chat incorporada. Esta pensado para tareas de generacion y evaluacion en turco e ingles. La relevancia de esta ficha radica en que documenta una conversion de precision reducida con mediciones empiricas de degradacion (perplejidad, QA extractiva, clasificacion de noticias) frente al modelo en bfloat16, algo poco habitual en conversiones comunitarias.

La conversion mantiene las proyecciones del transformer en 4 bits con grupos afines de 64 pesos (escala y sesgo en bfloat16), mientras que el embedding de tokens, la cabeza de salida y las capas de normalizacion permanecen en bfloat16. El resultado ocupa 6,78 GB en disco y 7,39 GB de asignacion pico en MLX, lo que permite ejecutarlo en equipos Apple Silicon con memoria unificada abundante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (segun tags del repo) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (rope_theta = 1000000) |
| Tipos de cuantizacion | 4 bits mixta (proyecciones en 4 bits, embedding/cabeza/norm en bfloat16) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (other) |
| Formato de pesos | safetensors (MLX) |
| Libreria | mlx-lm 0.31.1 |
| Tamano en disco | 6,78 GB (6,00 bits por parametro original) |
| Revision del modelo fuente | 80a1afcddd45b33cebad7924d3233316d33dde88 |

## Arquitectura y entrenamiento

El modelo base Bilge-9B-base es un transformer denso de aproximadamente 9B parametros, etiquetado como Qwen3 en los tags del repositorio, lo que sugiere una arquitectura derivada de la familia Qwen3 (atención con RoPE, normalizacion RMSNorm y proyecciones lineales estandar). El valor de `rope_theta` es 1000000, coherente con contextos largos en modelos de esta familia. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; la model card solo indica que es un modelo preentrenado de completado de texto sin plantilla de chat.

La innovacion tecnica de esta ficha no reside en el entrenamiento sino en la cuantizacion: el autor aplica cuantizacion afin de 4 bits con grupos de 64 pesos (escala y sesgo en bfloat16) solo a las proyecciones del transformer, preservando en bfloat16 el embedding de tokens, la cabeza de salida y las normalizaciones. Esta estrategia mixta reduce la perplejidad un 22,10 % frente a una cuantizacion uniforme de 4 bits (que usaba 5,08 GB), a costa de anadir 1,70 GB al mantener embedding y cabeza en bfloat16. El autor documento tambien ajustes de compatibilidad con mlx-lm 0.31.1: copia de `rope_theta` al nivel superior de `config.json`, correccion de `eos_token_id` de `[1]` a `1` y adicion de las entradas `quantization` y `quantization_config`.

## Capacidades

- Generacion de texto y completado de texto en turco e ingles.
- Razonamiento y respuesta a preguntas extractivas (evaluado con QA sobre TurHistQuadRetrieval).
- Clasificacion de texto (evaluado en categorizacion de noticias con cinco etiquetas: spor, saglik, ekonomi, siyaset, magazin).
- Capacidades multilingues limitadas a turco e ingles segun la model card.
- No dispone de plantilla de chat incorporada; requiere prompts de completado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documenta modo thinking, vision ni audio.
- Compatible con decodificacion greedy y con los parametros sugeridos por el autor: temperature 0.6, top-p 0.9 y repetition penalty 1.1 (en mlx-lm la penalizacion requiere un procesador de logits separado).

## Casos de uso

- Completado de texto en turco en aplicaciones de escritura asistida: el modelo puede continuar parrafos y sugerir frases en turco con un coste de inferencia bajo (6,78 GB de pesos) en equipos Apple Silicon, sin necesidad de GPU dedicada.
- Clasificacion de noticias en turco: segun las mediciones del autor, alcanza un 90,75 % de exactitud en categorizacion de noticias (frente a 89,00 % en bf16), lo que lo hace util para pipelines de etiquetado editorial en cinco categorias predefinidas.
- Respuesta a preguntas extractivas sobre documentos turcos: con un F1 de palabra de 74,20 en QA extractiva, puede emplearse en sistemas de busqueda documental que devuelvan fragmentos de respuesta a partir de pasajes.
- Prototipado local en Mac: gracias a mlx-lm y a la cuantizacion de 4 bits, permite experimentar con un modelo de 9B en un portatil o sobremesa Apple sin infraestructura de GPU, con un pico de 7,39 GB de memoria.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye mediciones detalladas de perplejidad, KL y coincidencia de tokens, lo que lo convierte en una referencia practica para estudiar el impacto de la cuantizacion mixta frente a la uniforme.
- Generacion de texto en ingles como tarea secundaria: aunque el foco es el turco, la model card declara soporte de ingles, por lo que puede usarse en tareas de completado bilingue de baja exigencia.
- Investigacion en PLN turco: util para experimentos academicos que necesiten un modelo base de 9B ejecutable en hardware de consumo Apple, con licencia comunitaria que debe revisarse antes de su uso.

## Benchmarks y rendimiento

Evaluacion en turco realizada por el autor en un Apple M3 Max con 128 GB de memoria unificada, MLX 0.31.1 y mlx-lm 0.31.1, comparando esta cuantizacion con el mismo modelo en bf16:

| Metrica | Este modelo | bf16 | Cambio [IC 95%] |
|---|---:|---:|---:|
| Perplejidad (menor es mejor) | 21,38 | 20,79 | +2,84 % [2,50; 3,18] |
| QA exact match | 52,74 | 53,24 | -0,50 [-2,60; 1,50] |
| QA F1 de palabra | 74,20 | 75,36 | -1,16 [-2,67; 0,24] |
| Exactitud en noticias | 90,75 | 89,00 | +1,75 [0,50; 3,25] |

Datos adicionales aportados por el autor:

| Metrica | Valor |
|---|---|
| KL medio (bf16 frente a este modelo) | 0,09439 nats por posicion |
| Coincidencia del token mas probable | 83,79 % de las posiciones |
| Perplejidad con 4 bits uniforme | 27,448 |
| Perplejidad en 220 documentos adicionales (este modelo) | 20,557 |
| Perplejidad en 220 documentos adicionales (4 bits uniforme) | 26,268 |
| Cambio relativo de perplejidad frente a 4 bits uniforme | -21,74 % [-22,28; -21,19] |
| KL medio (fp32 frente a este modelo) | 0,06346 nats por posicion |
| Coincidencia de token frente a fp32 | 78,90 % de las posiciones |

Condiciones de evaluacion: perplejidad sobre 88.150 posiciones de 350 entradas turcas (trmteb/news-cat, trmteb/75haber, trmteb/scifact-tr, trmteb/tquad), entradas limitadas a 512 tokens; QA extractiva con 3 demostraciones y 802 preguntas sobre 254 pasajes de mteb/TurHistQuadRetrieval; noticias con 5 demostraciones y 400 items de trmteb/news-cat. El autor advierte que estos prompts y muestras difieren de la evaluacion del editor original y que se desconoce el solapamiento con el entrenamiento.

## Requisitos de hardware

- Peso en disco: 6,78 GB; asignacion pico en MLX: 7,39 GB.
- Hardware de referencia: Apple M3 Max con 128 GB de memoria unificada.
- Cabe en equipos Apple Silicon con al menos 16 GB de memoria unificada, aunque con margen ajustado; se recomienda 32 GB o mas para contexto largo y otras cargas simultaneas.
- No esta pensado para GPU NVIDIA: el formato MLX es especifico de Apple Silicon.
- Despliegue mediante mlx-lm 0.31.1 (libreria `mlx_lm`, funciones `load` y `generate`).
- Velocidad medida por el autor con prompt de 402 tokens y 256 tokens greedy: mediana de 9,8 tokens/s (rango 9,8-51,9) y procesamiento de prompt de 650,8 tokens/s; en orden inverso, mediana de 11,0 tokens/s (rango 7,9-47,3).
- El propio autor advierte que las mediciones se tomaron en un Mac compartido con otras cargas y que el rendimiento puede variar sustancialmente en un equipo inactivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mesutfelat-Bilge-9B-base-MLX-4bit-mixed | 9,03B | no disponible | MLX safetensors 4 bits mixta | bilge-community-1.0 | Hugging Face (comunidad) |
| BILGEM-AI/Bilge-9B-base (bf16) | 9,03B | no disponible | safetensors bf16 | bilge-community-1.0 | Hugging Face (oficial) |
| Cuantizacion uniforme 4 bits del mismo modelo | 9,03B | no disponible | 4 bits uniforme | bilge-community-1.0 | Referencia interna del autor |
| Qwen3 de tamano comparable | no disponible | no disponible | safetensors, GGUF | Apache 2.0 (familia Qwen) | Hugging Face |

La comparacion con la version bf16 es la mas directa: esta cuantizacion pierde un 2,84 % de perplejidad y gana 1,75 puntos en exactitud de noticias, con un tamano de 6,78 GB frente al peso completo en bfloat16. Frente a la cuantizacion uniforme de 4 bits, la mixta mejora la perplejidad un 21,74 % a costa de 1,70 GB adicionales. No se dispone de datos de benchmarks comparables con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es una version oficial: el autor la realiza a titulo personal y no ha sido aprobada, probada, certificada ni respaldada por TUBITAK ni por TUBITAK BILGEM.
- Modelo base de completado de texto sin plantilla de chat: no esta ajustado para instrucciones ni para conversacion multi-turno.
- Idiomas limitados a turco e ingles; no se declara soporte de castellano.
- Riesgo de alucinacion inherente a un modelo preentrenado de 9B sin ajuste por RLHF; no se han publicado evaluaciones de veracidad.
- Sesgos desconocidos: no se documenta la composicion del dataset de entrenamiento ni sesgos conocidos.
- La licencia bilge-community-1.0 es de tipo "other" y debe revisarse en el archivo LICENSE antes de cualquier uso comercial; no se detallan en la informacion disponible las restricciones concretas.
- Perdida de precision medible frente a bf16: +2,84 % de perplejidad y un 83,79 % de coincidencia del token mas probable, con un 30,01 % de posiciones con empates en primera posicion.
- El rendimiento medido (9,8-11,0 tokens/s) se obtuvo en un Mac compartido con otras cargas; la latencia real puede diferir.
- La ventana de contexto no esta documentada en la informacion proporcionada; el valor de `rope_theta` sugiere soporte de contextos largos, pero no se confirma.
- La cuantizacion esta ligada a mlx-lm 0.31.1; versiones distintas pueden requerir ajustes en `config.json`.
- El autor modifico `eos_token_id` y anadio entradas de cuantizacion; aunque declara haber dejado el tokenizador y los archivos de licencia intactos, conviene verificar la integridad antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mesutfelat/mesutfelat-Bilge-9B-base-MLX-4bit-mixed
- Modelo base oficial: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Repositorio de mlx-lm: no disponible en la informacion proporcionada
- Paper o blog del modelo base: no disponible en la informacion proporcionada
- Demos: no disponible en la informacion proporcionada
