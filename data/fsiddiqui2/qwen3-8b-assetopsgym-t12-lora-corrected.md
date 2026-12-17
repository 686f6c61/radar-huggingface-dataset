# fsiddiqui2/qwen3-8b-assetopsgym-t12-lora-corrected

## Resumen

`fsiddiqui2/qwen3-8b-assetopsgym-t12-lora-corrected` es un adaptador LoRA sobre el modelo base Qwen3-8B, desarrollado por el usuario fsiddiqui2, orientado a la gestion de mantenimiento predictivo de un chiller simulado dentro del entorno AssetOpsGym. El adaptador imita a un experto programado que monitoriza el equipo mediante llamadas a herramientas (tool calling) durante episodios de 60 dias y emite ordenes de mantenimiento antes de que se produzca un fallo.

Su relevancia radica en que corrige el principal defecto de su predecesor (`qwen3-8b-assetopsgym-t12-lora`), que solo habia visto episodios perfectos del experto y obtenia una puntuacion equivalente a no hacer nada (-0.11). Esta version incorpora una ronda de entrenamiento estilo DAgger con 94 episodios en los que ya se habia cometido un error, elevando la puntuacion media a 0.77 sobre 50 episodios (frente a 0.85 del experto imitado y -0.10 del Qwen3-8B base).

