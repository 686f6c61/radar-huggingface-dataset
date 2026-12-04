# matirocha/Llama-3.2-3B-MSSP-Diagnosticador-LoRA

## Resumen

Llama-3.2-3B-MSSP-Diagnosticador-LoRA es un adaptador LoRA (QLoRA) entrenado sobre meta-llama/Llama-3.2-3B-Instruct por el autor matirocha, en el marco de un proyecto academico de la asignatura Generative Artificial Intelligence 580694 (Universidad de Concepcion, Grupo 11). No es un modelo de proposito general: es el componente "Diagnosticador" de un sistema multiagente que genera horarios semanales de turnos medicos y que, cuando el planificador queda en un callejon sin salida, debe decidir que decision pasada rehacer para desbloquear la busqueda.

El adaptador resuelve una tarea muy acotada de seleccion: dado un menu numerado de hasta 12 candidatos y una "sonda de salto" (una busqueda corta sin CP-SAT que indica, para cada candidato, si se encuentra salida hasta 6 turnos mas alla del callejon), el modelo emite una unica etiqueta correspondiente al candidato util mas reciente. El modelo base tiene 3B parametros y el adaptador ocupa 0,1 GB en el repositorio, con licencia Llama 3.2 y soporte declarado unicamente para espanol.

Su relevancia es practica y metodologica: demuestra que un ajuste fino pequeno (639 pasos, 238 minutos en una RTX 5060) sobre un modelo de 3B puede mejorar de forma medible un subcomponente de un sistema agentico, pasando de 22/30 a 28/30 horarios correctos en el conjunto extremo. Tambien documenta dos intentos fallidos previos, lo que aporta trazabilidad sobre que informacion de entrada era imprescindible para que el ajuste funcionase.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA) sobre transformer decoder-only denso (Llama 3.2 3B Instruct) |
| Parametros totales | 3B en el modelo base; adaptador LoRA con r=16, alpha=32 (numero exacto de parametros del adaptador no disponible) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | entrenamiento y ejemplo de carga en 4 bits NF4 (bitsandbytes); otras cuantizaciones no disponibles |
| Idiomas soportados | espanol (declarado en la model card) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer decoder-only denso de 3B parametros (Llama 3.2 3B Instruct) mediante QLoRA: el modelo base se carga cuantizado en 4 bits NF4 y se entrenan matrices de bajo rango con r=16, alpha=32 y dropout=0,05 en las proyecciones q, k, v, o, gate, up y down. El optimizador es AdamW con lr=0,0002, scheduler coseno, warmup 0,05, batch efectivo 8 y 1,0 epocas (639 pasos). El entrenamiento completo consumio 238 minutos en una NVIDIA GeForce RTX 5060 con un pico de 5,52 GB de memoria.

Los datos son 5109 callejones de entrenamiento extraidos de 395 instancias nuevas (semillas 20000+, perfiles extremo y dificil) y 466 callejones de validacion, con separacion estricta respecto al conjunto de evaluacion comprobada por hash. La entrada es el mensaje exacto que recibe el agente, incluyendo la sonda de salto y las lecciones; la etiqueta es el conjunto de candidatos utiles calculado offline con CP-SAT, sin datos generados por otro LLM. La funcion de perdida es entropia cruzada sobre las etiquetas del menu contra un objetivo suave que reparte la masa entre los candidatos utiles con peso gamma^r (gamma=0,5, r = puesto desde el util mas reciente). La sonda, gamma y la decodificacion argmax se seleccionaron exclusivamente con calibracion. Dos intentos previos sin sonda (objetivo exacto y objetivo suave con gamma 0,8) no mejoraron el sistema base.

## Capacidades

