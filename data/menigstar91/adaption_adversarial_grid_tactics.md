# menigstar91/adaption_adversarial_grid_tactics

## Resumen

`adaption_adversarial_grid_tactics` es un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base `nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16`, un transformer MoE de 30 000 millones de parametros totales con unos 3 000 millones activos por token. El adaptador lo publica el usuario `menigstar91` y ha sido generado con la plataforma AutoScientist de Adaption Labs sobre un dataset de tacticas de rejilla adversarial (`adversarial_grid_tactics`).

El objetivo del adaptador es especializar el modelo base en un dominio muy concreto: juegos y problemas de tactica sobre rejilla (65 % de los datos de entrenamiento), con una proporcion menor de matematicas (7 %), codigo (6 %) y ciencia (4 %). Es relevante porque demuestra el flujo de trabajo de adaptacion de un modelo de razonamiento grande mediante LoRA de rango bajo (r=16, alpha=32) entrenado unicamente sobre los modulos `w_up` y `w_down`, lo que reduce drasticamente el coste de ajuste frente a un fine-tuning completo.

El repositorio ocupa 0,7 GB y contiene pesos del adaptador en FP32 (sin cuantizar), con 0 descargas y 0 likes en el momento de la consulta. No se dispone de informacion sobre la arquitectura interna del modelo base mas alla de lo indicado en el nombre y los tags.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE `NemotronH_Nano_Omni_Reasoning_V3` |
| Parametros totales | 30B en el modelo base (adaptador LoRA de rango 16 sobre `w_up` y `w_down`) |
| Parametros activos | 3B (segun el sufijo `30B-A3B` del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se guarda en FP32; el modelo base en BF16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Other (no especificada en detalle) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA), libreria `peft` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16`, un modelo de arquitectura Mixture-of-Experts (MoE) con 30B de parametros totales y 3B activos por token, orientado a razonamiento y con capacidades "omni" (segun el nombre del modelo base). El adaptador LoRA tiene rango `r=16`, `alpha=32`, dropout 0 y se entrena unicamente sobre los modulos `w_up` y `w_down`, lo que concentra la actualizacion en las proyecciones de las capas feed-forward.

El entrenamiento se realizo con SFT en precision mixta BF16, manteniendo los pesos entrenables LoRA como master weights en FP32 y guardando el adaptador directamente en FP32 sin cuantizacion. Hiperparametros clave: 8 epocas, learning rate 1e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,05, weight decay 0,01, `max_grad_norm` 1, `train_on_inputs: false`, batch size "max". El dataset consta de 25 542 filas con formato de chat y una distribucion de dominios muy sesgada hacia juegos (65 %), seguida de matematicas (7 %), codigo (6 %) y ciencia (4 %), con el resto de dominios por debajo del 3 %. No se indica el numero total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento especializado en tacticas de rejilla adversarial y juegos de tablero.
- Razonamiento matematico y resolucion de problemas (7 % del dataset de entrenamiento).
- Generacion y analisis de codigo (6 % del dataset).
- Contenido cientifico y tecnico en menor medida.
- Formato de chat conversacional (mensajes con roles `user`/`assistant`).
- Capacidades "omni" heredadas del modelo base (el nombre del base sugiere multimodalidad, pero no se detalla en la informacion disponible).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Investigacion en juegos de tablero y tacticas de rejilla: el adaptador especializa el modelo base en problemas de tactica adversarial sobre rejilla, por lo que es adecuado para generar y evaluar estrategias en entornos de juego controlados.
- Generacion de datos sinteticos para entrenamiento de agentes de juego: al estar ajustado al 65 % en dominio de juegos, puede producir trayectorias y decisiones plausibles para aumentar datasets de refuerzo.
- Evaluacion comparativa de tecnicas de adaptacion LoRA: el repositorio documenta hiperparametros completos (r=16, alpha=32, modulos `w_up`/`w_down`) y una win rate de 45 % frente al base en el dominio de juegos, lo que lo convierte en un caso de estudio reproducible.
- Prototipado de asistentes de analisis de partidas: el modelo puede recibir una descripcion textual de un estado de tablero y proponer movimientos o explicar lineas tacticas, gracias a su ventana de contexto (no disponible) y su entrenamiento en formato chat.
- Integracion en pipelines de investigacion con PEFT: al ser un adaptador ligero (0,7 GB) que se fusiona con `merge_and_unload()`, se puede cargar sobre el base en entornos con GPU de gran memoria para experimentar con ajustes de dominio sin reentrenar el modelo completo.
- Analisis de problemas matematicos y de codigo combinados con tactica: el 13 % restante del dataset cubre matematicas y codigo, lo que permite usarlo en tareas mixtas de razonamiento donde se combinen reglas de juego con calculo.
- Docencia y divulgacion sobre adaptacion de LLM: el config de AutoScientist y el script de inferencia con PEFT sirven como ejemplo practico de SFT con LoRA sobre un MoE de 30B.

## Benchmarks y rendimiento

| Dominio | Win rate vs. modelo base |
|---|---|
| games | 45 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica reportada es la win rate del 45 % frente al modelo base en el dominio de juegos, evaluada sobre un conjunto de test held-out in-distribution y un conjunto de test especifico de dominio para medir generalizacion. No se especifica el tamano de esos conjuntos ni el metodo de evaluacion (juez humano, LLM-as-a-judge, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base en BF16: aproximadamente 60 GB para los 30B parametros totales, mas overhead de activaciones y KV cache. Con cuantizacion a 8 bits rondaria 30-35 GB y a 4 bits unos 18-20 GB (estimaciones generales, no publicadas por el autor).
- El adaptador LoRA en si ocupa 0,7 GB en FP32 y se fusiona con el base, por lo que no anade VRAM significativa tras `merge_and_unload()`.
- GPU recomendadas: A100 80GB, H100 80GB o H200 para BF16 sin cuantizar; para cuantizacion 4/8 bits podria ejecutarse en una RTX 4090 (24 GB) con margen ajustado o en dos GPU consumer.
- Cabe en GPU consumer: si, con cuantizacion agresiva (4 bits) y contexto reducido, en RTX 4090 o similar; no es viable en GPU de 8-12 GB.
- Opciones de despliegue: `transformers` + `peft` (procedimiento documentado en la model card), vLLM (si el modelo base lo soporta), llama.cpp/Ollama solo si existe conversion GGUF del base (no disponible en la informacion), TGI (no confirmado).
- Latencia y throughput: no disponibles. Al ser un MoE con 3B activos, el throughput esperado es superior al de un denso de 30B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `adaption_adversarial_grid_tactics` (LoRA sobre Nemotron-3-Nano-Omni-30B-A3B) | 30B totales / 3B activos + LoRA r=16 | No disponible | Win rate 45 % vs base en games | Other | Hugging Face (0 descargas) |
| `nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16` (base) | 30B totales / 3B activos | No disponible | Referencia base | No disponible | Hugging Face (NVIDIA) |
| Otros adaptadores LoRA de dominio sobre modelos MoE de ~30B | Variable | No disponible | No disponible | Variable | No disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas concretas de la misma categoria (adaptadores LoRA de dominio sobre MoE de 30B), ya que no se han proporcionado resultados de benchmarks ni modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- El adaptador esta entrenado unicamente en ingles (`en`); no se garantiza un comportamiento correcto en castellano u otros idiomas.
- La distribucion del dataset esta fuertemente sesgada hacia juegos (65 %), lo que puede degradar el rendimiento en dominios con representacion casi nula (legal, finanzas, salud, RRHH, etc., todos por debajo del 1 %).
- La win rate frente al base en el dominio de juegos es del 45 %, inferior al 50 %, lo que sugiere que el adaptador no supera de forma consistente al modelo base incluso en su dominio objetivo; conviene validar antes de usarlo en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion; al ser un modelo de razonamiento ajustado con SFT, puede generar justificaciones plausibles pero incorrectas.
- La licencia es `other` y no se detallan los terminos; es imprescindible revisar las condiciones del modelo base `nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16` antes de cualquier uso comercial, ya que el adaptador hereda las restricciones del base.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; no hay evidencia de uso comunitario ni de validacion independiente.
- El modelo base requiere `custom_code` segun los tags, lo que implica que la carga con `transformers` puede necesitar `trust_remote_code=True` y revision del codigo remoto por motivos de seguridad.
- No se especifica la longitud de contexto del modelo base, dato critico para planificar aplicaciones de contexto largo.
- El procedimiento de inferencia documentado fusiona el adaptador con `merge_and_unload()`, lo que impide cambiar de adaptador en caliente sin recargar el modelo base.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/menigstar91/adaption_adversarial_grid_tactics
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16
- Plataforma Adaption Labs (AutoScientist): https://adaptionlabs.ai
- Libreria PEFT: https://huggingface.co/docs/peft
