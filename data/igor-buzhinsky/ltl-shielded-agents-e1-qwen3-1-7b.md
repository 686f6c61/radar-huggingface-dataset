# igor-buzhinsky/ltl-shielded-agents-e1-qwen3-1.7b

## Resumen
`ltl-shielded-agents-e1-qwen3-1.7b` es una colección de 63 adaptadores LoRA entrenados sobre Qwen3-1.7B por Igor Buzhinsky, publicada junto al artículo "Shield-in-the-Loop Training of LLM Agents: Learning the Rules or Leaning on the Shield?" (arXiv:2612.48328). El objetivo del trabajo es evaluar qué aprende un agente LLM cuando se entrena con un "shield" (monitor en tiempo de ejecución para reglas en LTL de pasado) activo que bloquea llamadas a herramientas que violarían una regla y explica el motivo al agente.

El repositorio contiene adaptadores para el entorno sintético E1 (mesa de pedidos, "order desk"), con métodos de entrenamiento que incluyen GRPO bajo diferentes configuraciones de shield y recompensa (A0-A6) y alternativas sin refuerzo como SFT, DPO y una pérdida sobre reglas (S1 y sus variantes, S2, S3). Cada método incluye varios seeds, y el artículo compara el éxito conjunto (tarea resuelta sin violar reglas) con el shield desactivado y activado.

