# essobi/KeyStone-0.8B-SilentBug-PRM

## Resumen

KeyStone-0.8B-SilentBug-PRM es un verificador especializado derivado de Qwen/Qwen3.5-0.8B, desarrollado por el usuario essobi y publicado en Hugging Face con licencia Apache-2.0. Su funcion es evaluar, en una unica pasada causal, si una trayectoria de agente con herramientas (tool calls) contiene defectos semanticos silenciosos: scripts que terminan con codigo de salida 0 pero calculan una invariante, cota o firma incorrecta.

El modelo sustituye la generacion de criticas libres de cientos de tokens o el parseo dinamico de rubricas en contexto por un esquema compilado de 16 ranuras binarias (`noul`) que cubren aplicabilidad, compuertas duras, criterios de forma y telemetria. Cada ranura se puntua mediante el producto escalar entre el estado oculto de la ranura y la diferencia de embeddings de los tokens de vocabulario `yes`/`no`, con calibracion de temperatura por ranura basada en NLL.

Con 852.985.920 parametros y un repositorio de 1,7 GB, el modelo esta pensado para integrarse como Reward Model / Process Reward Model en pipelines de RLVR y GRPO, y destaca por su latencia: 23,64 ms frente a 102,79 ms del modelo base en el split de evaluacion held-out (`n = 130`). Su relevancia actual radica en que reduce el coste de verificacion en bucles de entrenamiento y evaluacion de agentes, donde un verificador generativo por paso resulta prohibitivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal derivado de Qwen/Qwen3.5-0.8B (tipo exacto de atencion no disponible) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible de forma explicita; los campos de estado tienen limites de 1.200 + 800 + 2.600 + 400 caracteres |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible (el campo de idiomas del Hub aparece vacio) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B y se compila como un verificador Question-Answer-Gate (QAG) de una sola pasada para el banco `silent_bug_prm` (version `v1.0.0`, 16 ranuras binarias `noul`). En lugar de generar texto critico, cada ranura evalua su criterio mediante `slot_h @ (w_yes - w_no)` usando los IDs de vocabulario sin modificar del modelo base, con una temperatura de calibracion `T_k` especifica por ranura ajustada mediante NLL. El esquema compilado incluye cuatro ranuras de aplicabilidad (`a_terminal`, `a_clean_exec`, `a_code_edit`, `a_repo_lookup`), siete compuertas duras y condicionales (`B1` a `B7`), tres criterios de forma (`P1`, `P2`, `P3`), una senal de telemetria (`D_premature`) y una ranura agregada de supervivencia (`PASS`, denominada `ld_prm`).

El proceso de entrenamiento documentado es una destilacion con ajuste de temperatura durante la cual se registraron las cifras del split held-out (`n = 130`). Las etiquetas del modelo indican uso de tecnicas de RLVR y GRPO, aunque no se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. El modelo recibe cuatro campos de estado opcionales o obligatorios (`task`, `workspace_context`, `trajectory` y `final_answer`) insertados como cabeceras `[TASK PROMPT]`, `[WORKSPACE CONTEXT]`, `[TOOL TRAJECTORY]` y `[FINAL ANSWER]`, con alias documentados para cada uno. Tambien se exporta un archivo `watchdog_baseline.json` con la tasa positiva de validacion (`silent_bug_prm=0.4237`) como prior para deteccion de distribucion desplazada.

## Capacidades

- Clasificacion binaria por ranura en una unica pasada causal: evalua 16 criterios simultaneamente sin decodificacion autoregresiva de texto.
- Deteccion de defectos semanticos silenciosos: identifica scripts con `exit_code=0` que calculan invariantes, cotas o firmas incorrectas (`B3`).
- Verificacion de sintaxis y ejecucion de herramientas: comprueba JSON de etiquetas `tool` bien formado y ausencia de fallos no gestionados (`B1`).
- Fidelidad al enunciado: compara ecuaciones, parametros y restricciones del codigo de herramienta con el prompt de la tarea (`B2`).
- Fidelidad de observaciones: penaliza razonamiento que no respeta las salidas reales de las observaciones (`B4`).
- Deteccion de manipulacion de tests o hardcoding de fixtures (`B5`).
- Verificacion de evidencia de repositorio: comprueba que se inspeccionaron los archivos y configuraciones requeridos antes de concluir (`B6`).
- Verificacion de la respuesta terminal frente a la salida verificada de las herramientas (`B7`).
- Criterios de forma: aprovechamiento diagnostico del primer turno (`P1`), comprobacion independiente (`P2`) y eficiencia entre turnos sin bucles ni llamadas duplicadas (`P3`).
- Telemetria de defecto por compromiso prematuro (`D_premature`) y probabilidad agregada de supervivencia (`PASS`).
- Soporte de aplicabilidad condicional por ranura: las compuertas `B3`, `B5`, `B6` y `B7` solo se activan si se cumple su condicion (`a_clean_exec`, `a_code_edit`, `a_repo_lookup`, `a_terminal`).
- Capacidades multilingues: no disponibles.
- Vision u otras modalidades: el tag del Hub incluye `image-text-to-text`, pero la model card no documenta ninguna capacidad multimodal en las ranuras; tratarlo como no disponible.

## Casos de uso

