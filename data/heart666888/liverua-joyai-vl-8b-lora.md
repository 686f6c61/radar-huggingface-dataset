# heart666888/LiveRUA-JoyAI-VL-8B-LoRA

## Resumen

LiveRUA-JoyAI-VL-8B-LoRA es un adaptador LoRA (PEFT) sobre el modelo base jdopensource/JoyAI-VL-Interaction (8B), desarrollado por investigadores de la Hong Kong University of Science and Technology (Guangzhou) y OneRobotics. Su proposito es actuar como "Streaming Monitor" en tiempo real dentro del framework asincrono de tres bucles de LiveRUA, un sistema orientado a agentes roboticos que interactuan fisicamente con el entorno (robot-use agents).

El adaptador convierte el modelo base en un monitor que procesa una ventana visual rodante de 8 fotogramas (4 segundos de horizonte visual) junto con telemetria cinematica compacta y habla humana en directo, y emite decisiones nativas de tres vias: silencio, respuesta conversacional full-duplex o preemption semantica con guia de replanificacion. Corre a 2 Hz (85-100 ms por paso) junto a un planificador turn-based congelado, sin modificarlo.

Es relevante porque demuestra que un adaptador entrenado unicamente con 1.883 clips simulados de LIBERO (sin frames de robot real ni de RoboDojo) transfiere zero-shot a planificadores, simuladores, morfologias y hardware fisico distintos, con tasas de falsos positivos de preemption de 0,00% en varios entornos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language Model (ViT congelado + proyector multimodal congelado + LoRA sobre transformer) |
| Parametros totales | 8,85B (modelo base 8B) |
| Parametros activos | No aplica (no es MoE); 87,3M entrenables (0,99%) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de vLLM usa max-model-len 32768) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (se menciona verificacion bilingue EN+ZH en el shadow check fisico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre jdopensource/JoyAI-VL-Interaction (8B), un modelo vision-language de tipo image-text-to-text. La torre de vision (ViT) y el proyector multimodal permanecen congelados; solo se entrenan modulos LoRA con rango 32, alpha 64 y dropout 0,05 sobre las proyecciones q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. En total, 87,3M de parametros entrenables sobre 8,85B (0,99%).

El entrenamiento se realizo exclusivamente con 1.883 clips simulados multi-fase de LIBERO, con un curriculum de 14 slots que equilibra 6 slots no interrumpibles de transporte y conversacion. El entrenamiento completo duro aproximadamente 25 minutos en una sola GPU. No se usaron frames de RoboDojo ni de robot real. La innovacion tecnica principal es el diseno de monitorizacion continua a 2 Hz con ventana visual rodante de W = 8 fotogramas (4 s, acotada a un maximo de 8 imagenes por peticion) que combina senal visual, telemetria [EXEC_STATE] y habla en vivo para emitir decisiones de tres vias: silencio, respuesta full-duplex o preemption semantica con guia de replanificacion hacia el planificador congelado.

## Capacidades

- Generacion de texto y razonamiento multimodal image-text-to-text.
- Monitorizacion en streaming a 2 Hz con ventana visual rodante de 8 fotogramas (4 s de horizonte).
- Decisiones de tres vias: silencio, respuesta conversacional full-duplex y preemption semantica.
- Respuesta conversacional full-duplex sin interrumpir la ejecucion del brazo robotico.
- Preemption semantica con guia concisa de replanificacion dirigida a un planificador turn-based congelado.
- Soporte de interrupcion por habla humana en tiempo real (recall de parada verbal del 100% en LIBERO-Live).
- Operacion bilingue EN+ZH verificada en pruebas fisicas (shadow check).
- Integracion con vLLM mediante LoRA dinamica y con PEFT + Transformers.
- Capacidad de transferencia zero-shot entre planificadores (9B y 27B), simuladores (LIBERO, RoboDojo, Isaac Sim) y hardware fisico (manipulador 6-DoF de sobremesa).

## Casos de uso

- Monitorizacion de ejecucion robotica en tiempo real: el adaptador se ejecuta a 2 Hz junto a un planificador congelado y decide en cada tick si debe callar, responder o interrumpir, lo que permite supervision continua sin modificar el planificador existente.
- Interaccion full-duplex con operarios humanos: durante la ejecucion de una tarea, el modelo responde a comentarios casuales del operario (100% de tasa de respuesta en LIBERO-Live) sin detener ni interrumpir el brazo robotico.
- Parada de seguridad por habla: el monitor detecta ordenes verbales de parada con recall del 100% y activa una retencion suave con bloqueo de pinza y amortiguacion de velocidad en el primer token de preemption no negado (latencia de disparo de 156,8 ms, TTFT de 132 ms).
- Replanificacion semantica en entornos cambiantes: cuando el objetivo se desplaza o cambia, el adaptador emite guia de replanificacion concisa al planificador; en LIBERO-Live con planificador 27B se alcanzo un 62,5% de exito en target shift frente al 40% de la linea base turn-based.
- Supervision de manipulacion de doble brazo en simulacion: en RoboDojo (42/42 tareas) el adaptador logro 100% de recall de parada y chat en replay offline con 0,73% de FPR estatico y latencia mediana de 76,1 ms.
- Despliegue en hardware fisico de sobremesa: en un manipulador 6-DoF fisico el adaptador mantuvo 0/211 ticks limpios con FPR de 0,00% y respuestas en chino a mitad de movimiento con latencias de 286-288 ms.
- Integracion en pipelines de robotica con vLLM: el ejemplo de despliegue con --enable-lora y --max-lora-rank 64 permite servir el adaptador junto al modelo base en un unico servidor OpenAI-compatible.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| LIBERO-Live (40 tareas, Fast-RUA-9B-SFT, 2 Hz) | 45,0% target shift (87,5% recall); 100,0% recall de parada verbal; 100,0% chat reply (0,0% FPR por tick); 17,5% 3D goal switch (vs. 5,0% Binary-Stop+Fwd; limite 22,5% Oracle+Sem); 0/2.855 = 0,00% FPR en 6 escenarios |
| Plug-and-Play Scaling (40 tareas, Fast-RUA-27B-RL, sin reentrenamiento) | 90,0% estatico; 62,5% target shift (+22,5 pts vs. Turn-Based, p = 0,035); 55,0% 3D goal switch (+17,5 pts vs. 37,5% Binary-Stop+Fwd; limite 62,5% Oracle+Sem); 0/2.298 = 0,00% FPR (0/5.153 combinado con 9B) |
| Zero-Shot Dual-Arm RoboDojo (42/42 tareas) | Replay offline (378 streams): 100,0% stop recall (42/42), 100,0% chat reply (42/42), 0,73% FPR estatico, 76,1 ms mediana (p50). Isaac Sim 5.1 en bucle cerrado (168 eps, 2 Hz, RT_TRIGGER_STEP=12): 100,0% recall y chat en 40/40 episodios alcanzados (95,2% global), 0,70% FPR global (24/3.427). Shift fisico de 12 cm (N=12): 12/12 = 100,0% recall con 0,00% FPR (153,5 ms) |
| Zero-Shot manipulador fisico 6-DoF de sobremesa | 0/211 = 0,00% ticks limpios (0/10 shadow check bilingue EN+ZH + 0/158 Trials 1-4 en bucle cerrado con respuestas en chino a mitad de movimiento de 286-288 ms + 0/43 trial de parada por primer token); disparo de preemption en primer token a 156,8 ms (TTFT 132 ms) con retencion suave sin objetos caidos |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base es de 8B; en bfloat16 requiere aproximadamente 16-17 GB de VRAM para pesos, mas cache KV. El adaptador LoRA anade 87,3M de parametros entrenables (menos de 1% adicional).
- GPU recomendadas: A100, H100 o GPUs con al menos 24 GB de VRAM para inferencia en bfloat16 sin cuantizar. El despliegue de ejemplo con vLLM usa --gpu-memory-utilization 0.85.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) en bfloat16; en GPUs de 16 GB seria necesario cuantizar (no se proporcionan datos de cuantizacion en la informacion disponible).
- Opciones de despliegue: vLLM con --enable-lora y --max-lora-rank 64 (recomendado para monitorizacion en tiempo real a 2 Hz); PEFT + Transformers con AutoModelForImageTextToText y PeftModel.
- Latencia y throughput: 85-100 ms por paso a 2 Hz; TTFT de 132 ms; latencia de disparo de preemption de 156,8 ms en hardware fisico; latencia mediana (p50) de 76,1 ms en replay offline de RoboDojo.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El modelo base jdopensource/JoyAI-VL-Interaction (8B) es la referencia directa, pero no se aportan datos comparativos de otros adaptadores o modelos de monitorizacion robotica.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LiveRUA-JoyAI-VL-8B-LoRA | 87,3M entrenables / 8,85B base | No disponible | Apache 2.0 | Hugging Face (55 descargas, 1 like) |
| jdopensource/JoyAI-VL-Interaction | 8B | No disponible | No disponible | Hugging Face (modelo base) |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no se documenta; el modelo esta disenado para emitir decisiones acotadas (silencio, respuesta, preemption) pero no se aportan evaluaciones de alucinacion.
- Limitaciones de contexto o idioma: los idiomas soportados no estan disponibles; solo se verifica comportamiento bilingue EN+ZH en el shadow check fisico. La ventana visual esta estrictamente acotada a 8 imagenes por peticion (4 s de horizonte).
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial con attribution. El modelo base tiene su propia licencia (no disponible en la informacion proporcionada) que debe verificarse antes de uso comercial.
- Caveats para produccion: el adaptador fue entrenado solo con 1.883 clips simulados de LIBERO; la transferencia zero-shot a otros entornos se ha validado en un numero limitado de pruebas (42 tareas RoboDojo, 12 trials de shift fisico, 211 ticks fisicos). El modelo requiere un planificador externo (Frozen RUA Planner) para la replanificacion real; el adaptador solo emite guia semantica. El despliegue recomendado es vLLM con LoRA dinamica; el rendimiento en otros backends no esta documentado. El repositorio tiene 55 descargas y 1 like, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heart666888/LiveRUA-JoyAI-VL-8B-LoRA
- Modelo base: https://huggingface.co/jdopensource/JoyAI-VL-Interaction
- Repositorio de codigo: https://github.com/boss-server-ops/LiveRUA
- Paper: no disponible en la informacion proporcionada (se cita el titulo "LiveRUA: Towards Real-Time, Physically Interactive Robot-Use Agents")
