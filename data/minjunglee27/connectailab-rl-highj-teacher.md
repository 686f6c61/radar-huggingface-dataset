# minjunglee27/connectailab-rl-highj-teacher

## Resumen

connectailab-rl-highj-teacher es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.5-0.8B, desarrollado por Minjung Lee (Highj) en el marco del proyecto CONNECT AI LAB. No es un modelo de lenguaje generico, sino un modelo de decision entrenado por refuerzo para operar como agente autonomo en el simulador de gestion empresarial CONNECT TYCOON, donde debe tomar decisiones mes a mes sobre una empresa virtual y, adicionalmente, actuar como sistema de deteccion de fraude (FDS) en transacciones con tarjeta.

Su relevancia es metodologica: se presenta como la linea base "teacher" (profesor) del ecosistema CONNECT TYCOON, es decir, el estandar objetivo contra el que se comparan los modelos posteriores del autor. El pipeline combina un profesor PPO entrenado en el simulador, generacion de un "cuaderno de problemas" por puntuacion contrafactual de cada opcion, aprendizaje supervisado (SFT) y un refinamiento con GRPO (Group Relative Policy Optimization) con normalizacion por grupo y penalizacion KL respecto al modelo de partida.

El modelo base tiene 0,8 mil millones de parametros y el adaptador se distribuye en formato safetensors bajo licencia Apache 2.0. El repositorio ocupa 0,0 GB segun Hugging Face, lo que es coherente con un adaptador LoRA de pequeno tamano. Los idiomas declarados son coreano e ingles. El modelo esta orientado a decision estructurada (seleccion entre opciones), no a generacion abierta de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen/Qwen3.5-0.8B |
| Parametros totales | 0,8 mil millones (modelo base); parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA acoplado a Qwen3.5-0.8B, un transformer decoder-only de 0,8 mil millones de parametros. El entrenamiento sigue un pipeline en cuatro fases descrito en la model card: (1) un profesor PPO entrenado durante miles de meses simulados en el entorno CONNECT TYCOON; (2) generacion de un conjunto de problemas donde, para cada mes operado por el profesor, se altera una decision y se re-simula el mes completo para puntuar cada alternativa; (3) aprendizaje supervisado sobre la opcion de mayor puntuacion; y (4) refinamiento con GRPO, que agrupa todas las opciones de un mismo problema, normaliza las ventajas dentro del grupo y maximiza la probabilidad de las opciones con puntuacion superior a la media, con una penalizacion KL respecto al modelo de partida.

El conjunto de datos se compone de problemas derivados de la distribucion de empresas `general` (empresa generica calibrada con datos publicos), con 4.082 problemas de entrenamiento, 832 de validacion y 840 de prueba. La innovacion tecnica principal no esta en la arquitectura del transformer, sino en el metodo de destilacion: convertir una politica PPO de simulador en un problema de seleccion multiple puntuado contrafactualmente, y luego alinear el modelo de lenguaje con GRPO sobre esas puntuaciones. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF con preferencias humanas.

## Capacidades

- Decision estructurada en un entorno de simulacion empresarial: seleccion de la mejor opcion entre un conjunto de acciones de gestion (precios, personal, inversion, riesgo).
- Razonamiento multi-paso a lo largo de una partida: el modelo opera mes a mes manteniendo coherencia con el estado de la empresa simulada.
- Deteccion de fraude en transacciones (FDS): clasificacion de operaciones con tarjeta como fraudulentas o legitimas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes autonomos: si, en el sentido de agente de decision dentro del simulador CONNECT TYCOON; no se documenta integracion con frameworks de agentes externos.
- Capacidades multilingues: coreano e ingles declarados; no se documenta cobertura adicional.
- Capacidades especiales: no se documenta modo thinking, vision ni audio.

## Casos de uso

- Evaluacion comparativa de modelos de decision: el modelo sirve como linea base teacher contra la que medir modelos posteriores (por ejemplo, connectailab-rl-highj-v1 y v2) usando la misma bateria de 840 problemas de prueba y las metricas de beneficio, satisfaccion y riesgo.
- Investigacion en destilacion de politicas RL: util para reproducir el pipeline PPO -> puntuacion contrafactual -> SFT -> GRPO en otros dominios de simulacion, dado que el modelo y el simulador son publicos.
- Deteccion de fraude en pagos con tarjeta: el modelo alcanza una tasa de defensa del 72,0% (146 de 177 casos fraudulentos detectados sobre 713 transacciones reales de prueba), lo que permite prototipar un motor FDS de bajo coste computacional.
- Simulacion de gestion empresarial para formacion: el modelo puede operar la empresa virtual en escenarios docentes, mostrando decisiones y sus consecuencias en beneficio, satisfaccion y siniestralidad.
- Pruebas de estres de politicas de negocio: al variar opciones y re-simular, se pueden comparar estrategias alternativas contra la politica del teacher para estimar su impacto mensual.
- Despliegue local de bajo coste: con 0,8 mil millones de parametros y un adaptador LoRA, cabe en hardware de consumo y permite experimentar con agentes de decision sin infraestructura de GPU de datacenter.
- Generacion de datos sinteticos de decision: las puntuaciones del teacher pueden usarse para etiquetar nuevos problemas y ampliar el conjunto de entrenamiento de modelos derivados.

