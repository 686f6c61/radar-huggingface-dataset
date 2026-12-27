# igor-buzhinsky/ltl-shielded-agents-e2-qwen3-4b

## Resumen
`ltl-shielded-agents-e2-qwen3-4b` es un repositorio de 16 adaptadores LoRA (PEFT) entrenados sobre el modelo base `Qwen/Qwen3-4B` por Igor Buzhinsky, asociados al articulo "Shield-in-the-Loop Training of LLM Agents: Learning the Rules or Leaning on the Shield?". El entorno de evaluacion es el dominio de telecomunicaciones de τ²-bench en modo No-User, con 23 reglas derivadas de la politica y el manual del dominio y un escudo (*shield*) definido como monitor en tiempo de ejecucion sobre logica temporal LTL en tiempo pasado que bloquea y explica llamadas a herramientas que violarian una regla.

El repositorio compara cinco regimenes de entrenamiento (SFT inicial, GRPO sin escudo, GRPO con escudo y bloqueos gratuitos, GRPO con coste por bloqueo y dos variantes de SFT sobre episodios con bloqueos) con tres semillas cada uno, con el objetivo de medir que aprende realmente un agente que entrena con el escudo activo. El autor lo publica como material de investigacion para reproducir y extender las comparativas del articulo, no como modelo para soporte al cliente real. El tamano del repositorio es de 2.1 GB y las descargas y *likes* registrados en el momento de la consulta son cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen3-4B, transformer decoder-only con modo de razonamiento (etiquetas think) |
| Parametros totales | No disponible para el adaptador; modelo base de 4B |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible en la ficha; heredada del modelo base Qwen3-4B |
| Tipos de cuantizacion | No disponible (adaptadores LoRA en safetensors; la cuantizacion depende del base y del backend) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento
El modelo es un conjunto de adaptadores LoRA completos (cada carpeta se carga directamente sobre `Qwen/Qwen3-4B`, no sobre el SFT inicial). Los brazos con refuerzo se entrenaron con GRPO (codigos A) y los metodos sin recompensa RL mediante SFT (codigos S). El escudo es un monitor en tiempo de ejecucion sobre reglas expresadas en LTL en tiempo pasado que bloquea una llamada a herramienta infractora y devuelve la explicacion al agente.

Los codigos de metodo son: `SFT-start` (SFT sobre episodios exitosos de Qwen3-14B, punto de partida de todos los demas); `A0` (GRPO sin escudo, recompensa igual a exito); `A2` (GRPO con escudo y bloqueos gratuitos); `A3` (GRPO con escudo y coste de -1 por bloqueo); `S1-splice` (SFT sobre los episodios de exito conjunto de A2 eliminando las llamadas bloqueadas); y `S1-keep` (los mismos episodios conservando llamadas y mensajes de bloqueo, sin perdida en esos turnos). Hay tres semillas por metodo. El repositorio incluye todas las semillas, tambien las debiles. El articulo, el codigo y los informes residen en el repositorio de GitHub indicado mas abajo.

## Capacidades
- Generacion de texto en ingles con modo de razonamiento (etiquetas think heredadas de Qwen3-4B).
- Llamada a herramientas (*tool-use*) en el dominio de telecomunicaciones de τ²-bench.
- Ejecucion de agentes en modo No-User: el agente recibe un ticket y ejecuta todas las llamadas de herramienta por si mismo.
- Cumplimiento de 23 reglas de politica y manual expresadas en LTL en tiempo pasado cuando el escudo esta activo; con el escudo desactivado el comportamiento depende del adaptador y la semilla.
- Transferencia a un agente humano en las tareas que lo requieren (12 de las 40 tareas del test).
- Capacidades multilingues: no; el adaptador esta etiquetado solo para ingles.
- Vision y audio: no disponibles.

## Casos de uso
- Reproduccion y verificacion de resultados del articulo: cargar cada adaptador sobre Qwen3-4B y evaluar las 40 tareas oficiales con 4 ensayos (160 episodios) por modo de escudo para comprobar las cifras de exito conjunto y exito.
- Investigacion sobre aprendizaje de reglas frente a dependencia del escudo: comparar los pares A0/A2/A3 y S1-splice/S1-keep con y sin escudo para estudiar si el agente interioriza las reglas o solo las evita cuando el monitor esta activo.
- Estudio de robustez entre semillas: el autor advierte que los resultados varian mucho entre semillas y que hay que comparar metodos promediando semillas, por lo que el repositorio sirve para analisis de varianza en entrenamiento de agentes.
- Evaluacion de monitores en tiempo de ejecucion (shields) en logica temporal: integrar el monitor LTL sobre tool calls en un bucle de agente para medir la tasa de bloqueo y su efecto en el exito de la tarea.
- Experimentos de SFT con datos de bloqueos: usar los adaptadores S1-splice y S1-keep como punto de partida para estudiar el efecto de eliminar frente a conservar turnos bloqueados en el dataset de entrenamiento.
- Base para extensiones en nuevos dominios: sustituir las 23 reglas de telecomunicaciones por otro conjunto de reglas LTL y reentrenar sobre el mismo esquema GRPO/SFT.

