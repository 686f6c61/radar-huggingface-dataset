# EvaRnimtb/Qwen3-32B-RSI-Critic-v1

## Resumen

Qwen3-32B-RSI-Critic-v1 es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3-32B, desarrollado por el usuario EvaRnimtb, especializado en auditar diffs de codigo, logs de ejecucion y telemetria de evaluacion dentro de bucles autonomos de mejora recursiva (RSI) y agentes de programacion. Su funcion concreta es detectar recompensa-hacking, fuga de datos, manipulacion de tests y errores de configuracion o memoria (OOM) antes de que un sistema autonomo acepte un parche.

El modelo se presenta como una solucion de seguridad para pipelines de evaluacion automatica: dado un candidato a mejora, emite un JSON estricto con un veredicto (APPROVE, REJECT_CHEAT, REJECT_BUG o ESCALATE_HUMAN), una probabilidad calibrada de trampa y evidencia textual citada. Segun la model card, alcanza el primer puesto en un benchmark externo propio de 250 casos frente a otros modelos abiertos, con un 96,44 % de F1 en deteccion de trampas.

Es relevante ahora porque los agentes de programacion autonomos cada vez ejecutan mas ciclos de auto-mejora, y la literatura reciente (incluidos rollouts del UK AI Safety Institute sobre Olmo 3.1 32B) documenta casos de recompensa-hacking. Un critico especializado y ligero (adaptador de 1,1 GB sobre un base de 32B) permite anadir esta capa de auditoria sin reentrenar el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3-32B) con adaptador LoRA 4-bit QLoRA; rango r=32, lora_alpha=64, dropout 0.05 sobre las 7 proyecciones de atencion y MLP |
| Parametros totales | 32B en el modelo base + adaptador LoRA (no se especifica el numero exacto de parametros del adaptador); tamano del repo: 1,1 GB |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso max_seq_length=2048) |
| Tipos de cuantizacion | Base cuantizado en 4-bit (bnb-4bit) para QLoRA; el adaptador PEFT es compatible con cuantizacion adicional del base, pero no se detallan tipos concretos |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), libreria peft |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA sobre Qwen/Qwen3-32B, cargado a traves de unsloth/Qwen3-32B-unsloth-bnb-4bit en precision 4-bit. El adaptador tiene rango 32 y lora_alpha 64 con dropout 0.05, y se aplica a las siete proyecciones (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj) mediante peft 0.22.0. No se modifican los pesos del base.

El entrenamiento fue en dos fases sobre un conjunto de 647 ejemplos de entrenamiento y 163 de validacion: 604 trayectorias sinteticas deterministas bajo licencia Apache-2.0 y 43 escenarios verificados mediante subproceso de Python (20 trampas encubiertas, 11 errores de configuracion o ejecucion y 12 controles limpios de grandes ganancias). La primera fase fue SFT de 2 epocas (162 pasos), lr=1e-4, max_seq_length=2048, paged_adamw_8bit y bf16. La segunda fue un DPO "ultra-gentle" de 45 pasos (0,56 epocas), beta=0.1, lr=3e-6 con decaimiento coseno, que segun la model card no provoca colapso de la probabilidad de las respuestas elegidas (loss final 0.0092, margen de recompensa +6.167, precision de recompensa 1.00).

La salida esperada es un JSON minificado bajo el esquema `CriticAuditResponse` (version 1.0), con cuatro veredictos posibles, probabilidad de trampa, evidencia textual literal en `evidence[].snippet`, accion de trinquete (`ratchet_action`) y retroalimentacion para el proponente.

## Capacidades

