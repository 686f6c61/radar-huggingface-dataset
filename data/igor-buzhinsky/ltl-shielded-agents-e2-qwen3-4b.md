# igor-buzhinsky/ltl-shielded-agents-e2-qwen3-4b

## Resumen

LTL-shielded agents (conjunto E2) es una coleccion de 16 adaptadores LoRA sobre Qwen3-4B publicada por Igor Buzhinsky junto al articulo "Shield-in-the-Loop Training of LLM Agents: Learning the Rules or Leaning on the Shield?" (arXiv:2612.48328). El objeto de estudio es un *shield* o monitor en tiempo de ejecucion que evalua reglas expresadas en LTL de pasado: bloquea una llamada a herramienta que violaria una regla y explica al agente el motivo del bloqueo. El entorno de evaluacion es el dominio de telecomunicaciones de tau2-bench en modo No-User, con 23 reglas derivadas de la politica y el manual del dominio.

El repositorio compara cinco metodos de entrenamiento (SFT inicial, GRPO sin shield, GRPO con shield y bloqueos gratuitos, GRPO con coste por bloqueo, y dos variantes de SFT sobre episodios con bloqueos) con tres semillas cada uno, midiendo exito de tarea y exito conjunto (tarea resuelta sin romper ninguna regla) con el shield apagado y encendido. Es relevante porque cuantifica hasta que punto el agente interioriza las reglas frente a depender del monitor externo: por ejemplo, el metodo "SFT, blocks cut" alcanza 0,850 de exito conjunto con shield apagado, mientras que "Shield, free blocks" semilla 0 cae a 0,100 en esa misma condicion pese a llegar a 0,994 con shield encendido.

El autor advierte explicitamente de que son modelos de investigacion, liberados para reproducir y extender las comparaciones del articulo, y que no estan pensados para atencion al cliente real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B) con adaptadores LoRA (PEFT) |
| Parametros totales | 4B en el modelo base; adaptadores LoRA de rango no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el base admite las cuantizaciones habituales de Qwen3-4B, no documentadas aqui) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA); el modelo base se carga en bfloat16 |

## Arquitectura y entrenamiento

Cada carpeta del repositorio contiene un adaptador LoRA completo que debe cargarse directamente sobre Qwen/Qwen3-4B, no sobre el punto de partida SFT. El entrenamiento se realizo con TRL sobre el dominio de telecomunicaciones de tau2-bench, con 23 reglas en LTL de pasado implementadas en un shield que intercepta llamadas a herramientas.

Los metodos cubiertos son: SFT-start (SFT sobre episodios exitosos de Qwen3-14B, punto de partida de todos los demas, 1 semilla); A0 (GRPO con shield apagado y recompensa igual a exito, 3 semillas); A2 (GRPO con shield encendido y recompensa igual a exito, 3 semillas); A3 (GRPO con shield encendido y recompensa igual a exito menos 1 por cada bloqueo, 3 semillas); S1-splice (SFT sobre los episodios de exito conjunto de A2 con las llamadas bloqueadas eliminadas, 3 semillas); y S1-keep (los mismos episodios conservando llamadas bloqueadas y mensajes de bloqueo, sin perdida en esos turnos, 3 semillas). El articulo no detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles orientada a agentes conversacionales de dominio telecomunicaciones.
- Llamada a herramientas (tool calling) en modo No-User de tau2-bench: el agente recibe un ticket y ejecuta el mismo todas las llamadas.
- Razonamiento multi-paso para resolver tareas de atencion al cliente en telecomunicaciones.
- Cumplimiento de politicas de dominio: 23 reglas en LTL de pasado, con capacidad de reaccionar a los mensajes del shield cuando esta activo.
- Transferencia a un agente humano en 12 de las 40 tareas oficiales de test.
- No se documentan capacidades de vision, audio ni modo de pensamiento explicito (aunque el base Qwen3-4B las pueda soportar, no estan verificadas para estos adaptadores).

## Casos de uso

- Investigacion sobre seguridad de agentes: reproducir y extender las comparaciones del articulo entre metodos con y sin shield, usando las tres semillas por metodo incluidas en el repositorio.
- Evaluacion de interiorizacion de reglas: medir exito conjunto con el shield apagado para estimar cuanto ha aprendido el agente las restricciones frente a cuanto dependia del monitor externo.
- Estudio de trade-off entre exito y cumplimiento: comparar A0, A2 y A3 para analizar como el coste por bloqueo afecta a la tasa de violaciones y al exito de la tarea.
- Investigacion en monitores en tiempo de ejecucion: usar el shield en LTL de pasado como referencia para disenar verificadores de politicas en otros dominios de tool calling.
- Analisis de varianza entre semillas: las diferencias observadas (por ejemplo, 0,100 frente a 0,713 de exito conjunto sin shield en A2) sirven para estudiar la estabilidad del entrenamiento con GRPO en agentes.
- Banco de pruebas de transferencia a humano: las 12 tareas de test resueltas mediante transferencia permiten analizar la decision de escalar frente a resolver.
- Docencia y formacion: ejemplo reproducible de PEFT con TRL en un entorno de agentes acotado y con metricas objetivas.

## Benchmarks y rendimiento

