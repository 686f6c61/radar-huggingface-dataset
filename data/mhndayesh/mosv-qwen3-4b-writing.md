# mhndayesh/MoSV-Qwen3-4B-Writing

## Resumen

MoSV-Qwen3-4B-Writing es una variante experimental del modelo Qwen3-4B-Instruct-2507 desarrollada por el usuario independiente mhndayesh dentro del proyecto MoSV (Mixture of Steering Vectors). Se trata de un modelo de generacion de texto orientado a escritura creativa que mantiene congelados los pesos del modelo base e incorpora siete pequenos expertos de steering que se activan dinamicamente por token mediante un router de ocho clases (siete rutas creativas mas una ruta "none"). El modelo resuelve el problema de especializar un LLM en generacion creativa sin reentrenar el modelo base ni degradar sus capacidades generales, ya que la ruta "none" deja pasar las peticiones no creativas sin modificacion alguna.

La arquitectura MoSV no es un MoE clasico de pesos de feed-forward, sino un mecanismo de vectores de steering condicionados por token: cada experto es una red pequena con tres matrices de 128 x 2.560 en cada una de las capas 9, 18 y 27 del transformer base. El router decide, por token, que experto aplicar o si no aplicar ninguno. El modelo base Qwen3-4B-Instruct-2507 aporta 4.046.122.496 parametros y la ventana de contexto nativa de la familia Qwen3, mientras que los expertos anaden una sobrecarga minima.

Es relevante ahora como prueba de concepto de personalizacion ligera y modular de LLMs: demuestra que se puede orientar un modelo hacia siete subgeneros de escritura creativa (personajes, cuentos infantiles, poesia, ciencia ficcion, guion, narrativa general y worldbuilding) con un unico fichero GGUF de 4,3 GB, compatible con llama.cpp y LM Studio, sin sacrificar el comportamiento del modelo base en matematicas, codigo o conversacion cotidiana. La release es de investigacion, fechada el 6 de diciembre de 2026, con cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B-Instruct-2507) con Mixture of Steering Vectors (MoSV): expertos de steering en capas 9, 18 y 27 y router de 8 clases por token |
| Parametros totales | 4.046.122.496 (modelo base); los expertos anaden tres matrices de 128 x 2.560 por capa en tres capas |
| Parametros activos | No es MoE de feed-forward; el router activa un experto de steering por token, con ruta "none" que no anade nada |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-4B-Instruct-2507; la model card limita las escenas de guion a 4.096 tokens) |
| Tipos de cuantizacion | GGUF Q8_0 publicado; el runtime permite otras cuantizaciones GGUF, aunque no se documentan en la model card |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`MoSV-Qwen3-4B-Writing-Q8_0.gguf`); requiere runtime llama.cpp compatible con `hy_v3` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.046 millones de parametros, y lo mantiene completamente congelado. Sobre el se anaden siete expertos de steering, cada uno compuesto por tres matrices de 128 x 2.560 en cada una de las capas 9, 18 y 27, mas una ranura "none" inicializada a ceros que garantiza que las peticiones no creativas atraviesen el modelo base sin alteracion. Un router de ocho clases, entrenado de forma secuencial en RAM (L9, L18, L27) mediante la funcion `fit_sequential_in_ram` del modulo `mosv/router.py`, selecciona el experto por token. El entrenamiento del router uso 13.345 textos estratificados y se evaluo sobre 1.603 textos retenidos (1.560.093 tokens muestreados), con pesos de clase inversos a la frecuencia aplicados por separado a tokens de prompt y de respuesta (correccion F-14). Ademas, se aplico una cota de norma (correccion F-13) para evitar bucles generativos.

La innovacion tecnica principal es la separacion entre capacidades generales y especializacion creativa: en lugar de fine-tuning completo o LoRA, se aprenden pequenos vectores de steering condicionados por contexto que solo se aplican cuando el router detecta la intencion creativa. Los resultados de estabilidad generativa sin limite de tokens muestran que la version final con la cota de norma (F-13) alcanza 27/27 paradas naturales, cero bucles y cero preambulos de chat, frente a 22/27 paradas y 5 bucles en la primera version con expertos aislados sin cota. El modelo se entreno y verifico el 6 de diciembre de 2026 y se publica como release de investigacion.

## Capacidades

