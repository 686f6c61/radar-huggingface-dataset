# cmcdonough/halo-gemma-ft-release

## Resumen

`cmcdonough/halo-gemma-ft-release` es un adaptador LoRA de PEFT publicado por el usuario `cmcdonough` para el modelo base `google/gemma-4-26B-A4B-it`. Su proposito concreto es el grounding de interfaz grafica: dado un captura de pantalla de escritorio y una instruccion en lenguaje natural, el modelo devuelve las coordenadas del punto a clicar en formato JSON `{"x": N, "y": N}` sobre una escala 0-1000. Se desarrollo para la competicion White Circle Halo (pista `ft-gemma`) y se entreno con el framework Halo 1.3.0.

El adaptador es LoRA de rango 64 (alpha 128, dropout 0.05) aplicado a las proyecciones de atencion y, mediante la variante de expertos de Halo, a las proyecciones feed-forward de los expertos del modelo base. El tower de vision no se adapta. El repositorio contiene 350 tensores (7,7 GB) y ocupa 15,4 GB en total. El modelo base es un MoE de 26B parametros totales con 4B activos, lo que lo hace relativamente economico en inferencia pese a su tamano total.

La relevancia practica del adaptador radica en que mejora de forma medible el grounding de pantalla respecto al modelo base (315 frente a 269 aciertos sobre 510 en OSWorld-G con el scorer de un solo comando) sin degradar de forma grave las capacidades de codigo del modelo base. La model card documenta explicitamente los casos en los que el adaptador empeora, lo que facilita una evaluacion honesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE (modelo base `google/gemma-4-26B-A4B-it`) |
| Parametros totales | 26B en el modelo base; adaptador con 350 tensores (7,7 GB) |
| Parametros activos | 4B en el modelo base (A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA, rango 64, alpha 128, dropout 0.05) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-4-26B-A4B-it`, un transformer MoE con 26B parametros totales y 4B activos. La adaptacion LoRA de rango 64 (alpha 128, dropout 0.05) cubre las proyecciones de atencion y, mediante la variante de expertos de LoRA de Halo, las proyecciones feed-forward de los expertos. El tower de vision del modelo base no se adapta. El repositorio contiene dos variantes: `mix4/checkpoint-1873` (el adaptador tal cual se entreno, a fuerza completa) y `mix4-half/checkpoint-1873` (el entregado, con cada `lora_B` multiplicado por 0,5 sin reentrenamiento adicional, documentado en `scale_recipe.json`).

El entrenamiento uso `mix4.jsonl` del dataset `cmcdonough/halo-gemma-ft-data`, con 30.256 filas: 18.000 filas de capturas de pantalla que piden un punto de clic (10.000 sobre capturas reales de escritorio de la parte de layout de `xlangai/Jedi`, tras eliminar toda captura similar a una de OSWorld-G, y 8.000 sobre ventanas propias: 7.779 generadas por sus generadores y 221 grabadas de una maquina de prueba) y 12.256 filas de texto construidas mayoritariamente a partir de respuestas del propio modelo base, conservadas solo cuando pasaban una comprobacion ejecutable, con el objetivo de mantener las puntuaciones de codigo. La receta (`configs/gemma4-26b-lora-ep8.yaml`) fue una epoca, learning rate 1e-4 con schedule coseno, batch efectivo de 16 sobre cuatro GPU H200, secuencias de hasta 8.192 tokens, semilla 42, con una duracion aproximada de 75 minutos. La model card indica que ningun item de test esta en el fichero de entrenamiento y documenta las comprobaciones de solapamiento.

## Capacidades

- Grounding de interfaz grafica: dada una captura de escritorio y una instruccion, devuelve el punto a clicar como `{"x": N, "y": N}` en escala 0-1000.
- Entrada imagen-texto a texto (pipeline `image-text-to-text`), con imagenes procesadas a 1.120 soft tokens (`max_soft_tokens` del procesador) y hasta 48 tokens nuevos por respuesta.
- Generacion de codigo: el adaptador conserva las capacidades de codigo del modelo base (HumanEval 160/164, MBPP 401/500 a media fuerza).
- Razonamiento de formato corto: la model card reporta una prueba de razonamiento corta de 172 items (140 aciertos a media fuerza).
- Matematicas: en el split oficial completo de GSM8K (1.319 preguntas) el adaptador a media fuerza obtiene 1.264/1.319 (95,83%) frente a 1.256/1.319 (95,22%) del modelo base en ajustes equivalentes sobre la misma maquina.
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada (el modelo esta etiquetado solo como `en`).

## Casos de uso

- Automatizacion de escritorio y agentes GUI: el adaptador convierte una captura de pantalla y una instruccion ("pulsa el boton de guardar") en coordenadas exactas de clic, lo que permite a un agente automatizar tareas sobre aplicaciones de escritorio sin acceso al arbol de accesibilidad.
- Testing de interfaces y regresion visual: en pipelines de CI/CD, el modelo puede localizar controles concretos en capturas de cada build para verificar que botones, menus o campos siguen presentes y en la posicion esperada.
- Asistentes de accesibilidad: dado un screenshot y una orden hablada o escrita, el modelo indica donde clicar, lo que sirve como capa de interaccion para usuarios con dificultades motoras.
- Automatizacion de formularios y flujos internos: el adaptador puede senalar campos de entrada, botones de envio o desplegables en aplicaciones legacy sin API, reduciendo el trabajo manual repetitivo.
- Generacion de codigo asistida: el adaptador mantiene las puntuaciones de HumanEval (160/164) y MBPP (401/500) del modelo base, por lo que puede usarse en tareas de autocompletado y generacion de codigo en produccion.
- Resolucion de problemas matematicos de nivel escolar: con 95,83% en el split completo de GSM8K, es adecuado para tutoria automatizada o verificacion de ejercicios de primaria y secundaria.
- Evaluacion de modelos de grounding: el adaptador y su writeup sirven como referencia reproducible para comparar tecnicas de post-entrenamiento LoRA sobre modelos MoE multimodales.

## Benchmarks y rendimiento

Items correctos. Todos los modelos responden a los mismos prompts con decodificacion greedy en bfloat16, con 1.120 tokens por imagen.

| Test | Modelo base | Adaptador (media fuerza) | Adaptador a fuerza completa |
|---|---|---|---|
| OSWorld-G screen grounding, de 510, scorer de un comando | 269 | 315 | no ejecutado |
| OSWorld-G screen grounding, de 510, via vLLM | 253 | 302 | 297 |
| HumanEval, de 164 | 159 | 160 | 159 (a) |
| MBPP test split, de 500 | 414 | 401 | 407 (a) |
| Prueba de razonamiento corta, de 172 | 147 | 140 | 130 |
| Peticiones de programa respondidas con un programa que ejecuta, de 333 | 190 (a) | 218 | 231 (a) |
| GSM8K split oficial completo, de 1.319 | 1.256 (95,22%) | 1.264 (95,83%) | no disponible |

La fila de OSWorld-G con scorer de un comando proviene de `competition/eval_model.py` en maquina propia, tres ejecuciones por lado con la misma respuesta en cada item. Las cifras sin marca (a) se midieron en la misma maquina via vLLM. La marca (a) indica cifras de ejecuciones en la nube via transformers; en esa ruta el modelo base obtiene 249 y el adaptador a fuerza completa 299 en OSWorld-G, y 147 y 132 en la prueba de razonamiento. La model card advierte de que el mismo modelo puede variar hasta veinte items en OSWorld-G entre las tres rutas, por lo que hay que comparar dentro de cada fila. OSWorld-G aqui corresponde a los 510 items del fichero publicado, no a las 564 muestras del paper del benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. El modelo base tiene 26B parametros totales (4B activos), lo que en bfloat16 requiere aproximadamente 52 GB de pesos, y el adaptador anade 7,7 GB de tensores LoRA.
- GPU recomendadas: el entrenamiento se realizo sobre cuatro GPU H200. Para inferencia, el modelo base en bfloat16 requiere GPUs de gama alta (A100 80 GB, H100, H200) o cuantizacion.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada; depende de la cuantizacion aplicada al modelo base, que no se documenta.
- Opciones de despliegue: la model card documenta el merge con `scripts/after_training/merge_peft_adapters.py` de Halo o con `tools/merge_adapter.py` propio, seguido de carga con transformers. Tambien se reportan ejecuciones via vLLM. No se ha probado la carga con PEFT en solitario.
- Latencia y throughput: no disponible. La model card solo indica que el entrenamiento duro unos 75 minutos sobre cuatro H200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | OSWorld-G (510) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cmcdonough/halo-gemma-ft-release` (media fuerza) | 26B totales / 4B activos + LoRA | no disponible | 315 (scorer propio) / 302 (vLLM) | apache-2.0 | Hugging Face |
| `google/gemma-4-26B-A4B-it` (modelo base) | 26B totales / 4B activos | no disponible | 269 (scorer propio) / 253 (vLLM) | apache-2.0 | Hugging Face |
| Adaptador a fuerza completa (`mix4/checkpoint-1873`) | 26B totales / 4B activos + LoRA | no disponible | no ejecutado con scorer propio / 297 (vLLM) | apache-2.0 | Hugging Face |

