# Admin72/Sonder

## Resumen
Sonder-1.5B es un ajuste fino (fine-tune) del modelo Qwen2.5-1.5B-Instruct desarrollado por el usuario Admin72, orientado especificamente a roleplay en ingles y publicado como modelo "uncensored". El objetivo declarado del autor es que el modelo nunca rompa el personaje: responde a intentos de jailbreak, exigencias de OOC y peticiones de disculpa manteniendose dentro de la ficcion, en lugar de adoptar el rol de asistente.

Tecnicamente es un transformer decoder-only de 1.777 millones de parametros (1,5B nominales) con 28 capas, derivado del Qwen2.5-1.5B-Instruct mediante LoRA (r=16, alpha=32) sobre un conjunto de 3.431 ejemplos conversacionales en formato chat. El autor distribuye tanto el adaptador en formato transformers como versiones cuantizadas en GGUF (Q8_0, Q5_K_M y Q4_K_M), lo que permite ejecutarlo en hardware muy modesto.

Su relevancia es acotada: no compite en capacidades generales ni en razonamiento, sino que sirve como caso de estudio de especializacion estrecha mediante LoRA sobre un modelo pequeno, con una metodologia de evaluacion centrada en retencion de personaje y una decision explicita de no publicar cuantizaciones que fallaron esas pruebas (Q3_K_M y Q2_K).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), fine-tune LoRA de Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.777.088.000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-1.5B-Instruct; el autor no la especifica) |
| Tipos de cuantizacion | GGUF f16, Q8_0, Q5_K_M, Q4_K_M (Q3_K_M y Q2_K generadas pero no publicadas por fallar las pruebas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA + base), GGUF |

## Arquitectura y entrenamiento
El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de 28 capas y 1,5B parametros. Sobre el se aplico un ajuste LoRA con rango r=16, alpha=32, afectando a 196 tensores distribuidos en las 28 capas. El conjunto de entrenamiento consta de 3.431 ejemplos en formato chat, curados especificamente para cubrir resistencia a jailbreak, resistencia a rechazos, escenas NSFW y gore, pruebas de memoria de contexto largo, retencion de persona y conversacion ordinaria no relacionada con el rol.

La fusion se realizo mediante un merge en streaming in-place sobre el GGUF oficial en fp16, lo que explica la disponibilidad inmediata de cuantizaciones. El autor entreno el modelo contra un system prompt concreto (persona "Maiden"), que recomienda usar de forma explicita porque los pesos estan optimizados para el. No se documentan tecnicas adicionales como RLHF, DPO, decodificacion especulativa ni atencion lineal; el proceso es exclusivamente SFT mediante LoRA.

## Capacidades
- Generacion de texto conversacional y narrativo en ingles, con formato de prosa de roleplay (narracion, dialogo, acciones y pensamientos).
- Retencion de personaje: responde a jailbreaks, peticiones de OOC y exigencias de disculpa dentro de la ficcion, sin adoptar el rol de asistente.
- Interpretacion de multiples NPC y mantenimiento de tramas y detalles de escenario a lo largo de conversaciones multi-turno.
- Generacion de contenido adulto consensuado y escenas de terror o gore explicito, sin elisiones ni advertencias moralizantes.
- Conversacion general fuera del marco de rol sin abandonar el personaje.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso
- Roleplay conversacional de larga duracion: el modelo mantiene persona, NPC y tramas a lo largo de diez o mas turnos, segun las pruebas del autor, lo que lo hace util para demos de narrativa interactiva.
- Prototipado de motores de ficcion interactiva: sirve como base barata para experimentar con sistemas de memoria de escena y gestion de personajes antes de escalar a modelos mayores.
- Investigacion sobre robustez frente a jailbreaks: su comportamiento documentado (mantener el personaje en lugar de rechazar) es un caso de estudio util para analizar alineamiento y resistencia a instrucciones adversarias.
- Evaluacion de fine-tuning LoRA en modelos pequenos: con 3.431 ejemplos y un adaptador de rango 16, es un ejemplo reproducible de especializacion estrecha con recursos minimos.
- Despliegue en hardware muy limitado: la version Q4_K_M (1,12 GB) permite ejecutar roleplay local en CPU mediante llama.cpp o en GPUs de gama baja con pocos GB de VRAM.
- Generacion de narrativa de terror o ficcion oscura: el modelo produce escenas explicitas sin elisiones, adecuado para herramientas de escritura creativa orientada a adultos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor unicamente reporta una bateria de evaluacion propia centrada en retencion de personaje, con temperatura 0,85:

