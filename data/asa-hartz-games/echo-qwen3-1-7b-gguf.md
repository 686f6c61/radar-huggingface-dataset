# Asa-Hartz-Games/Echo-Qwen3-1.7B-GGUF

## Resumen

Echo-Qwen3-1.7B-GGUF es un ajuste fino con LoRA del modelo Qwen3-1.7B de Qwen, cuantizado en formato GGUF (Q4_K_M) y publicado por Asa-Hartz-Games. Sirve a dos propositos concretos dentro del ecosistema de Asa Hartz Games: encarnar la persona de Laf (un gnomo de jardin de LAF AI Studios) en conversacion, y actuar como Dungeon Master en Echo Dungeon, un juego de mazmorras controlado por voz y disenado para jugadores ciegos.

El modelo esta pensado para ejecutarse en el navegador con la libreria wllama 2.3.7 (WASI/WebAssembly), lo que justifica tanto el tamano reducido (1.720.574.976 parametros completos, repositorio de 1.1 GB) como la cuantizacion Q4_K_M. En el caso de Echo Dungeon, el juego conserva toda la logica numerica y las reglas, y el modelo solo genera las lineas narrativas del Dungeon Master a partir de una tarjeta de estado breve.

Su relevancia radica en el nicho de accesibilidad: un LLM pequeno, con licencia Apache 2.0, capaz de correr en dispositivo final (on-device, navegador) y de dar cobertura narrativa a un juego accesible por voz sin depender de una API remota.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3-1.7B, ajuste fino LoRA) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer de 1.7 mil millones de parametros, y se obtiene mediante un ajuste fino con LoRA, segun indica la model card. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, la duracion del entrenamiento ni si se aplico RLHF o DPO.

La innovacion practica del artefacto es su orientacion a ejecucion en navegador: se distribuye unicamente en GGUF Q4_K_M para cargarse con wllama 2.3.7. El diseno funcional separa responsabilidades: el juego Echo Dungeon mantiene las reglas y los numeros, y el modelo recibe el system prompt "You are the Dungeon Master of Echo Dungeon." junto a una tarjeta de estado corta para generar solo el texto del Dungeon Master. En modo persona, el mismo modelo responde como Laf. La model card menciona etiquetas think, pero no se detallan los parametros de razonamiento ni de decodificacion.

## Capacidades

- Generacion de texto conversacional multi-turno para interpretar la persona de Laf.
- Generacion narrativa de rol como Dungeon Master a partir de una tarjeta de estado del juego.
- Integracion con voz mediante el juego (entrada de voz) y salida textual interpretada por el motor de Echo Dungeon.
- Ejecucion on-device en el navegador mediante wllama 2.3.7.
- Cuantizacion Q4_K_M para reducir el uso de memoria en cliente.
- Soporte de etiquetas think heredado de Qwen3: no disponible en el contenido de la model card mas alla de su mencion.
- Multilingue, tool calling y function calling: no disponibles en la informacion proporcionada.

## Casos de uso

- Campana de rol asistida en navegador (Echo Dungeon): el modelo recibe la tarjeta de estado y genera las lineas del Dungeon Master; el motor del juego aplica reglas, dados y numeros, por lo que el LLM no necesita fiabilidad numerica.
- Juego accesible para personas ciegas: la combinacion de control por voz y respuestas breves en texto permite que un lector de pantalla o sintetizador de voz narre las respuestas del Dungeon Master sin salir del navegador.
- Asistente con persona de marca (Laf): chatbots o gadgets de LAF AI Studios que mantengan la voz del personaje en conversaciones cotidianas con un modelo de 1.7B ejecutado en cliente.
- Demo web offline: prototipos de juegos o asistentes que deben funcionar sin backend ni claves de API, cargando el GGUF Q4_K_M en el navegador con wllama.
- Pruebas de generacion de dialogos de juego: los desarrolladores pueden generar lineas de PNJ con el system prompt del Dungeon Master para revision o inclusion manual en el juego.
- Entorno educativo y de accesibilidad en dispositivos modestos: la carga de 1.1 GB de repositorio y la cuantizacion Q4_K_M permiten experimentar con LLM en equipos sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con pesos Q4_K_M de un modelo de 1.72B y un repositorio de 1.1 GB, la inferencia cabe en un ordenador portatil sin GPU dedicada; en GPU, se estima un consumo de 2 a 4 GB con contexto moderado (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: para un modelo de este tamano no se exigen A100 ni H100; funciona en CPU y en GPU consumer.
- Compatibilidad consumer: si, en cualquier GPU consumer (por ejemplo RTX 3060, RTX 4060 o integrada Radeon/Arc) y tambien en CPU.
- Despliegue: wllama 2.3.7 en navegador (caso de uso declarado), llama.cpp y Ollama como opciones habituales para GGUF; vLLM y TGI no soportan GGUF directamente.
- Latencia y throughput: no disponibles. En modo navegador dependera de WASM/WebGPU y del dispositivo cliente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Formato |
|---|---|---|---|---|---|
| Echo-Qwen3-1.7B-GGUF | 1.720.574.976 | No disponible | Apache 2.0 | Hugging Face (GGUF Q4_K_M) | GGUF |
| Qwen/Qwen3-1.7B | 1.7B | No disponible en esta ficha | Apache 2.0 | Hugging Face | safetensors y derivados |
| Gemma 3 1B | No disponible en esta ficha | No disponible | No disponible | Hugging Face | No disponible |
| Llama 3.2 1B | No disponible en esta ficha | No disponible | No disponible | Hugging Face | No disponible |

Comparado con su modelo base, Echo-Qwen3-1.7B-GGUF no gana capacidades generales: cambia el comportamiento mediante LoRA para dos tareas concretas (persona Laf y Dungeon Master) y renuncia a safetensors para distribuir solo GGUF Q4_K_M. Frente a otros modelos de 1B, la diferencia es de proposito: esta ficha esta orientada a juegos accesibles por voz en navegador.

## Limitaciones y advertencias

- Al estar ajustado para dos personas/modos concretos, su rendimiento fuera de esos contextos sera inferior al del Qwen3-1.7B original; no reutilizarlo como chat generalista sin evaluacion previa.
- La model card no detalla la composicion del dataset de ajuste, los idiomas soportados ni el contexto; no hay garantia documentada de cobertura multilingue.
- Riesgo de alucinacion: aunque Echo Dungeon mantiene reglas y numeros en el juego, el texto generado puede contradecir detalles del estado si la tarjeta de estado es ambigua o demasiado larga.
- No hay benchmarks publicados; cualquier decision de produccion debe basarse en pruebas propias.
- Descargas 0 y likes 0 en el momento de la consulta: el repositorio no tiene validacion de la comunidad.
- La carga del GGUF en wllama 2.3.7 depende del soporte WASM/WebGPU del navegador del usuario; no se especifican requisitos minimos de hardware.
- Licencia Apache 2.0: permite uso comercial y modificacion, con obligacion de conservar avisos de copyright y licencia; el modelo base Qwen/Qwen3-1.7B tambien es Apache 2.0 segun la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Asa-Hartz-Games/Echo-Qwen3-1.7B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Libreria wllama (mencionada en la model card, v2.3.7): no se proporciona enlace en la informacion disponible
- LAF AI Studios y Echo Dungeon: no se proporcionan enlaces en la informacion disponible
