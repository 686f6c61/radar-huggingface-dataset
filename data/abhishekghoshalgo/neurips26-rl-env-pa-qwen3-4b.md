# Abhishekghoshalgo/neurips26-rl-env-pa-qwen3-4b

## Resumen

Este repositorio contiene un adaptador LoRA entrenado con GRPO (Group Relative Policy Optimization) sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Lo publica el usuario Abhishekghoshalgo como parte de un ejercicio de reproduccion para NeurIPS 2026 del articulo *Neglected Free Lunch from Post-training: Progress Advantage for LLM Agents* (arXiv 2606.26080). No es un modelo de proposito general, sino un artefacto de investigacion orientado a una tarea muy concreta: la seleccion de trayectorias de agente en un entorno WebShop.

La tarea consiste en, dada una instruccion de compra y cuatro intentos reales generados por Qwen3.5-9B (acciones y ultima pagina vista, sin la pagina de puntuacion), responder con la letra del intento que efectivamente compro el producto correcto. El reward es binario: 1 si la eleccion es un exito de WebShop, 0 en caso contrario (incluidas respuestas invalidas o ambiguas).

El interes del artefacto es metodologico mas que de rendimiento: documenta de forma transparente un caso donde la mejora observada (+3,6 pp, intervalo de confianza bootstrap del 95% [-5,4, +12,5], no significativa) procede de cumplimiento de formato y no de una mejor capacidad de juicio, y donde emerge un sesgo posicional hacia la letra "A" que constituye una senal leve de reward hacking. Es, por tanto, un ejemplo util de evaluacion critica de RL sobre agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (PEFT) |
| Parametros totales | 4B en el modelo base; adaptador LoRA con r=16, alpha=32 sobre todas las capas lineales (numero exacto de parametros del adaptador no disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible (el repo solo contiene pesos del adaptador en safetensors) |
| Idiomas soportados | no disponible (heredados del modelo base; la tarea es en ingles por el dataset WebShop) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; requiere el modelo base Qwen/Qwen3-4B-Instruct-2507) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de 4B parametros. El entrenamiento usa GRPO con la implementacion de TRL, variante de perdida `dr_grpo` con beta=0, sobre el split de entrenamiento del dataset Abhishekghoshalgo/neurips26-rl-env-pa-2606-26080, un entorno RL de Harbor construido a partir de la reproduccion del articulo citado. La configuracion concreta: 150 pasos, 8 generaciones por prompt, 4 prompts por paso, learning rate 2e-05, LoRA r=16/alpha=32 en todas las capas lineales, maximo de 384 tokens de completion y temperatura 1.0. El entrenamiento se ejecuto en HF Jobs sobre una instancia `a100-large` y duro 47 minutos de reloj.

El detalle mas relevante es la debilidad de la senal de aprendizaje: en promedio el 97,2% de los grupos GRPO tuvieron recompensas identicas entre todas sus generaciones, porque el modelo base responde en pocos tokens y es casi determinista a temperatura 1.0. Solo 16 de los 150 pasos produjeron gradiente distinto de cero. La recompensa media de entrenamiento paso de 0,80 en los primeros 10 pasos a 0,87 en los ultimos 10. No se menciona RLHF ni DPO; el unico mecanismo de optimizacion es GRPO con reward verificado en servidor (el verificador lee las etiquetas solo en `core/verifier_core.py`, con tests unitarios, y las etiquetas nunca aparecen en los prompts).

## Capacidades

- Seleccion de trayectorias de agente: dada una instruccion de WebShop y cuatro intentos (acciones y ultima pagina), emite `Answer: <letra>` para el intento que compro el producto correcto.
- Cumplimiento estricto de formato: en el conjunto held-out reduce la tasa de respuestas invalidas del 10,7% (base) al 0,0%.
- Respuestas muy cortas: media de 4 tokens de completion en el conjunto held-out, frente a 47 del modelo base, lo que abarata la inferencia.
- Razonamiento de juicio limitado: segun el analisis post-hoc del autor, la mejora no proviene de mejor capacidad de juicio, sino de formato.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking en este adaptador.
- Capacidades multilingues: no documentadas para el adaptador; dependen del modelo base.

## Casos de uso

- Investigacion en RL para agentes: reproducir y auditar el experimento del articulo 2606.26080 usando este adaptador como referencia del metodo progress-advantage frente al selector del paper (63,4%) y la eleccion aleatoria (54,2%).
- Estudio de reward hacking: analizar el sesgo posicional hacia "A" que emerge durante el entrenamiento (histograma entrenado: A=64, B=26, D=13, C=9) y disenar mitigaciones como permutacion de letras por prompt dentro del grupo.
- Evaluacion de selectores de trayectoria en pipelines de agentes: usar el adaptador como componente de ranking entre multiples rollouts de un agente WebShop antes de ejecutar la accion final.
- Docencia y formacion en RLHF/GRPO: el repositorio incluye `eval/eval_report.json`, `eval/eval_rows.jsonl` y `eval/train_log_history.json`, lo que permite recorrer el ciclo completo de entrenamiento, evaluacion y analisis de significancia estadistica con datos reales.
- Baseline para experimentos de seleccion de trayectorias: comparar metodos propios contra un selector entrenado con GRPO que ya alcanza 74,1% de exito en 112 prompts held-out de 14 tareas no vistas.
- Analisis de eficiencia de formato: medir el ahorro en tokens de completion (4 frente a 47) al forzar respuestas estructuradas, util para reducir coste en produccion de clasificadores de eleccion.
- Verificacion de infraestructura de RL: servir como caso de prueba de entornos Harbor y de jobs de entrenamiento en HF Jobs con A100.

