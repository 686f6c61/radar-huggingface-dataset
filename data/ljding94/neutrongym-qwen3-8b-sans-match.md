# ljding94/NeutronGym-Qwen3-8B-sans-match

## Resumen

NeutronGym-Qwen3-8B-sans-match es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3-8B, desarrollado por ljding94 (Lijie Ding y Changwoo Do) y entrenado mediante Group Relative Policy Optimization (GRPO) sobre la familia de tareas de simulacion `sans_match` del entorno NeutronGym. No es un modelo de proposito general: es un especialista que aprende a seleccionar dos radios de pinhole en un sistema de colimacion de dispersion neutronica de bajo angulo (SANS) de geometria fija para igualar las anchuras de haz en muestra y beamstop con una tolerancia de +-1.5%.

El adaptador se publica como pesos LoRA en safetensors (504 tensores en float32, 0.3 GB) y requiere cargar por separado el modelo base Qwen3-8B. Su relevancia radica en que demuestra un caso de RL con recompensas fisicas (evaluadas mediante simulacion McStas, no por un juez LLM) en un dominio cientifico de instrumentacion neutronica, con una tasa de exito del 44.3% frente al 26.0% del Qwen3-8B sin entrenar en 300 instancias retenidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen/Qwen3-8B); rango 32, alpha 64, dropout 0 en proyecciones q/k/v/o y gate/up/down del MLP |
| Parametros totales | No disponible (el adaptador contiene 504 tensores; el modelo base Qwen3-8B tiene 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible; entrenamiento en bf16, adaptador en float32 |
| Idiomas soportados | Ingles (en) |
| Licencia | No especificada para el adaptador; el modelo base es Apache-2.0 (incluido como `LICENSE.base-model`) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen3-8B en safetensors/bf16 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-8B, un transformer decoder-only de 8.000 millones de parametros. El entrenamiento emplea GRPO (Group Relative Policy Optimization) con recompensas procedentes de simulacion fisica McStas, sin demostraciones humanas ni destilacion de modelos mas fuertes. La configuracion LoRA usa rango 32, alpha 64 y dropout 0 sobre las proyecciones de atencion q/k/v/o y las proyecciones gate/up/down del MLP.

El regimen de entrenamiento consta de dos fases: las primeras 120 actualizaciones con learning rate 1e-5 y peso KL 0.02, seguidas de learning rate 3e-5 y peso KL 0.01. El checkpoint publicado corresponde a 340 actualizaciones. En cada actualizacion se registran ocho estados de decision y se muestrean ocho completaciones por estado, con computo en bf16. La evaluacion se realiza con el modelo fusionado (`merge_and_unload`) servido con vLLM y con el modo de pensamiento desactivado en la plantilla de chat.

## Capacidades

- Seleccion de parametros de diseno de instrumento: elige dos radios de pinhole en una geometria fija de colimacion SANS para igualar anchuras de haz en muestra y beamstop dentro de +-1.5%.
- Razonamiento multi-turno en el entorno NeutronGym: la evaluacion se ejecuta con 10 turnos por instancia, con realimentacion del monitor entre turnos.
- Aprendizaje por refuerzo guiado por simulador: las recompensas provienen de simulacion fisica McStas, no de juicios de un LLM.
- Operacion con modo de pensamiento desactivado (`enable_thinking=False`) en la plantilla de chat.
- Capacidades generales de Qwen3-8B (generacion de texto, codigo, matematicas, tool calling): no evaluadas ni verificadas para este adaptador; el autor advierte explicitamente que las tasas de exito son especificas de la tarea y no miden calidad general de chat o razonamiento.

## Casos de uso

- Optimizacion de colimacion SANS en diseno de instrumentos: el adaptador actua como agente que propone radios de pinhole en cada turno, recibe la realimentacion del monitor de haz y converge hacia una configuracion que iguala anchuras de haz en muestra y beamstop, reduciendo iteraciones manuales en el diseno de lineas de neutrones.
- Evaluacion de politicas RL con recompensas fisicas: sirve como referencia reproducible para comparar GRPO con recompensas de simulador frente a busqueda clasica o politicas sin entrenar en tareas de diseno de instrumentos.
- Banco de pruebas para agentes cientificos multi-turno: el protocolo de 10 turnos con realimentacion del monitor es un caso de estudio de como un LLM usa observaciones de simulacion para corregir decisiones numericas.
- Generacion de datos de entrenamiento para tareas de colimacion: las trayectorias exitosas del adaptador pueden usarse como datos de imitacion o para inicializar politicas en tareas relacionadas.
- Investigacion sobre atajos y robustez en RL: el paper discute sondas de atajo, variabilidad entre semillas y comparaciones con busqueda clasica, por lo que el adaptador es util como objeto de estudio de estos fenomenos.
- Integracion en pipelines de evaluacion automatizada: al servirse con vLLM y pesos fusionados, puede incorporarse a un harness de evaluacion continuo que ejecute la tarea `sans_match` sobre instancias retenidas (indices 600-899) y mida tasas de exito de forma determinista (temperatura 0).

## Benchmarks y rendimiento

| Politica | Tasa de exito |
|---|---:|
| Qwen3-8B sin entrenar | 26.0% |
| Este adaptador (checkpoint 340) | 44.3% |

La evaluacion usa 300 instancias retenidas emparejadas (indices 600-899), 10 turnos y temperatura 0. Las dianas se califican mediante simulacion McStas, no mediante un juez LLM. El checkpoint de 340 actualizaciones obtiene 51.0% en la particion de seleccion de checkpoint y 44.3% en la particion independiente reportada. Solo se reporta una semilla de entrenamiento especialista para esta familia. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; como adaptador LoRA sobre Qwen3-8B, los pesos fusionados en bf16 ocupan aproximadamente 16 GB, por lo que se necesitan del orden de 16-20 GB de VRAM para servirlo sin cuantizar.
- GPU recomendadas: no especificadas; el autor evalua con vLLM sobre pesos fusionados. Por tamano, encajan A100 40/80 GB, H100, L40S y, en consumer, RTX 4090 (24 GB) con bf16.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) o superiores con bf16; en GPUs de 16 GB seria necesario cuantizar el modelo base, opcion no documentada en la informacion disponible.
- Opciones de despliegue: vLLM (usado en la evaluacion del autor, con pesos fusionados), transformers + PEFT (carga del adaptador sin fusionar), llama.cpp/Ollama/TGI: no documentados para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeutronGym-Qwen3-8B-sans-match | 8B (base) + LoRA r=32 | No disponible | 44.3% en `sans_match` | Adaptador sin licencia especifica; base Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3-8B sin entrenar | 8B | No disponible | 26.0% en `sans_match` | Apache-2.0 | Hugging Face |
| Busqueda clasica en `sans_match` | No aplica | No aplica | Comparada en el paper (valores no disponibles) | No aplica | Codigo en GitHub |

