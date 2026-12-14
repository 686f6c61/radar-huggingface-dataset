# deryana/nekopara-qwen2.5-7b

## Resumen

NEKOPARA Multi-Persona Chat es un adaptador QLoRA sobre Qwen 2.5 7B Instruct, desarrollado por el usuario deryana como proyecto de fan no oficial, que permite interpretar a los ocho personajes principales de la franquicia NEKOPARA (Chocola, Vanilla, Azuki, Maple, Cinnamon, Coconut, Shigure y Fraise) mediante un prompt de sistema que selecciona personaje e idioma. Cada respuesta comienza con una etiqueta de emocion entre siete posibles, pensada para que una aplicacion pueda accionar la expresion de un avatar o el estilo de una voz TTS.

La version v4 del adaptador esta orientada explicitamente a la memoria conversacional: incorpora 80 conversaciones escritas a mano en las que el usuario menciona un hecho y el personaje lo recupera uno o dos turnos despues. Segun la model card, esta capacidad de recuperacion mejora entre dos y tres veces respecto a la v2, y en una comparacion ciega asistida por IA la v4 gana el 61,7 % de los enfrentamientos.

El modelo no es un modelo base nuevo: es un adaptador PEFT de rango 16 entrenado con Unsloth QLoRA en 4 bits sobre Qwen 2.5 7B Instruct, con un GGUF fusionado en cuantizacion Q4_K_M para despliegue local. Su interes practico es acotado: sirve como referencia de fine-tuning de personajes con etiquetado emocional y evaluacion de memoria multi-turno, no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen 2.5) con adaptador LoRA/QLoRA |
| Parametros totales | No disponible (el modelo base es Qwen 2.5 7B; la cifra exacta no se declara) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens en el Modelfile de Ollama (no disponible el maximo del modelo base en esta ficha) |
| Tipos de cuantizacion | QLoRA 4-bit en entrenamiento; GGUF Q4_K_M para inferencia; adaptador PEFT en safetensors |
| Idiomas soportados | Japones, ingles e indonesio (este ultimo funciona via prompts `.id`, aunque el entrenamiento fue JA/EN) |
| Licencia | Other: uso personal y de investigacion no comercial |
| Formato de pesos | safetensors (adaptador PEFT, 162 MB) y GGUF (fusionado, 4,7 GB) |

## Arquitectura y entrenamiento

El adaptador se aplica a un Qwen 2.5 7B Instruct cuantizado en 4 bits con Unsloth. El LoRA tiene rango 16, alpha 16, dropout 0 y se aplica a todas las proyecciones de atencion y MLP. El entrenamiento consistio en 2 epocas con learning rate 2e-4, scheduler coseno, batch efectivo de 8, longitud maxima de 1024 tokens y calculo de perdida solo sobre los turnos del asistente. Se ejecuto en una Google Colab Tesla T4 en 24 minutos.

El conjunto de datos consta de 908 conversaciones de entrenamiento y 60 de validacion, repartidas entre 8 personajes y los idiomas JA/EN. Incluye 678 conversaciones de la v2 (guion del juego y material escrito a mano), 46 conversaciones adicionales del guion y 80 conversaciones de "memoria" escritas a mano y multiplicadas por JA/EN. El 43 % de los datos son multi-turno. La perdida de validacion evoluciono de 2,08 a 1,99, con el mejor punto en el paso 114 (aproximadamente una epoca). El dataset no se publica por derivar del guion del juego.

La innovacion tecnica destacable no esta en la arquitectura sino en el formato de salida: cada respuesta empieza obligatoriamente con una de siete etiquetas de emocion (`NEUTRAL`, `HAPPY`, `SHY`, `SAD`, `ANGRY`, `CURIOUS`, `SURPRISED`), lo que facilita el acoplamiento con sistemas de avatar o sintesis de voz. La v4 refuerza ademas los patrones de recuperacion de hechos a corto plazo dentro de la conversacion.

## Capacidades

- Generacion de texto conversacional con rol de personaje fijo, seleccionable mediante prompt de sistema.
- Interpretacion de ocho personajes distintos con registros y tratamientos diferenciados entre ellos.
- Etiquetado emocional al inicio de cada respuesta, con siete categorias.
- Memoria conversacional a corto plazo: recupera hechos mencionados uno o dos turnos antes.
- Consistencia relacional entre personajes (por ejemplo, el tratamiento que un personaje usa para otro).
- Multilinguee en japones e ingles; el indonesio funciona a partir de los prompts especificos aunque no se entreno de forma nativa.
- No dispone de tool calling, function calling, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Chatbot de personaje para videojuegos o visual novels: el modelo mantiene el rol con un prompt de sistema y devuelve una etiqueta de emocion que el motor puede mapear a una animacion de sprite.
- Avatar virtual con TTS: la etiqueta emocional inicial permite seleccionar el estilo de voz en un pipeline de sintesis, combinable con el repositorio de voces emparejadas del mismo autor.
- Demostracion de fine-tuning de personajes: sirve como caso de estudio reproducible de QLoRA con Unsloth sobre un modelo de 7B en hardware consumer.
- Prototipado de sistemas de memoria conversacional: las conversaciones de memoria y el conjunto de evaluacion permiten medir la recuperacion de hechos a corto plazo en un dialogo multi-turno.
- Asistente de rol en japones para practica de conversacion: el modelo responde en JA con registro de personaje y frases de una a tres oraciones.
- Evaluacion de metodologias de comparacion ciega: el autor publica el protocolo y los resultados, util como referencia para disenar evaluaciones de modelos de rol.
- Integracion local en Ollama para pruebas de latencia en GPU de 8 GB, por ejemplo en un equipo de escritorio con RX 6600.

