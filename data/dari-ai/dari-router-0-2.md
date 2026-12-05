# dari-ai/dari-router-0.2

## Resumen

Dari Router 0.2 es un adaptador LoRA de tipo router desarrollado por dari-ai sobre el modelo base Qwen/Qwen3.6-35B-A3B. No es un modelo conversacional de proposito general: implementa una politica de enrutamiento entre modelos candidatos que, dado un conjunto de modelos anonimizados con sus puntuaciones de evaluacion y costes proyectados, junto con una conversacion de agente de programacion, selecciona un candidato y un compromiso temporal (lease) de 5, 10 o 30 turnos. Su salida tiene la forma `{"action":"B","turns":10}` y el llamador mantiene esa seleccion durante los turnos comprometidos antes de volver a consultar la politica.

La version 0.2 introduce un cambio incompatible respecto a 0.1: la v1 emitia unicamente la accion sin compromiso temporal, mientras que la v2 anade el lease y espera proyecciones de coste en esos horizontes como parte de la entrada. El adaptador se entrena con GRPO episodico sobre trayectorias reales de agentes de programacion en SWE-bench, con una recompensa que combina exito de la tarea con penalizaciones por coste y longitud de razonamiento.

Es relevante porque demuestra que un adaptador de rango 32 sobre un modelo MoE de 35 mil millones de parametros totales puede igualar a una configuracion de produccion ajustada a mano en Terminal-Bench 2.1 (71/89 tareas resueltas en ambos casos) reduciendo el coste por tarea resuelta de 1,07 a 0,91 dolares. El adaptador es de inferencia exclusivamente y se distribuye bajo licencia Apache-2.0, aunque el uso queda sujeto a los terminos del modelo base Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 32) sobre transformer MoE Qwen/Qwen3.6-35B-A3B |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Qwen3.6-35B-A3B declara 35B en su denominacion) |
| Parametros activos | no disponible (modelo base MoE con 3B activos segun denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se carga en bfloat16 junto al base) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos del adaptador); sujeto a los terminos del modelo base Qwen |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); tamano del repo 0,2 GB |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 aplicado sobre Qwen/Qwen3.6-35B-A3B, un transformer con mezcla de expertos. No se modifican los pesos del modelo base: se anaden matrices de bajo rango entrenadas para la tarea de enrutamiento. La inferencia requiere el prompt selector de Dari, candidatos anonimizados y decodificacion restringida sobre el conjunto exacto de finalizaciones accion x longitud de lease; el autor indica explicitamente que `generate()` sin restricciones no es una interfaz soportada.

El entrenamiento emplea GRPO episodico (Group Relative Policy Optimization) sobre trayectorias en vivo de agentes de programacion en SWE-bench. La recompensa combina el exito de la tarea con penalizaciones pequenas por coste y por longitud de razonamiento, lo que empuja a la politica hacia selecciones de modelo y horizontes de compromiso economicamente eficientes. El checkpoint recomendado es la etiqueta `v40` (sha256 del adaptador: e6a2ab867c18d2789bbbdf978ee699d2630d2cbe4f6563d137eaacb3e4dd2be2), y el autor aconseja fijar la etiqueta en lugar de `main`. El repositorio contiene unicamente el adaptador de inferencia, sin estado del optimizador ni datos de trayectorias.

## Capacidades

- Seleccion de modelo candidato entre un conjunto anonimizado, devolviendo la accion y la longitud de lease en formato JSON estructurado.
- Compromiso temporal (lease) de 5, 10 o 30 turnos, con expectativa de proyecciones de coste en esos horizontes en la entrada.
- Razonamiento sobre conversaciones de agentes de programacion para decidir el enrutamiento.
- Integracion con decodificacion restringida al conjunto exacto de finalizaciones validas.
- No soporta generacion de texto libre ni chat general: no es un modelo conversacional.
- No dispone de soporte documentado de tool calling, vision, audio ni modo de pensamiento extendido mas alla del heredado del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Enrutamiento de agentes de programacion en produccion: el adaptador selecciona entre varios modelos candidatos el mas adecuado para cada tarea de codigo, con un compromiso de 5 a 30 turnos que evita reconsultas costosas en cada paso.
- Optimizacion de coste en pipelines de agentes: al incorporar proyecciones de coste en la entrada y penalizaciones de coste en la recompensa, permite reducir el gasto por tarea resuelta manteniendo la tasa de exito, como muestra la comparacion de 0,91 frente a 1,07 dolares por tarea en Terminal-Bench 2.1.
- Sustitucion de configuraciones de enrutamiento ajustadas a mano: equipara el rendimiento de una configuracion de produccion afinada manualmente (71/89 en ambos casos) con menor coste, lo que simplifica el mantenimiento de reglas heuristicas.
- Balanceo de carga entre proveedores o modelos: la anonimizacion de candidatos permite enrutar entre modelos de distintos proveedores sin que la politica dependa de identidades concretas.
- Agentes de resolucion de incidencias (SWE-bench): entrenado sobre trayectorias reales de agentes que corrigen bugs, resulta adecuado para decidir que modelo conviene en cada fase de una tarea de reparacion de codigo.
- Investigacion en politicas de enrutamiento con aprendizaje por refuerzo: sirve como referencia reproducible de GRPO episodico aplicado a seleccion de modelos con compromisos temporales.
- Evaluacion comparativa de routers: util para medir el impacto de leases y proyecciones de coste frente a politicas sin compromiso (como la version 0.1).