## Benchmarks y rendimiento

Resultados held-out sobre 112 prompts de 14 tareas WebShop no vistas, decodificacion greedy, tal como los reporta el autor:

| Politica | Exito | Respuestas invalidas | Tokens medios de completion |
|---|---:|---:|---:|
| Eleccion aleatoria (Mean-of-K) | 54,2% | – | – |
| Selector progress-advantage (metodo del paper, min/last) | 63,4% | – | – |
| Qwen3-4B-Instruct-2507 (base) | 70,5% | 10,7% | 47 |
| + LoRA GRPO (este modelo) | 74,1% | 0,0% | 4 |
| Oracle | 100% | – | – |

Analisis post-hoc del autor: la diferencia pareada entrenado menos base es de +3,6 pp con intervalo de confianza bootstrap del 95% de [-5,4, +12,5] (15 prompts ganados, 11 perdidos), por lo que no es significativa. En los 100 prompts donde el base respondio de forma valida, la exactitud del base es 79,0% frente al 75,0% del entrenado; sustituyendo las respuestas invalidas del base por una eleccion aleatoria, el base obtendria 77,7%. La mejora es, por tanto, de cumplimiento de formato, no de mejor juicio. El autor tambien reporta el exito de politicas puramente posicionales en held-out: A=0,455, B=0,455, C=0,661, D=0,598.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un adaptador LoRA sobre un modelo de 4B, la huella la determina el modelo base. En fp16/bf16, aproximadamente 8 GB de pesos mas overhead de activaciones y KV cache; en cuantizacion de 4 bits (no incluida en el repo, habria que generarla) cabria en torno a 3-4 GB.
- GPU recomendadas: el entrenamiento se ejecuto en una A100 (`a100-large`). Para inferencia, una RTX 4090 (24 GB) o una RTX 3090 son suficientes en bf16; tambien una GPU consumer de 12 GB si se cuantiza el base.
- Cabe en GPU consumer: si, con el modelo base en bf16 en GPUs de 12-16 GB o superiores; con cuantizacion, en GPUs de 8 GB.
- Opciones de despliegue: transformers + peft (patron documentado en la model card); el adaptador puede fusionarse con el base para exportar a vLLM, TGI, llama.cpp u Ollama, aunque esas rutas no estan documentadas en el repositorio.
- Latencia y throughput: no disponibles de forma directa. Como referencia, el modelo genera una media de 4 tokens de completion por prompt en la tarea, lo que implica latencias muy bajas frente a los 47 tokens del base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen3-4B + LoRA GRPO) | 4B + LoRA r=16 | no disponible | 74,1% exito, 0% invalidas | apache-2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | 70,5% exito, 10,7% invalidas | apache-2.0 | Hugging Face |
| Selector progress-advantage (metodo del paper) | no aplica (heuristica) | no aplica | 63,4% exito | no disponible | implementacion en el Space de reproduccion |
| Eleccion aleatoria (Mean-of-K) | no aplica | no aplica | 54,2% exito | no aplica | no aplica |

No se dispone de comparaciones con otros adaptadores GRPO publicos para esta misma tarea en la informacion proporcionada.

## Limitaciones y advertencias

- La mejora sobre el modelo base no es estadisticamente significativa: +3,6 pp con IC95% [-5,4, +12,5] sobre una sola semilla y 112 prompts held-out.
- La ganancia procede de cumplimiento de formato (eliminacion de respuestas invalidas), no de mejor capacidad de juicio; en prompts con respuesta valida del base, este acierta mas (79,0% frente a 75,0%).
- Sesgo posicional hacia la letra "A" inducido por el entrenamiento (57,1% de las respuestas), senal leve de reward hacking; el autor recomienda permutar letras por prompt o aumentar la diversidad de muestreo.
- Senal de aprendizaje muy debil: el 97,2% de los grupos GRPO tuvieron recompensas identicas y solo 16 de 150 pasos generaron gradiente.
- Ambito de aplicacion extremadamente estrecho: solo la tarea de seleccion de trayectorias WebShop descrita; no es un modelo de proposito general y no debe usarse como sustituto del base para otras tareas.
- Riesgo de alucinacion y sesgos generales del modelo base Qwen3-4B-Instruct-2507, no evaluados en este adaptador.
- Idiomas soportados no documentados para el adaptador; la tarea y el dataset estan en ingles.
- Licencia apache-2.0 permite uso comercial, pero el modelo base conserva su propia licencia y condiciones, que deben verificarse por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de los resultados mas alla de los ficheros de evaluacion incluidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Abhishekghoshalgo/neurips26-rl-env-pa-qwen3-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/Abhishekghoshalgo/neurips26-rl-env-pa-2606-26080
- Articulo: https://arxiv.org/abs/2606.26080
- Space de reproduccion: https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/neurips26-repro-2606-26080
