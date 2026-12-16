# Eurong2/rldx2-openarm-partial-finetune

## Resumen

RLDX-2 OpenArm partial fine-tune es un conjunto de políticas robóticas publicadas por el usuario Eurong2 en Hugging Face, derivadas del checkpoint base `Eurong2/rldx2-openarm-simonly`. Cada ejecución parte de ese modelo entrenado únicamente en simulación (60k pasos) y aplica un ajuste fino parcial de 10k pasos, con batch 32, sobre 7.412 episodios simulados más los rollouts reales propios de cada política en el brazo robótico OpenArm. El objetivo es adaptar una política de control robótico entrenada en simulación a datos reales del robot sin reentrenar la totalidad de la red.

El repositorio no contiene un único modelo, sino tres ejecuciones diferenciadas que varían en el conjunto de rollouts empleado (12-13 o 12-15) y en la parte entrenada: LoRA de rango 32 sobre la atención del "gen-tower" y el DiT de acciones (0,37 % de los pesos), o solo el DiT de acciones con el backbone congelado y sin pérdida de vídeo. El pipeline declarado es `robotics` y el tamaño del repositorio es de 286,3 GB, lo que refleja el almacenamiento de pesos en formato DCP junto con índices de episodios y configuraciones de entrenamiento.

La relevancia de esta publicación es acotada: se trata de un artefacto de investigación con 0 descargas y 0 likes, sin model card extendida ni resultados de benchmarks, orientado a quien quiera reproducir o servir políticas de manipulación robótica sobre OpenArm. No es un modelo de lenguaje y no debe evaluarse con los criterios habituales de LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política robótica basada en DiT de acciones con "gen-tower" de atención y backbone congelado en algunas ejecuciones; arquitectura exacta no disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de política: RGB y, opcionalmente, render del robot; sin ventana de contexto textual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de robótica, sin capacidades lingüísticas declaradas) |
| Licencia | No disponible |
| Formato de pesos | DCP (`.metadata` + `__*_0.distcp`) |
| Tamano del repositorio | 286,3 GB |
| Pipeline | robotics |
| Checkpoint base | `Eurong2/rldx2-openarm-simonly` (60k pasos, solo simulación) |
| Pasos de ajuste fino | 10.000 |
| Batch | 32 |
| Episodios simulados | 7.412 |
| Porcentaje de pesos entrenados (LoRA) | 0,37 % |

## Arquitectura y entrenamiento

Cada ejecución arranca del checkpoint `Eurong2/rldx2-openarm-simonly`, entrenado exclusivamente en simulación durante 60k pasos con la misma entrada de política. El ajuste fino parcial dura 10k pasos con batch 32 y mezcla los 7.412 episodios simulados con los rollouts reales propios de cada política en el brazo OpenArm, incluyendo todos los fallos; la mitad de las ventanas muestreadas provienen de esos rollouts. Cada política utiliza únicamente los rollouts de su propia política, y las colecciones 12-13 y 12-15 son independientes. Solo se almacenan los pesos del modelo de 10k pasos.

Las tres ejecuciones documentadas son: `oa_s1213an_norender_lora_b32_10k`, con entrada solo RGB y LoRA r32 sobre la atención del gen-tower y el DiT de acciones (0,37 % de los pesos); `oa_s1213an_norender_dit_b32_10k`, con entrada solo RGB y entrenamiento únicamente del DiT de acciones, backbone congelado y sin pérdida de vídeo; y `oa_s1213ao_oursie_lora_b32_10k`, con entrada RGB más render del robot y LoRA r32 sobre atención del gen-tower y DiT de acciones. Los rollouts se usan con sus propias acciones ejecutadas, indexados mediante `openarm_index/oa_v5sq20s1213an.json` y `openarm_index/oa_v5sq20s1213ao.json`. No se detalla la composición del dataset simulado ni si hubo etapas de RLHF o DPO, que en un modelo de robótica no resultan aplicables.

## Capacidades