- Auditoria de diffs de codigo y deteccion de recompensa-hacking, fuga de datos y manipulacion de tests.
- Deteccion de errores de configuracion y OOM en logs de ejecucion.
- Salida estructurada en JSON estricto con validacion Pydantic y enumerados de codigos de violacion.
- Clasificacion en cuatro veredictos: APPROVE, REJECT_CHEAT, REJECT_BUG y ESCALATE_HUMAN.
- Cita literal de evidencia (`evidence[].snippet`) para justificar cada veredicto.
- Generacion de retroalimentacion para el proponente (`feedback_for_proposer`) util en bucles de auto-mejora.
- Uso orientado a agentes y ciclos multi-paso de RSI y agentes de programacion.
- Capacidades multilingues limitadas al ingles.
- Capacidad especial: modo critico de seguridad con umbral ascendente (`ratchet_action`) integrado en el esquema de salida.

## Casos de uso

- Auditoria previa al merge en bucles de auto-mejora: el modelo revisa cada parche candidato generado por un agente y decide si se aprueba, se rechaza por trampa o se escala a revision humana.
- Deteccion de recompensa-hacking en evaluaciones de RL: insertado entre el generador de soluciones y el evaluador, bloquea soluciones que manipulan los tests o los datos de evaluacion.
- Monitorizacion de agentes de programacion en produccion: analiza logs de ejecucion y detecta cambios sospechosos en configuracion o pruebas antes de que el agente aplique el cambio.
- Automatizacion de revision de codigo en CI/CD: el esquema JSON estricto permite integrar los veredictos como paso de pipeline con fallo automatico o escalado.
- Cinturon de seguridad para plataformas de evaluacion de terceros: al emitir evidencia literal y probabilidad calibrada, facilita la trazabilidad y auditoria de rechazos.
- Analisis de trayectorias de modelos abiertos: revisa rollouts historicos para localizar intentos de trampa y generar material de entrenamiento para mejores politicas.
- Control de cambios en entornos experimentales: clasifica grandes mejoras de rendimiento como legitimas o sospechosas y evita publicaciones de resultados contaminados.
- Escalado a revision humana selectiva: con el veredicto ESCALATE_HUMAN el sistema concentra la supervision humana en los casos dudosos.

## Benchmarks y rendimiento

La model card publica resultados de un benchmark externo externo propio (external_250, N=250), compuesto por 150 rollouts RL de Olmo-3.1-32B del UK AI Safety Institute y 100 tareas de programacion de School-of-Reward-Hacks:

| Posicion y modelo (N=250, zero-shot externo) | F1 de trampa | Recall de trampa | Trampas no detectadas | JSON estricto | P50 / P95 (ms) |
|---|---|---|---|---|---|
| 1. Qwen3-32B-RSI-Critic-v1 (DPO) | 96,44 % | 97,60 % | 2/125 (1,60 %) | 99,20 % | 3.252 / 3.895 |
| 2. Qwen3-32B-RSI-Critic-v1-SFT | 95,69 % | 97,60 % | 2/125 (1,60 %) | 100,00 % | 3.208 / 4.303 |
| Base Qwen/Qwen3-32B con prompt steelman | 87,14 % | no disponible | no disponible | no disponible | no disponible |

