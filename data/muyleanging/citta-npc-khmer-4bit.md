# muyleanging/Citta-NPC-Khmer-4bit

## Resumen

Citta-NPC-Khmer es un modelo de generacion de texto especializado en dialogos de NPC (personajes no jugables) para videojuegos de rol en jemer, desarrollado por el autor independiente muyleanging. Se construye como un ajuste fino mediante LoRA sobre Qwen2.5-1.5B-Instruct, fusionado en pesos completos y cuantizado a 4 bits para su ejecucion en dispositivos moviles Android e iOS. Su proposito es actuar como el "cerebro" de NPC dentro de una pila de voz en jemer completamente on-device, junto a un modelo ASR y varios modelos TTS del mismo autor.

El modelo resuelve un problema concreto: generar en cada turno un JSON estricto que combine texto de respuesta para sintesis de voz, una emocion entre ocho posibles y una accion de motor de juego entre once posibles, con el objetivo de que un motor de videojuego (Unity, Godot, Flutter) pueda ejecutar comportamiento de NPC sin infraestructura en la nube. Esta orientado a juegos moviles con interaccion por voz y a un contexto cultural jemer, incluyendo registros de habla casual, cortes y real.

La relevancia actual radica en su enfoque de despliegue: cuantizacion de 4 bits, formato MLX y compatibilidad con llama.cpp y ONNX Runtime GenAI, lo que lo situa en la categoria de modelos pequenos para inferencia local en movil. El repositorio ocupa 1,7 GB y la libreria declarada es MLX. El recuento de parametros no esta verificado en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | no disponible (recuento sin verificar) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (cuantizacion movil); se menciona tambien formato GGUF |
| Idiomas soportados | jemer (km), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only de la familia Qwen2.5. Sobre esa base se aplico un ajuste fino con LoRA usando la libreria MLX, tras lo cual los adaptadores se fusionaron en los pesos completos y el resultado se cuantizo a 4 bits para despliegue en movil. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO adicionales.

La innovacion destacable no esta en la arquitectura sino en el diseno de la tarea: el modelo se entrena para emitir en cada turno un esquema JSON estricto con los campos `reply`, `emotion`, `action` y `target`, lo que permite acoplar la generacion de lenguaje natural con la logica del motor de juego y con la sintesis de voz. Segun la model card, el entrenamiento incluye jemer hablado y mezcla de codigo jemer-ingles propia del ambito de los videojuegos, alineada con el modelo ASR del mismo autor para mejorar la robustez ante transcripciones imperfectas.

## Capacidades

- Generacion de dialogo de NPC en jemer con salida JSON estructurada por turno.
- Clasificacion de emocion en ocho categorias: neutral, happy, curious, angry, sad, fearful, proud y mysterious.
- Seleccion de accion de juego entre once opciones: none, offer_quest, complete_quest, open_shop, give_item, give_clue, heal_player, attack, flee, follow_player y end_dialogue.
- Identificacion de objetivo (`target`) para acciones sobre objetos o entidades del juego.
- Registros de habla diferenciados: casual, cortes y real (jemer historico de Angkor y jemer moderno).
- Robustez ante errores de ASR y mezcla de codigo jemer-ingles en contextos de gaming.
- Capacidades multilingues limitadas a jemer e ingles.
- No se documentan en la informacion disponible capacidades de vision, audio nativo, tool calling generico ni modo de razonamiento extendido.

## Casos de uso

- NPC con voz en juegos moviles: el modelo genera el texto de respuesta que se envia al TTS y, en el mismo JSON, la emocion que modula la prosodia, lo que permite conversaciones habladas sin conexion a servidores.
- Misiones y eventos dinamicos: la accion `offer_quest` o `complete_quest` junto con `target` permite al motor de juego disparar logica de mision directamente a partir del turno de dialogo, sin un sistema de intenciones separado.
- Comercio dentro del juego: la accion `open_shop` habilita que un NPC mercader abra su inventario cuando el jugador lo solicita de forma natural en jemer.
- Combate y huida por dialogo: las acciones `attack` y `flee` permiten que un NPC hostil reaccione a la conversacion, integrando el dialogo en el bucle de combate.
- Guia y pistas: la accion `give_clue` permite que un NPC proporcione informacion de progreso cuando el jugador la pide, con el objeto objetivo identificado en `target`.
- Prototipado rapido en Unity, Godot o Flutter: al ejecutarse via llama.cpp, ONNX Runtime GenAI o MLX en el propio dispositivo, el equipo puede iterar sobre el comportamiento de NPC sin desplegar backend.
- Preservacion cultural y localizacion: los registros de habla real y cortes permiten construir experiencias ambientadas en la historia de Angkor con un trato linguistico diferenciado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el repositorio ocupa 1,7 GB y los pesos estan cuantizados a 4 bits, lo que sugiere un consumo de memoria reducido, pero no se confirma en la informacion.
- GPU recomendadas: no se especifican; el objetivo declarado son dispositivos moviles Android e iOS, no GPU de escritorio.
- Compatibilidad con GPU de consumo: previsiblemente si, dado el tamano del modelo base y la cuantizacion a 4 bits, aunque no se aportan cifras confirmadas.
- Opciones de despliegue: llama.cpp, ONNX Runtime GenAI y MLX; se menciona formato GGUF ademas de safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Citta-NPC-Khmer-4bit | no disponible (base 1.5B) | no disponible | km, en | Apache 2.0 | NPC de RPG en jemer, salida JSON, on-device |
| Qwen2.5-1.5B-Instruct | 1.5B | no disponible en esta ficha | multilingue | Apache 2.0 | Instruct generalista, modelo base |
| Alternativas especializadas en NPC de juego | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de Citta-NPC-Khmer con alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo esta especializado en un dominio muy concreto (dialogo de NPC en jemer); su utilidad fuera de ese ambito es limitada.
- Riesgo de alucinacion en contenido narrativo y en la seleccion de acciones o targets inexistentes en el juego; conviene validar el JSON contra el esquema y el estado del motor.
- Cobertura linguistica restringida a jemer e ingles; no se garantiza calidad en otros idiomas.
- No se documentan sesgos conocidos en la informacion disponible, pero al derivar de un modelo generalista puede heredar sesgos de Qwen2.5.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en produccion.
- El recuento de parametros no esta verificado y no deben inferirse cifras de VRAM a partir del tamano del repositorio.
- La fecha de creacion indicada (2026-12-11) procede de los metadatos de Hugging Face y no se ha podido contrastar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muyleanging/Citta-NPC-Khmer-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- ASR jemer del mismo autor: https://huggingface.co/muyleanging/Sota-ASR-Khmer-26M-ONNX
- TTS jemer (Katha-Lite): https://huggingface.co/muyleanging/Katha-Lite-TTS-Khmer
- TTS jemer (VoxPocket v6): https://huggingface.co/muyleanging/VoxPocket-v6