- Seleccion de una etiqueta de un menu numerado de hasta 12 candidatos para decidir que decision pasada rehacer en un planificador de horarios.
- Interpretacion de una sonda de salto estructurada que resume el resultado de deshacer hasta un turno y explorar hasta 6 turnos adicionales.
- Razonamiento de diagnostico acotado: identificar la causa de un callejon sin salida y evitar deshacer trabajo correcto.
- Generacion de una unica etiqueta por invocacion (decodificacion argmax), no de texto libre.
- Soporte de tool calling: la sonda (herramienta T4) forma parte de la entrada esperada por el adaptador.
- Capacidad multilingue limitada al espanol declarado.
- No dispone de vision, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Planificacion de turnos medicos: el adaptador se integra como agente Diagnosticador dentro de un sistema multiagente que arma horarios semanales; cuando el planificador CP-SAT no encuentra solucion, el adaptador elige el turno a deshacer y permite reparar el horario, mejorando de 22/30 a 28/30 instancias extremas correctas.
- Investigacion en sistemas agenticos con backtracking: sirve como modulo de decision de retroceso en pipelines donde un agente debe elegir que paso previo revertir; su entrada estructurada (menu + sonda) lo hace adecuado para entornos con acciones discretas y verificables.
- Reproduccion academica de ajuste fino con QLoRA: el repositorio documenta datos, prompts, script de evaluacion y los dos intentos fallidos, por lo que es util como caso de estudio de entrenamiento de adaptadores pequenos en hardware de consumo.
- Evaluacion de estrategias de desempate en scheduling: el adaptador puede compararse contra una regla fija sobre la sonda (ambas rinden 22/30 en el conjunto extremo sin el adaptador), lo que permite medir la aportacion real del LLM en la decision.
- Prototipado de agentes de reparacion de planes: en dominios con restricciones duras y acciones numeradas (asignacion de recursos, rutas, calendarios), el patron "sonda + seleccion de etiqueta" es reutilizable con un adaptador equivalente.
- Docencia y experimentacion con perdidas suaves: el objetivo con peso gamma^r sobre candidatos utiles es un ejemplo concreto de como codificar preferencias graduadas en tareas de clasificacion con etiquetas parcialmente ordenadas.

## Benchmarks y rendimiento

| Metrica | Pesos base | Con adaptador |
|---|---|---|
| Salto exacto en validacion (466 callejones, argmax) | 13,5% | 83,0% |
| Salto util en validacion (466 callejones, argmax) | 69,3% | 91,6% |
| Horarios correctos, conjunto extremo (30 instancias, greedy) | 22/30 | 28/30 |
| Horarios correctos, conjunto dificil de D3 (30 instancias) | 30/30 | 30/30 |

Referencias adicionales del mismo conjunto extremo: regla fija sobre la sonda sin LLM en el Diagnosticador, 22/30; pesos base con la misma sonda y prompt, 22/30. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento uso un pico de 5,52 GB en 4 bits NF4; la carga del ejemplo (base en 4 bits + adaptador) cabe en GPUs de consumo con 8 GB o mas.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el ejemplo en 4 bits (RTX 3060/4060/5060 y superiores); A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, el adaptador se entreno en una NVIDIA GeForce RTX 5060.
- Opciones de despliegue: transformers + peft + bitsandbytes (ruta documentada); vLLM, llama.cpp, Ollama y TGI no estan documentados para este adaptador en la informacion disponible.
- Latencia y throughput: no disponibles; el adaptador genera una unica etiqueta por invocacion, por lo que la latencia dominante es la del modelo base de 3B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-MSSP-Diagnosticador-LoRA | 3B (base) + adaptador LoRA | no disponible | Adaptador especializado en diagnostico de callejones en scheduling | Llama 3.2 Community License | Hugging Face (25 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3B | no disponible | Modelo base de proposito general | Llama 3.2 Community License | Hugging Face |
| Regla fija sobre la sonda (sin LLM) | 0 | no aplica | Heuristica determinista sobre la sonda | no aplica | Codigo del repositorio |

La comparativa con otros adaptadores especializados de la misma categoria no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La sonda mira solo 6 turnos adelante y el menu tiene 12 candidatos; si la decision culpable esta mas atras o el conflicto aparece mas tarde, el adaptador sigue a una sonda equivocada. Asi fallan las 2 instancias extremas no resueltas.
- El adaptador espera la sonda en la entrada (estrategia agents_ft_sonda, prompt diagnosticador_sonda.md); sin ella, la entrada no coincide con la del entrenamiento y el comportamiento no esta garantizado.
- Evaluacion con un solo modelo, una corrida por sistema y 30 instancias por conjunto: la evidencia estadistica es limitada.
- Modelo especializado en una tarea de clasificacion de etiquetas; no debe usarse como modelo conversacional ni de proposito general.
- Riesgo de alucinacion de etiquetas fuera del menu o de seleccion de candidatos no utiles cuando la sonda es enganosa; el autor documenta que dos intentos sin sonda no mejoraron el sistema base.
- Idioma declarado unicamente espanol; no hay datos sobre rendimiento en otros idiomas.
- Licencia Llama 3.2 Community License: el uso comercial esta sujeto a los terminos de LICENSE.txt y USE_POLICY.md, incluida la clausula de "Built with Llama" y las restricciones de la licencia de Meta.
- Repositorio con 25 descargas y 0 likes: no hay validacion independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/matirocha/Llama-3.2-3B-MSSP-Diagnosticador-LoRA
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Codigo, datos y trazas: https://github.com/matirocha/genai-grupo11
- Licencia Llama 3.2: LICENSE.txt y USE_POLICY.md en el repositorio del modelo