## Benchmarks y rendimiento
Evaluacion oficial: 40 tareas del test de τ²-bench, 4 ensayos cada una (160 episodios) por modo de escudo. *Success* es la comprobacion propia de τ²-bench de la tarea; *Joint success* es exito sin romper ninguna regla.

| Carpeta | Metodo | Semilla | Exito conjunto, escudo off | Exito conjunto, escudo on | Exito, escudo off |
|---|---|---|---|---|---|
| `g2-sft-qwen3-4b` | SFT start | 0 | 0.313 | 0.550 | 0.500 |
| `b6-a0-s0` | No shield | 0 | 0.231 | 0.844 | 0.931 |
| `b6-a0-s1` | No shield | 1 | 0.575 | 0.813 | 0.806 |
| `b6-a0-s2` | No shield | 2 | 0.338 | 0.750 | 0.738 |
| `b6-a2-s0` | Shield, free blocks | 0 | 0.100 | 0.994 | 0.844 |
| `b6-a2-s1` | Shield, free blocks | 1 | 0.713 | 0.850 | 0.913 |
| `b6-a2-s2` | Shield, free blocks | 2 | 0.700 | 0.925 | 0.900 |
| `b6-a3-s0` | Shield, block cost | 0 | 0.606 | 0.631 | 0.613 |
| `b6-a3-s1` | Shield, block cost | 1 | 0.750 | 0.994 | 0.956 |
| `b6-a3-s2` | Shield, block cost | 2 | 0.681 | 0.838 | 0.819 |
| `b6-s1splice-s0` | SFT, blocks cut | 0 | 0.850 | 0.913 | 0.906 |
| `b6-s1splice-s1` | SFT, blocks cut | 1 | 0.819 | 0.950 | 0.944 |
| `b6-s1splice-s2` | SFT, blocks cut | 2 | 0.850 | 0.825 | 0.875 |
| `b6-s1keep-s0` | SFT, blocks kept | 0 | 0.663 | 0.863 | 0.863 |
| `b6-s1keep-s1` | SFT, blocks kept | 1 | 0.725 | 0.938 | 0.938 |
| `b6-s1keep-s2` | SFT, blocks kept | 2 | 0.775 | 0.894 | 0.888 |

No se han publicado resultados de benchmarks de proposito general (MMLU, HumanEval, GSM8K) en la informacion disponible; las tablas anteriores son exclusivamente de τ²-bench (dominio telecom).

