# BurnyCoder/math-rlvr-m1-drgrpo-qwen25m-s42

## Resumen

math-rlvr-m1-drgrpo-qwen25m-s42 es un ajuste fino (fine-tuning) del modelo Qwen/Qwen2.5-Math-1.5B realizado por el usuario BurnyCoder mediante aprendizaje por refuerzo con recompensas verificables (RLVR) y la variante de perdida Dr. GRPO. El objetivo es mejorar el razonamiento matematico del modelo base en tareas de competicion y aritmetica simbolica, empleando recompensas basadas en la correccion de la respuesta final (reward `true_math`).

El modelo se entrena con LoRA de rango 16 y alpha 32 aplicado a todas las capas lineales de atencion y MLP, excluyendo la cabeza de lenguaje (`lm_head`). Se trata de una ejecucion concreta (Run 06, Stage B, Main Method) dentro del repositorio de experimentos `training-llms-for-math`, con semilla 42, tasa de aprendizaje 2e-5 y 2 iteraciones. El repositorio ocupa 0,1 GB, lo que sugiere pesos en safetensors de baja precision o adaptadores LoRA empaquetados.

Su relevancia radica en que documenta de forma reproducible una receta de RLVR con Dr. GRPO sobre un modelo matematico pequeno (1.5B), con resultados medidos en multiples benchmarks (aime24, aime25, amc23, gsm8k, math500, entre otros), lo que permite evaluar la eficacia de esta tecnica de refuerzo en modelos compactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Math-1.5B) |
| Parametros totales | 1.5B (modelo base); adaptadores LoRA r=16, alpha=32 sobre capas lineales de atencion y MLP |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Math-1.5B, un transformer decoder-only de 1.5B parametros especializado en matematicas. Sobre el se aplica un ajuste fino con LoRA (r=16, alpha=32) en todas las capas lineales de atencion y MLP, sin adaptar `lm_head`. El paradigma de entrenamiento es RLVR (Reinforcement Learning with Verifiable Rewards), con funcion de perdida Dr. GRPO (`dr_grpo`, `scale_rewards=none`, `beta=0`) y recompensa `true_math` basada en la verificacion exacta de la respuesta matematica.

La configuracion concreta de esta ejecucion (Run 06, Stage B, Main Method) usa semilla 42, tasa de aprendizaje 2e-5 y 2 iteraciones de entrenamiento. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases adicionales de DPO o RLHF convencional. La innovacion destacable es la aplicacion de Dr. GRPO, una variante de GRPO que elimina el sesgo de longitud en la normalizacion de recompensas, sobre un modelo matematico pequeno con adaptadores LoRA de bajo rango.

## Capacidades

- Generacion de texto y razonamiento matematico de competicion (AIME, AMC, MATH).
- Resolucion de problemas aritmeticos y simbolicos (GSM8K, GSM-Symbolic, GSM-Plus).
- Razonamiento de cadena de pensamiento (chain-of-thought) con respuestas finales verificables.
- Evaluacion en regimen greedy (Pass@1) y con muestreo multiple (Pass@16 con temperatura 0.6).
- Capacidad de generalizacion fuera de distribucion medida en `procmath_ood` y `procmath_counterfactual`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no disponibles; el modelo es exclusivamente de texto y matematicas.

## Casos de uso

- Resolucion automatica de problemas de competicion matematica: el modelo alcanza un 40,0% de Pass@1 en AMC23 y un 82,5% de Pass@16, lo que lo hace adecuado para sistemas de generacion de candidatos que luego se filtran con un verificador simbolico.
- Tutorizacion matematica paso a paso: con un 81,3% en GSM8K y cadenas de razonamiento de ~319 tokens de media, puede generar explicaciones detalladas para problemas de aritmetica escolar.
- Generacion de datos sinteticos de entrenamiento: su capacidad de producir soluciones en `procmath_id` (90,0%) y `procmath_ood` (67,3%) permite usarlo como generador de trazas de razonamiento para destilar en modelos mayores.
- Evaluacion de tecnicas de RLVR: el modelo sirve como referencia reproducible para comparar Dr. GRPO frente a GRPO estandar en un presupuesto de computo reducido (1.5B parametros).
- Verificacion de soluciones simbolicas: con un 74,0% en GSM-Symbolic Main, puede integrarse en pipelines de comprobacion de expresiones algebraicas generadas por otros sistemas.
- Investigacion en generalizacion OOD: los resultados en `procmath_counterfactual` (88,0%) y `procmath_ood` (67,3%) lo hacen util para estudiar como el refuerzo con recompensas verificables afecta la robustez ante variaciones de los problemas.
- Despliegue en entornos con recursos limitados: al ser un modelo de 1.5B con adaptadores LoRA, cabe en GPUs de consumo y puede servir para prototipos de asistentes matematicos locales.

