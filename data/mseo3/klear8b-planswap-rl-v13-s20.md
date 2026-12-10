# mseo3/klear8b-planswap-rl-v13-s20

## Resumen

klear8b-planswap-rl-v13-s20 es un ajuste fino por aprendizaje por refuerzo (RL) sobre la familia Qwen3, con 8.190.735.360 parametros en formato bf16 safetensors. Lo publica el usuario mseo3 en Hugging Face y forma parte de una serie de experimentos encadenados (v7, v12, v13) centrados en el "plan swapping": entrenar al modelo para que ejecute un plan de razonamiento impuesto externamente, propio o ajeno, y complete la solucion de forma coherente.

El modelo no es un lanzamiento de producto, sino un checkpoint de investigacion. Segun la model card, parte del checkpoint RL v12 (mseo3/klear8b-planswap-rfdpo-v1-s60, commit 73d70df) y aplica una unica etapa de RL con GRPO sobre puntos de entrenamiento DAPO-Math, con recompensas compuestas por la etiqueta de fin de paso, el exito en la continuacion y penalizaciones por repeticion. Esto lo hace relevante para quien investigue fidelidad al plan, robustez ante instrucciones de planificacion ajenas y control de repeticiones en cadenas de razonamiento largas.

La ficha se basa exclusivamente en los metadatos y la model card disponibles; no hay informacion publica sobre benchmarks, licencia, idiomas ni pipeline de inferencia, por lo que muchos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, segun tag del repositorio) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el entrenamiento usa un presupuesto de respuesta de 30.463 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El checkpoint es una copia en bf16 (cast exacto `.to(bf16)`) del guardado en fp32, que puede no conservarse. Por el tag `qwen3` y el numero de parametros, se trata de un transformer decoder-only de aproximadamente 8B, aunque la model card no detalla la configuracion de capas, cabezas ni atencion. No se indica si usa atencion lineal, decodificacion especulativa u otras innovaciones de inferencia.

El entrenamiento es una etapa unica de RL (v13) con GRPO, inicializada desde el checkpoint RL v12 con optimizador nuevo y KL de 0,001 (low_var_kl) respecto al ancla de inicio. Los datos son los puntos de entrenamiento DAPO-Math de RL v12: la linea de plan k de los rollouts de RL v7 s60, antes de cualquier plan repetido, con plan forzado propio, SKIP (el siguiente propio) o FOREIGN (el de otro problema), en posiciones temprana, media y tardia. Cada punto genera 8 muestras; 4 de 8 continuan hasta el final de la solucion dentro de un presupuesto de 30.463 tokens y el resto se detiene tras el paso forzado. La recompensa combina una puntuacion de paso (etiqueta de fin de paso: DONE 1, OVER 0,5, UNDER 0,25, OFF 0), el exito en los tokens de continuacion (terminar dentro del presupuesto y que la respuesta final coincida con la verdad de referencia DAPO, con factor x2,0 si el plan forzado no es el propio) y penalizaciones de repeticion por token (hasta 1.100 por muestra) sobre lineas de plan reabiertas y parrafos repetidos. Se usan 64 puntos por paso, perdida media por token, lr 5e-6 y paso global 20.

## Capacidades

- Generacion de texto y razonamiento matematico, heredados del modelo base Qwen3 y del entrenamiento sobre DAPO-Math.
- Ejecucion de planes de razonamiento impuestos: el modelo ha sido entrenado para seguir un plan propio, saltarse el siguiente paso o adoptar el plan de otro problema.
- Control de finalizacion de pasos: el entrenamiento penaliza pasos incompletos (UNDER), excesivos (OVER) o fuera de plan (OFF).
- Mitigacion de repeticiones en cadenas de planificacion largas mediante penalizacion token-local.
- Capacidad de continuacion de soluciones largas bajo presupuesto de hasta 30.463 tokens por respuesta.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcial, orientado especificamente a la ejecucion de planes multi-paso, no a agentes con herramientas.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking explicito): no disponible.

## Casos de uso

