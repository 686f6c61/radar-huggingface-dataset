# jerogo/Qwen2.5-7B-Instruct-CAPS-TACO720-RFT-DAPO-Polish2

## Resumen
Qwen2.5-7B-Instruct-CAPS-TACO720-RFT-DAPO-Polish2 es un ajuste fino (fine-tune) del modelo Qwen/Qwen2.5-7B-Instruct, publicado por el usuario jerogo en Hugging Face. El modelo esta especializado en generacion de codigo competitivo y resuelve un problema concreto: los ajustes SFT fuera de politica (off-policy) degradaban el rendimiento en codigo del modelo base (de 16/100 a 3-7/100 en TACO100-medium-v1). Para evitarlo, el autor aplica una pipeline de tres fases (RFT en politica + RLVR online con DAPO/Dr. GRPO + consolidacion adaptativa de KL) usando un conjunto de entrenamiento acotado a 648 problemas CAPS TACO.

El resultado reportado por el autor es una mejora de pass@1 en codigo del 16,0% al 22,0% sobre el modelo base en el dominio Code, y de hasta +33 puntos porcentuales en dominios como Medicina. El modelo se distribuye con los pesos completos fusionados en BF16 (7.615.616.512 parametros, 339 tensores en 4 shards safetensors), sin necesidad de cargar adaptadores LoRA, y usa la plantilla de chat original de Qwen2.5-7B-Instruct. Es relevante para desarrolladores que investigan RLVR (reinforcement learning with verifiable rewards) sobre modelos de 7B y para quienes necesitan un checkpoint especializado en codigo con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2.5) |
| Parametros totales | 7.615.616.512 (7,6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen2.5-7B-Instruct; el modelo base soporta hasta 131.072 tokens segun documentacion de Qwen) |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; compatible con cuantizacion estandar de transformers/llama.cpp no verificada en la model card) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, 4 shards, 339 tensores) |

## Arquitectura y entrenamiento
La arquitectura es la de Qwen2.5-7B-Instruct: transformer decoder-only de ~7,6B parametros con RoPE, GQA y atencion completa, mas los componentes estandar de Qwen2.5 (RMSNorm, SwiGLU). El entrenamiento se realizo en tres etapas segun la model card:

1. **Etapa 1 - RFT on-policy (pass@32 self-distillation)**: se muestrearon K=32 rollouts por cada uno de los 648 problemas del split de entrenamiento CAPS TACO (20.736 rollouts en total, T=0,85, top_p=0,95, top_k=50). El modelo base resolvio 194/648 (29,9%) en politica. Se curaron hasta 3 soluciones AST-distintas con 100% de aciertos por problema resuelto (455 trayectorias, 107.561 tokens) y se entreno LoRA (r=32, alpha=64, 80,7M parametros = 1,05%) durante 2 epocas con CE uniforme. Se selecciono el checkpoint rft-2 mediante una compuerta automatica sobre Dev-72.

2. **Etapa 2 - RLVR online con DAPO / Dr. GRPO**: se partio de rft-2 con KL anclada a la Base original (KL_BETA=0,015, estimador Schulman k3). G=16 rollouts online por prompt, SUPER_BATCH=32 prompts (512 rollouts/paso), recompensa jerarquica de ejecucion (0,00 a 1,00 segun tasa de tests superados y penalizacion por crash), DAPO Clip-Higher [0,80, 1,28]. Se introdujo un Banco de Replay On-Policy Verificado (194 -> 252 -> 301 problemas) para sostener senales cuando un grupo tiene 0/16 aciertos.

3. **Etapa 3 - Consolidacion RL con KL adaptativa (polish-2)**: se reanudo desde dapo-1 con clipping PPO simetrico [0,80, 1,20], controlador de KL adaptativa (beta inicial 0,030 con factores 1,35x / 0,90x y fusible a entropia >0,45), lr 2,0e-5 -> 2,0e-6 cosine, G=16. El LoRA (r=32, alpha=64) se fusiono limpiamente en el modelo base para dar los pesos BF16 publicados.

Los conjuntos de prueba Dev-72 (72 problemas de 9 fuentes) y TACO100-medium-v1 (100 problemas, 12.114 casos de test) se mantuvieron disjuntos y solo de lectura.

## Capacidades
- Generacion de texto y conversacion multi-turno, heredadas de Qwen2.5-7B-Instruct.
- Generacion de codigo especializado en programacion competitiva (benchmark TACO), con evaluacion sandbox de Python 3.12 en el entrenamiento.
- Razonamiento paso a paso y resolucion de problemas matematicos.
- Soporte de tool calling / function calling heredado de la familia Qwen2.5-Instruct.
- Capacidad de razonamiento multi-paso y uso potencial en agentes (no verificado especificamente en la model card).
- Multilingue limitado a ingles y chino.
- No se declara vision ni audio; es un modelo puramente de texto.

