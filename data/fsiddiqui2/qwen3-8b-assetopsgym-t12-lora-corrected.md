# fsiddiqui2/qwen3-8b-assetopsgym-t12-lora-corrected

## Resumen

El modelo `fsiddiqui2/qwen3-8b-assetopsgym-t12-lora-corrected` es un adaptador LoRA entrenado sobre el modelo base Qwen3-8B, desarrollado por el usuario fsiddiqui2. Su propósito es gestionar mediante llamadas a herramientas (tool calling) la monitorización de un enfriador (chiller) simulado durante 60 días en el entorno AssetOpsGym, ordenando mantenimiento antes de que se produzca un fallo. El adaptador imita a un experto programado mediante reglas y se entrenó con una ronda adicional de tipo DAgger para corregir los fallos del adaptador predecesor.

La relevancia de este modelo radica en que demuestra un caso concreto de aprendizaje por imitación con corrección iterativa en un dominio de mantenimiento predictivo simulado, mejorando sustancialmente el rendimiento frente al adaptador anterior (de -0,11 a 0,79 en la métrica del entorno). No es un modelo de propósito general, sino un adaptador especializado para un entorno y unas herramientas concretas.

El adaptador tiene rango 16 y se distribuye como pesos PEFT en formato safetensors, con un tamaño de repositorio de 0,2 GB. El modelo base Qwen3-8B aporta la capacidad de razonamiento y generación de texto subyacente, mientras que el LoRA añade el comportamiento específico de la tarea.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r=16, alpha=32, dropout=0,05) sobre transformer Qwen3-8B; proyecciones de atención y MLP |
| Parámetros totales | No disponible (adaptador LoRA sobre Qwen3-8B; el modelo base tiene 8 mil millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens (requerido para los episodios del entorno) |
| Tipos de cuantización | No disponible (pesos PEFT en safetensors; la cuantización depende del despliegue del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3-8B, un transformer denso de 8 mil millones de parámetros. El LoRA aplica rango 16, alpha 32 y dropout 0,05 sobre todas las proyecciones de atención y MLP. El entrenamiento parte del adaptador predecesor (`qwen3-8b-assetopsgym-t12-lora`) y añade una ronda de corrección estilo DAgger: 154 episodios de aproximadamente 39.000 tokens cada uno (94 episodios corregidos donde el agente ya había cometido un error y el experto continuaba, más 60 episodios limpios del experto), con semillas 1000-1004.

La pérdida se calcula únicamente sobre los turnos del experto, de modo que los errores nunca se entrenan; el primer turno y los turnos que generan una orden de trabajo tienen un peso triple. Se realizaron 2 épocas, 154 pasos, batch 1 con acumulación de 2, tasa de aprendizaje 1e-4 con decaimiento coseno, durante 123 minutos en una A100 de 80 GB. El adaptador requiere el `chat_template.jinja` del repositorio con el modo de pensamiento desactivado, ya que la plantilla nativa de Qwen3 elimina el bloque de pensamiento vacío con el que se entrenó el adaptador.

## Capacidades

- Generación de texto y razonamiento heredados de Qwen3-8B.
- Llamada a herramientas (tool calling) con el parser `hermes` en vLLM, orientada a las herramientas específicas del entorno AssetOpsGym.
- Razonamiento multi-paso a lo largo de episodios de hasta 40.960 tokens (60 días simulados).
- Toma de decisiones secuenciales: monitorizar el enfriador, interpretar tendencias y emitir órdenes de mantenimiento planificadas o urgentes.
- Capacidad de generalización a semillas y tiempos de fallo no vistos durante el entrenamiento (evaluado con 20 días de inicio de fallo nuevos).
- No se ha documentado soporte multilingüe ni capacidades de visión o audio en la información disponible.

## Casos de uso

- Mantenimiento predictivo en simulación: el adaptador monitoriza un enfriador a lo largo de 60 días simulados mediante llamadas a herramientas y decide cuándo emitir una orden de trabajo, útil para investigar políticas de mantenimiento antes de trasladarlas a equipos reales.
- Investigación en aprendizaje por imitación: sirve como caso de estudio reproducible de una ronda DAgger sobre un agente que imita a un experto programado, con métricas y análisis publicados en el repositorio.
- Evaluación de agentes con tool calling de contexto largo: los episodios requieren 40.960 tokens de contexto, por lo que el adaptador es un banco de pruebas para pipelines de agentes que mantienen estado durante decenas de turnos.
- Generación de políticas de mantenimiento base: el adaptador puede servir como punto de partida (predecessor) para futuras rondas de corrección o para comparar estrategias de entrenamiento en el mismo entorno.
- Análisis de errores en sistemas de decisión: el comportamiento documentado (sobreestimar el tiempo hasta el fallo y emitir órdenes urgentes donde correspondía una planificada) permite estudiar modos de fallo típicos de agentes que imitan expertos.
- Despliegue con vLLM y LoRA dinámico: puede servirse junto al modelo base mediante `--enable-lora` con rango máximo 16, lo que permite comparar el adaptador con el modelo base en el mismo servidor.

## Benchmarks y rendimiento

| Agente | Semillas 2000-2002 (30 episodios) | Semillas 2000-2004 (50 episodios) |
|---|---|---|
| Experto imitado (mismos episodios) | 0,88 | 0,85 |
| Este adaptador | 0,79 | 0,77 (IC 95 %: 0,62-0,89) |
| Qwen3-8B base | -0,10 | No disponible |
| Adaptador predecesor | -0,11 | No disponible |

La métrica asigna 1 a un oráculo que conoce el fallo y 0 al nivel de coste de una regla de umbral simple. Se evaluaron diez escenarios con temperatura 0. En los 50 episodios se completaron los 60 días sin falsos despachos y se evitaron los mismos 35 fallos que el experto. Con tiempos de inicio de fallo no vistos (20 días y velocidades de fallo ausentes en los datos de entrenamiento), el adaptador obtiene 0,88 (IC 95 %: 0,70-1,00) frente a 0,89 del experto, sin falsos despachos.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA ocupa 0,2 GB; el modelo base Qwen3-8B en precisión completa requiere aproximadamente 16 GB en bf16, y con cuantización de 4 bits alrededor de 5-6 GB (estimación orientativa, no documentada en la información disponible).
- GPU recomendadas: el entrenamiento se realizó en una A100 de 80 GB durante 123 minutos; para inferencia con contexto de 40.960 tokens se recomienda una GPU con al menos 24 GB (A10G, L4, RTX 4090) en bf16, o menos con cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con el modelo base en bf16 o cuantizado; en tarjetas de 8-12 GB solo con cuantización agresiva del modelo base.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 16 --max-model-len 40960`, plantilla `chat_template.jinja` del repositorio, `--default-chat-template-kwargs '{"enable_thinking": false}'`, `--enable-auto-tool-choice --tool-call-parser hermes`. No se documentan otras opciones (llama.cpp, Ollama, TGI) en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en AssetOpsGym T12 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (LoRA sobre Qwen3-8B) | LoRA r=16 sobre 8B | 40.960 | 0,77 (50 episodios) | Apache 2.0 | Hugging Face (35 descargas) |
| Adaptador predecesor (`qwen3-8b-assetopsgym-t12-lora`) | LoRA sobre 8B | No disponible | -0,11 (30 episodios) | Apache 2.0 | Hugging Face |
| Qwen3-8B base | 8B | 40.960 (según configuración) | -0,10 (30 episodios) | Apache 2.0 | Hugging Face |

No se dispone de otros adaptadores comparables en el mismo entorno en la información proporcionada.

## Limitaciones y advertencias

- Solo se ha probado con los tipos de fallo y complicaciones del entrenamiento; no se han evaluado nuevos tipos de fallo ni otros equipos.
- El adaptador estima el tiempo hasta el fallo de forma aproximada (a menudo "13 días" o "18 días" independientemente de la tendencia); todos los episodios en los que puntuó por debajo del experto se deben a emitir una orden urgente donde correspondía una planificada.
- Emite órdenes ligeramente antes que la regla del experto (3 desviaciones estándar), lo que ayudó en dos fugas rápidas pero podría provocar falsos despachos en otros contextos.
- Falla en el escenario de espera de piezas lentas (`cw_parts_wait`), igual que el experto.
- Un único entrenamiento; está diseñado para las herramientas y prompts de este entorno simulado, no para equipos reales.
- Requiere el `chat_template.jinja` del repositorio y el modo de pensamiento desactivado; la plantilla nativa de Qwen3 no es compatible.
- Licencia Apache 2.0: permite uso comercial, pero el adaptador está especializado en un simulador concreto y no debe interpretarse como un sistema de mantenimiento para equipos reales.
- Riesgo de alucinación en la estimación del tiempo hasta el fallo, documentado explícitamente por el autor.
- Sesgos conocidos: no se documentan sesgos adicionales en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fsiddiqui2/qwen3-8b-assetopsgym-t12-lora-corrected
- Adaptador predecesor: https://huggingface.co/fsiddiqui2/qwen3-8b-assetopsgym-t12-lora
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio AssetOpsGym: https://github.com/fsiddiqui2/AssetOpsGym
- Análisis completo: archivo `T12_RESULTS.md` en el repositorio, rama `farhaan_t12_results`