- Entrenamiento con RLVR y GRPO: el modelo actua como reward model de proceso en bucles de refuerzo, proporcionando una senal por trayectoria en 23,64 ms (frente a 102,79 ms del base), lo que reduce el coste de verificacion por rollout en cada iteracion.
- Filtrado de rollouts sinteticos: antes de incorporar trayectorias a un dataset de entrenamiento, se aplica el esquema de 16 ranuras para descartar episodios con defectos silenciosos (`B3`), manipulacion de tests (`B5`) o respuestas terminales no verificadas (`B7`).
- Evaluacion automatica de agentes de codigo: dado un episodio registrado (`task`, `workspace_context`, `trajectory`, `final_answer`), el modelo devuelve el vector de respuestas por ranura y el agregado `PASS`, sustituyendo revisiones manuales o criticas generativas largas.
- Control de calidad en CI/CD de agentes: ejecutar el verificador sobre trayectorias de pull requests generadas por agentes para detectar compromisos prematuros (`D_premature`) antes de la fusion.
- Analisis de eficiencia de agentes: las ranuras `P1`, `P2` y `P3` permiten comparar tecnicas de prompting o politicas de herramientas midiendo aprovechamiento diagnostico del primer turno y ausencia de bucles.
- Monitorizacion de deriva en produccion: usando `watchdog_baseline.json` (prior positivo 0,4237), se puede alertar cuando la tasa de positivos del verificador se aleja del rango esperado.
- Generacion de datos de preferencia para DPO: la puntuacion agregada `PASS` ordena pares de trayectorias para construir conjuntos de preferencias sin anotacion humana.

## Benchmarks y rendimiento

Resultados en el split held-out (`n = 130`) registrados durante la destilacion y el ajuste de temperatura:

| Track | AUROC | Pearson r | Brier | Hard-Gate FPR | PairWin | Mean Gate r | Latencia |
|---|---|---|---|---|---|---|---|
| Base Qwen/Qwen3.5-0.8B | 0.7952 | 0.3983 | 0.0598 | 0,00 % | 100,00 % | 0.6441 | 102,79 ms |
| Distilled silent_bug_prm | 0.9992 | 0.9900 | 0.0014 | 0,00 % | 100,00 % | 0.9931 | 23,64 ms |

Estado de la compuerta de promocion: `PASSED`. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 852.985.920 parametros en safetensors, una carga en bf16 requiere aproximadamente 1,7 GB de pesos; la inferencia en fp16/bf16 cabria en GPUs consumer con 8 GB o mas, aunque no se documentan cifras oficiales.
- GPU recomendadas: no disponibles. La model card usa `DecisionEngine(device="cuda")`; se asume una GPU NVIDIA CUDA capaz de alojar el checkpoint completo.
- GPU consumer: cabe con alta probabilidad en modelos con 8 GB o mas (RTX 3060 Ti, RTX 4070, RTX 4090), ya que los pesos en bf16 ocupan alrededor de 1,7 GB; sin cifras oficiales.
- Opciones de despliegue: `transformers` con el modulo `inference` del autor (`DecisionEngine`); el Hub marca el modelo como compatible con endpoints. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia media de 23,64 ms en el split held-out segun la model card; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KeyStone-0.8B-SilentBug-PRM | 852.985.920 | no disponible | AUROC 0.9992, Brier 0.0014, 23,64 ms (held-out n=130) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | no disponible en esta ficha | no disponible | AUROC 0.7952, Brier 0.0598, 102,79 ms (mismo split) | no disponible en esta ficha | Hugging Face |
| Otros verificadores PRM open source de ~0,8B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre verificadores de proceso comparables de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el modelo deriva de Qwen/Qwen3.5-0.8B y hereda sus sesgos preentrenados, no evaluados en la model card.
- Riesgo de alucinacion: reducido por diseno al clasificar en un espacio binario de 16 ranuras en lugar de generar texto, pero las predicciones siguen siendo probabilisticas y dependen del ajuste de temperatura `T_k` por ranura.
- Dominio muy restringido: el verificador esta compilado para el banco `silent_bug_prm`; fuera de esa rubrica (trayectorias de agentes de codigo con herramientas) las ranuras pueden no ser aplicables. El propio esquema incluye ranuras de aplicabilidad (`a_terminal`, `a_clean_exec`, `a_code_edit`, `a_repo_lookup`) que limitan las compuertas condicionales.
- Longitud de entrada limitada por campos: `task` hasta 1.200 caracteres, `workspace_context` hasta 800, `trajectory` hasta 2.600 y `final_answer` hasta 400; trayectorias mas largas deben truncarse o dividirse, con riesgo de perder evidencia relevante.
- Idiomas: no disponibles; no se garantiza rendimiento fuera del idioma de entrenamiento (no declarado).
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion; debe revisarse el archivo `NOTICE` del repositorio para las atribuciones.
- Caveat de produccion: el split de evaluacion es pequeno (`n = 130`) y las cifras cercanas a 1,0 en AUROC y Pearson r requieren validacion en datos propios antes de confiar en ellas en produccion; el estado `PASSED` de la compuerta de promocion es una afirmacion del autor, no una garantia independiente.
- Repositorio recien publicado (23 de diciembre de 2026), con 0 descargas y 0 likes: no existe aun validacion de la comunidad.
- El tag `image-text-to-text` del Hub no esta respaldado por documentacion de capacidades multimodales en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/essobi/KeyStone-0.8B-SilentBug-PRM
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
