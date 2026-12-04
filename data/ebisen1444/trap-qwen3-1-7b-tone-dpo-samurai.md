# ebisen1444/trap-qwen3-1.7b-tone-dpo-samurai

## Resumen

`ebisen1444/trap-qwen3-1.7b-tone-dpo-samurai` es un adaptador LoRA/QLoRA de ajuste fino por preferencias (DPO con variante RPO) construido sobre el modelo base Qwen/Qwen3-1.7B-Base. Lo desarrolla el usuario ebisen1444 en el contexto de un taller denominado "traP QLoRA Workshop" y su objetivo es muy concreto: imponer un registro de habla en japones con tono de samurai (武士口調) a un modelo pequeno de 1.700 millones de parametros. No es un modelo de proposito general, sino una pieza de un pipeline de estilizacion por etapas (primero SFT, despues DPO/RPO) orientada a un unico idioma y a una unica persona estilistica.

El adaptador parte del checkpoint intermedio `trap-qwen3-1.7b-tone-sft` y se entrena con RPO combinando dos funciones de perdida (sigmoid y sft con pesos 1.0 y 3.0) sobre 250 pares de preferencia, donde la respuesta elegida siempre es la version en tono samurai y la rechazada la version estandar. El repositorio ocupa solo 0,2 GB, coherente con un adaptador PEFT y no con pesos completos.

Su relevancia es limitada pero ilustrativa: demuestra un flujo de trabajo reproducible de alineacion estilistica con Unsloth y TRL sobre una GPU de consumo (Tesla T4), con evaluacion cuantitativa propia (benchmark de 15 casos y conjunto held-out de 12). Es util como referencia metodologica para quien quiera replicar ajustes de tono en modelos pequenos, no como sustituto de un modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/QLoRA (PEFT) sobre transformer decoder-only Qwen3-1.7B-Base |
| Parametros totales | 1.700 millones en el modelo base; el adaptador anade un numero no especificado de parametros entrenables |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | MAX_LENGTH de entrenamiento de 640 tokens (MAX_PROMPT_LENGTH 320); la ventana nativa del base Qwen3-1.7B no se detalla en la informacion disponible |
| Tipos de cuantizacion | no disponible para el adaptador; el base Qwen3 admite cuantizaciones estandar (GGUF, AWQ, GPTQ) pero no se confirma compatibilidad de este adaptador con todas ellas |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen3-1.7B-Base, un transformer decoder-only de la familia Qwen3. El entrenamiento se realiza en dos etapas: una SFT previa (checkpoint `trap-qwen3-1.7b-tone-sft`) y una segunda etapa de optimizacion por preferencias con RPO, una variante de DPO implementada en TRL que combina la perdida sigmoide clasica con una perdida SFT adicional. Los hiperparametros documentados son `loss_type=["sigmoid", "sft"]`, `loss_weights=[1.0, 3.0]`, `lr=1.2e-4`, `beta=0.20`, 75 pasos, `MAX_LENGTH=640` y `MAX_PROMPT_LENGTH=320`.

El dataset de preferencias contiene 250 pares (160 de dominio general y 90 de un dominio abreviado como "CS", presumiblemente informatica o ciencia de la computacion), donde la respuesta elegida es la version con tono samurai y la rechazada la version estandar. El entrenamiento se ejecuto con Unsloth y TRL sobre una Tesla T4. No se especifica el numero de tokens de entrenamiento ni la composicion detallada del corpus base; la informacion disponible no va mas alla de lo anterior.

## Capacidades

- Generacion de texto en japones con un registro estilistico concreto (tono samurai), aplicado sobre las capacidades heredadas de Qwen3-1.7B-Base.
- Conversacion multi-turno de formato corto, limitada por el contexto de entrenamiento de 640 tokens.
- Respuesta a instrucciones generales y a tareas del dominio "CS" dentro del estilo aprendido, segun el benchmark propio del autor.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documenta vision, audio ni modo de razonamiento extendido (thinking mode).
- Capacidad multilingue limitada al japones segun la etiqueta de idioma del repositorio.

## Casos de uso