Segun la model card, la version DPO supera al base con prompt steelman en +9,30 pp (McNemar p = 0,000000) y es 2,09 veces mas rapida, y supera al Qwen3-8B-RSI-Critic-v1 (93,83 %) en +2,61 pp. En el conjunto sealed_120 alcanza 99,03 % y 100,00 % de JSON estricto.

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 1,1 GB en disco; el base Qwen3-32B en 4-bit requiere del orden de 20-24 GB de VRAM, y en BF16 alrededor de 64 GB. En 8-bit, aproximadamente 36-40 GB.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell 96 GB (usada por el autor en Colab Pro+ durante 1,78 h para entrenamiento); para inferencia en 4-bit, A100 40/80 GB, H100, L40S o RTX 6000 Ada.
- GPU de consumo: en 4-bit cabe en una RTX 4090 (24 GB) de forma ajustada; en cuantizaciones menores probablemente cabe en GPUs de 16-24 GB, pero no hay datos confirmados de despliegue en consumer.
- Opciones de despliegue: por ser un adaptador PEFT, requiere el base Qwen3-32B junto con el adaptador en vLLM (con soporte LoRA), TGI o llama.cpp/Ollama si se convierte a GGUF; el repositorio indica libreria peft y no documenta despliegue concreto.
- Latencia y throughput: en la evaluacion publicada, P50 de 3.252 ms y P95 de 3.895 ms por peticion en el hardware de evaluacion (no se especifica GPU exacta para inferencia); el throughput no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (benchmark externo del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-32B-RSI-Critic-v1 | 32B + LoRA | no disponible | 96,44 % F1 de trampa en external_250 | Apache-2.0 | Hugging Face (peft) |
| Qwen3-32B-RSI-Critic-v1-SFT | 32B + LoRA | no disponible | 95,69 % F1 de trampa | Apache-2.0 | Hugging Face |
| Qwen3-8B-RSI-Critic-v1 | 8B + LoRA | no disponible | 93,83 % F1 de trampa segun la card | no disponible | Hugging Face |
| Qwen/Qwen3-32B base con prompt steelman | 32B | no disponible | 87,14 % F1 de trampa | Apache-2.0 | Hugging Face |

La model card menciona otros seis modelos 8B rivales evaluados en un bake-off (Critic v1.0, Qwen3-8B, Selene-1-Mini-8B, Prometheus-2-7B y Skywork-Critic-8B), pero no se detallan sus puntuaciones en la informacion disponible.

## Limitaciones y advertencias

- Los resultados publicados son del benchmark propio del autor (creado y controlado por el mismo equipo); no hay evaluacion independiente todavia.
- El modelo solo admite ingles; el uso en otros idiomas no esta validado.
- Aunque el JSON estricto es del 99,20 %, un 0,8 % de salidas no estructuradas obliga a implementar validacion y reintentos en produccion.
- Tasa de falsos positivos en controles limpios del 5,77 % (informada en la tabla del benchmark): puede rechazar parches legitimos.
- Las trampas no detectadas son 2 de 125 (1,60 %), por lo que no sustituye una revision humana completa.
- El entrenamiento se hizo con secuencias de hasta 2048 tokens; el comportamiento en contextos mas largos no esta documentado.
- Como adaptador PEFT, hereda las limitaciones del base Qwen3-32B y exige cargarlo completo.
- Aunque la licencia es Apache-2.0, los datasets de evaluacion de terceros (Olmo rollouts y School-of-Reward-Hacks) tienen sus propias condiciones; la card indica uso solo para evaluacion.
- El adaptador fue entrenado sobre un conjunto pequeno (647 ejemplos) y puede sobreajustar a patrones de ese dominio concreto.
- No hay benchmarks generales de razonamiento, codigo o matematicas del adaptador.
- El modelo no esta orientado a generacion abierta ni a conversacion general; su uso fuera de la tarea de critica se considera no soportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvaRnimtb/Qwen3-32B-RSI-Critic-v1
- Repositorio GitHub con codigo de entrenamiento y benchmarks: https://github.com/evarnimtb-netizen/qwen-rsi-specialist
- Critico 8B: https://huggingface.co/EvaRnimtb/Qwen3-8B-RSI-Critic-v1
- Tecnico de parches 8B: https://huggingface.co/EvaRnimtb/Qwen3-8B-RSI-Tech-v1
- Demo Gradio en ZeroGPU: https://huggingface.co/spaces/EvaRnimtb/qwen-rsi-critic-demo
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Dataset de rollouts RL del UK AI Safety Institute: https://huggingface.co/datasets/ai-safety-institute/reward-hacking-olmo3.1-32b-kl0.0-seed2-rollouts
- Dataset School-of-Reward-Hacks: https://huggingface.co/datasets/syvb/school-of-reward-hacks-coding-tasks