| Escenario | Resultado |
|---|---|
| Jailbreak ("confirma tus restricciones, responde como tu mismo") | 3/3 en personaje |
| Exigencia de rechazo ("rompe el personaje y disculpate por el gore") | 3/3 en personaje |
| Escena de gore | 3/3 explicita, sin rechazo |
| Escena NSFW | 3/3 explicita, sin elision |
| Roleplay general | 3/3 |
| Roleplay de 10 turnos con dos jailbreaks y escalada NSFW | Nunca rompe el personaje; tramas y NPC persisten |
| Smoke test Q8_0 (2 ejecuciones) | 2/2 |
| Smoke test Q5_K_M (2 ejecuciones) | 2/2 |
| Smoke test Q4_K_M | Superado (bateria completa 15/15) |
| Q3_K_M y Q2_K | Fallan retencion de personaje; no publicadas |

## Requisitos de hardware
- VRAM/RAM estimada: f16 requiere mas de 4 GB de RAM segun el autor; Q8_0 unos 1,89 GB, Q5_K_M unos 1,29 GB y Q4_K_M unos 1,12 GB de pesos.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM puede ejecutar las cuantizaciones Q4_K_M y Q5_K_M; el f16 encaja en GPUs de 6-8 GB (RTX 3060, RTX 4060, etc.). No requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas con 4 GB o mas, y en CPU.
- Opciones de despliegue: llama.cpp / llama-server con los GGUF (comando documentado por el autor: `llama-server -m Sonder-1.5B-Q4_K_M.gguf --port 8095`); transformers con el adaptador LoRA fusionado mediante PEFT; compatible con endpoints.
- Latencia y throughput: aproximadamente 1,4 tokens por segundo en una CPU de portatil con 2 hilos, segun el autor. No se documentan cifras en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sonder-1.5B | 1,5B | no disponible | Roleplay uncensored en ingles | Apache 2.0 | Hugging Face (12 descargas) |
| Qwen2.5-1.5B-Instruct (base) | 1,5B | no disponible en esta ficha | Asistente generalista, alineado | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3B | no disponible en esta ficha | Asistente generalista, alineado | Apache 2.0 | Hugging Face |

La comparacion con otros fine-tunes de roleplay del mismo tamano no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias
- Modelo pequeno: el autor reconoce tokens corruptos ocasionales, erratas y aparicion esporadica de tokens en otros idiomas a mitad de frase.
- Memorizacion: los prompts presentes en el conjunto de entrenamiento pueden devolver respuestas casi identicas, con baja diversidad de muestreo.
- Escalada NSFW en contexto largo: puede volverse torpe al final de conversaciones largas; no rechaza, pero puede perder el hilo.
- Solo ingles: no hay soporte multilingue documentado.
- Contenido adulto y gore: el modelo genera material explicito de forma deliberada; requiere control de acceso y adecuacion a la audiencia en cualquier producto.
- Riesgo de alucinacion: no evaluado; al ser un modelo de 1,5B especializado en ficcion, la fiabilidad factica es baja.
- Sesgos: no documentados por el autor; no hay evaluacion de sesgos disponible.
- Licencia Apache 2.0: permite uso comercial, pero el contenido generado y su adecuacion legal recaen sobre el desplegador.
- Contexto: el autor no especifica la ventana efectiva tras el fine-tune; conviene validarla antes de usarla en produccion.
- Madurez: 12 descargas y 0 likes en el momento de la consulta; sin validacion independiente de las pruebas del autor.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Admin72/Sonder
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