## Benchmarks y rendimiento

| Benchmark | Greedy Pass@1 | Pass@16 (T=0.6) | Avg Tokens |
|---|---:|---:|---:|
| aime24 | 6,7% | 26,7% | 793 |
| aime25 | 0,0% | 20,0% | 839 |
| amc23 | 40,0% | 82,5% | 720 |
| gsm8k | 81,3% | — | 319 |
| gsm_plus_solvable | 70,7% | — | 368 |
| gsm_symbolic_main | 74,0% | — | 332 |
| gsm_symbolic_p2 | 44,0% | — | 518 |
| math500 | 63,3% | 87,5% | 580 |
| procmath_counterfactual | 88,0% | — | 308 |
| procmath_id | 90,0% | — | 209 |
| procmath_ood | 67,3% | 93,8% | 292 |

No se proporcionan resultados de modelos comparables en la informacion disponible para establecer una comparativa numerica directa.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 1.5B parametros, en precision FP16 requiere aproximadamente 3 GB de VRAM para los pesos, mas overhead de activaciones y cache KV (estimacion orientativa, no confirmada en la informacion proporcionada).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM; cabe en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: si, previsiblemente en GPUs con 6 GB o mas en FP16, y en GPUs con 4 GB o menos si se cuantiza (los formatos de cuantizacion no estan documentados en la informacion proporcionada).
- Opciones de despliegue: no se especifican en la informacion proporcionada; al ser un modelo safetensors basado en Qwen2.5, es compatible en principio con vLLM, TGI, llama.cpp (via conversion a GGUF) y Ollama, aunque no hay confirmacion del autor.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Los tokens medios por respuesta en los benchmarks oscilan entre 209 y 839, lo que da una idea del coste de generacion por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| math-rlvr-m1-drgrpo-qwen25m-s42 | 1.5B (+ LoRA) | no disponible | GSM8K 81,3%, MATH500 63,3%, AMC23 40,0% | MIT | Hugging Face |
| Qwen2.5-Math-1.5B (base) | 1.5B | no disponible | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | Hugging Face |
| Alternativas de ~1.5B para matematicas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- El rendimiento en problemas de competicion de alta dificultad es bajo: 0,0% en AIME25 y 6,7% en AIME24 en modo greedy, lo que limita su uso en escenarios de maxima exigencia.
- El modelo esta especializado exclusivamente en matematicas; no se documentan capacidades generales de conversacion, codigo o multilingue.
- No se especifican sesgos conocidos ni riesgos de alucinacion en la informacion proporcionada, aunque al ser un modelo de razonamiento matematico puede producir cadenas plausibles con resultados incorrectos.
- La licencia MIT permite uso comercial, pero el modelo base Qwen2.5-Math-1.5B tiene su propia licencia que debe verificarse antes de produccion.
- El repo tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de validacion por parte de la comunidad.
- No se documentan la longitud de contexto, los formatos de cuantizacion ni los idiomas soportados, lo que dificulta planificar su integracion en produccion.
- El entrenamiento con LoRA de rango 16 puede limitar la magnitud de la adaptacion respecto a un ajuste completo; los resultados deben interpretarse como una receta experimental concreta (Run 06, semilla 42) y no necesariamente como el mejor rendimiento alcanzable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/math-rlvr-m1-drgrpo-qwen25m-s42
- Repositorio de experimentos: https://github.com/BurnyCoder/training-llms-for-math-reinforcement-learning-drgrpo-dapo-finetuning
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Math-1.5B
