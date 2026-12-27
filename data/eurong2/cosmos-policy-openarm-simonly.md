# Eurong2/cosmos-policy-openarm-simonly

## Resumen
Cosmos Policy (Predict2.5-2B) for OpenArm, trained on simulation only es un modelo de politica robotica desarrollado por el usuario Eurong2 sobre la base de Cosmos-Predict2.5-2B. Se trata de un ajuste fino orientado al robot bimanual OpenArm, con comandos articulares de 28 dimensiones y trozos de accion (action chunk) de 32 pasos. La entrada combina imagen RGB junto con un render del robot y una instruccion en lenguaje natural incrustada mediante Cosmos-Reason1.

Es relevante en el contexto de la robotica basada en modelos fundacionales ("world models" aplicados a politicas de control), ya que demuestra la adaptacion de un modelo de prediccion de video de 2.000 millones de parametros a una tarea concreta de manipulacion. El entrenamiento se realizo durante 40.000 pasos con tamano de lote 100 sobre 7.412 episodios simulados de pick-and-place (referencia `openarm_index/oa_v5sq20.json` en `Eurong2/rldx2-openarm-simonly`), sin emplear datos de robot real. Es importante senalar que el propio autor indica que el modelo no ha sido evaluado ni offline ni en el robot y que no existe todavia un servidor de politicas de OpenArm para este modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cosmos-Predict2.5 (modelo de prediccion de video con difusion, adaptado como politica) |
| Parametros totales | 2.000 millones (por el identificador Predict2.5-2B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles; recepcion de instrucciones en lenguaje natural via Cosmos-Reason1, idiomas no especificados |
| Licencia | no disponible |
| Formato de pesos | DCP (`.metadata` + `__*_0.distcp`); tamano del repo 4,1 GB |

## Arquitectura y entrenamiento
El modelo se apoya en Cosmos-Predict2.5-2B, un modelo de prediccion de video basado en difusion, reutilizado como politica robotica. La entrada al modelo combina imagenes RGB con un render del robot, y la instruccion textual se incorpora mediante incrustaciones generadas por Cosmos-Reason1, el componente de razonamiento visual-lenguaje de la familia Cosmos. La salida es un trozo de accion de 32 pasos sobre un espacio de comandos articulares de 28 dimensiones, adecuado para el robot bimanual OpenArm.

El ajuste fino se llevo a cabo durante 40.000 iteraciones con tamano de lote 100 sobre 7.412 episodios simulados de pick-and-place provenientes de `openarm_index/oa_v5sq20.json` (repositorio `Eurong2/rldx2-openarm-simonly`). No se utilizo ninguna muestra de robot real. El autor no detalla tecnicas adicionales como RLHF/DPO ni innovaciones especificas de decodificacion; unicamente se publican archivos de configuracion (`slurm/oa_v5sq20_sim_r1cap_b100_40k/config.yaml`) y pesos DCP (`checkpoints/iter_000040000/model/`).

## Capacidades
- Generacion de acciones de control para robot bimanual OpenArm en un espacio de 28 dimensiones articulares.
- Prediccion en formato de trozo de accion de 32 pasos, para reducir el coste de replanificacion a alta frecuencia.
- Condicionamiento multimodal con imagen RGB y render del robot.
- Recepcion de instrucciones en lenguaje natural incrustadas via Cosmos-Reason1.
- Tarea especifica entrenada: manipulacion de tipo pick-and-place en simulacion (sin datos reales).
- Sin soporte documentado de tool calling, function calling, despliegue como agente general ni modos de razonamiento extendido ("thinking mode").
- Capacidades multilingues: no disponibles.

## Casos de uso
- Manipulacion bimanual en simulacion: ejecutar pick-and-place sobre el robot OpenArm dentro de un entorno fisico simulado (Isaac, MuJoCo o equivalente), aprovechando el entrenamiento exclusivo con datos simulados.
- Generacion de politicas en pipelines de aprendizaje por imitacion: el modelo puede servir como inicializacion o linea base en experimentos de comportamiento robótico antes de realizar ajustes finos con datos reales.
- Evaluacion de tecnicas de world models para robotica: util como referencia para comparar enfoques de difusion aplicados a control frente a arquitecturas VLA mas clasicas.
- Investigacion en generalizacion sim-a-real: al haberse entrenado solo en simulacion, permite estudiar la brecha sim-to-real una vez que exista un servidor de politicas funcional.
- Prototipado de politicas instruccionales bimanuales: admite instrucciones en lenguaje natural a traves de Cosmos-Reason1 para tareas de recogida y colocacion en entornos recreados.
- Banco de pruebas de chunking de acciones: el trozo de 32 pasos permite experimentar con estrategias de replanificacion y frecuencia de control.
- Base para entrenamientos posteriores especificos (fine-tuning por tarea, variaciones de objetos o posiciones), partiendo de los 40.000 pasos publicados como punto de partida.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El propio autor senala que el modelo no ha sido evaluado ni offline ni sobre el robot real.

## Requisitos de hardware
- VRAM estimada: por el tamano del repositorio (4,1 GB) y los 2.000 millones de parametros, en precision completa (FP32) se necesitarian del orden de 8-10 GB solo para los pesos, mas overhead de inferencia; en FP16/BF16, ~4-5 GB de pesos; cuantizaciones no disponibles.
- GPU recomendadas: no disponibles de forma explicita; para inferencia de un modelo de difusion de 2B en FP16 se requiere como minimo una GPU consumer con 8-12 GB de VRAM (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4090). Para entrenamiento a 40.000 pasos y lote 100, se esperaria el uso de A100/H100 en cluster (el autor menciona configuracion de SLURM).
- Cabe en GPU consumer: probablemente si, en cuantizaciones como FP16/BF16 (estimacion no confirmada porque no se publican requisitos oficiales).
- Opciones de despliegue: no disponibles. El autor indica que no existe servidor de politicas de OpenArm para este modelo; el formato DCP (`.distcp`) sugiere su uso dentro del stack de entrenamiento de Cosmos/Isaac, no en vLLM, llama.cpp u Ollama (que estan pensados para modelos de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado de evaluacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eurong2/cosmos-policy-openarm-simonly | 2B | no disponible | sin evaluar (offline ni robot) | no disponible | Hugging Face, repo 4,1 GB |
| Cosmos-Predict2.5-2B (base) | 2B | no disponible | publicado por NVIDIA (referencia del autor) | no disponible en la informacion | disponible como base en el ecosistema Cosmos |
| Cosmos-Reason1 (VLM usado como codificador de instruccion) | no disponible | no disponible | referencia en la model card | no disponible en la informacion | usado como componente de este modelo |
| Otras politicas VLA de tamano 2B (p. ej. OpenVLA y similares) | ~7B en OpenVLA; no disponible en general | no disponible | no comparable con los datos aportados | no disponible en la informacion | no disponible en la informacion |

No se aportan datos suficientes para una comparativa numerica fiable con alternativas comparables en rendimiento.

## Limitaciones y advertencias
- Modelo no evaluado: ni offline ni sobre el robot real, segun el autor; cualquier uso en produccion carece de garantias.
- Entrenado exclusivamente en simulacion (7.412 episodios simulados de pick-and-place); se espera una brecha sim-to-real no cuantificada.
- Tarea muy acotada: pick-and-place bimanual sobre OpenArm con 28-D y chunk de 32 pasos; no hay evidencia de generalizacion a otras tareas, robots o espacios de accion.
- No existe servidor de politicas de OpenArm para este modelo, lo que impide un despliegue rapido.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribucion.
- Idiomas no disponibles; la calidad multilingue de las instrucciones via Cosmos-Reason1 no esta documentada.
- Riesgo de sobreajuste al conjunto simulado de 7.412 episodios; ausencia de datos reales.
- Formatos de pesos DCP (`.distcp`), no habituales en herramientas de inferencia estandar; requiere el stack de Cosmos/DCP para cargar los pesos.
- Sin benchmarks ni metricas de exito publicadas; no se puede comparar de forma objetiva con otras politicas.
- Sesgos: no se documentan, pero al ser un modelo de difusion basado en datos de simulacion, puede trasladar sesgos del entorno simulado.

## Enlaces
- Hugging Face: https://huggingface.co/Eurong2/cosmos-policy-openarm-simonly
- Repositorio de datos de simulacion citado: `Eurong2/rldx2-openarm-simonly` (referencia a `openarm_index/oa_v5sq20.json`, sin URL directa en la informacion)
- Configuracion de entrenamiento: `slurm/oa_v5sq20_sim_r1cap_b100_40k/config.yaml` (ruta interna del repo)
- Pesos DCP: `slurm/oa_v5sq20_sim_r1cap_b100_40k/checkpoints/iter_000040000/model/` (ruta interna del repo)
- Paper, blog, demo o repositorio adicional: no disponibles en la informacion proporcionada.
