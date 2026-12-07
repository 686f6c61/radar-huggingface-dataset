# iapp/OpenThai-SystemOne-MLX-nvfp4

## Resumen

OpenThai-SystemOne-MLX-nvfp4 es una cuantizacion en formato MLX NVFP4 del modelo iapp/OpenThai-SystemOne, un modelo de decision de tipo "System One" desarrollado por iApp (parte de la familia OpenThai, anteriormente OpenThaiGPT). No es un modelo generativo: en un unico forward pass responde preguntas tipadas sobre un estado de texto o JSON, devolviendo probabilidades calibradas. Admite tres tipos de consulta: `choice` (eleccion entre hasta 255 opciones), `score` (puntuacion ordinal) y `noul` (si/no). El modelo base combina una torre de texto Qwen3.5-0.8B con preentrenamiento continuado en tailandes y una cabeza de decision de 256 ranuras.

Esta version concreta esta optimizada para Apple Silicon mediante mlx-lm y cuantiza la torre (incluida la tabla de embeddings) a 4 bits NVFP4, mientras que la cabeza de decision y las temperaturas por tipo se mantienen en fp32. El resultado es un paquete de 424 MB que, segun el autor, ejecuta una decision de tres preguntas en tailandes en unos 19 ms en un MacBook Pro M3 Max, frente a los aproximadamente 150 ms del modelo PyTorch sobre MPS.

Su relevancia practica esta en el nicho: ofrece clasificacion y decision estructurada bilingue tailandes-ingles con latencia muy baja en hardware de consumo Apple, con una perdida de precision moderada respecto al original bf16 (macro de 73,2 frente a 74,3 en el banco publico de 13 subconjuntos, y 79,4 frente a 80,1 en los conjuntos tailandeses).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (torre Qwen3.5-0.8B) con cabeza de decision de 256 ranuras |
| Parametros totales | 752.412.480 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 de 4 bits para la torre y embeddings; cabeza de decision y temperaturas en fp32 |
| Idiomas soportados | Tailandes (th), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 0,4 GB; paquete de 424 MB |

## Arquitectura y entrenamiento

El modelo base OpenThai-SystemOne parte de una torre de texto Qwen3.5-0.8B sometida a preentrenamiento continuado en tailandes y rematada con una cabeza de decision de 256 ranuras que se aplica sobre los estados ocultos finales. La inferencia no genera texto: el cliente incluido en el repositorio ejecuta la torre con mlx-lm y aplica la cabeza sobre la ultima capa oculta, produciendo probabilidades calibradas para cada pregunta tipada. Cada tipo de consulta dispone de su propia temperatura.

La cuantizacion NVFP4 afecta a la torre completa, incluida la tabla de embeddings, ya que MLX cuantiza tambien esa matriz. La cabeza de decision y las temperaturas por tipo permanecen en fp32 en `head.safetensors`, de modo que la cuantizacion solo perturba el estado oculto que lee la cabeza. Esta version corresponde a la v0.3 del modelo base (commit `f3709948`). No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Decision tipada en un solo forward pass: consultas `choice` con hasta 255 opciones, `score` ordinal y `noul` (si/no).
- Salida de probabilidades calibradas por opcion, apta para umbrales y agregacion posterior.
- Procesamiento de estados de entrada en texto libre o JSON.
- Clasificacion de sentimiento, coherencia, relevancia, implicacion textual, QA booleana, deteccion de toxicidad y clasificacion de intenciones, segun los conjuntos evaluados.
- Capacidad bilingue tailandes-ingles.
- Sin generacion de texto, tool calling ni razonamiento multi-paso: el modelo esta disenado exclusivamente para decision y clasificacion.
- Ejecucion en Apple Silicon mediante mlx-lm, con cliente Python incluido en el repositorio.

## Casos de uso

- Moderacion de contenido en tailandes: clasificar comentarios como toxicos o no (`noul`) sobre civil_comments, con latencia de milisegundos que permite filtrar en tiempo real.
- Enrutado de intenciones en asistentes conversacionales: usar `choice` para asignar un mensaje a una de las intenciones predefinidas, con la ventaja de que la respuesta llega en un unico paso y sin generar texto.
- Analisis de sentimiento en resenas de restaurantes y comercios: consultas `choice` con opciones positivo, negativo y neutro sobre texto tailandes, como muestra el ejemplo de la model card.
- Control de calidad de resumenes: puntuar coherencia y relevancia (`score`) de resumenes generados por otro modelo antes de publicarlos.
- Verificacion de respuestas en pipelines RAG: comprobar con `noul` si un fragmento recuperado respalda una afirmacion, usando los conjuntos squad2 y pubmedqa como referencia de rendimiento.
- Clasificacion de tickets de soporte en ingles y tailandes: asignar categoria mediante `choice` y derivar al equipo correspondiente, con throughput alto gracias al bajo coste por inferencia.
- Etiquetado por lotes en local: procesar grandes volumenes de registros en un portatil Apple sin GPU dedicada, dado el tamano de 424 MB y los tiempos medidos.

## Benchmarks y rendimiento

Datos de la model card: exactitud con un unico orden de opciones sobre los primeros 800 registros de cada conjunto.

