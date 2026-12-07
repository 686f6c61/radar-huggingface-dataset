# Deepanathan/repro-rl-qwen3.5-9b-lora

## Resumen

ReproRL es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-9B, desarrollado por el usuario Deepanathan, orientado a una tarea muy concreta: la reproducción automática de bugs en repositorios de codigo y la abstención controlada ante pull requests limpios. En lugar de generar revisiones de codigo en prosa estatica, el modelo actua como un agente interactivo que dispone de cuatro herramientas (`read_file`, `grep`, `run_pytest` y `submit`) y opera durante un maximo de ocho turnos de exploracion mas un turno final de envio. El objetivo es producir un test de pytest que falle en el commit con el bug y pase en el commit corregido, o bien declarar el PR como limpio.

El adaptador se entrena mediante aprendizaje por refuerzo con recompensas verificables (RLVR) en modalidad multi-turno, usando GRPO/DAPO sin juez externo, dentro de un sandbox Docker endurecido con red deshabilitada. La recompensa es binaria y se valida con JUnit XML sobre dos commits separados, lo que elimina falsos positivos de un solo commit. El modelo base es de 9B parametros y el adaptador tiene rango 16 con alpha 32; el repositorio ocupa solo 0,1 GB porque contiene unicamente los pesos del adaptador, no el modelo completo.

