# 0xemkey/qwen25-coder-3b-evr-qlora

## Resumen

Qwen2.5-Coder-3B-EVR es un adaptador PEFT LoRA (entrenado con QLoRA de 4 bits) desarrollado por 0xemkey sobre el modelo base Qwen/Qwen2.5-Coder-3B-Instruct. Su objetivo es mejorar la correccion de ejecucion, la fiabilidad sintactica y la concision en tareas atomicas de ingenieria robotica: cinematica, control, planificacion de movimiento, sensores y estimacion, conceptos de ROS 2 y MuJoCo 3.x. El adaptador no redistribuye los pesos base; requiere descargar el modelo original de Qwen.

El modelo resuelve un problema concreto: los LLM de codigo generalistas cometen errores de formulacion matematica y de marcos de coordenadas al generar codigo de robotica. El autor entrena sobre un dataset privado (EVR-Code v1) de 1.248 registros con tareas verificadas por ejecucion en Docker (Gold+Mutant) y trazas de reparacion ancladas a errores. El resultado es un adaptador pequeno (repo de 0,1 GB) que mejora Pass@5 en el benchmark ART v1 (+5,78 pp) y elimina la tasa de repeticion, a costa de una ligera regresion en codigo general (HumanEval -1,8 pp).

Es relevante porque demuestra un flujo de ajuste fino barato (una sola T4 de 16 GB, ~60 minutos) orientado a un dominio tecnico estrecho, con benchmark propio publicado y metricas de regresion explicitas. No es un modelo de proposito general ni un sustituto del base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA; base Qwen2.5-Coder-3B-Instruct |
| Parametros totales | 3B en el modelo base; el adaptador LoRA es un subconjunto (r=16, alpha=32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1536 tokens durante entrenamiento (max_len); el contexto nativo del base no se especifica en la informacion disponible |
| Tipos de cuantizacion | Entrenado en 4-bit NF4 con doble cuantizacion y computo FP16; el adaptador se distribuye en safetensors (precision del adaptador no detallada) |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (Qwen Research License); heredada del modelo base |
| Formato de pesos | safetensors (adaptador PEFT LoRA); requiere el base Qwen/Qwen2.5-Coder-3B-Instruct |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-3B-Instruct, un transformer decoder-only de 3B parametros. El ajuste usa QLoRA de 4 bits NF4 con doble cuantizacion y computo en FP16, con perdida enmascarada solo sobre turnos del asistente. La configuracion LoRA es r=16, alpha=32, dropout=0,05, bias=none, con modulos objetivo q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. Optimizador AdamW con lr=1,5e-4, weight_decay=0,01, betas=(0,9; 0,95) y acumulacion de gradiente de 8. Se entrenaron 3 epocas con max_len=1536, seleccionando el mejor checkpoint de validacion en la epoca 1 (val_loss de 0,7300 a 0,3113).

El dataset EVR-Code v1 es privado y consta de 1.248 registros (1.123 de entrenamiento y 125 de validacion): aproximadamente 71,2% de robotica (tareas verificadas Gold+Mutant en Docker, trazas de reparacion ancladas a errores, codigo de robotica limpio segun AST, API legacy filtrada y decontaminado contra ART v1) y aproximadamente 28,8% de replay de Python. El entrenamiento se ejecuto en una unica NVIDIA Tesla T4 de 16 GB con un pico de VRAM de 6.677 MB y un tiempo total de 3.623,5 s (~60 min). No se menciona RLHF ni DPO; el autor indica que RLVR/GRPO esta planificado como siguiente paso.

## Capacidades

- Generacion de codigo de robotica: cinematica, control, planificacion de movimiento, sensores y estimacion, ROS 2 y MuJoCo 3.x.
- Generacion de codigo Python general (heredada del base, con ligera regresion medida).
- Reparacion de codigo anclada a errores de ejecucion (el dataset incluye trazas de reparacion).
- Alta validez sintactica en el dominio: 100% en ART v1 frente a 95,83% del base.
- Baja tendencia a la repeticion: 0% de tasa de repeticion en ART v1 frente a 8,33% del base.
- Respuestas mas concisas y con menor latencia (12,01 s frente a 16,78 s de media en T4).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (depende del base).
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente para el adaptador.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Generacion de scripts de cinematica directa e inversa: el adaptador produce codigo de transformaciones y cadenas cinematicas con mayor tasa de exito en Pass@5, adecuado para prototipado de brazos roboticos en simulacion.
- Planificacion de movimiento en MuJoCo 3.x: sirve para generar controladores y configuraciones de escenas de simulacion, con validacion previa en entorno simulado antes de trasladar a hardware.
- Reparacion de codigo ROS 2: dado un nodo o launch file que falla, el modelo puede proponer correcciones ancladas a errores de ejecucion, util en pipelines de integracion continua para repositorios de robotica.
- Asistente de ingenieria en IDE: autocompletado y generacion de funciones de control y estimacion con menor latencia (12 s medios en T4) y respuestas concisas, apropiado para entornos con recursos limitados.
- Generacion de codigo de sensores y filtros (Kalman, odometria): el modelo cubre tareas atomicas de estimacion, util para equipos que necesitan andamiaje rapido de modulos de percepcion.
- Prototipado en hardware de gama baja: al requerir solo una T4 de 16 GB para entrenamiento y un adaptador de 0,1 GB, es viable desplegarlo en estaciones de trabajo modestas para experimentacion interna.
- Evaluacion comparativa de modelos de codigo en robotica: el benchmark ART v1 publicado permite reproducir la comparacion base frente a adaptador en un conjunto de 24 tareas.

## Benchmarks y rendimiento

Protocolo B (evaluacion unificada de fase 3, seed=42, prompt de sistema unificado, n=10 con temp=0,6 y top_p=0,95):

| Metrica | Qwen2.5-Coder-3B Base | Qwen2.5-Coder-3B-EVR | Delta |
|---|---:|---:|---:|
| ART v1 Greedy Pass@1 | 25,0% (6/24) | 25,0% (6/24) | 0,0 pp |
| ART v1 Sampled Pass@1 | 22,92% | 25,00% | +2,08 pp |
| ART v1 Pass@5 | 39,81% | 45,59% | +5,78 pp |
| ART v1 Pass@10 | 54,17% (13/24) | 54,17% (13/24) | 0,0 pp |
| ART v1 validez sintactica | 95,83% | 100,0% | +4,17 pp |
| ART v1 tasa de repeticion | 8,33% | 0,0% | -8,33 pp |
| Latencia media (T4) | 16,78 s | 12,01 s | -28,4% |
| HumanEval Pass@1 | 82,9% | 81,1% | -1,8 pp |
| EvalPlus (HumanEval+) Pass@1 | 80,5% | 76,8% | -3,7 pp |

Protocolo A (script original ART v1, run_art_capacity.py / eval_evr.py):

| Metrica | Qwen2.5-Coder-3B Base | Qwen2.5-Coder-3B-EVR |
|---|---:|---:|
| ART v1 Pass@1 | 20,8% (5/24) | 29,17% (7/24) |
| Validez sintactica | 23/24 | 24/24 |
| Salidas truncadas | no disponible | 0 |

La diferencia entre protocolos (sensibilidad al prompt de +-1 tarea sobre 24) esta reconocida por el autor.

## Requisitos de hardware

- VRAM para inferencia: el adaptador pesa 0,1 GB y se suma al modelo base de 3B. En FP16 el base ocupa aproximadamente 6 GB; en 4 bits, aproximadamente 2-3 GB. Cifras exactas de inferencia no publicadas.
- Entrenamiento verificado: una unica NVIDIA Tesla T4 de 16 GB, con pico de 6.677 MB y ~60 minutos de ejecucion.
- GPU recomendadas: T4 (validada), A100, H100, RTX 4090, RTX 3090 y cualquier GPU consumer con al menos 8 GB de VRAM para el base en cuantizacion.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090).
- Opciones de despliegue: transformers + peft (flujo documentado en la model card). vLLM, llama.cpp, Ollama y TGI no estan documentados para este adaptador; requeririan fusion del adaptador con el base.
- Latencia: 12,01 s de media por tarea en ART v1 sobre T4. Throughput no publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Coder-3B-EVR (este) | 3B + LoRA | 1536 (entrenamiento) | Codigo de robotica verificado por ejecucion | qwen-research | Hugging Face, 0 descargas |
| Qwen2.5-Coder-3B-Instruct (base) | 3B | no disponible en esta ficha | Codigo general | qwen-research | Hugging Face, ampliamente usado |
| Adaptadores de dominio comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros para una comparativa directa con otros adaptadores de robotica en la informacion proporcionada.