- Generación de acciones de control para el brazo robótico OpenArm a partir de observaciones RGB.
- Política condicionada opcionalmente por un render del robot (ejecución `oa_s1213ao_oursie_lora_b32_10k`).
- Ajuste fino parcial sobre datos reales de rollouts propios, incluyendo episodios fallidos.
- Servido mediante un servidor de política (`rj/policy_server_openarm.py`) con parámetros de pasos y guía.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües declaradas.

## Casos de uso

- Evaluación de ajuste fino parcial en robótica: comparar las tres ejecuciones (LoRA sobre atención y DiT, solo DiT, y LoRA con render) para medir cuánto aporta cada componente al adaptar una política simulada a hardware real.
- Servido de política en un bucle de control: lanzar `policy_server_openarm.py` con el directorio de la ejecución, el paso 10000, un puerto y los parámetros `num_steps` y `guidance` para obtener acciones en tiempo de ejecución sobre el OpenArm.
- Reproducción de experimentos: reutilizar `config.yaml` de cada ejecución, que contiene las rutas de clúster del checkpoint base, el VAE y la variable `OA_INDEX`, para repetir el entrenamiento o el servido.
- Análisis de robustez ante fallos: los rollouts reales incluyen todos los fallos, por lo que el modelo resultante puede emplearse para estudiar el comportamiento de la política en episodios difíciles.
- Investigación en sim-to-real: partir del checkpoint sim-only de 60k pasos y aplicar el mismo esquema de ajuste parcial con nuevos rollouts propios para transferir la política a otras configuraciones del brazo.
- Integración en pipelines de investigación robótica: usar los índices de episodios (`openarm_index/`) y los pesos DCP como base para entrenamientos posteriores o para comparativas entre colecciones de rollouts (12-13 frente a 12-15).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 286,3 GB, pero no se desglosa el tamaño de cada ejecución ni el de los pesos en inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: servidor propio incluido en el repositorio (`rj/policy_server_openarm.py <run dir> 10000 <port> [num_steps=4] [guidance=3.0]`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RLDX-2 OpenArm partial fine-tune | Política robótica (DiT + gen-tower) | No disponible | No aplica | No disponible | Hugging Face, 0 descargas |
| `Eurong2/rldx2-openarm-simonly` | Política robótica base, solo simulación | No disponible | No aplica | No disponible | Hugging Face |
| Otras políticas robóticas de manipulación (p. ej. familias RT/OpenVLA) | Políticas robóticas | No disponible en la información proporcionada | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas; la única referencia directa es el checkpoint base `rldx2-openarm-simonly`, del que estas ejecuciones derivan.

## Limitaciones y advertencias

- No se declara licencia, por lo que el uso comercial queda sin definir y requiere contactar con el autor.
- El repositorio tiene 0 descargas y 0 likes y una model card mínima; no hay validación externa ni resultados publicados.
- Solo se almacenan los pesos de 10k pasos; no se incluyen los checkpoints intermedios ni el modelo base completo.
- Cada política se ajusta únicamente con sus propios rollouts, lo que limita la generalización a configuraciones o colecciones de datos distintas.
- El ajuste fino incluye todos los fallos de los rollouts, lo que puede sesgar el comportamiento hacia episodios difíciles.
- La entrada depende de RGB y, en una ejecución, de un render del robot; no hay soporte de otros sensores declarado.
- El tamaño del repositorio (286,3 GB) y el formato DCP dificultan el despliegue en entornos con recursos limitados.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de texto ni usarse para tareas lingüísticas.
- Riesgo de alucinación y sesgos: no aplica en el sentido habitual de LLM; el riesgo principal es el fallo de la política en el control físico del robot.

## Enlaces

- Hugging Face: https://huggingface.co/Eurong2/rldx2-openarm-partial-finetune
- Checkpoint base: https://huggingface.co/Eurong2/rldx2-openarm-simonly
- Código: https://github.com/EuroMinyoung186/openarm-mine
