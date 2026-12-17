# heart666888/LiveRUA-JoyAI-VL-8B-LoRA

## Resumen

LiveRUA-JoyAI-VL-8B-LoRA es un adaptador LoRA publicado por heart666888 sobre el modelo vision-lenguaje JoyAI-VL-Interaction (8B) de jdopensource. Su proposito es convertir el modelo base en un monitor de ejecucion en tiempo real ("System 1") para agentes roboticos basados en el uso de robots (Robot-Use Agents), dentro del proyecto LiveRUA: Beyond Turn-Based Robot-Use Agents. El adaptador se ejecuta a 2 Hz (85-100 ms por paso) junto a un planificador turn-based sin modificar ("System 2") y emite decisiones nativas de tres vias: silencio, respuesta conversacional full-duplex o preemption semantica con guia de replanificacion.

La relevancia del adaptador radica en que anade percepcion continua, interaccion full-duplex e interrumpibilidad a agentes roboticos que de otro modo solo operan por turnos. Se entrena exclusivamente con 1.883 clips simulados de LIBERO (sin frames reales ni de RoboDojo) y, segun la model card, transfiere zero-shot a distintos planificadores, morfologias y hardware fisico. El adaptador ocupa 0.4 GB y entrena solo 87,3M de parametros sobre 8,85B (0,99%), con la torre de vision y el proyector multimodal congelados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo vision-lenguaje (base JoyAI-VL-Interaction) con adaptador LoRA sobre capas de atencion y MLP; ViT y proyector multimodal congelados |
| Parametros totales | 8,85B (modelo base); adaptador LoRA: 87,3M entrenables (0,99%) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en el ejemplo de despliegue con vLLM (`--max-model-len 32768`); el modelo base no especifica contexto propio en la informacion disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible en metadatos; la model card reporta chat bilingue ingles y chino en pruebas fisicas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); libreria `peft` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base `jdopensource/JoyAI-VL-Interaction` (8B), un modelo image-text-to-text. La torre de vision (ViT) y el proyector multimodal permanecen congelados; solo se entrenan modulos LoRA en `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`, con rango `r=32`, `alpha=64` y `dropout=0.05`. El adaptador consume una ventana visual rodante de `W=8` frames (4 segundos de horizonte visual) a 2 Hz, junto con un estado de ejecucion compacto y habla humana en vivo.

El entrenamiento se realizo con 1.883 clips simulados multi-fase de LIBERO, con un curriculum de 14 slots que equilibra 6 slots no interrumpibles (transporte y chat) frente a 8 slots de perturbacion accionable. Segun la model card, el entrenamiento completo requirio aproximadamente 25 minutos en una sola GPU, sin frames de RoboDojo ni de robot real. La innovacion principal es la salida de tres vias que permite al agente decidir entre silencio, respuesta conversacional o preemption semantica con parada suave que preserva el gripper en el primer token de preemption.

## Capacidades

- Monitorizacion de ejecucion en tiempo real a 2 Hz (85-100 ms por paso) con ventana visual rodante de 8 frames.
- Decisiones de tres vias: silencio (`</silence>`), respuesta full-duplex (`</response> <reply>`) y preemption semantica (`</response> <ack> </delegation> [PREEMPT:reason] <guidance>`).
- Interaccion full-duplex: responde a comentarios humanos casuales sin pausar ni interrumpir el brazo robotico.
- Preemption semantica con parada suave que preserva el gripper y guia de replanificacion para el planificador System 2.
- Percepcion visual multimodal mediante el modelo base JoyAI-VL-Interaction.
- Chat bilingue ingles y chino en pruebas fisicas segun la model card.
- Integracion plug-and-play con planificadores turn-based sin modificar (Fast-RUA-9B-SFT, Fast-RUA-27B-RL).
- Transferencia zero-shot a morfologias dual-arm y manipulador fisico 6-DoF.

## Casos de uso