- Investigacion en fidelidad al plan: evaluar si el modelo ejecuta un plan de razonamiento dado y completa la solucion, usando el mismo protocolo de plan forzado (propio, SKIP, FOREIGN) descrito en la model card.
- Estudio de robustez ante planes ajenos: medir como responde el modelo cuando se le impone el plan de otro problema, escenario util para analizar contaminacion de contexto en cadenas de razonamiento.
- Analisis de repeticion en razonamiento largo: comparar la tasa de lineas de plan reabiertas y parrafos repetidos frente a checkpoints anteriores (v7, v12) con la misma metrica de penalizacion.
- Generacion de soluciones matematicas verificables: el modelo produce respuestas finales en formato boxed, lo que permite evaluacion automatica contra una verdad de referencia.
- Ablacion de hiperparametros de RL: servir como punto de partida (paso global 20, lr 5e-6, KL 0,001) para experimentos de GRPO con recompensas compuestas.
- Evaluacion de presupuestos de respuesta: estudiar el comportamiento del modelo con limites de 30.463 tokens y su tasa de finalizacion dentro de presupuesto.
- Base para ajustes posteriores: al ser un cast bf16 de un checkpoint intermedio, puede usarse como inicializacion para nuevas etapas de RL o SFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB solo para pesos, mas memoria para KV cache y activaciones; en la practica, 20-24 GB como minimo.
- Cuantizacion a 8 bits: alrededor de 8-9 GB de pesos; a 4 bits: alrededor de 4-5 GB, aunque no se publican ficheros GGUF ni cuantizaciones oficiales.
- GPU recomendadas: A100 40/80 GB o H100 para bf16 sin cuantizar con contexto largo; RTX 4090 (24 GB) para bf16 justo o cuantizado; RTX 3090 y GPUs de 16 GB solo con cuantizacion.
- Cabe en GPU de consumo: si, con cuantizacion en GPUs de 16-24 GB; en bf16 requiere al menos 24 GB.
- Opciones de despliegue: vLLM, TGI o transformers para safetensors; llama.cpp u Ollama solo si se generan cuantizaciones GGUF, no incluidas en el repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| klear8b-planswap-rl-v13-s20 | 8,19B | no disponible | sin benchmarks publicados | no disponible | Hugging Face (mseo3) |
| Qwen3 8B (base de la familia) | ~8B | no disponible en esta ficha | benchmarks publicos del modelo original | segun Qwen3 | Hugging Face |
| mseo3/klear8b-planswap-rfdpo-v1-s60 (RL v12) | ~8,19B | no disponible | sin benchmarks publicados | no disponible | Hugging Face (mseo3) |

La comparacion con Qwen3 8B es por herencia de arquitectura, no por rendimiento verificado; no hay datos que permitan afirmar equivalencia o mejora. El checkpoint RL v12 es el ancestro directo y el ancla de KL, por lo que la comparacion mas informativa es contra el mismo en las metricas de plan swapping, que tampoco se publican.

## Limitaciones y advertencias

- No hay benchmarks ni evaluaciones independientes; el rendimiento real es desconocido.
- Licencia no especificada: no se puede asumir uso comercial permitido.
- Idiomas no declarados; el entrenamiento se centra en matematicas (DAPO-Math), lo que puede degradar el comportamiento general fuera de ese dominio.
- Riesgo de alucinacion y de respuestas incorrectas pese a terminar dentro del presupuesto: la recompensa premia formato y coincidencia con la verdad de referencia, no correccion general.
- El modelo esta especializado en seguir planes forzados; puede comportarse de forma atipica ante instrucciones de planificacion no vistas en entrenamiento.
- Checkpoint de una sola etapa (paso global 20) sobre un linaje experimental; no es un modelo de produccion.
- El cast a bf16 puede introducir diferencias numericas respecto al guardado fp32 original, que puede no conservarse.
- Sin informacion sobre sesgos, seguridad, tool calling ni soporte de agentes con herramientas.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-rl-v13-s20
- Checkpoint de origen (RL v12): https://huggingface.co/mseo3/klear8b-planswap-rfdpo-v1-s60
- Commit de referencia del checkpoint de origen: 73d70df8376770b759ab360424facb12187c00fd
- Paper de DAPO (fuente de los puntos de entrenamiento): no disponible en la informacion proporcionada
- Repositorio o demo adicional: no disponible en la informacion proporcionada
