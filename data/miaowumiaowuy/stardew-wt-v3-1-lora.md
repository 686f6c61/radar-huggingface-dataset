# MiaoWuMiaoWuy/stardew-wt-v3.1-lora

## Resumen

Stardew WT v3.1 es un adaptador LoRA desarrollado por MiaoWuMiaoWuy sobre el modelo base Qwen/Qwen3-1.7B. No es un modelo conversacional generalista, sino un componente especializado de "semantic grounding" para un agente jugador de Stardew Valley: recibe una tarea de alto nivel ("ir a minar cobre", "regar los cultivos") junto con el estado del jugador y un índice compacto del mundo, y devuelve un JSON estricto con el destino exacto (mapa y tile), una estrategia de movimiento y una primitiva de llegada (chop_tree, water_crops, interact, fish, sleep).

El modelo no decide que hacer; esa responsabilidad recae en el agente principal. Su funcion es traducir intenciones abstractas a acciones ejecutables y verificables dentro del juego, delegando la validacion final a la aplicacion. Esta separacion de responsabilidades lo hace util en arquitecturas de agentes donde se necesita determinismo y formato estructurado en la capa de ejecucion.

Con 34.865.152 parametros en el adaptador (r=32, alpha=64) y un repo de 0,3 GB, se distribuye en safetensors y GGUF para llama.cpp. Su relevancia actual radica en ser un ejemplo de adaptacion eficiente de un modelo pequeno (1.7B) a un dominio cerrado con requisitos estrictos de formato y validacion, sin necesidad de entrenar un modelo desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder (Qwen3-1.7B) |
| Parametros totales | 34.865.152 (adaptador LoRA); el modelo base Qwen3-1.7B no se incluye en el repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (valor recomendado en el ejemplo de llama.cpp; el modelo base soporta mas) |
| Tipos de cuantizacion | GGUF Q8_0 recomendado para el modelo base; el adaptador se distribuye en safetensors y GGUF |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 (heredada de Qwen/Qwen3-1.7B) |
| Formato de pesos | safetensors (adapter_model.safetensors) y GGUF (wt31-lora.gguf) |

## Arquitectura y entrenamiento

El adaptador se entrena como LoRA con r=32 y alpha=64 sobre Qwen/Qwen3-1.7B, un transformer decoder de 1.7B parametros. El entrenamiento se realizo sobre 36.000 ejemplos sinteticos de grounding, es decir, pares de entrada (intencion de macro paso, estado del jugador, indice del mundo y objetos cercanos) y salida (JSON estricto con destino, estrategia de movimiento y primitiva de llegada). No se menciona el uso de RLHF ni DPO; el objetivo es imitar el formato y las restricciones del validador de la aplicacion.

La innovacion tecnica principal no esta en la arquitectura, sino en el diseno del pipeline: el modelo genera JSON estricto y la aplicacion rechaza mapas, coordenadas, entidades o herramientas invalidas en lugar de reescribirlas silenciosamente. Esto convierte al modelo en una capa de traduccion determinista dentro de un agente mayor, con validacion externa obligatoria. No se documentan tecnicas como decodificacion especulativa o attention linear.

## Capacidades

- Generacion de JSON estricto con destino (mapa y tile), estrategia de movimiento y primitiva de llegada.
- Traduccion de tareas de alto nivel a acciones concretas del juego (chop_tree, water_crops, interact, fish, sleep).
- Interpretacion del estado del jugador (mapa, posicion, energia, inventario).
- Uso de un indice compacto del mundo (tiendas, entradas de mina, horarios de NPC, puntos de pesca).
- Razonamiento sobre objetos y entidades cercanas para seleccionar destino y primitiva.
- Soporte de idiomas chino e ingles en las entradas.
- No soporta tool calling generico ni function calling fuera del esquema JSON definido por la aplicacion.
- No es un modelo conversacional ni de razonamiento multi-paso autonomo; el agente principal decide los macro pasos.