## Casos de uso
- **Autocompletado y generacion de codigo en IDE**: el modelo produce soluciones completas de funciones a partir de descripciones; su entrenamiento sobre TACO reduce fragmentacion y paradas precipitadas, y la plantilla de chat de Qwen2.5 facilita su integracion en asistentes tipo Copilot.
- **Evaluacion de tecnicas RLVR en investigacion**: sirve como caso reproducible de pipeline RFT + DAPO + consolidacion con KL adaptativa sobre 7B, util para validar implementaciones propias de RLVR verificable.
- **Tareas de codigo con verificacion automatica en CI**: los checkpoints derivados se prestaron a evaluaciones con sandbox (taco-py312-v2); se puede integrar en pipelines que ejecutan tests generados por el modelo.
- **Generacion de soluciones en problemas de algoritmica / entrevistas tecnicas**: los problemas tipo TACO son tipicos de pruebas de programacion; el modelo mejora el pass@1 frente al base segun el autor.
- **Chat tecnico asistido en ingles y chino**: para documentacion y discusion de codigo bilingue en equipos que operan en esos dos idiomas.
- **Punto de partida para fine-tuning adicional**: al publicar pesos completos BF16 fusionados y con licencia Apache-2.0, se puede reentrenar en otros dominios (finanzas, derecho, medicina) como el autor reporta en su tabla de dominios.
- **Estudios de degradacion off-policy**: documenta experimentalmente por que SFT fuera de politica colapsa el rendimiento en codigo, util como referencia metodologica.

## Benchmarks y rendimiento
Datos reportados por el autor en la model card (pass@1):

| Dominio | Base (Qwen2.5-7B-Instruct) | CAPS (este modelo) | Ganancia |
|---|---:|---:|---:|
| Math | 62,8% | 74,4% | +11,7 pp |
| Code | 16,0% | 22,0% | +6,0 pp |
| Finance | 10,0% | 35,0% | +25,0 pp |
| Medicine | 28,0% | 61,0% | +33,0 pp |
| Law | 72,0% | 84,0% | +12,0 pp |

Resultados intermedios en el benchmark de codigo (TACO100-medium-v1 y Dev-72):
- Base: 16/100 en Medium-100; 5/72 greedy y 34,78% T=0,7 en Dev-72.
- rft-2: 39,67% T=0,7 y 7/72 greedy en Dev-72.
- dapo-1: 19/100 (35,44) en Medium-100; 11/72 (40,59%) en Dev-72.
- polish-2 (este checkpoint): 22/100 (22,0%) en Medium-100 segun tabla resumen.

No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware
- Peso en BF16: ~15,2 GB (tamano del repo), lo que exige al menos ~16 GB de VRAM para inferencia sin cuantizar.
- VRAM estimada: BF16 ~15-16 GB; int8 ~8 GB; int4 (np.int4/GGUF q4) ~4-5 GB.
- GPU recomendadas: A100 40/80GB, H100, L40S; para uso consumer, RTX 4090 (24 GB) en BF16 son suficientes; RTX 3090 (24 GB) tambien.
- Consumer GPU: si cabe en RTX 4090/3090; en GPUs de 8 GB requerira cuantizacion 4 bits (no verificada en la card).
- Opciones de despliegue: transformers, text-generation-inference, vLLM, llama.cpp / Ollama (previa conversion a GGUF, no aportada por el autor), endpoints compatibles.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct (base) | 7,6B | 131.072 tokens (familia Qwen2.5) | Apache-2.0 | Chat general | Hugging Face |
| Este modelo (CAPS TACO720) | 7,6B | No disponible | Apache-2.0 | Fine-tune para codigo competitivo | Hugging Face, 0 descargas, 0 likes |
| Qwen2.5-Coder-7B-Instruct | 7,6B | 131.072 tokens (familia Qwen2.5-Coder) | Apache-2.0 | Especializado en codigo | Hugging Face |
| DeepSeek-R1-Distill-Qwen-7B | 7,6B | No disponible | MIT (modelo original) | Razonamiento y matematicas | Hugging Face |

Nota: los datos de Qwen2.5-Coder y DeepSeek-R1-Distill-Qwen provienen del conocimiento general de la familia y no estan en la informacion proporcionada; verifiquense antes de citar.

## Limitaciones y advertencias
- **Rendimiento de codigo modesto en absoluto**: el pass@1 reportado es 22%, lejos de modelos de codigo dedicados de 7B; puede ser insuficiente para produccion sin postprocesado o verificacion.
- **Sesgo de idioma**: solo ingles y chino; sin soporte declarado de castellano.
- **Riesgo de alucinacion y errores de compilacion/ejecucion**: la model card documenta crashes (`error_1`) y fallos de coherencia en iteraciones previas; aunque el checkpoint final los reduce, no se garantiza ausencia de errores en codigo largo.
- **Sobreajuste a la distribucion TACO**: el entrenamiento se limita a 648 problemas de programacion competitiva; la generalizacion fuera de ese dominio (codigo de sistemas, frameworks modernos) no esta verificada.
- **Datos de benchmarks limitados**: los resultados se centran en pass@1 en dominios CAPS; no hay evaluaciones independientes publicadas ni comparaciones con MMLU/HumanEval.
- **Reputacion y descargas**: 0 descargas y 0 likes en el momento de la ficha; sin revision de la comunidad, lo que supone un riesgo de calidad que debe validarse.
- **Licencia Apache-2.0**: permite uso comercial sin restricciones relevantes, pero al ser un derivado de Qwen2.5-7B-Instruct conviene revisar las condiciones de la licencia original de Qwen.
- **Contexto y cuantizaciones**: no se documentan formalmente la ventana de contexto ni las cuantizaciones soportadas para este checkpoint; debe asumirse la herencia de Qwen2.5-7B-Instruct y verificarse en la practica.

## Enlaces
- Hugging Face: https://huggingface.co/jerogo/Qwen2.5-7B-Instruct-CAPS-TACO720-RFT-DAPO-Polish2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Grafico de resultados (pass@1): figure_pass_at_1.png y figure_pass_at_1.pdf (en el repositorio del modelo)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