- Generacion de texto creativo en siete subgeneros: perfiles de personaje (con motivaciones, defectos y voz propia), cuentos infantiles (vocabulario y conflictos apropiados a la edad), poesia (respeto de saltos de linea, estrofas y rima, sin repeticiones desbocadas), ciencia ficcion (regla especulativa coherente dentro de la escena), guion corto (sluglines INT./EXT., accion en presente, cues de personaje separados), narrativa general (apertura directa sin preambulo, escenas dramatizadas, desenlace coherente) y worldbuilding (componentes concretos de escenario y reglas interconectadas).
- Generacion de texto general, matematicas, codigo, correos y conversacion cotidiana a traves de la ruta "none", que se comporta como el Qwen3-4B-Instruct-2507 original.
- Enrutamiento por token con router de ocho clases entrenado de forma supervisada sobre textos etiquetados por subgenero.
- Generacion de loglines y escenas cortas de guion (hasta 4.096 tokens segun la model card).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada; el modelo base Qwen3-Instruct-2507 tiene capacidades generales, pero la model card no documenta tool calling ni uso agentico.
- Capacidades multilingues: solo ingles declarado; el resto de idiomas no esta garantizado.
- Modo thinking: la model card indica que las pruebas se hicieron con thinking desactivado; no se documenta soporte de las etiquetas think en este modelo.

## Casos de uso

- Generacion de ficcion narrativa por capitulos: el experto "story" produce aperturas directas sin preambulo conversacional, escenas dramatizadas con dialogo y desenlaces coherentes, adecuado para autores que necesitan borradores de capitulos con continuidad.
- Creacion de personajes para juegos de rol o narrativa: el experto "character" genera perfiles estructurados con perspectiva distintiva, habitos concretos y contradicciones, util para guionistas y disenadores de narrativa interactiva.
- Cuentos infantiles personalizados: el experto "children" ajusta vocabulario y apuestas narrativas a la edad, con arco causa-efecto claro y final suave, apropiado para apps de cuentos bajo demanda o editoriales infantiles.
- Guiones cortos y loglines para video o cine: el experto "screenplay" respeta sluglines INT./EXT., accion observable en presente y cues de dialogo, lo que permite generar escenas listas para revision en formato estandar.
- Poesia y letras de canciones: el experto "poetry" preserva saltos de linea y forma estoquial, con imagenes y sonoridad deliberadas y sin repeticion descontrolada, util para generacion de versos en herramientas editoriales.
- Worldbuilding para novelas o videojuegos: el experto "worldbuilding" produce componentes de escenario concretos y reglas de magia o tecnologia interconectadas, sin la chachara de foro que suelen introducir los modelos genericos.
- Ciencia ficcion dura: el experto "scifi" mantiene una regla especulativa clara y consecuencias consistentes dentro de la escena, adecuado para relatos con premisa cientifica o tecnologica.
- Asistente general sin perdida de calidad: la ruta "none" permite usar el mismo fichero GGUF para matematicas, codigo o correo electronico, comportandose como Qwen3-4B-Instruct-2507 sin degradacion, lo que simplifica el despliegue de un unico modelo para multiples tareas.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K). Los datos disponibles son metricas internas del router y de estabilidad generativa.

Router secuencial de 8 clases (precision por capa, prompt / respuesta):

| Clase | Prompt L9 / L18 / L27 | Respuesta L9 / L18 / L27 |
|---|---|---|
| none | 82,9 / 85,4 / 85,5 % | 97,5 / 99,6 / 99,5 % |
| character | 96,4 / 100,0 / 92,1 % | 98,2 / 99,7 / 99,6 % |
| children | 76,1 / 98,3 / 98,3 % | 95,7 / 99,9 / 99,9 % |
| poetry | 93,5 / 93,6 / 95,8 % | 99,7 / 100,0 / 100,0 % |
| scifi | 85,0 / 87,9 / 94,1 % | 78,9 / 87,4 / 88,9 % |
| screenplay | 86,3 / 90,0 / 93,7 % | 94,5 / 99,2 / 99,6 % |
| story | 70,4 / 85,8 / 82,6 % | 84,1 / 91,1 / 88,4 % |
| worldbuilding | 94,8 / 98,2 / 97,8 % | 98,4 / 99,5 / 99,1 % |

Metricas agregadas del router: las tres capas coinciden en el mismo experto el 89,02 % de las veces y coinciden acertando el 87,88 %; no hay clases con precision inferior al 50 % en ninguna capa.

Estabilidad generativa sin limite de tokens (27 prompts diagnosticos, llama-server con Vulkan, temperatura 0,7, top_k 20, top_p 0,8, seed 42, thinking off):