## Casos de uso

- Agente jugador de Stardew Valley: el modelo recibe "ve a minar cobre" y devuelve el mapa, el tile y la primitiva de llegada, permitiendo que el agente principal ejecute la accion sin calcular coordenadas manualmente.
- Automatizacion de tareas de rutina: para "regar los cultivos", el modelo selecciona el tile correcto y la primitiva water_crops, reduciendo la logica de navegacion en el codigo del agente.
- Navegacion a puntos de interes: dado un indice del mundo con tiendas y entradas de mina, el modelo resuelve el destino y la estrategia de movimiento para llegar a ellos.
- Interaccion con NPC y objetos: el modelo devuelve la primitiva interact con la entidad correcta, integrable en un bucle de agente que gestiona dialogos y horarios.
- Pesca y recoleccion: traduce "ir a pescar" a un punto de pesca valido y la primitiva fish, usando el indice de puntos de pesca disponible.
- Descanso y gestion de energia: el modelo puede devolver la primitiva sleep con el destino adecuado cuando el estado del jugador lo requiere.
- Prototipado de agentes en entornos cerrados: sirve como ejemplo de adaptacion LoRA de un modelo de 1.7B a un dominio con formato estricto y validacion externa, reutilizable en otros juegos o simuladores.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| JSON valido | 100% |
| Pasa el validador estricto de la aplicacion | 99,5% |
| Sigue una pista de destino explicita | 98,5% |
| Conjunto de evaluacion | 5.424 ejemplos held-out |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA es pequeno (34,8M parametros), pero requiere cargar el modelo base Qwen3-1.7B. En Q8_0, el modelo base ocupa aproximadamente 1,8 GB; en FP16, unos 3,4 GB. Con overhead de contexto y runtime, se recomienda al menos 4-6 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas (RTX 3060, RTX 4060, RTX 4090) puede ejecutar el modelo base en Q8_0 o FP16. Para despliegue en servidor, A100 o H100 no son necesarias dado el tamano.
- Cabe en GPU consumer: si, en GPUs con 6 GB o mas de VRAM.
- Opciones de despliegue: Transformers + PEFT, llama.cpp con llama-server y el LoRA GGUF, y potencialmente Ollama si se importa el GGUF con el adaptador.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El contexto recomendado es de 4096 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stardew WT v3.1 (este) | 34,8M (adaptador) sobre Qwen3-1.7B | 4096 (recomendado) | Grounding de acciones para Stardew Valley | apache-2.0 | Hugging Face |
| Qwen/Qwen3-1.7B | 1,7B | no disponible | Modelo base generalista | apache-2.0 | Hugging Face |
| Stardew MD v3 (mismo autor) | no disponible | no disponible | Navegacion para el mismo agente | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada. La comparativa se limita a parametros, contexto, enfoque y licencia.

## Limitaciones y advertencias

- Cubre unicamente el mundo estandar de un jugador; cabanas multijugador, chat y logica de grupo las gestiona la aplicacion, no el modelo.
- Un pequeno numero de salidas (variantes de mapa no vistas y tiles fuera de limites) es rechazado por el validador y escalado al agente principal.
- No se ha probado con otros idiomas ni otras versiones del juego.
- No es un modelo conversacional ni toma decisiones de alto nivel; usarlo fuera de su esquema JSON produce resultados no validos.
- Riesgo de alucinacion en mapas o entidades no vistas durante el entrenamiento; la validacion externa es obligatoria.
- La licencia apache-2.0 se hereda del modelo base Qwen3-1.7B; revisar LICENSE y NOTICE para uso comercial.
- El repo no incluye los pesos del modelo base; es necesario descargarlos y cuantizarlos por separado.
- Sesgos conocidos: no documentados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MiaoWuMiaoWuy/stardew-wt-v3.1-lora
- Modelo de navegacion (MD v3): https://huggingface.co/MiaoWuMiaoWuy/stardew-md-v3
- Modelo base Qwen/Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