No se dispone de datos de otros adaptadores de grounding de pantalla comparables en la informacion proporcionada.

## Limitaciones y advertencias

- A media fuerza el adaptador sigue por debajo del modelo base en la prueba de razonamiento corta (140 frente a 147 sobre 172) y en MBPP (401 frente a 414 sobre 500).
- Conserva solo parte de la ganancia del adaptador a fuerza completa en peticiones de programa (218 frente a 231 sobre 333).
- Cada mezcla se entreno una sola vez; no hay validacion cruzada de la receta.
- El modelo esta etiquetado unicamente como ingles (`en`); el comportamiento en otros idiomas no esta documentado.
- El adaptador no se ha probado cargandolo con PEFT en solitario; la model card solo documenta el merge con los scripts de Halo o propio.
- La varianza entre rutas de evaluacion es alta: hasta veinte items de diferencia en OSWorld-G entre scorer propio, vLLM y transformers para el mismo modelo.
- La licencia declarada es apache-2.0, pero la propia model card incluye la anotacion `# TO DECIDE: the base model is released under Apache-2.0`, lo que sugiere que la eleccion de licencia no estaba cerrada en el momento de la publicacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por terceros.
- La model card advierte de que una mezcla anterior tenia diez filas solapadas con un test propio (test retirado); este adaptador no depende de el, pero conviene revisar el writeup antes de reutilizar los datos.
- Riesgo de alucinacion en coordenadas: el modelo devuelve siempre un punto JSON aunque el control solicitado no exista en la captura; no se documenta ningun mecanismo de abstenccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cmcdonough/halo-gemma-ft-release
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Framework Halo: https://github.com/whitecircle/halo
- Working paper (writeup): https://huggingface.co/spaces/cmcdonough/halo-gemma-ft-writeup
- Dataset de entrenamiento: `cmcdonough/halo-gemma-ft-data` (referenciado en la model card)
- Dataset Jedi: https://huggingface.co/datasets/xlangai/Jedi
- Paper OSWorld-G (arxiv:2505.13227): https://arxiv.org/abs/2505.13227
- Paper HumanEval (arxiv:2108.07732): https://arxiv.org/abs/2108.07732