| Subconjunto | bf16 original | Esta cuantizacion | Delta |
|---|---|---|---|
| aegis2 (noul) | 83,2 | 80,8 | -2,4 |
| boolq (noul) | 79,7 | 78,7 | -1,0 |
| civil_comments (noul) | 79,0 | 81,3 | +2,3 |
| helpsteer2 (score) | 41,6 | 42,8 | +1,2 |
| massive-de-DE (choice) | 88,3 | 84,0 | -4,3 |
| massive-en-US (choice) | 88,3 | 87,7 | -0,6 |
| multinli (choice) | 89,0 | 85,6 | -3,3 |
| paws (noul) | 94,0 | 92,8 | -1,2 |
| pubmedqa (choice) | 64,0 | 62,4 | -1,6 |
| squad2 (noul) | 89,3 | 86,3 | -3,0 |
| summeval-consistency (score) | 75,0 | 79,2 | +4,2 |
| summeval-relevance (score) | 21,7 | 20,8 | -0,8 |
| vitaminc-dev (choice) | 72,5 | 69,8 | -2,7 |
| Macro publico (13 subconjuntos) | 74,3 | 73,2 | -1,0 |
| banking77 (choice) | 59,1 | 60,6 | +1,5 |
| contrastive_th (choice) | 80,7 | 80,7 | 0,0 |
| contrastive_th (noul) | 83,5 | 81,0 | -2,4 |
| contrastive_th (score) | 78,6 | 75,0 | -3,6 |
| massive_th (choice) | 90,6 | 89,8 | -0,9 |
| prachathai (choice) | 98,3 | 98,8 | +0,5 |
| prachathai (noul) | 93,4 | 93,9 | +0,4 |
| sib200_th (choice) | 77,9 | 76,5 | -1,5 |
| wisesight (choice) | 48,9 | 48,6 | -0,2 |
| wongnai (score) | 64,5 | 64,6 | +0,1 |
| xlam_tools (choice) | 99,4 | 99,2 | -0,1 |
| xnli_th (choice) | 79,8 | 77,0 | -2,8 |
| xnli_th (noul) | 86,8 | 86,1 | -0,6 |
| Macro tailandes | 80,1 | 79,4 | -0,7 |

Latencia declarada por el autor: aproximadamente 19 ms por decision de tres preguntas en tailandes en un MacBook Pro M3 Max, frente a unos 150 ms del modelo PyTorch sobre MPS.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el paquete ocupa 424 MB (repositorio de 0,4 GB), por lo que la inferencia cabe holgadamente en cualquier Mac con 8 GB o mas de memoria unificada.
- Hardware objetivo: Apple Silicon (series M1, M2, M3, M4 y posteriores) mediante mlx-lm.
- No esta pensado para GPU NVIDIA o AMD: el formato NVFP4 de MLX no es portable directamente a CUDA.
- Despliegue: mlx-lm para la torre mas el cliente `openthai_systemone.mlx_client` incluido en el repositorio, que aplica la cabeza de decision sobre los estados ocultos finales.
- Dependencias declaradas: mlx-lm, torch, transformers, safetensors y pydantic.
- Latencia: unos 19 ms por decision de tres preguntas en un M3 Max. No se ha publicado throughput agregado ni latencia en otros chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenThai-SystemOne-MLX-nvfp4 (este) | 752 M | No disponible | Decision tipada, th/en, MLX 4 bits | Apache-2.0 | Hugging Face |
| iapp/OpenThai-SystemOne (bf16) | 752 M | No disponible | Decision tipada, th/en, precision completa | Apache-2.0 | Hugging Face |
| Qwen3.5-0.8B (torre base) | ~0,8 B | No disponible | Generacion de texto | No disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada, por lo que la comparacion se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni soporta tool calling, agentes o razonamiento multi-paso.
- Solo cubre tailandes e ingles; el rendimiento en otros idiomas no esta documentado.
- La cuantizacion introduce perdidas notables en algunos subconjuntos: massive-de-DE (-4,3), summeval-consistency y summeval-relevance en score, multinli (-3,3) y squad2 (-3,0). Los resultados de summeval-relevance son muy bajos en ambos formatos (21,7 y 20,8).
- Las metricas se han medido con un unico orden de opciones y sobre los primeros 800 registros de cada conjunto, lo que puede no reflejar el comportamiento con ordenes aleatorizados.
- El rendimiento en tailandes es desigual: wisesight (48,6) y banking77 (60,6) quedan lejos de los conjuntos mejor resueltos.
- Riesgo de alucinacion no aplica en el sentido generativo, pero las probabilidades pueden estar mal calibradas fuera de la distribucion de entrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda validar el modelo en el dominio concreto antes de desplegarlo en produccion.
- Dependencia de Apple Silicon: no es ejecutable con vLLM, llama.cpp, Ollama ni TGI en su formato actual.
- No se ha publicado informacion sobre sesgos, composicion del dataset de entrenamiento ni contexto maximo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iapp/OpenThai-SystemOne-MLX-nvfp4
- Modelo base: https://huggingface.co/iapp/OpenThai-SystemOne
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