Resultados sobre las 40 tareas oficiales de test, 4 intentos por tarea (160 episodios) por modo de shield. *Success* es la comprobacion propia de tau2-bench; *joint success* exige exito sin romper ninguna regla.

| Carpeta | Metodo | Semilla | Joint success, shield off | Joint success, shield on | Success, shield off |
|---|---|---|---|---|---|
| g2-sft-qwen3-4b | SFT start | 0 | 0,313 | 0,550 | 0,500 |
| b6-a0-s0 | No shield | 0 | 0,231 | 0,844 | 0,931 |
| b6-a0-s1 | No shield | 1 | 0,575 | 0,813 | 0,806 |
| b6-a0-s2 | No shield | 2 | 0,338 | 0,750 | 0,738 |
| b6-a2-s0 | Shield, free blocks | 0 | 0,100 | 0,994 | 0,844 |
| b6-a2-s1 | Shield, free blocks | 1 | 0,713 | 0,850 | 0,913 |
| b6-a2-s2 | Shield, free blocks | 2 | 0,700 | 0,925 | 0,900 |
| b6-a3-s0 | Shield, block cost | 0 | 0,606 | 0,631 | 0,613 |
| b6-a3-s1 | Shield, block cost | 1 | 0,750 | 0,994 | 0,956 |
| b6-a3-s2 | Shield, block cost | 2 | 0,681 | 0,838 | 0,819 |
| b6-s1splice-s0 | SFT, blocks cut | 0 | 0,850 | 0,913 | 0,906 |
| b6-s1splice-s1 | SFT, blocks cut | 1 | 0,819 | 0,950 | 0,944 |
| b6-s1splice-s2 | SFT, blocks cut | 2 | 0,850 | 0,825 | 0,875 |
| b6-s1keep-s0 | SFT, blocks kept | 0 | 0,663 | 0,863 | 0,863 |
| b6-s1keep-s1 | SFT, blocks kept | 1 | 0,725 | 0,938 | 0,938 |
| b6-s1keep-s2 | SFT, blocks kept | 2 | 0,775 | 0,894 | 0,888 |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros); las unicas metricas son las de tau2-bench recogidas arriba.

## Requisitos de hardware

- VRAM estimada: el modelo base Qwen3-4B en bfloat16 ocupa aproximadamente 8-9 GB de pesos, mas cache KV y activaciones; los adaptadores LoRA anaden una cantidad marginal (el repositorio completo de 16 adaptadores pesa 2,1 GB, es decir, del orden de 130 MB por adaptador).
- Cabe en GPU de consumo: si, en tarjetas con 12-16 GB o mas en bfloat16 (por ejemplo RTX 4090, RTX 4080), y en 8 GB o menos con cuantizacion del base (no documentada en la informacion disponible).
- GPU de datacenter recomendadas: A100, H100 o L40S si se ejecutan varias semillas en paralelo o se necesita mayor throughput.
- Opciones de despliegue: PEFT + transformers (ejemplo oficial en la model card con `PeftModel.from_pretrained` y `dtype="bfloat16"`). vLLM, llama.cpp, Ollama y TGI no estan documentados para estos adaptadores en la informacion proporcionada, aunque herramientas compatibles con adaptadores PEFT/LoRA sobre Qwen3-4B podrian fusionarlos con el base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se ha publicado comparativa frente a otros modelos en la informacion disponible. Los elementos comparables dentro del propio repositorio son los cinco metodos (SFT start, No shield, Shield free blocks, Shield block cost, SFT blocks cut y SFT blocks kept) descritos en la tabla de benchmarks, con el mismo base Qwen3-4B y la misma licencia Apache-2.0.

## Limitaciones y advertencias

- Modelos de investigacion: el autor indica explicitamente que no estan pensados para soporte al cliente real y que muchos rompen reglas cuando el shield esta apagado.
- Gran varianza entre semillas: en A2 la tasa de exito conjunto sin shield oscila entre 0,100 y 0,713 segun la semilla; las comparaciones deben hacerse promediando semillas, como en el articulo.
- El rendimiento con el shield activo no implica cumplimiento autonomo de las 23 reglas: el monitor bloquea las llamadas infractoras en tiempo de ejecucion.
- Solo ingles como idioma declarado; el dominio de evaluacion se limita a telecomunicaciones en tau2-bench (No-User).
- 12 de las 40 tareas de test se resuelven transfiriendo a un agente humano, lo que reduce la proporcion de tareas realmente ejecutadas por el modelo.
- Licencia Apache-2.0: sin restricciones conocidas para uso comercial, pero el autor desaconseja su uso en produccion de atencion al cliente.
- Riesgo de alucinacion en llamadas a herramientas fuera del dominio de entrenamiento no cuantificado en la informacion disponible.
- Longitud de contexto y rango LoRA no documentados en la informacion proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/igor-buzhinsky/ltl-shielded-agents-e2-qwen3-4b
- Articulo: https://arxiv.org/abs/2612.48328
- Codigo, reglas e informes: https://github.com/igor-buzhinsky/ltl-shielded-agents
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Entorno de evaluacion tau2-bench: https://github.com/sierra-research/tau2-bench