## Benchmarks y rendimiento

Resultados de la evaluacion del autor. El conjunto de contexto tiene 12 items de memoria y 6 de relacion, ejecutados para los 8 personajes (144 respuestas por idioma).

| Metrica | chat v2 JA / EN / ID | chat v4 JA / EN / ID |
|---|---|---|
| memory_ok | 25,0 / 27,1 / 42,7 | 60,4 / 72,9 / 76,0 |
| relation_ok | 100 / 100 / 94,4 | 97,1 / 100 / 92,0 |
| address_ok | 98,6 / 99,3 / 95,8 | 97,9 / 100 / 97,2 |

Dialogo de juego no visto en entrenamiento (38 conversaciones por idioma, media ± desviacion tipica sobre 3 semillas):

| Modelo | Precision emocional JA | EN | Frases 1-3 JA / EN |
|---|---|---|---|
| qwen2.5:7b sin fine-tune (1 semilla) | 34,2 | 26,3 | 86,8 / 78,9 |
| chat v2 | 49,1 ± 9,2 | 47,4 ± 2,7 | 93,9 / 95,6 |
| chat v4 | 49,1 ± 4,0 | 43,0 ± 8,5 | 98,3 / 97,4 |

Comparacion ciega contra v2 (60 pares en ingles e indonesio, orden aleatorizado, evaluacion asistida por IA):

| Ambito | Victorias v4 | Empates | Victorias v2 |
|---|---|---|---|
| Total | 31 | 12 | 17 |
| Items de memoria | 19 | 11 | 4 |
| Items de relacion | 10 | 1 | 6 |
| Lineas de guion no vistas | 2 | 0 | 7 |

Tasa de victoria de la v4: 61,7 % contando empates como medio punto. En velocidad, el autor reporta unos 18 tok/s de generacion con el modelo cabiendo entero en una GPU de 8 GB.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5-6 GB para el GGUF Q4_K_M (4,7 GB de pesos mas overhead de contexto); el autor confirma que cabe en 8 GB.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RX 6600, RTX 3060 Ti, RTX 4060); sin datos publicados para A100 o H100, aunque el modelo cabe holgadamente.
- Cabe en GPU consumer: si, con cuantizacion Q4_K_M.
- Opciones de despliegue: Ollama con el Modelfile incluido; llama.cpp para el GGUF; vLLM o TGI requeririan fusionar el adaptador con el modelo base en precision completa o FP16, no documentado por el autor.
- Latencia y throughput: unos 18 tok/s en AMD RX 6600 8 GB con Vulkan y Ollama 0.33. La variante de 3B del mismo autor es aproximadamente 3 veces mas rapida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nekopara-qwen2.5-7b (v4) | 7B (base) + LoRA r16 | 2048 en Modelfile | Rol multi-personaje con etiquetas de emocion | Other, solo uso personal/no comercial | HF, GGUF y Ollama |
| nekopara-qwen2.5-3b (mismo autor) | 3B (base) | No disponible | Mismo enfoque, menor tamano | Other | HF |
| Qwen2.5 7B Instruct (base) | 7B | No disponible en esta ficha | Asistente general | Licencia de Qwen | HF |
| chat v2 (misma familia) | 7B (base) + LoRA | 2048 | Version anterior, sin memoria reforzada | Other | HF, revision `v2` |

## Limitaciones y advertencias

- Licencia restrictiva: uso personal y de investigacion no comercial unicamente; prohibida la venta, redistribucion comercial o monetizacion del modelo o sus salidas.
- Los personajes, nombres y marcas pertenecen a NEKO WORKs / Sekai Project; es un proyecto de fan no oficial sin vinculacion con los titulares.
- El dataset de entrenamiento no se publica por derivar del guion del juego, lo que impide auditar la composicion real de los datos.
- La precision emocional en ingles baja de 47,4 (v2) a 43,0 (v4) con mayor varianza (± 8,5), y en lineas de guion no vistas la v4 pierde frente a la v2 (2 victorias frente a 7).
- El indonesio no forma parte del entrenamiento declarado; su rendimiento depende de los prompts `.id` y de la transferencia desde JA/EN.
- Ventana de contexto efectiva de 2048 tokens en la configuracion de Ollama; no apta para conversaciones muy largas ni documentos extensos.
- Riesgo de alucinacion en hechos externos al guion y de deriva de personaje fuera de las condiciones de muestreo recomendadas (temperatura 0,7, top_p 0,9, repeat_penalty 1,1).
- La evaluacion la realizo el propio autor con asistencia de IA en el juicio de la comparacion ciega, sin validacion independiente.
- No soporta tool calling, agentes, vision ni audio; no debe emplearse como modelo de proposito general en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/deryana/nekopara-qwen2.5-7b
- Revision v2: https://huggingface.co/deryana/nekopara-qwen2.5-7b/tree/v2
- Variante de 3B: https://huggingface.co/deryana/nekopara-qwen2.5-3b
- Repositorio de datasets, evaluacion y entrenamiento: https://github.com/deriana/nekopara-datasets-builder
- Voces TTS emparejadas: https://huggingface.co/deryana/nekopara-gpt-sovits
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct-bnb-4bit