## Benchmarks y rendimiento

| Modelo | Precision en problemas de prueba | Arrepentimiento (menor es mejor) | Beneficio mensual en simulador | Defensa FDS en transacciones reales |
|---|---|---|---|---|
| Qwen base (sin entrenar) | 30,4% | 2,67 | no disponible | no disponible |
| SFT | 78,1% | 1,89 | no disponible | no disponible |
| connectailab-rl-highj-teacher | 77,5% | 1,90 | 12,21 millones de KRW/mes | 72,0% (146/177) |

Detalle de validacion del teacher: en dos meses de gestion simulada, beneficio operativo medio de 12,212 millones de KRW al mes, satisfaccion del cliente del 96,8% (`sat: 0.9684`) y 8,0 incidentes de riesgo al mes. En la prueba FDS sobre 713 transacciones reales con 177 casos fraudulentos, detecto 146, con una perdida economica evitada del 72,0% (`saved: 0.7199`). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,8 mil millones de parametros ocupa aproximadamente 1,6 GB en FP16 y alrededor de 0,5-0,8 GB en cuantizacion de 4 bits; el adaptador LoRA anade una cantidad marginal. No se dispone de mediciones oficiales del autor.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente para el modelo base en cuantizacion; para FP16 se recomienda 8 GB o mas (RTX 3060, RTX 4060, RTX 4090).
- Cabe en GPU consumer: si, en la mayoria de tarjetas modernas, incluidas las de gama de entrada con cuantizacion.
- Opciones de despliegue: transformers con PEFT (metodo documentado en la model card); llama.cpp, Ollama, vLLM o TGI no estan documentados para este adaptador y requeririan convertir el modelo fusionado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| connectailab-rl-highj-teacher | 0,8 B (base) + LoRA | no disponible | Decision en simulador + FDS, teacher baseline | Apache 2.0 | Hugging Face |
| connectailab-rl-highj-v1 | 0,8 B (base) + LoRA | no disponible | Gestion autonoma con "cerebro" propio del autor; 3,62 millones de KRW/mes de beneficio | Apache 2.0 (segun repositorio) | Hugging Face |
| connectailab-rl-highj-v2 | 0,8 B (base) + LoRA | no disponible | FDS avanzado; 70,6% de defensa de perdidas por fraude | Apache 2.0 (segun repositorio) | Hugging Face |
| Qwen/Qwen3.5-0.8B | 0,8 B | no disponible | Modelo de lenguaje generalista | no disponible en la informacion | Hugging Face |

No se dispone de comparaciones con modelos de decision de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en el simulador CONNECT TYCOON y en FDS; no es un modelo de proposito general y su uso fuera de ese dominio producira respuestas poco fiables.
- La validacion FDS se realizo sobre 713 transacciones y 177 casos fraudulentos, una muestra pequena; las tasas de deteccion pueden no generalizar a otros emisores, paises o patrones de fraude.
- El beneficio y la satisfaccion reportados provienen de una simulacion de dos meses; no hay evidencia de estabilidad a largo plazo ni de robustez ante cambios en el entorno.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo de decision con opciones cerradas, el riesgo se traslada a la seleccion de opciones suboptimas mas que a la invencion de hechos.
- Idiomas limitados a coreano e ingles; el castellano no esta declarado como soportado.
- Sesgos conocidos: no documentados; el dataset `general` se calibra con datos publicos, lo que puede introducir sesgos de ese corpus.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B tiene su propia licencia que debe verificarse por separado.
- Para produccion: el adaptador requiere cargar el modelo base y aplicar PEFT; no hay artefactos cuantizados ni servidores de inferencia documentados, lo que anade trabajo de integracion.
- El modelo se presenta como linea base teacher; los modelos derivados del autor (v1, v2) estan pensados para superarlo en dominios especificos, por lo que usarlo como solucion final puede ser suboptimo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minjunglee27/connectailab-rl-highj-teacher
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo derivado v1: https://huggingface.co/minjunglee27/connectailab-rl-highj-v1
- Modelo derivado v2: https://huggingface.co/minjunglee27/connectailab-rl-highj-v2
- Repositorio GitHub del simulador: https://github.com/wonseokjung/connect-tycoon
- Notebook de entrenamiento en Colab: https://colab.research.google.com/github/wonseokjung/connect-tycoon/blob/main/notebooks/rl_decision_model_qwen_colab.ipynb
- Canal de YouTube CONNECT AI LAB: https://www.youtube.com/@CONNECT-AI-LAB
- AI CITY BUILDERS: https://www.aicitybuilders.com/robot