Se trata de un adaptador de investigacion muy especializado, con LoRA de rango 16 (unos 0.2 GB en el repositorio), entrenado en una unica ejecucion sobre una A100 80 GB, y disenado exclusivamente para las herramientas y prompts de este gimnasio de simulacion, no para equipamiento real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3-8B; r=16, alpha=32, dropout=0.05 en todas las proyecciones de atencion y MLP |
| Parametros totales | No disponible (adaptador LoRA sobre Qwen3-8B de 8B; el repo ocupa 0.2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens (requerido para los episodios) |
| Tipos de cuantizacion | No disponible (el adaptador se sirve junto al modelo base; cuantizaciones del base no especificadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-8B, un transformer denso de 8.000 millones de parametros, mediante LoRA de rango 16 y alpha 32 con dropout 0.05 en todas las proyecciones de atencion y MLP. El entrenamiento parte del adaptador predecesor y utiliza 154 episodios de aproximadamente 39.000 tokens cada uno (94 corregidos con DAgger y 60 limpios del experto), con semillas 1000-1004. La perdida se calcula unicamente sobre los turnos del experto, de modo que los errores nunca se entrenan; el primer turno y los turnos que emiten una orden de trabajo tienen un peso triple. Se realizaron 2 epocas, 154 pasos, batch 1 con acumulacion de 2, learning rate 1e-4 con decaimiento coseno, en 123 minutos sobre una A100 80 GB.

La innovacion tecnica clave es la ronda unica de entrenamiento estilo DAgger: al exponer el adaptador a estados alcanzados tras errores propios y ensenarle a recuperarse desde ellos, se corrige el sesgo de distribucion del predecesor. El adaptador requiere el `chat_template.jinja` del repositorio con el bloque de pensamiento vacio desactivado (`enable_thinking: false`), ya que la plantilla nativa de Qwen3 elimina ese bloque con el que fue entrenado.

## Capacidades

- Generacion de texto conversacional con llamadas a herramientas (tool calling) en el entorno AssetOpsGym.
- Monitorizacion de un chiller simulado a lo largo de 60 dias mediante tool calls.
- Emision de ordenes de mantenimiento (urgentes y planificadas) antes de que se produzca un fallo.
- Recuperacion tras errores propios gracias al entrenamiento DAgger.
- Razonamiento multi-paso dentro de episodios de hasta 40.960 tokens.
- Capacidad multilingue: no disponible (no se documenta).
- Capacidades especiales: modo de pensamiento desactivado obligatoriamente; parser de tool calling `hermes`.

## Casos de uso

- Investigacion en imitation learning y DAgger: el adaptador sirve como caso de estudio reproducible de como una ronda de correccion de errores recupera el rendimiento de un agente que fracasaba por sesgo de distribucion.
- Evaluacion de agentes de tool calling en entornos simulados: permite medir la puntuacion frente a un experto programado y a una regla de umbral simple en 10 escenarios de fallo.
- Mantenimiento predictivo simulado: el agente vigila variables del chiller y decide cuando emitir ordenes de trabajo, util como banco de pruebas antes de trasladar politicas a equipos reales.
- Generacion de datos de recuperacion: los episodios corregidos pueden reutilizarse para entrenar otros adaptadores o modelos de politica.
- Comparativa de estrategias de entrenamiento: su puntuacion (0.77 en 50 episodios) frente al predecesor (-0.11) y al base (-0.10) lo hace adecuado para estudios comparativos de metodos de imitacion.
- Despliegue de referencia con vLLM: el repositorio incluye el comando exacto de servicio con `--enable-lora`, `--max-lora-rank 16`, `--max-model-len 40960` y parser `hermes`, util como plantilla de integracion.

## Benchmarks y rendimiento

| Agente | Semillas 2000-2002 (30 episodios) | Semillas 2000-2004 (50 episodios) |
|---|---|---|
| Experto imitado (mismos episodios) | 0.88 | 0.85 |
| Este adaptador | 0.79 | 0.77 (IC 95%: 0.62-0.89) |
| Qwen3-8B base | -0.10 | No disponible |
| Predecesor | -0.11 | No disponible |

Puntuacion: 1 = oraculo que conoce el fallo, 0 = nivel de coste de una regla de umbral simple. Diez escenarios, temperatura 0. Los 50 episodios completaron los 60 dias sin falsos despachos y el adaptador previno los mismos 35 fallos que el experto. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el adaptador LoRA ocupa 0.2 GB y se sirve junto a Qwen3-8B (8B parametros), con contexto de 40.960 tokens que incrementa el consumo de KV cache.
- GPU recomendadas: A100 80 GB fue la usada para el entrenamiento (123 minutos); para inferencia con contexto largo se requiere una GPU con VRAM suficiente para el modelo base y la cache de 40.960 tokens.
- Cabe en GPU consumer: no disponible; el contexto de 40.960 tokens hace improbable su ajuste en GPUs consumer de gama media.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 16 --lora-modules expert=t12-lora --max-model-len 40960 --chat-template t12-lora/chat_template.jinja --default-chat-template-kwargs '{"enable_thinking": false}' --enable-auto-tool-choice --tool-call-parser hermes`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen3-8B + LoRA AssetOpsGym T12) | 8B base + LoRA r=16 | 40.960 | 0.77 (50 episodios) | Apache 2.0 | Hugging Face |
| Predecesor (`qwen3-8b-assetopsgym-t12-lora`) | 8B base + LoRA | No disponible | -0.11 (30 episodios) | Apache 2.0 | Hugging Face |
| Qwen3-8B base | 8B | No disponible | -0.10 (30 episodios) | Apache 2.0 | Hugging Face |

No se dispone de otros modelos comparables en la misma tarea especifica (gestion de chiller en AssetOpsGym) en la informacion proporcionada.

## Limitaciones y advertencias

- Probado solo con semillas nuevas, no con escenarios nuevos: cada escenario mantiene el mismo dia de inicio de fallo que en entrenamiento; no se probaron otros dias de inicio ni velocidades de fallo.
- El adaptador adivina el tiempo hasta el fallo: esta es la causa de los tres episodios en que puntuo por debajo del experto, al emitir una orden urgente donde correspondia una planificada.
- Falla en el escenario de piezas lentas (`cw_parts_wait`), igual que el experto.
- Entrenado en una unica ejecucion; disenado para las herramientas y prompts de este gimnasio, no para equipamiento real.
- Sesgos conocidos: no disponibles (no documentados).
- Riesgo de alucinacion: no evaluado de forma general; el riesgo se limita al dominio del simulador.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo esta pensado para investigacion en simulacion.
- Caveat de produccion: requiere el `chat_template.jinja` del repositorio y `enable_thinking: false`; la plantilla nativa de Qwen3 rompe el formato entrenado.

## Enlaces

- Hugging Face: https://huggingface.co/fsiddiqui2/qwen3-8b-assetopsgym-t12-lora-corrected
- Predecesor: https://huggingface.co/fsiddiqui2/qwen3-8b-assetopsgym-t12-lora
- Repositorio AssetOpsGym: https://github.com/fsiddiqui2/AssetOpsGym
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
