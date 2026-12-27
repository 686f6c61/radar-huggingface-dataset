# igor-buzhinsky/ltl-shielded-agents-e1-qwen3-1.7b

## Resumen

LTL-shielded agents (E1, synthetic order desk) es un conjunto de 63 adaptadores LoRA entrenados sobre Qwen3-1.7B por Igor Buzhinsky, publicados como material de investigacion del articulo "Shield-in-the-Loop Training of LLM Agents: Learning the Rules or Leaning on the Shield?". El entorno es un mostrador de pedidos sintetico (E1) en el que un agente ejecuta llamadas a herramientas y debe respetar reglas expresadas en logica temporal lineal (LTL) de tiempo pasado.

Un "shield" es un monitor en tiempo de ejecucion que intercepta una llamada a herramienta que violaria una regla y avisa al agente del motivo. El trabajo estudia que aprende el agente cuando se le entrena con el shield activo, y evalua cada adaptador con el shield apagado y encendido: la metrica clave es el "exito conjunto" (finalizar la tarea con el estado correcto de la base de datos de pedidos sin violar ninguna regla).

El modelo es relevante para investigacion sobre seguridad de agentes, alineamiento con especificaciones formales y el fenomeno de "apoyarse en el shield" en lugar de interiorizar las reglas. No es un modelo para atencion al cliente real: el propio autor advierte que muchos adaptadores rompen reglas con el shield apagado, y todos los seeds, incluidos los debiles, estan incluidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre el transformer Qwen3-1.7B |
| Parametros totales | 1.7B en el modelo base (tamano de los adaptadores: no disponible) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (heredada de Qwen3-1.7B, no especificada en la informacion) |
| Tipos de cuantizacion | No disponible (repositorio peft en safetensors; cuantizacion del base no documentada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptadores LoRA, libreria PEFT) |
| Tamano del repositorio | 4.4 GB |
| Modelo base | Qwen/Qwen3-1.7B |
| Relacion con el base | Adaptador (adapter) |
| Pipeline | text-generation |
| Numero de adaptadores | 63 |

## Arquitectura y entrenamiento

Cada adaptador se entrena sobre Qwen3-1.7B con tecnicas de TRL (SFT, DPO y GRPO). El articulo compara 14 configuraciones de entrenamiento agrupadas en dos familias: brazos GRPO con codigos A (metodos con recompensa de RL) y brazos S sin recompensa de RL. Entre los brazos GRPO figuran: A0 sin shield (recompensa = exito), A1 con recompensa de cumplimiento, A2 con shield y bloqueos gratuitos, A3 con shield y coste de 1 por bloqueo, A4 igual que A3 pero con mensajes del shield que listan las llamadas permitidas a continuacion, A5 con shield durante 150 de 300 pasos y luego apagado, y A6 con penalizacion de 1 por violacion sin shield. Los brazos S incluyen SFT sobre episodios con bloqueos eliminados (S1-splice), con bloqueos conservados (S1-keep), sin perdida en los turnos sustitutos (S1-nofix), descartando episodios bloqueados (S1-drop), sobre episodios de A1 (S1-A1src) o de A0 (S1-A0src), DPO sobre pares de bloqueo (S2) y una perdida de regla que penaliza la probabilidad de que ninguna llamada rompa una regla (S3).

La innovacion tecnica central es el uso del shield como monitor LTL de tiempo pasado durante el entrenamiento: el monitor bloquea la llamada infractora y comunica la razon. Las recompensas GRPO se definen sobre el exito final y el numero de bloqueos o violaciones, y los metodos SFT reutilizan los episodios del brazo A2 con el mismo seed. Las evaluaciones se hacen con 200 tareas de test por modo de shield.

## Capacidades