## Limitaciones y advertencias

- Regresion en codigo general: HumanEval cae 1,8 pp y EvalPlus 3,7 pp frente al base.
- Modos de fallo residuales: errores de formulacion matematica/cinematica (61,4% de las ejecuciones fallidas muestreadas) y errores de marco de coordenadas (18,2%).
- Seguridad fisica: el autor advierte explicitamente de no desplegar codigo de robotica generado directamente en hardware sin verificacion independiente, pruebas en simulacion e interlocks de seguridad.
- Dataset privado: EVR-Code v1 no se redistribuye, lo que limita la reproducibilidad del entrenamiento.
- Benchmark pequeno: ART v1 consta de solo 24 tareas, por lo que las diferencias de +-1 tarea son sensibles al prompt (reconocido por el autor).
- Licencia qwen-research: restricciones para uso comercial; consultar los terminos del modelo base Qwen2.5-Coder-3B-Instruct.
- Idiomas y capacidades multilingues no documentados.
- Sin datos de tool calling, agentes ni despliegue en vLLM/llama.cpp.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/0xemkey/qwen25-coder-3b-evr-qlora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Repositorio GitHub: https://github.com/0xemkey/robotics-llm-tuning-harness
- Dataset de benchmarks: https://huggingface.co/datasets/0xemkey/robotics-llm-benchmarks