| Checkpoint | Paradas naturales | Bucles | Preambulos de chat | Tokens medios (sin bucle) |
|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 plano (Q8_0) | 27 / 27 | 0 | 0 | 463,9 |
| Expertos aislados ronda 1 (sin cota) | 22 / 27 | 5 | 0 | 271,1 |
| Run conjunto 44,7k, router 8 clases (antes de F-13) | 25 / 27 | 2 | 0 | 258,9 |
| MoSV-Qwen3-4B-Writing (router 8 clases + cota F-13) | 27 / 27 | 0 | 0 | 429,2 |

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero publicado es Q8_0 de aproximadamente 4,3 GB; con overhead de contexto y KV cache, el consumo realista se situa en torno a 5-6 GB para contextos moderados. Las cuantizaciones de menor precision reduciran el requisito, aunque no se documentan en la model card.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM puede ejecutar el Q8_0; para mayor throughput y contexto largo se recomiendan RTX 4090, A100 o H100. El autor probo en llama-server con backend Vulkan.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090). En 6 GB puede requerir cuantizacion menor u offload parcial a CPU.
- Opciones de despliegue: llama.cpp (`llama-server`) con soporte `hy_v3` y flag `--jinja`; LM Studio con runtime llama.cpp compatible con `hy_v3`. vLLM, TGI y Ollama no estan documentados en la model card; Ollama podria funcionar si importa el GGUF, pero no se verifica.
- Parametros de muestreo recomendados por el autor: `temperature 0.7`, `top_k 20`, `top_p 0.8`, `min_p 0`, `repeat_penalty 1.0`, `presence_penalty 0`, `frequency_penalty 0`, `typical 1.0`, `xtc_probability 0`, `dry_multiplier 0`, `top_nsigma -1`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| MoSV-Qwen3-4B-Writing | 4.046 M (base congelada + expertos de steering) | No disponible (heredado de Qwen3-4B-Instruct-2507) | Escritura creativa en 7 subgeneros + ruta general | Apache 2.0 | GGUF Q8_0, llama.cpp / LM Studio |
| Qwen3-4B-Instruct-2507 (base) | 4.046 M | No disponible en esta ficha | Proposito general, instrucciones | Apache 2.0 | Safetensors, GGUF, multiples runtimes |
| Fine-tuning completo o LoRA de Qwen3-4B para escritura | 4.046 M + adaptadores | Igual que el base | Un unico estilo o subgenero por adaptador | Segun el autor | Safetensors / adaptadores PEFT |
| Modelos creativos de mayor tamano (p. ej. familia Mistral o Llama de 7-8B) | 7.000-8.000 M | Variable | Proposito general con calidad creativa superior por escala | Variable | Multiples |

La comparativa con alternativas de la misma categoria es limitada porque la model card no proporciona resultados frente a otros modelos creativos. La ventaja diferencial de MoSV es la modularidad: un unico fichero GGUF cubre siete subgeneros y conserva el comportamiento general del base, frente a la practica habitual de un adaptador LoRA por estilo.

## Limitaciones y advertencias

- Release de investigacion con cero descargas y cero likes en el momento de la consulta; no hay validacion independiente de las metricas declaradas.
- Solo soporta ingles de forma declarada; el rendimiento en castellano u otros idiomas no esta garantizado y probablemente degrade.
- El router comete errores: la clase "story" tiene precision de prompt del 70,4 % en la capa 9 y la clase "scifi" baja al 78,9 % en tokens de respuesta en la capa 9; en esos casos se aplicara un experto distinto al deseado.
- Las tres capas coinciden en el mismo experto solo el 89,02 % de las veces, lo que implica un 10,98 % de desacuerdo interno entre capas.
- Riesgo de alucinacion: no se documenta ninguna evaluacion de factualidad; al ser un modelo orientado a ficcion, la propension a inventar datos es alta y no debe usarse como fuente factica.
- Riesgo de bucles generativos si se elimina la cota de norma F-13 o si se modifica el muestreo recomendado; la model card insiste en los parametros exactos de generacion.
- Requiere un runtime llama.cpp con soporte `hy_v3`; runtimes sin esa extension no cargaran correctamente los expertos de steering.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3-4B-Instruct-2507 conviene revisar tambien las condiciones del modelo base.
- El limite de 4.096 tokens para escenas de guion es una restriccion practica declarada por el autor, no una garantia del modelo.
- No se documentan capacidades de tool calling, agentes ni vision; no deben asumirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mhndayesh/MoSV-Qwen3-4B-Writing
- Repositorio GitHub del proyecto MoSV: https://github.com/mhndayesh/MoSV-Mixture-of-Steering-Vectors
- Resultados de escritura (JSON): https://github.com/mhndayesh/MoSV-Mixture-of-Steering-Vectors/blob/main/results/writing_qwen3_4b.json
- Documento de correcciones bloqueadas (F-13, F-14): https://github.com/mhndayesh/MoSV-Mixture-of-Steering-Vectors/blob/main/docs/LOCKED_FIXES.md
- Coleccion MoSV en Hugging Face: https://huggingface.co/collections/mhndayesh/mosv-mixture-of-steering-vectors-models-6b0741f6d2a1ae60f85f3dbb
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