## Benchmarks y rendimiento

Terminal-Bench 2.1 (89 tareas no vistas en entrenamiento), enrutando un agente mini-SWE entre 8 candidatos, un intento por tarea:

| Configuracion | Tareas resueltas | Coste por tarea resuelta |
|---|---|---|
| dari-router-0.2 v40 | 71/89 (79,8 %) | 0,91 USD |
| Configuracion de produccion ajustada a mano | 71/89 (79,8 %) | 1,07 USD |
| openrouter auto (beta) | 59/89 (66,3 %) | 0,73 USD |

## Requisitos de hardware

- El adaptador ocupa 0,2 GB, pero requiere cargar el modelo base Qwen/Qwen3.6-35B-A3B completo en bfloat16 junto a el.
- VRAM estimada: no disponible de forma explicita; depende del modelo base y de la cuantizacion aplicada a este.
- GPU recomendadas: no disponibles en la informacion proporcionada; el ejemplo de carga usa `device_map="auto"` con bfloat16, lo que sugiere GPUs de datacenter con memoria suficiente para el modelo base.
- Ajuste en GPU de consumo: no disponible; el modelo base de 35B en bfloat16 excede la memoria de las GPU de consumo habituales.
- Opciones de despliegue: carga mediante `peft` + `transformers` con `PeftModel.from_pretrained`; requiere decodificacion restringida sobre el conjunto de acciones y leases validos. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (Terminal-Bench 2.1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| dari-router-0.2 | LoRA router sobre Qwen3.6-35B-A3B | adaptador rank 32 | no disponible | 71/89 (79,8 %), 0,91 USD/tarea | Apache-2.0 (adaptador) | Hugging Face |
| dari-router-0.1 | LoRA router sobre el mismo base | adaptador rank 32 | no disponible | no disponible | no disponible | Hugging Face |
| openrouter auto (beta) | Router gestionado | no aplica | no disponible | 59/89 (66,3 %), 0,73 USD/tarea | servicio propietario | API de OpenRouter |
| Configuracion de produccion ajustada a mano | Reglas heuristicas | no aplica | no disponible | 71/89 (79,8 %), 1,07 USD/tarea | no aplica | interna |

## Limitaciones y advertencias

- No es un modelo de chat general: solo funciona con el prompt selector de Dari, candidatos anonimizados y decodificacion restringida; `generate()` sin restricciones no esta soportado.
- Version superada por dari-router-1.1, que el autor senala como el router actual; conviene evaluar la migracion.
- Cambio incompatible respecto a 0.1: la v2 anade el lease y espera proyecciones de coste en esos horizontes; ninguna de las dos direcciones es intercambiable directamente.
- El llamador debe gestionar la elegibilidad de candidatos, la contabilidad de leases y el rechazo de salidas invalidas de la politica.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser una politica de enrutamiento, una seleccion erronea puede degradar la tarea del agente.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia: los pesos del adaptador son Apache-2.0, pero el uso debe cumplir los terminos del modelo base Qwen fijado en la revision indicada.
- Aunque el benchmark muestra menor coste por tarea resuelta que la configuracion manual, el coste absoluto por tarea resuelta es superior al de openrouter auto (0,91 frente a 0,73 USD), que resuelve menos tareas.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/dari-ai/dari-router-0.2
- Version anterior: https://huggingface.co/dari-ai/dari-router-0.1
- Version actual recomendada por el autor: https://huggingface.co/dari-ai/dari-router-1.1
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la busqueda web proporcionada.