- Monitorizacion de agentes roboticos en tiempo real: el adaptador se ejecuta a 2 Hz junto a un planificador turn-based y detecta cambios de objetivo o instrucciones verbales mientras el robot ejecuta, permitiendo interrumpir la tarea antes de completarla.
- Interaccion conversacional durante tareas roboticas: responde a comentarios humanos en pleno transporte de objetos (286-288 ms en pruebas fisicas bilingues) sin pausar el brazo, adecuado para entornos colaborativos humano-robot.
- Preemption semantica en manipulacion de objetos: ante una orden de parada o cambio de objetivo, dispara una parada suave que preserva el gripper (156,8 ms end-to-end en manipulador 6-DoF fisico), evitando caidas de objetos.
- Replanificacion de tareas en entornos simulados: en LIBERO-Live y RoboDojo, el adaptador pasa guia de replanificacion concisa al planificador System 2 tras detectar perturbaciones, con 100% de recall en deteccion de cambios de objetivo en RoboDojo offline.
- Despliegue en simulacion Isaac Sim: integrado en bucle cerrado a 2 Hz con 168 episodios y 0,70% de falsos paros, util para validar agentes roboticos antes de pasar a hardware.
- Evaluacion de robustez de planificadores: al ser plug-and-play, permite medir el impacto de la interrupcion en tiempo real sobre planificadores existentes (por ejemplo, +22,5 puntos en cambio repentino de objetivo con Fast-RUA-27B-RL) sin reentrenar.
- Investigacion en agentes embodied: sirve como componente System 1 reutilizable para estudiar percepcion continua y ejecucion interrumpible en agentes de uso de robots.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| LIBERO-Live (40 tareas, Fast-RUA-9B-SFT) | 45,0% cambio repentino de objetivo (87,5% recall); 100% recall de parada verbal; 100% respuesta de chat; 17,5% cambio de objetivo 3D (3,5x Oracle); 0/2.855 = 0,00% falsos paros |
| Plug-and-Play Scaling (40 tareas, Fast-RUA-27B-RL, sin reentrenar) | 90,0% estatico; 62,5% cambio repentino de objetivo (+22,5 puntos vs. Turn-Based, p=0,035); 55,0% cambio de objetivo 3D (2,2x Oracle 27B, p=0,0018); 0/2.298 = 0,00% falsos paros |
| Zero-Shot Dual-Arm RoboDojo (42/42 tareas) | Offline (378 streams): 100% recall (42/42), 100% respuesta de chat (42/42), 76,1 ms latencia mediana. Isaac Sim 5.1 en bucle cerrado (168 episodios a 2 Hz): 100% recall y chat (40/40 disparados), 0,70% falsos paros globales (24/3.427 pasos) |
| Zero-Shot manipulador fisico 6-DoF de sobremesa | 0,00% falsos paros en todos los ensayos en bucle cerrado; 286-288 ms chat bilingue (ingles y chino) a mitad de transporte sin pausar; 156,8 ms parada suave en el primer token de preemption (132 ms time-to-first-token) sin objetos caidos |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 8B y el adaptador LoRA ocupa 0,4 GB. En bfloat16 el modelo base ronda los 16-18 GB de VRAM, y con cuantizacion de 4 bits podria reducirse a unos 5-6 GB (estimacion orientativa, no confirmada en la informacion disponible).
- GPU recomendadas: no disponible. El ejemplo de despliegue con vLLM usa `--gpu-memory-utilization 0.85` y `--max-model-len 32768`, lo que sugiere GPU con al menos 24 GB para contexto completo en bfloat16.
- Cabe en consumer GPU: no confirmado; con cuantizacion de 4 bits seria plausible en RTX 4090 (24 GB), pero no hay datos en la informacion proporcionada.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 64 --lora-modules`, y PEFT + Transformers (`PeftModel.from_pretrained` sobre `AutoModelForImageTextToText`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 85-100 ms por paso a 2 Hz; 76,1 ms de latencia mediana en RoboDojo offline; 156,8 ms end-to-end en parada suave fisica; 286-288 ms en chat bilingue fisico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LiveRUA-JoyAI-VL-8B-LoRA | 8,85B base + 87,3M LoRA | 32.768 tokens (despliegue vLLM) | Monitor streaming System 1 para agentes roboticos | Apache 2.0 | Hugging Face (PEFT) |
| JoyAI-VL-Interaction (base) | 8B | No disponible | Vision-lenguaje image-text-to-text | No disponible | Hugging Face |
| Fast-RUA-9B-SFT (planificador citado) | 9B | No disponible | Planificador turn-based para Robot-Use Agents | No disponible | No disponible en la informacion |
| Fast-RUA-27B-RL (planificador citado) | 27B | No disponible | Planificador turn-based para Robot-Use Agents | No disponible | No disponible en la informacion |

## Limitaciones y advertencias

- Entrenado solo con 1.883 clips simulados de LIBERO; la generalizacion a tareas fuera de esa distribucion no esta verificada en la informacion disponible.
- Los resultados zero-shot en RoboDojo y en hardware fisico son los reportados por los autores en la model card; no hay evaluacion independiente.
- Tasa de falsos paros no nula en Isaac Sim en bucle cerrado (0,70%, 24/3.427 pasos), aunque 0,00% en LIBERO-Live y en el manipulador fisico.
- El adaptador depende del modelo base `jdopensource/JoyAI-VL-Interaction`; no es un modelo autonomo y requiere descargar el base.
- Idiomas soportados no declarados en metadatos; el chat bilingue ingles-chino se reporta solo en pruebas fisicas.
- No hay datos de sesgos, alucinacion ni cuantizacion en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto de investigacion reciente (creado en diciembre de 2026) sin validacion comunitaria.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base tiene licencia no disponible en la informacion proporcionada, lo que puede condicionar el uso en produccion.
- Requiere integracion con un planificador System 2 externo; no sustituye al agente completo.

## Enlaces

- Hugging Face: https://huggingface.co/heart666888/LiveRUA-JoyAI-VL-8B-LoRA
- Modelo base: https://huggingface.co/jdopensource/JoyAI-VL-Interaction
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper y repositorio del proyecto LiveRUA: no disponible en la informacion proporcionada.