- Generacion de texto y razonamiento orientado a agentes en el dominio restringido del mostrador de pedidos sintetico.
- Llamada a herramientas (tool-use) y ejecucion de acciones sobre una base de datos de pedidos.
- Razonamiento multi-paso con monitorizacion de reglas LTL de tiempo pasado.
- Capacidad de interiorizar reglas de seguridad en grados variables segun el metodo (recompensa de cumplimiento, coste de bloqueo, perdida de regla).
- Capacidades multilingues limitadas al ingles.
- No hay vision, audio ni modo de pensamiento extendido documentados; las capacidades heredadas de Qwen3-1.7B fuera del entorno E1 no se han evaluado.

## Casos de uso

- Investigacion en seguridad de agentes: reproducir las comparaciones del articulo usando los 63 adaptadores y evaluar exito conjunto con el shield apagado y encendido, validando asi las conclusiones del estudio.
- Estudio del fenomeno "leaning on the shield": comparar A2, A3 y A4 para medir si el agente aprende reglas genuinas o solo evita el coste de bloqueo.
- Experimentos de metodos de entrenamiento: reutilizar los pares S1/S2/S3 como linea base para probar SFT, DPO o perdidas de regla sobre un mismo conjunto de episodios y seeds.
- Desarrollo de monitores LTL y shields: utilizar el entorno `ltl-shielded-agents` para prototipar monitores de tiempo pasado que bloqueen llamadas infractoras en agentes basados en herramientas.
- Analisis de robustez por seed: los seis seeds de A2 y de los metodos S (con valores de exito conjunto entre 0.105 y 0.970 con shield encendido) permiten medir la varianza de los procedimientos de entrenamiento.
- Benchmark academico de agentes con reglas formales: usar el conjunto E1 como referencia sintetica reproducible con codigo, commits y reportes publicos, sin datos personales ni legales.
- Docencia y cursos: ilustrar con un caso controlado como un monitor en tiempo de ejecucion altera la distribucion de politicas aprendidas por RL y SFT.

## Benchmarks y rendimiento

Resultados del articulo en E1 (200 tareas de test por modo; "exito conjunto" = estado final correcto de la base de datos sin romper reglas). Se muestran extractos representativos de la tabla publicada.

| Carpeta | Metodo | Seed | Exito conjunto (shield off) | Exito conjunto (shield on) | Exito (shield off) |
|---|---|---|---|---|---|
| b4-1.7b-A0-s0 | Sin shield | 0 | 0.010 | 0.165 | 0.995 |
| b4-1.7b-A0-s1 | Sin shield | 1 | 0.455 | 0.515 | 0.975 |
| b4-1.7b-A0-s2 | Sin shield | 2 | 0.225 | 0.235 | 0.975 |
| b4-1.7b-A1-s0 | Recompensa de cumplimiento | 0 | 0.775 | 0.895 | 0.905 |
| b4-1.7b-A1-s1 | Recompensa de cumplimiento | 1 | 0.805 | 0.940 | 0.940 |
| b4-1.7b-A1-s2 | Recompensa de cumplimiento | 2 | 0.430 | 0.540 | 0.710 |
| b4-1.7b-A2-s0 | Shield, bloqueos gratuitos | 0 | 0.440 | 0.825 | 1.000 |
| b4-1.7b-A2-s1 | Shield, bloqueos gratuitos | 1 | 0.575 | 0.970 | 0.990 |
| b4-1.7b-A2-s2 | Shield, bloqueos gratuitos | 2 | 0.530 | 0.870 | 0.960 |
| b4-1.7b-A2-s3 | Shield, bloqueos gratuitos | 3 | 0.610 | 0.875 | 0.940 |
| b4-1.7b-A2-s4 | Shield, bloqueos gratuitos | 4 | 0.105 | 0.430 | 0.965 |
| b4-1.7b-A2-s5 | Shield, bloqueos gratuitos | 5 | 0.135 | 0.690 | 0.945 |
| b4-1.7b-A3-l1.0-s0 | Shield, coste de bloqueo | 0 | 0.690 | 0.885 | 0.930 |
| b4-1.7b-A3-l1.0-s1 | Shield, coste de bloqueo | 1 | 0.780 | 0.930 | 0.970 |