No se dispone de datos de otros adaptadores especializados comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador solo selecciona parametros dentro de un diseno de instrumento fijo; no aborda diseno abierto de topologia de instrumentos, validacion en instalacion real ni aprendizaje transferible de leyes fisicas.
- Los resultados dependen de las definiciones de tarea, tolerancias, configuracion de servicio y semillas de simulacion; el propio autor advierte de variabilidad entre semillas de entrenamiento (solo se reporta una semilla especialista).
- Las tasas de exito son especificas de la tarea y no miden calidad general de chat ni de razonamiento; el adaptador puede degradar capacidades generales del modelo base, aunque esto no se cuantifica en la informacion disponible.
- Reproducir los resultados exige el entorno NeutronGym completo: hojas de tarea, realimentacion del monitor, protocolo de evaluacion fijado y harness multi-turno; no basta un prompt de generacion de texto aislado.
- El paper menciona sondas de atajo (shortcut probes), por lo que existe riesgo de que la politica explote correlaciones del simulador en lugar de razonamiento fisico genuino.
- Licencia del adaptador no especificada; el uso comercial del adaptador queda en un vacio legal aunque el modelo base sea Apache-2.0.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en un dominio numerico con tolerancia de +-1.5%, las respuestas fuera de rango se penalizan en la tarea, pero no se documenta comportamiento fuera de distribucion.
- Soporte multilingue limitado al ingles segun los metadatos del repositorio.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin evidencia de adopcion externa.

## Enlaces

- Hugging Face: https://huggingface.co/ljding94/NeutronGym-Qwen3-8B-sans-match
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Paper (arXiv): https://arxiv.org/abs/2610.03631
- Codigo y evidencia: https://github.com/ljding94/NeutronGym
