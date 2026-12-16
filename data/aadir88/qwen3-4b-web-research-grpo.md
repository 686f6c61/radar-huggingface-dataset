# Aadir88/qwen3-4b-web-research-grpo

## Resumen

`Aadir88/qwen3-4b-web-research-grpo` es un ajuste fino (fine-tuning) de Qwen/Qwen3-4B-Instruct-2507 desarrollado por el usuario Aadir88 para la competicion White Circle Halo (`ft-hf` track). El modelo esta especializado en investigacion web agentica: dado un entorno con acceso a un snapshot web congelado, ejecuta busquedas mediante las herramientas `web_search` y `read_page`, cita una pagina que haya abierto realmente y responde `not stated` cuando la evidencia no aparece en las fuentes consultadas.

El entrenamiento combina GRPO con entorno (environmental GRPO), ajuste fino por rechazo de muestras (rejection-sampled fine-tuning, RFT) con LoRA de rango 64, cuatro ramas de mejora en etapa 3 (SFT con trayectorias multi-hop, ReST, LUFFY con GRPO de politica mixta y GRPO con penalizacion de abstencion) y una fusion final mediante TIES de los checkpoints resultantes. El resultado es un modelo de 4.022.468.096 parametros, con licencia Apache 2.0 y pesos en safetensors, orientado a tareas de investigacion multi-salto con verificacion de citas.