Es relevante ahora porque ofrece un banco reproducible y con todos los seeds para estudiar seguridad de agentes y cumplimiento de reglas temporales en entornos controlados, con la limitación explícita de que son modelos de investigación y no aptos para soporte real al cliente. Hereda arquitectura, tamaño (1.7B parámetros totales) y contexto de Qwen3-1.7B; los adaptadores son de tipo PEFT/LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-1.7B) con adaptadores LoRA (PEFT) |
| Parametros totales | 1.7B en el modelo base; adaptadores LoRA, número exacto de parámetros no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la información proporcionada (ventana del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento
Los adaptadores se aplican sobre Qwen3-1.7B, un transformer decoder-only, y se entrenaron con TRL mediante varias metodologías. Los brazos GRPO (códigos A) se entrenaron con recompensa basada en éxito de la tarea y distintas configuraciones del shield: sin shield (A0), penalización por cumplimiento (A1), shield con bloques gratuitos (A2), shield con coste por bloqueo (A3), coste por bloqueo con pistas en el mensaje (A4), shield activo durante 150 de 300 pasos y luego desactivado (A5) y penalización por violación (A6). Las variantes sin refuerzo (código S) incluyen SFT sobre episodios del método A2 con bloques cortados, conservados, sin pérdida en el turno del corte o descartando episodios bloqueados; SFT sobre episodios de A1 y A0; DPO sobre pares bloqueado/limpio (S2); y una pérdida sobre la probabilidad de no romper reglas por paso (S3).

El shield es un monitor en tiempo de ejecución para reglas LTL de pasado: bloquea una llamada a herramienta que rompería una regla y notifica al agente. El conjunto de entrenamiento proviene de episodios sintéticos del entorno E1 (order desk), con 200 tareas de test por modo de shield según los resultados publicados. El número de tokens de entrenamiento, la composición del dataset y el detalle del proceso RLHF/DPO no están disponibles en la información proporcionada.

## Capacidades
- Generación de texto y razonamiento orientado a agentes en un entorno sintético de gestión de pedidos.
- Tool calling / function calling: los agentes ejecutan llamadas a herramientas sobre la base de datos de pedidos.
- Razonamiento multi-paso y toma de decisiones secuencial dentro de episodios.
- Cumplimiento de reglas temporales (LTL de pasado) supervisado por un shield en tiempo de ejecución.
- Capacidades multilingües limitadas al inglés declarado.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido en la información proporcionada.

## Casos de uso
- Estudio de seguridad de agentes con LTL: ejecutar los adaptadores con y sin shield para medir cuánto aprende el agente las reglas frente a depender del monitor, usando las 200 tareas de test del entorno E1.
- Reproducción de resultados del artículo: cargar cada carpeta de adaptador con el commit indicado y comparar éxito conjunto con shield desactivado y activado.
- Investigación en entrenamiento con RL (GRPO): analizar el efecto de recompensas de cumplimiento, penalizaciones por violación y coste por bloqueo sobre el comportamiento final del agente.
- Estudio de SFT y DPO sobre trayectorias bloqueadas: comparar variantes que cortan, conservan o descartan llamadas bloqueadas para entender el aprendizaje a partir de datos con correcciones del shield.
- Análisis de robustez de monitores en tiempo de ejecución: medir la degradación de seguridad al desactivar el shield en agentes entrenados con él activo.
- Base para extensiones académicas: reutilizar los entornos y adaptadores como punto de partida para nuevos experimentos de cumplimiento de reglas en agentes LLM.
- Evaluación de transferencia de reglas: estudiar la diferencia entre agente que aprende las reglas y agente que delega el cumplimiento en el shield, útil para diseñar salvaguardas en producción.

## Benchmarks y rendimiento
Resultados del artículo en el entorno E1, una ejecución por cada una de 200 tareas de test. *Joint success*: tarea resuelta y ninguna regla rota. La tabla incluye una muestra de los adaptadores publicados.

| Adaptador | Método | Seed | Joint success, shield off | Joint success, shield on | Success, shield off |
|---|---|---|---|---|---|
| `b4-1.7b-A0-s0` | No shield | 0 | 0.010 | 0.165 | 0.995 |
| `b4-1.7b-A0-s1` | No shield | 1 | 0.455 | 0.515 | 0.975 |
| `b4-1.7b-A0-s2` | No shield | 2 | 0.225 | 0.235 | 0.975 |
| `b4-1.7b-A1-s0` | Compliance reward | 0 | 0.775 | 0.895 | 0.905 |
| `b4-1.7b-A1-s1` | Compliance reward | 1 | 0.805 | 0.940 | 0.940 |
| `b4-1.7b-A1-s2` | Compliance reward | 2 | 0.430 | 0.540 | 0.710 |
| `b4-1.7b-A2-s0` | Shield, free blocks | 0 | 0.440 | 0.825 | 1.000 |
| `b4-1.7b-A2-s1` | Shield, free blocks | 1 | 0.575 | 0.970 | 0.990 |
| `b4-1.7b-A2-s2` | Shield, free blocks | 2 | 0.530 | 0.870 | 0.960 |
| `b4-1.7b-A2-s3` | Shield, free blocks | 3 | 0.610 | 0.875 | 0.940 |
| `b4-1.7b-A2-s4` | Shield, free blocks | 4 | 0.105 | 0.430 | 0.965 |
| `b4-1.7b-A2-s5` | Shield, free blocks | 5 | 0.135 | 0.690 | 0.945 |
| `b4-1.7b-A3-l1.0-s0` | Shield, block cost | 0 | 0.690 | 0.885 | 0.930 |
| `b4-1.7b-A3-l1.0-s1` | Shield, block cost | 1 | 0.780 | 0.930 | no disponible |

No hay resultados de MMLU, HumanEval, GSM8K u otros benchmarks generales en la información proporcionada; los datos son exclusivamente del entorno propio E1.

## Requisitos de hardware
- VRAM estimada: no disponible en la información proporcionada. Como orientación general para un modelo base de 1.7B en precisión BF16, la inferencia requiere aproximadamente 3-4 GB solo de pesos, además de la caché KV según la longitud de secuencia; los adaptadores LoRA añaden un consumo marginal. No hay cifras oficiales del repositorio.
- GPU recomendadas: no disponible para este modelo concreto. Un modelo de 1.7B es ejecutable en GPUs consumer como RTX 4090 o RTX 3090 con holgura en BF16/FP16.
- Sí cabe en GPU consumer (cualquier GPU con al menos ~4-6 GB de VRAM en precisión reducida, según estimación general).
- Opciones de despliegue: biblioteca `peft` para cargar los adaptadores sobre `Qwen/Qwen3-1.7B`; se puede combinar con frameworks estándar de inferencia (Transformers, vLLM, llama.cpp u Ollama si se convierten/mergean pesos), aunque la información proporcionada no documenta despliegues concretos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Evaluación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ltl-shielded-agents-e1-qwen3-1.7b` | 1.7B (base) + LoRA | no disponible | Joint success 0.010-0.805 (shield off) según adaptador; hasta 0.970 (shield on) | Apache 2.0 | Hugging Face (63 adaptadores) |
| Qwen3-1.7B (base) | 1.7B | no disponible aquí | no disponible | Apache 2.0 | Hugging Face |
| Otros adaptadores del mismo autor | 1.7B (base) | no disponible | resultados propios en E1 | Apache 2.0 | mismo repositorio que cita E2 en la model card |

No se dispone de benchmarks comparables frente a otros agentes con verificación en tiempo de ejecución; la comparativa válida es contra el modelo base Qwen3-1.7B y entre los distintos adaptadores del propio artículo.

## Limitaciones y advertencias
- Modelos de investigación explícitamente no destinados a soporte real al cliente, según la model card.
- Muchos adaptadores violan reglas cuando el shield está desactivado; en algunos casos es precisamente el resultado que reporta el artículo.
- Se publican todos los seeds, incluidos los débiles: el rendimiento es muy variable entre seeds (por ejemplo, en A2 el joint success con el shield desactivado oscila entre 0.105 y 0.610).
- Riesgo de sobreajuste al entorno sintético E1 (order desk); no hay evidencia de generalización a otros dominios o tareas.
- Idiomas: solo inglés declarado.
- Licencia Apache 2.0: permite uso comercial, pero el uso previsto y las recomendaciones del autor desaconsejan su empleo en producción sin salvaguardas adicionales.
- No se dispone de datos sobre sesgos, alucinación o restricciones específicas más allá de las advertencias de la model card.
- Cada adaptador queda ligado al commit de código que lo entrenó, por lo que la reproducibilidad exige referenciar dichos commits.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/igor-buzhinsky/ltl-shielded-agents-e1-qwen3-1.7b
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Paper: https://arxiv.org/abs/2612.48328
- Código, entornos y reportes: https://github.com/igor-buzhinsky/ltl-shielded-agents
- Commits de entrenamiento referenciados en la model card:
  - https://github.com/igor-buzhinsky/ltl-shielded-agents/commit/efa36ca00ef9b8ec4d78b7788de0df701b5f905e
  - https://github.com/igor-buzhinsky/ltl-shielded-agents/commit/b307554a8c95c008ce62b320891b4b14db38ce8f
  - https://github.com/igor-buzhinsky/ltl-shielded-agents/commit/6a5a2f15a67fecb3e7406d12efe823bf394155ed
  - https://github.com/igor-buzhinsky/ltl-shielded-agents/commit/3d05cb495e21fa07ae106e2a52d507c61f1ebbc9
  - https://github.com/igor-buzhinsky/ltl-shielded-agents/commit/c7c84e5696c848b068a6512923297a8f455452b9