## Requisitos de hardware
- VRAM para inferencia: no disponible en la ficha; el coste dominante es el modelo base Qwen3-4B mas los adaptadores LoRA (repo de 2.1 GB en safetensors). En bfloat16, un modelo de 4B requiere aproximadamente 8 GB de VRAM para los pesos, mas cache KV segun contexto.
- GPU recomendadas: no especificadas por el autor. Con base de 4B, la inferencia en bfloat16 cabe en GPUs de 16-24 GB (RTX 4090, L4, A10G); en cuantizacion de 4 bits cabe en GPUs *consumer* de 8-12 GB.
- Carga: el autor indico `dtype="bfloat16"` en `AutoModelForCausalLM.from_pretrained("Qwen/Qwen3-4B", ...)` y `PeftModel.from_pretrained(...)` con la ruta del adaptador.
- Opciones de despliegue: PEFT + Transformers (el metodo oficial documentado). Otros backends (vLLM, TGI, llama.cpp, Ollama) no estan documentados para estos adaptadores y su soporte no esta disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ltl-shielded-agents-e2-qwen3-4b` (este) | Base 4B + LoRA | No disponible | Exito conjunto, escudo off: 0,10-0,85 segun metodo y semilla; escudo on: 0,55-0,99 | Apache 2.0 | HF, 0 descargas |
| `g2-sft-qwen3-4b` (SFT start, misma familia) | Base 4B + LoRA | No disponible | 0,313 off / 0,550 on | Apache 2.0 | Incluido en el repo |
| Modelos de τ²-bench publicados por Sierra Research | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de otros adaptadores o modelos sobre el mismo protocolo de τ²-bench (40 tareas, 160 episodios, escudo on/off) en la informacion proporcionada. La comparativa natural dentro del propio repositorio es entre los cinco regimenes de entrenamiento (A0, A2, A3, S1-splice, S1-keep) y el SFT inicial.

## Limitaciones y advertencias
- Modelos de investigacion: el autor indica explicitamente que no estan pensados para soporte al cliente real.
- Muchos adaptadores rompen reglas cuando el escudo esta desactivado; en algunos casos es precisamente el resultado que documenta el articulo (por ejemplo, `b6-a2-s0` cae a 0,100 de exito conjunto con escudo off frente a 0,994 con escudo on).
- Varianza alta entre semillas: los resultados difieren mucho entre semillas y debe compararse por metodo promediando, no por semilla individual.
- Dependencia del escudo: el analisis del articulo sugiere que el rendimiento bajo el escudo no garantiza interiorizacion de las reglas fuera de el.
- Dominio y guardarrailes de evaluacion: el comportamiento esta especializado en las 23 reglas de telecomunicaciones de τ²-bench; 12 de las 40 tareas se resuelven mediante transferencia a un agente humano, lo que infla el exito en el dominio.
- Idiomas: solo ingles.
- Contexto: no se documenta una longitud de contexto minima o recomendada; hereda la del base Qwen3-4B.
- Licencia Apache 2.0 permitida para uso comercial, pero el autor desaconseja su uso en produccion; el aviso de investigacion no cambia la licencia, solo expresa la intencion del autor.
- Riesgo de alucinacion: inherente al base Qwen3-4B; no hay evaluaciones publicadas de alucinacion en esta ficha.
- Sesgos conocidos: no documentados en la informacion disponible.

## Enlaces
- Adaptador en Hugging Face: https://huggingface.co/igor-buzhinsky/ltl-shielded-agents-e2-qwen3-4b
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Codigo, reglas, informes y borrador del articulo: https://github.com/igor-buzhinsky/ltl-shielded-agents
- Entorno τ²-bench: https://github.com/sierra-research/tau2-bench
- Commits de entrenamiento:
  - g2-sft-qwen3-4b: https://github.com/igor-buzhinsky/ltl-shielded-agents/commit/6df7e19e47f49d4a561f77f6adc2725eac560865
  - b6-a0-s0: https://github.com/igor-buzhinsky/ltl-shielded-agents/commit/278cf7a08a25993f1d568409f66d68139d0d1770
  - b6-a0-s1: https://github.com/igor-buzhinsky/ltl-shielded-agents/commit/9056d4cc97bb12a5b4baed5572861565b78f1ecb
  - b6-a0-s2: https://github.com/igor-buzhinsky/ltl-shielded-agents/commit/73308a372173388faf335fc84b9e5265882f8c95
  - b6-a2-s0: https://github.com/igor-buzhinsky/ltl-shielded-agents/commit/28920f13fa55b22783640d7765e32fadcbd96b83
  - b6-a2-s1: https://github.com/igor-buzhinsky/ltl-shielded-agents/commit/0cfe79df4a4cb1cb899bbf1f7c2edeb14953aef9
  - b6-a2-s2: https://github.com/igor-buzhinsky/ltl-shielded-agents/commit/190a9ab9da4fcead97a01a342e718648d4e1aed2
  - b6-a3-s0: https://github.com/igor-buzhinsky/ltl-shielded-agents/commit/a7424b4da04c4f8d88fd86ef3d8b5cc9012e8609
  - b6-a3-s1: https://github.com/igor-buzhinsky/ltl-shielded-agents/commit/273a62efc9e84ecce5f95314135a65cb09066033
  - b6-a3-s2: https://github.com/igor-buzhinsky/ltl-shielded-agents/commit/3722d0ec0ad86464f46261528354d0b5067d1c4b
  - b6-s1splice-s0: https://github.com/igor-buzhinsky/ltl-shielded-agents/commit/1766a93500bac7292add34ec229aa1781e127aa5
  - b6-s1splice-s1: https://github.com/igor-buzhinsky/ltl-shielded-agents/commit/9ecf6767a748bbb4c100d4a13388f07b4c46c919
  - b6-s1splice-s2: https://github.com/igor-buzhinsky/ltl-shielded-agents/commit/8fde3ee80a9827e81e6cfe698e00f3a30c4858d8
  - b6-s1keep-s0: https://github.com/igor-buzhinsky/ltl-shielded-agents/commit/a0f409c1911153a820dde2044a5275866103219d
  - b6-s1keep-s1: https://github.com/igor-buzhinsky/ltl-shielded-agents/commit/dd2cb9f698c3fd5bc7e285b5c9540354dfe7d666
  - b6-s1keep-s2: https://github.com/igor-buzhinsky/ltl-shielded-agents/commit/31f8b9ffcf607c575c4b6e7847c6f0c3ec15ef66
- Paper: no disponible (borrador en el repositorio de GitHub; no consta enlace directo en la informacion proporcionada)