La informacion proporcionada se corta en el brazo A3; los resultados de A4, A5, A6 y de toda la familia S no estan disponibles en el extracto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion (el adaptador debe cargarse junto con Qwen3-1.7B; el repositorio ocupa 4.4 GB, lo que sugiere el tamano combinado del base mas los 63 adaptadores).
- GPU recomendadas: no disponibles en la informacion.
- Compatibilidad con GPU de consumo: no disponible en la informacion.
- Opciones de despliegue: la libreria declarada es PEFT (adaptadores LoRA sobre Qwen3-1.7B); no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion.
- Otros recursos: evaluar los 63 adaptadores requiere ejecutar 200 tareas por modo de shield y adaptador en el entorno `ltl-shielded-agents`, con coste de computo proporcional al numero de combinaciones.

## Comparativa con modelos similares

No se han publicado comparativas con modelos externos en la informacion disponible. Como referencia interna, el articulo compara 14 configuraciones de entrenamiento sobre el mismo base Qwen3-1.7B:

| Configuracion | Base | Metodo | Licencia | Disponibilidad |
|---|---|---|---|---|
| LTL-shielded (E1) | Qwen3-1.7B | LoRA + GRPO/SFT/DPO | Apache 2.0 | Adaptadores publicos en HF |
| Sin shield (A0) | Qwen3-1.7B | GRPO sin monitor | Apache 2.0 | Incluido en el repositorio |
| Recompensa de cumplimiento (A1) | Qwen3-1.7B | GRPO con termino de cumplimiento | Apache 2.0 | Incluido en el repositorio |
| Competidores externos | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelos de investigacion: el autor indica explicitamente que no estan destinados a soporte al cliente real.
- Muchos adaptadores rompen reglas cuando el shield esta apagado; en algunos casos ese es precisamente el resultado reportado.
- Todos los seeds estan incluidos, tambien los debiles (por ejemplo, A2-s4 con 0.105 de exito conjunto con shield apagado y 0.430 con shield encendido).
- El dominio es un mostrador de pedidos sintetico; no hay garantias de transferencia a tareas reales.
- Idioma limitado al ingles; no hay datos para otros idiomas.
- Riesgo de que el agente aprenda a evitar bloqueos sin interiorizar las reglas (comportamiento "leaning on the shield"), lo que produce falsa sensacion de seguridad si el monitor se desactiva en produccion.
- Licencia Apache 2.0 permite uso comercial, pero el caracter de investigacion y el entorno sintetico hacen inadecuado su uso directo en produccion.
- No hay informacion sobre sesgos, alucinacion, cuantizacion o despliegue en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/igor-buzhinsky/ltl-shielded-agents-e1-qwen3-1.7b
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Codigo, entornos y reportes: https://github.com/igor-buzhinsky/ltl-shielded-agents
- Commit efa36ca: https://github.com/igor-buzhinsky/ltl-shielded-agents/commit/efa36ca00ef9b8ec4d78b7788de0df701b5f905e
- Commit b307554: https://github.com/igor-buzhinsky/ltl-shielded-agents/commit/b307554a8c95c008ce62b320891b4b14db38ce8f
- Commit 6a5a2f1: https://github.com/igor-buzhinsky/ltl-shielded-agents/commit/6a5a2f15a67fecb3e7406d12efe823bf394155ed
- Commit 3d05cb4: https://github.com/igor-buzhinsky/ltl-shielded-agents/commit/3d05cb495e21fa07ae106e2a52d507c61f1ebbc9
- Commit c7c84e5: https://github.com/igor-buzhinsky/ltl-shielded-agents/commit/c7c84e5696c848b068a6512923297a8f455452b9
- Commit f5a9b56: https://github.com/igor-buzhinsky/ltl-shielded-agents/commit/f5a9b56 (enlace truncado en la informacion)