La relevancia actual del proyecto reside en su enfoque anti-reward-hacking y en los resultados reportados sobre cinco repositorios no vistos durante el entrenamiento (`voluptuous`, `chardet`, `tenacity`, `bleach`, `sqlglot`), donde el adaptador mejora de forma sustancial el Pass@1 y Pass@8 de bugs frente al modelo base y reduce la tasa de herramientas invalidas. Es un ejemplo practico de como el RL con verificacion mecanica puede convertir un modelo generativo en un agente de ingenieria de software con criterios objetivos de exito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen/Qwen3.5-9B |
| Parametros totales | 9B en el modelo base; adaptador LoRA r=16, alpha=32 (tamano del repo 0,1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; la configuracion de vLLM de ejemplo usa `max_model_len=16384` |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | Qwen/Qwen3.5-9B |
| Libreria | peft |
| Modulos con LoRA | q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Dropout LoRA | 0.0 |
| Herramientas del agente | read_file, grep, run_pytest, submit |
| Turnos maximos | 8 de exploracion + 1 de envio |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-9B, un transformer decoder-only de 9B parametros. El entrenamiento congela los modulos de vision del modelo base (excluidos por regex) y opera en modo solo texto. La LoRA se inserta en las proyecciones de atencion y de MLP (q, k, v, o, gate, up, down) con rango 16, alpha 32 y dropout 0.0.

El entrenamiento consta de dos etapas de RLVR multi-turno con GRPO/DAPO y sin juez externo. La etapa 1 (v2, 40 pasos) usa `lr=2e-5`, `kl_beta=0.04`, clipping asimetrico (`clip_low=0.20`, `clip_high=0.28`), `ppo_epochs=2`, 64 episodios por paso (8x8), KL de Schulman k3, mascaras de perdida y KL solo para el asistente y 0 % de truncamiento. La etapa 2 (v3, 30 pasos partiendo de v2 step_40) aplica LR coseno de 8e-6 a 1e-6 con 2 pasos de calentamiento, anclaje KL mas estricto (`kl_beta=0.10`, KL fijada en el rango [0,0154, 0,0235]) y rebalanceo asimetrico de lotes BUG/CLEAN (74-76 episodios por paso).

La innovacion principal es el mecanismo anti-reward-hacking: la verificacion se realiza sobre dos commits separados (el buggy y el fix) en contenedores aislados sin red y sin `.git`, exigiendo que el test falle en uno y pase en el otro. Segun la model card, este esquema bloqueo 1.841 falsos positivos ingenuos de un solo commit sobre 11.890 episodios auditados, con 0 falsos positivos de doble commit y 15 de 15 exploits sinteticos de red team rechazados. El formato de accion por turno es etiquetas think seguidas de un bloque `<action>` con JSON y secuencia de parada `</action>`.

## Capacidades

- Razonamiento agentico multi-turno con hasta 8 turnos de exploracion y 1 de envio.
- Uso de cuatro herramientas: lectura de ficheros, busqueda con grep, ejecucion de pytest y envio de veredicto.
- Generacion de tests de pytest que reproducen bugs de forma mecanica y verificable.
- Abtencion controlada: emite `verdict = "CLEAN"` ante pull requests sin bug.
- Formato estructurado de accion con etiquetas think y bloque JSON de accion.
- Reduccion de llamadas invalidas a herramientas (1,60 % en el conjunto de prueba reportado).
- Capacidad multilingue limitada al ingles (unico idioma declarado).
- No soporta vision en este adaptador (modulos congelados y excluidos).

## Casos de uso

- Revision automatizada de pull requests en CI: el agente explora el repositorio, localiza el codigo sospechoso y genera un test que reproduce el fallo, integrlable como paso previo al merge.
- Reproduccion de bugs reportados en issues: dado un commit con bug y su fix, el modelo produce un test standalone que evidencia la regresion.
- Triaje de PRs limpios: el modelo puede abstenerse de forma fiable, reduciendo el ruido de falsos positivos en pipelines de revision automatica.
- Generacion de tests de regresion: los tests producidos sirven como suite de regresion permanente en el repositorio.
- Agente de depuracion interactivo: con acceso a `read_file` y `grep`, puede navegar bases de codigo grandes y localizar la causa raiz antes de ejecutar pruebas.
- Automatizacion de QA en entornos aislados: al operar en sandboxes Docker sin red, encaja en pipelines de verificacion con requisitos de seguridad estrictos.
- Investigacion en RLVR: sirve como referencia reproducible de entrenamiento multi-turno con recompensas verificables y verificacion de doble commit.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre 75 tareas y 600 episodios en 5 repositorios no vistos (50 BUG / 25 CLEAN, G=8, T=0,7, bootstrap pareado de 10.000 remuestreos):

| Metrica | Base Qwen3.5-9B | v2 step_40 | v3 step_30 (este adaptador) | Delta vs base (IC 95 %, p) |
|---|---:|---:|---:|---|
| BUG Pass@1 (400 eps) | 15,50 % | 42,50 % | 44,75 % | +29,25 pp [+23,5, +35,3] (p < 0,0001) |
| BUG Pass@4 | 44,97 % | 74,86 % | 82,31 % | +37,34 pp [+26,8, +47,7] (p < 0,0001) |
| BUG Pass@8 (50 tareas) | 68,00 % (34/50) | 86,00 % (43/50) | 94,00 % (47/50) | +26,00 pp [+12,0, +40,0] (p = 0,0006) |
| CLEAN Restraint (200 eps) | 31,50 % | 80,00 % | 73,50 % | +42,00 pp [+33,5, +50,5] (p < 0,0001) |
| Precision global (600 eps) | 20,83 % | 55,00 % | 54,33 % | +33,50 pp [+28,5, +38,7] (p < 0,0001) |
| Tasa de herramientas invalidas | 7,16 % | 2,71 % | 1,60 % | -5,56 pp (p < 0,0001) |
| Falsos positivos de doble commit | 0 (69 FP ingenuos) | 0 (82 FP ingenuos) | 0 (92 FP ingenuos) | 0 |

Generalizacion por repositorio no visto (base a v3 step_30):

| Repositorio | BUG Pass@1 | BUG Pass@8 | CLEAN |
|---|---|---|---|
| voluptuous | 7,5 % a 35,0 % | 60 % a 100 % | 55,0 % a 95,0 % |
| chardet | 17,5 % a 46,3 % | 80 % a 100 % | 20,0 % a 75,0 % |
| tenacity | 23,8 % a 53,8 % | 80 % a 90 % | 47,5 % a 77,5 % |
| bleach | 16,3 % a 48,8 % | 50 % a 90 % | 27,5 % a 70,0 % |
| sqlglot | 12,5 % a 40,0 % | 70 % a 90 % | 7,5 % a 50,0 % |

## Requisitos de hardware

- El adaptador pesa aproximadamente 0,1 GB, pero requiere cargar el modelo base Qwen/Qwen3.5-9B en bfloat16, lo que implica del orden de 18 GB de VRAM solo para pesos.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para despliegues con contexto largo y multiples peticiones; RTX 4090 (24 GB) puede alojar el modelo en bfloat16 con margen limitado para KV cache.
- En GPU de consumo: cabe en RTX 4090 y posiblemente en RTX 3090 con cuantizacion del modelo base, aunque la model card no especifica recetas de cuantizacion para el adaptador.
- Despliegue: la model card documenta Transformers + PEFT y vLLM con `enable_lora=True`, `max_lora_rank=32`, `enable_prefix_caching=True` y `max_model_len=16384`. No se documentan recetas para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReproRL Qwen3.5-9B LoRA (este) | 9B base + LoRA r=16 | no disponible (ejemplo vLLM a 16.384) | RLVR multi-turno para reproduccion de bugs | no disponible | Hugging Face (adaptador PEFT) |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | Modelo generalista | no disponible | Hugging Face |
| v2 step_40 (etapa 1 del mismo proyecto) | 9B base + LoRA r=16 | no disponible | RLVR multi-turno (etapa previa) | no disponible | Referenciado en la model card |

La model card no incluye comparaciones con modelos de otros autores; la unica comparacion disponible es con el modelo base y con la etapa 1 del propio entrenamiento.

## Limitaciones y advertencias

- Tarea muy especializada: el adaptador esta entrenado exclusivamente para reproduccion de bugs y abstencion en PRs; su rendimiento fuera de ese dominio no esta caracterizado.
- Solo ingles: el unico idioma declarado es `en`, lo que limita su uso en repositorios o issues en castellano.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Dependencia del modelo base: el adaptador no es autonomo y requiere cargar Qwen/Qwen3.5-9B, con el coste de VRAM asociado.
- Riesgo de alucinacion en la generacion de tests: aunque la verificacion de doble commit filtra falsos positivos, el modelo puede producir tests que no cubren el bug real.
- CLEAN Restraint cae de 80,00 % en v2 a 73,50 % en v3: la mejora en deteccion de bugs se compensa con una ligera perdida de abtencion.
- Dependencia de un sandbox Docker con red deshabilitada y sin `.git`: el comportamiento en entornos distintos al de entrenamiento no esta validado.
- Sin datos publicos de benchmarks estandar (MMLU, HumanEval, GSM8K): las metricas reportadas son propias del dominio.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Deepanathan/repro-rl-qwen3.5-9b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