Su relevancia radica en que demuestra que un modelo de 4B puede alcanzar un 91-93% de acierto en tareas de investigacion web con citas verificables, manteniendo las capacidades generales del modelo base dentro de los intervalos de confianza del 95% de Wilson (IFEval, MMLU-Pro, GSM8K y BFCL sin degradacion significativa).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B-Instruct-2507, no disponible el detalle interno) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 safetensors) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507 (revision `cdbee75f17c01a7cc42f958dc650907174af0554`) y se entrena en cuatro fases sobre la infraestructura Halo (https://github.com/whitecircle/halo). La fase 1 aplica GRPO con entorno durante 150 pasos sobre el split de investigacion web de etapa 1, con semilla 7 y dos GPU H100, produciendo el checkpoint 150. La fase 2 realiza rejection-sampled fine-tuning: selecciona 895 trayectorias fundamentadas (incluidas 188 abstenciones correctas) de ocho rollouts por pregunta dificil, aplica LoRA SFT de rango 64 durante dos epocas con LR pico `2e-5` y semilla 7, y fusiona el adaptador en el checkpoint 150.

La fase 3 genera cuatro ramas de mejora: 3a (s6a) repite el recetario SFT desde el checkpoint 150 sobre las filas de etapa 2 mas 400 trayectorias deterministas multi-hop, de recuperacion y de cadena ausente; 3b (ReST mix2) muestrea una segunda ronda y reentrena con 749 trayectorias rejection-sampled y 431 trayectorias construidas; 3c (LUFFY) continua con GRPO de politica mixta admitiendo una traza off-policy de solo entrenamiento (pool de 76 trazas docentes verificadas por el grader) en cada grupo de rollouts totalmente fallidos, aportando el checkpoint 8; 3d (GRPO4) continua s6a con GRPO de entorno y una penalizacion de abstencion de `0.25` en filas respondibles, aportando tambien el checkpoint 8. La fase 4 fusiona los checkpoints con TIES: `ties-s6a45-g425-r7m215-l815` combina los vectores de tarea relativos al checkpoint 150 con pesos 0,45 s6a, 0,25 GRPO4 checkpoint 8, 0,15 ReST mix2 y 0,15 LUFFY checkpoint 8; TIES recorta cada tensor a densidad 0,5, elige signos por suma ponderada, aplica media ponderada disjunta a escala 1,0 y guarda en BF16 tras calculo en FP32.

## Capacidades

- Investigacion web agentica multi-salto: ejecuta `web_search` y `read_page` sobre un snapshot web congelado y encadena varias consultas (media de 3,00 a 3,27 llamadas a herramienta por consulta en evaluacion).
- Citacion verificable: cita una pagina que ha abierto efectivamente; el gate de evaluacion registro 0 citas fabricadas.
- Abstencion controlada: responde `not stated` cuando la evidencia no esta en las fuentes; en el split held-out acierta 65/65/65 de 66 abstenciones correctas.
- Razonamiento multi-hop y cadenas de recuperacion ante fallos de busqueda.
- Tool calling y function calling: compatible con BFCL (97,0% en la fusion TIES frente a 96,5% del base).
- Seguimiento de instrucciones: IFEval estricto 85,0% y laxo 87,7% (base 86,0% y 88,3%).
- Razonamiento matematico: GSM8K 93,2% (base 93,8%).
- Conocimiento general: MMLU-Pro 66,0% (base 66,6%).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes de investigacion web con citas: el modelo encadena `web_search` y `read_page` para responder preguntas complejas y devuelve la URL de la pagina abierta como fuente; es adecuado porque su recetario GRPO con entorno penaliza explicitamente las citas fabricadas y las respuestas sin evidencia.
- Verificacion de hechos en pipelines editoriales: se integra en un flujo donde el modelo busca y lee paginas antes de emitir una afirmacion; la tasa de abstencion correcta (65/66 en held-out) reduce el riesgo de afirmaciones no respaldadas.
- Automatizacion de atencion al cliente con base documental: el modelo puede responder consultas multi-turno apoyandose en un snapshot web o documental congelado y abstenerse cuando la informacion no existe, evitando alucinaciones en temas sensibles.
- Asistentes de recuperacion de informacion tecnica: para equipos que necesitan localizar datos en documentacion web y citar la fuente exacta, con un coste de inferencia bajo al ser un modelo de 4B.
- Evaluacion de sistemas RAG y agentes de busqueda: sirve como modelo de referencia en benchmarks de investigacion web (el dataset `Aadir88/halo-web-research-hard` y el gate de evaluacion estan publicados) para medir la calidad de otros agentes.
- Generacion de respuestas con trazabilidad en entornos regulados: la combinacion de citas verificables y abstencion explicita (`not stated`) encaja en flujos donde cada afirmacion debe poder auditarse contra una fuente abierta.
- Integracion en pipelines de CI/CD para pruebas de agentes: los scripts de evaluacion (`judge-eval`) permiten validar cambios en prompts o herramientas con seeds fijos y medir regresiones de acierto y de abstencion.

## Benchmarks y rendimiento

Resultados del gate de evaluacion (decodificacion greedy, seis turnos, semillas 1-3, split generado con semilla 7):

| Split | Base (%) | Stage 2 ref. | s6a60 | Fusion TIES | Screen (seed 1) |
|---|---:|---:|---:|---:|---:|
| Held-out (300) | 29,7 | 59,7 | 77,1 | 93,3 | 93,7 |
| Fresh (300) | 43,6 | 73,0 | 89,7 | 91,8 | 93,3 |
| Generated seed 7 (70) | 34,3 | 61,9 | 89,0 | 91,0 | 91,4 |

Capacidades generales (fusion TIES frente al base, con IC de Wilson al 95%):

| Benchmark | Base (%) | IC 95% Wilson (%) | Fusion TIES (%) |
|---|---:|---:|---:|
| IFEval strict | 86,0 | 81,6-89,5 | 85,0 |
| IFEval loose | 88,3 | 84,2-91,5 | 87,7 |
| MMLU-Pro | 66,6 | 62,4-70,6 | 66,0 |
| GSM8K | 93,8 | 91,3-95,6 | 93,2 |
| BFCL | 96,5 | 93,0-98,3 | 97,0 |

Datos adicionales: media de llamadas a herramienta de 3,05 (held-out), 3,00 (fresh) y 3,27 (generado semilla 7); 0 citas fabricadas registradas por el gate. En semillas generadas 11 y 13 (180 items creados despues de elegir la fusion) el modelo obtuvo 168/180 (93,3%) con una semilla greedy. La varianza entre jobs de vLLM se estima en unos 1,5 puntos en el split fresh.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Con 4.022.468.096 parametros, en BF16 se situa en torno a 8 GB de pesos mas overhead de contexto y KV cache; en cuantizacion de 4 bits se reduce aproximadamente a la mitad (estimacion estandar, no confirmada por el autor).
- GPU recomendadas: el autor indica que el entrenamiento se realizo con dos H100; para inferencia no se especifican GPU concretas.
- Cabe en GPU consumer: por tamano (4B) es compatible con GPU consumer de gama alta (por ejemplo, RTX 4090) en BF16 o cuantizado, aunque el autor no lo confirma en la informacion disponible.
- Opciones de despliegue: vLLM 0.32.0 (usado en el gate de evaluacion con `VLLM_SERVER_URL`), transformers (libreria declarada), text-generation-inference y endpoints compatibles (tags del Hub); no se mencionan llama.cpp, Ollama ni TGI en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en investigacion web | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aadir88/qwen3-4b-web-research-grpo | 4,02B | no disponible | 91,8-93,3% en splits held-out/fresh | Apache 2.0 | Hugging Face (136 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4B | no disponible | 29,7% held-out, 43,6% fresh | Apache 2.0 | Hugging Face |
| Stage 2 reference (checkpoint intermedio del mismo recetario) | ~4B | no disponible | 59,7% held-out, 73,0% fresh | Apache 2.0 | no disponible como modelo independiente |
| s6a60 (checkpoint intermedio del mismo recetario) | ~4B | no disponible | 77,1% held-out, 89,7% fresh | Apache 2.0 | no disponible como modelo independiente |

Nota: no se han identificado en la informacion proporcionada otros modelos de terceros directamente comparables en la tarea especifica de investigacion web con citas verificables.

## Limitaciones y advertencias

- Sesgos de seleccion: las recetas TIES y las mezclas lineales se cribaron con una semilla y el ganador se evaluo con tres semillas sobre los mismos splits, por lo que las cifras llevan sesgo de seleccion.
- Varianza entre jobs: la decodificacion greedy no es bit-exacta entre jobs de vLLM; se espera un movimiento de unos 1,5 puntos en el split fresh (tres jobs dieron 276/275/275, 280/280/280 y 278/280/279).
- Regresiones frente a s6a60: en items respondibles del split fresh, las respuestas incorrectas subieron de 3,3 a 8,3 por semilla, los hits del limite de turnos de 2,3 a 6,3 y las abstenciones correctas cayeron 3,3 por semilla.
- Formato: 14 de 300 respuestas fresh en la semilla auditada anteponen una frase antes de `Answer:`; el grader lo acepto, pero otros evaluadores podrian no hacerlo.
- Dependencia del entorno: el modelo esta entrenado para operar con las herramientas `web_search` y `read_page` sobre un snapshot web congelado; su comportamiento fuera de ese entorno no esta documentado.
- Fuga de datos: una auditoria de GRPO4 detecto una URL dorada del split fresh dentro de un snippet web de entrenamiento en un episodio de seleccion de filas; los rollouts de entrenamiento de GRPO4 estaban limpios.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion y las condiciones del modelo base Qwen3-4B-Instruct-2507.
- Idiomas y contexto: no hay informacion publicada sobre idiomas soportados ni longitud de contexto, lo que impide garantizar su comportamiento en produccion multilingue o con contextos largos.
- Riesgo de alucinacion: aunque el gate registro 0 citas fabricadas, el modelo no esta exento de alucinacion fuera de las condiciones de evaluacion; la penalizacion de abstencion de 0,25 en filas respondibles puede favorecer respuestas cuando la evidencia es debil.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aadir88/qwen3-4b-web-research-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de evaluacion: https://huggingface.co/datasets/Aadir88/halo-web-research-hard
- Repositorio Halo: https://github.com/whitecircle/halo
- Guia de reproduccion de la competicion: https://github.com/AAdityaisme/halo/blob/feat/final-submission/competition/stage4-merge.md
- Imagen de evaluacion: `public.ecr.aws/whitecircle/halo:hopper-1.3.1`