- Prototipado de personajes conversacionales en japones: el adaptador permite dotar a un chatbot de un registro arcaico y marcial sin reentrenar el modelo base, util para demos de videojuegos o narrativa interactiva.
- Investigacion sobre alineacion estilistica: sirve como caso reproducible de DPO/RPO con pares elegido/rechazado para estudiar como se impone un tono sin degradar la coherencia, dado que el autor publica hiperparametros y resultados.
- Docencia y talleres de QLoRA: el flujo completo (SFT + DPO con Unsloth y TRL sobre T4) es replicable en una GPU de consumo, lo que lo hace adecuado para material formativo.
- Generacion de dialogos para localizacion o doblaje: puede producir lineas con registro samurai para pruebas de guion antes de la revision humana.
- Evaluacion comparativa de metodos de preferencia: al estar construido con RPO y documentar perdidas y pesos, permite contrastar RPO frente a DPO estandar en tareas de estilo.
- Filtrado y aumentacion de datos: puede reescribir frases estandar en registro samurai para ampliar corpus estilisticos pequenos, siempre con revision posterior.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| CS Benchmark 15 / Persona | 8/15 (53,3 %) |
| Desglose TM | 4/5 |
| Desglose SKI | 2/5 |
| Desglose Hamming | 2/5 |
| Tasa de parada EOS | 15/15 |
| Marcadores CS (media) | 4,00 |
| Marcadores Gen (media) | 1,67 |
| Tiempo de evaluacion | 309,3 s en Tesla T4 |
| Held-out Eval 12 | 12/12 paradas limpias con `<|endoftext|>`; 3/6 casos CS resueltos en persona |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las metricas anteriores son evaluaciones internas del autor sobre sus propios conjuntos.

## Requisitos de hardware

- VRAM estimada: el adaptador en si ocupa unos 0,2 GB; el modelo base de 1.700 millones en fp16 requiere aproximadamente 3,4 GB, y en cuantizacion de 4 bits alrededor de 1,2-1,5 GB.
- GPU recomendadas: cualquier GPU con 8 GB o mas para el base en fp16; una Tesla T4 (16 GB) es suficiente, como demuestra la evaluacion del autor.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores; en 4 bits incluso en GPUs de 6-8 GB.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el base Qwen3-1.7B y fusionar o aplicar el adaptador con la libreria `peft`; es compatible con vLLM y TGI tras fusionar los pesos, y con llama.cpp/Ollama solo si se convierte a GGUF, lo cual no se documenta.
- Latencia y throughput: no disponible; el unico dato temporal es la evaluacion completa de 15 casos en 309,3 s sobre T4, que incluye generacion de multiples respuestas y no permite derivar throughput fiable.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| trap-qwen3-1.7b-tone-dpo-samurai | 1,7 B (base) + adaptador | 640 tokens de entrenamiento | Estilizacion por DPO/RPO en japones | Apache 2.0 | Hugging Face, 19 descargas |
| Qwen/Qwen3-1.7B-Base | 1,7 B | ventana nativa de Qwen3 (no detallada aqui) | Modelo base generalista | Apache 2.0 | Hugging Face, ampliamente usado |
| trap-qwen3-1.7b-tone-sft | 1,7 B (base) + adaptador | 640 tokens de entrenamiento | Etapa SFT previa del mismo pipeline | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparables entre estos modelos en la informacion proporcionada; la comparacion se limita a parametros, contexto de entrenamiento y licencia.

## Limitaciones y advertencias

- El adaptador solo declara soporte de japones; su uso en castellano u otros idiomas producira resultados degradados.
- La ventana de entrenamiento de 640 tokens limita las conversaciones y documentos largos; prompts por encima de ese tamano pueden provocar truncamientos o perdida de coherencia.
- Riesgo de alucinacion heredado del base Qwen3-1.7B, agravado por el sesgo estilistico: el tono samurai puede enmascarar respuestas incorrectas con una apariencia de seguridad.
- El benchmark propio del autor es muy pequeno (15 y 12 casos) y no ha sido validado externamente; la tasa de exito del 53,3 % en persona indica que el estilo no se aplica de forma fiable en todos los casos.
- No se documentan evaluaciones de sesgo, toxicidad ni seguridad; el registro samurai puede incluir connotaciones historicas y de genero que conviene revisar antes de un uso publico.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3-1.7B-Base conviene verificar las condiciones del modelo base y de los datos de preferencia, que no se detallan.
- El repositorio tiene muy poca traccion (19 descargas, 0 likes) y no ha pasado por revision de la comunidad; no es recomendable para produccion sin una evaluacion propia.
- No se confirma compatibilidad con formatos GGUF ni con herramientas de inferencia fuera de PEFT; el despliegue requiere pasos adicionales de fusion de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ebisen1444/trap-qwen3-1.7b-tone-dpo-samurai
- Checkpoint SFT previo: https://huggingface.co/ebisen1444/trap-qwen3-1.7b-tone-sft
- Dataset de preferencias: https://huggingface.co/datasets/ebisen1444/trap-qwen3-1.7b-tone-data
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
