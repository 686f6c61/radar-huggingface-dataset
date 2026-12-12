# mradermacher/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-v2.0-50X-i1-GGUF

## Resumen

Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-v2.0-50X-i1-GGUF es una cuantizacion GGUF del modelo DavidAU/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-v2.0-50X, publicada por mradermacher. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 26.070.385.152 parametros totales, derivado de la familia Inkling-2-Mini y afinado por DavidAU. La version "Heretic-Uncensored" indica que ha sido sometida a un proceso de abliteration para eliminar los mecanismos de rechazo, orientandola a generacion creativa sin restricciones tematicas.

El modelo destaca por incorporar un sistema declarado de modos de razonamiento e instruccion (27 modos de razonamiento, 27 modos de instruccion, 9 modos de razonamiento Xhigh) y un conjunto de "AI Constructs" (15 AI Constructs, 5 Super AI Constructs, 21 AGI Constructs) que el autor presenta como perfiles de comportamiento especializados (Brainstorm, Universal Teacher, Agent, Coder, entre otros). Esta orientado a usos de escritura creativa, roleplay, ficcion y generacion de codigo, con soporte declarado de ingles y chino.

Esta publicacion concreta es la variante i1 (imatrix) de mradermacher, que ofrece cuantizaciones ponderadas con fichero imatrix propio, ademas de una version estatica en un repositorio hermano. La licencia es Apache 2.0 y el tamano del repositorio alcanza los 311,6 GB, lo que refleja la gran cantidad de variantes de cuantizacion incluidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer |
| Parametros totales | 26.070.385.152 (~26 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M y variantes superiores (Q4, Q5, Q6, IQ4) segun el listado de quants del repositorio |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con fichero imatrix separado); el modelo base en bfloat16 |

## Arquitectura y entrenamiento

El modelo base es un MoE con aproximadamente 26 B de parametros totales, segun el campo safetensors del repositorio. La model card no detalla el numero de expertos, la dimension oculta, el numero de capas ni el numero de parametros activos por token, por lo que esos datos figuran como no disponibles. El autor declara el uso de bfloat16 en el modelo original y describe la variante como "Turbo-Brilliance", etiqueta comercial que no se traduce en una innovacion arquitectonica documentada.

En cuanto al entrenamiento, no se especifican en la informacion disponible el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. La designacion "Heretic-Uncensored" y la etiqueta "abliterated" indican que se aplico una tecnica de abliteration (ablacion de direcciones de rechazo en los pesos) sobre el modelo afinado. El sistema de "27 reasoning modes" y "AI Constructs" parece implementarse mediante prompts o perfiles de sistema mas que mediante cabezas o adaptadores separados, aunque esto no se confirma en la documentacion. Esta publicacion de mradermacher aplica cuantizacion con fichero imatrix (NEO Imatrix) para mejorar la fidelidad de los quants de baja precision.

## Capacidades

- Generacion de texto conversacional y de ficcion en multiples generos, con enfasis en escritura creativa y roleplay.
- Razonamiento declarado mediante modos especificos (27 reasoning modes, 9 Xhigh reasoning modes), activados por prompt.
- Modos de instruccion (27 instruct modes) para adaptar el estilo de respuesta.
- Perfiles de comportamiento ("AI Constructs"): Brainstorm AI, Brainstorm Business AI, Universal Teacher AI, Agent AI y Coder AI, entre otros.
- Generacion de codigo en el perfil Coder AI.
- Capacidades multilingues limitadas a ingles y chino segun la model card.
- Soporte declarado de vision: la model card indica que es un modelo de vision y que los ficheros mmproj, si existen, estarian en el repositorio estatico.
- Etiquetas think para modos de razonamiento explicito.
- No se documenta soporte de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Escritura creativa y narrativa: el modelo puede generar relatos, dialogos y ficcion de genero sin las restricciones tematicas habituales, aprovechando los modos creativos declarados y su orientacion a "all genres".
- Roleplay y personajes conversacionales: los AI Constructs permiten fijar personalidades y estilos, util para prototipos de chatbots de entretenimiento o simulaciones de personajes.
- Generacion de codigo asistida: el perfil Coder AI y los modos de instruccion permiten usarlo como asistente de programacion en local, integrado en editores mediante llama.cpp u Ollama.
- Brainstorming y generacion de ideas: el construct Brainstorm AI esta pensado para sesiones divergentes de ideacion, util en equipos de producto o marketing.
- Docencia y explicaciones: el Universal Teacher AI Construct sugiere un uso como tutor que reformula conceptos, adecuado para prototipos educativos.
- Experimentacion en investigacion sobre alineacion y abliteration: al ser un modelo "uncensored", sirve para estudiar el comportamiento de modelos sin rechazo y comparar con sus versiones alineadas.
- Despliegue local en hardware de consumo: las cuantizaciones de 8,7 a 13,8 GB permiten ejecutarlo en GPUs de gama alta de consumo con llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 8,7 GB para i1-IQ1_S, 10,8 GB para i1-IQ2_M, 13,8 GB para i1-Q3_K_M y previsiblemente 16-20 GB para cuantizaciones Q4-Q5 (los tamanos exactos de las variantes superiores no se detallan en el fragmento disponible).
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para cuantizaciones Q4-Q5; GPUs de 8-12 GB para las variantes IQ1-IQ3 de menor calidad; A100 o H100 para el modelo base en bfloat16.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o mas con cuantizaciones IQ3 o superiores; las variantes IQ1 e IQ2 caben en 8-10 GB con perdida notable de calidad.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el repositorio incluye fichero imatrix para generar cuantizaciones propias.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-26B-Heretic (esta ficha) | ~26 B (MoE) | no disponible | Apache 2.0 | GGUF | Sin censura, modos de razonamiento, vision declarada |
| Qwen3-30B-A3B-abliterated (mradermacher) | 30 B (MoE, ~3 B activos) | no disponible | Apache 2.0 | GGUF | Alternativa abliterated de tamano similar |
| Modelos Inkling-2-Mini base de DavidAU | ~26 B | no disponible | Apache 2.0 | safetensors / bfloat16 | Version alineada del mismo modelo |

La comparacion cuantitativa de rendimiento no esta disponible al no haberse publicado benchmarks.

## Limitaciones y advertencias

- Modelo "uncensored" y "abliterated": no aplica filtros de rechazo, por lo que puede generar contenido ofensivo, ilegal o danino; requiere moderacion externa en produccion.
- Riesgo elevado de alucinacion: no se documentan evaluaciones de fidelidad factual ni benchmarks.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta verificado.
- Longitud de contexto no documentada, lo que dificulta planificar casos de uso con ventanas largas.
- Calidad degradada en las cuantizaciones IQ1 e IQ2; el propio autor las etiqueta como "for the desperate" o "very low quality".
- La etiqueta de vision no se confirma: los ficheros mmproj podrian no existir en el repositorio estatico.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantias y la naturaleza del afinado hacen recomendable una revision legal y de seguridad antes de desplegarlo.
- El sistema de "modos" y "constructs" es una convencion de prompting del autor, no una capacidad verificada de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-v2.0-50X-i1-GGUF
- Modelo base: https://huggingface.co/DavidAU/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-v2.0-50X
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-v2.0-50X-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-v2.0-50X-i1-GGUF
- Perfil de mradermacher en GitHub: https://github.com/mradermacher
- Repositorio de peticiones de modelos: https://huggingface.co/mradermacher/model_requests
