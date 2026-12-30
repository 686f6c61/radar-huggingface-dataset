# Asher-Wu/vectaix-c2-flash

## Resumen

Vectaix C2 Flash (v1.2) es un modelo multimodal denso de 30.000 millones de parametros especializado en razonamiento de quimica cuantica y teorica, desarrollado por Asher-Wu sobre el modelo base `meta-models/Muse-Glimmer-1.5-30B`. Su propuesta principal es combinar razonamiento escalonado en cuatro niveles de esfuerzo (`low`, `medium`, `high`, `xhigh`) con capacidad nativa de imagen-texto para interpretear estructuras moleculares y diagramas, ademas de ejecutar codigo de quimica computacional contra ORCA 6.1.0 real durante el entrenamiento por refuerzo.

La relevancia del modelo radica en su receta de alineamiento verificable: `4.929` ejemplos de SFT y `908` prompts RLVR de un corpus quimico propietario, seguidos de `44` pasos efectivos de DAPO con recompensas de ejecucion real en ORCA 6.1.0 sobre HPC (Alpine, CU Boulder). Ademas, el autor reporta ganancias notables sobre el modelo base stock en seis benchmarks de quimica, lo que lo convierte en un caso interesante de especializacion vertical con licencia Apache 2.0 y pesos BF16 en `safetensors` (`16/16` shards verificados por SHA-256).

El modelo esta pensado para investigadores y desarrolladores que necesiten un asistente de quimica computacional autocontenido, con soporte bilingue ingles-chino, sin depender de herramientas externas en modo single-pass.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (base `Muse-Glimmer-1.5-30B`) con vision tower ViT-G/14 congelado por WiSE-FT |
| Parametros totales | 29.776.626.688 (~29,8 mil millones) |
| Parametros activos | No es MoE; denso, por tanto no aplica |
| Longitud de contexto | Hasta 36.864 tokens en despliegue recomendado con vLLM (`--max-model-len 36864`) |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; el autor no documenta GGUF ni AWQ) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 16 shards con SHA-256 verified) |

Otros datos del repositorio: tamano total del repo 59,6 GB, pipeline `image-text-to-text`, creado y actualizado el 30 de diciembre de 2026, base `meta-models/Muse-Glimmer-1.5-30B` con finetuning.

## Arquitectura y entrenamiento

Vectaix C2 Flash es un transformer denso multimodal de ~30B de parametros construido sobre `Muse-Glimmer-1.5-30B`. Incorpora un vision tower ViT-G/14 nativo que el autor mantiene bit-exacto mediante una fusion WiSE-FT decoupled por modalidad (`lam = 0.5`, `lam_vis = 0.0`), de modo que la torre de vision no se degrada durante la especializacion en quimica. La modalidad imagen-texto permite alimentar estructuras moleculares, diagramas de reaccion y figuras de articulos cientificos.

El entrenamiento se divide en dos fases documentadas. Fase 1 (SFT): `295` pasos sobre un corpus quimico propietario de `4.929` ejemplos con `100%` de seguridad comercial y sin fuga de benchmarks, con perdida de validacion de `0,61276` a `0,25271`. Fase 2 (DAPO): `86` rollouts en grupos DFlash-2 con recompensas de ejecucion real en ORCA 6.1.0 sobre CPU, completando `44` pasos efectivos de RLVR. El autor destaca un "reasoning-effort scaling" en cuatro niveles (`low`/`medium`/`high`/`xhigh`) que controla el presupuesto de tokens de razonamiento.

## Capacidades

- Razonamiento quimico avanzado: quimica cuantica, teorica, organica, inorganica, fisica, analitica y de materiales.
- Generacion de codigo de quimica computacional, incluyendo ficheros de entrada y ejecucion contra ORCA 6.1.0 (SCF/DFT).
- Multimodalidad nativa (image-text-to-text): interpretacion de estructuras moleculares, SMILES en imagenes y diagramas.
- Modos de razonamiento escalonables (`low`, `medium`, `high`, `xhigh`) con control de presupuesto de tokens.
- Soporte de tool calling / function calling: el autor menciona un agente RDKit offline con `tool_use=True`.
- Razonamiento multi-paso y uso de etiquetas think en modo `xhigh`/`high` (segun la model card).
- Bilingue ingles-chino.
- Compatible con decodificacion en contenedor vLLM oficial (`vllm/vllm-openai:muse-glimmer-15`).

## Casos de uso

- **Asistente de investigacion en quimica cuantica**: el modelo puede razonar sobre mecanismos de reaccion y proponer calculos SCF/DFT generando entradas de ORCA 6.1.0, gracias a su entrenamiento con recompensas de ejecucion real (83,33% en ExecBench-24 con `medium`).
- **Interpretacion de literatura cientifica multimodal**: subir figuras de articulos con estructuras quimicas, espectros o esquemas de reaccion y obtener traduccion a SMILES y analisis teorico, aprovechando la torre ViT-G/14 intacta (55,00% en SUPERChem-500 native multimodal).
- **Generacion de codigo RDKit en notebooks**: un quimico puede pedir scripts de analisis conformacional o docking con tool calling hacia un agente RDKit offline; el autor reporta 69,37% de acierto en ChemBench con tool_use.
- **Tutoria o formacion universitaria bilingue**: uso en asignaturas de quimica fisica y teorica para estudiantes angloparlantes y sinohablantes, con modos de esfuerzo variables segun dificultad.
- **Cribado de candidatos y prediccion de propiedades**: consultas multi-paso sobre propiedades termodinamicas o de seguridad quimica en modo `high` (donde el modelo sube a 70,66% en ChemBench 2.0.9).
- **Validacion automatizada en pipelines CI de quimioinformatica**: integrar el modelo via vLLM como servicio OpenAI-compatible (`vectaix-c2-flash`) para revisar ficheros de entrada ORCA, detectar errores de sintaxis o proponer correcciones.
- **Consenso heterogeneo con otro modelo (Boundary 3)**: combinado con `Vectaix C2 Pro v2` en un esquema dual-family consensus se alcanza 76,45–76,75% de exactitud micro sobre `n=4.989` items.

## Benchmarks y rendimiento

Datos reportados por el autor en Boundary 2 (single-model, single-pass, sin reintentos):

| Effort | ChemBench 2.0.9 (n=2.785) | MMLU-Pro Chem (n=1.132) | GPQA Diamond (n=198) | QCBench rel5 (n=350) | SUPERChem-500 | ORCA 6.1.0 ExecBench (n=24) |
|---|---|---|---|---|---|---|
| low | 67,61% | 88,96% | 74,75% | 79,43% | no disponible | 75,00% |
| medium | 68,08% | 90,72% | 85,86% | 81,43% | 41,00% text | 83,33% |
| high | 70,66% | 91,17% | 88,38% | 82,29% | 51,20% text / 55,00% native ViT | 70,83% |
| xhigh | 69,62% | 91,78% | 88,38% (non-trunc 90,21%) | 82,86% | 50,80% text | 66,67% |

Referencias comparativas citadas por el autor:
- ChemBench `high`: +12,50 pp sobre `Vectaix C2 Flash v1.1` (58,17%) y +13,21 pp sobre `Muse-Glimmer-1.5-30B` stock (57,45%), ambos con McNemar exacto `p < 1e-8`.
- MMLU-Pro Chem `xhigh`: +2,56 pp sobre v1.1 y +2,83 pp sobre stock.
- SUPERChem native multimodal `high`: +15,46 pp sobre v1.1 16K text y +12,65 pp sobre stock.
- ORCA 6.1.0 ExecBench-24 `medium`: +62,50 pp sobre stock (20,83%).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el repo pesa 59,6 GB, luego cabe en 1 x H100 80 GB o 1 x A100 80 GB; con cuantizacion INT8/FP8 (no disponible en el repo) se reducira teoricamente a ~30 GB, permitiendo RTX 6000 Ada (48 GB) o A100 40 GB.
- GPU recomendadas: NVIDIA H100 80 GB, A100 80 GB, o configuracion multi-GPU con tensor parallelism. En consumer GPU, solo cabe con cuantizaciones no oficiales (no hay GGUF publicado).
- Cabe en consumer GPU: no en configuracion BF16; RTX 4090 (24 GB) resulta insuficiente sin cuantizacion.
- Opciones de despliegue: vLLM (contenedor oficial `vllm/vllm-openai:muse-glimmer-15`), con `--max-model-len 36864`. El autor no documenta llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible de forma explicita; los benchmarks reportan `mean_tok` promedio entre 1.039 y 15.175 segun el nivel de esfuerzo, lo que indica costes de generacion proporcionales al nivel `low/xhigh`.
- En la Boundary 3 con consenso dual-family el codigo del harness requiere `1,33x`–`2,13x` de computo activo adicional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Destaca en | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vectaix C2 Flash v1.2 | ~30B denso multimodal | hasta 36.864 | ChemBench 70,66%, MMLU-Pro Chem 91,78% | Apache 2.0 | HF (repo 59,6 GB, safetensors BF16) |
| Muse-Glimmer-1.5-30B (stock) | ~30B denso multimodal | no disponible | ChemBench 57,45% | no disponible en la informacion | HF (base del modelo) |
| Vectaix C2 Flash v1.1 | ~30B denso multimodal | 16K segun SUPERChem text | ChemBench 58,17% | no disponible en la informacion | no disponible |
| Vectaix C2 Pro v2 | no disponible | no disponible | consenso dual-family con Flash | no disponible en la informacion | no disponible |

Notas: el autor compara casi exclusivamente contra versiones anteriores y el modelo base; no se han facilitado cifras para competidores generalistas como Qwen2.5-VL o Llama-3.x en benchmarks de quimica, por lo que esa comparativa cruzada queda fuera del alcance de la informacion disponible.

## Limitaciones y advertencias

- Riesgo de alucinacion quimica en modo single-pass: los benchmarks reportan exactitudes por debajo del 90% incluso en `xhigh` (GPQA 88,38%) y 70,66% en ChemBench global.
- Restriccion de idiomas: solo ingles y chino, no se documenta castellano; para uso en espanol habria que evaluar calidad empíricamente.
- Licencia Apache 2.0: uso comercial permitido, pero el corpus SFT/RLVR es propietario del autor y no se publica, complicando la reproducibilidad de los resultados.
- Ventana de contexto: 36.864 tokens en despliegue recomendado; el propio autor reporta `0,14%` de truncation en ChemBench `high`, y en modo `xhigh` el consumo de tokens crece hasta 15.175 de media en SUPERChem, lo que puede agotar presupuesto rapido en tareas largas.
- El repositorio tiene 0 descargas y 0 likes en el momento de redactar la ficha, lo que indica un modelo sin validacion comunitaria independiente.
- El autor separa strictamente Boundary 2 (single-pass) de Boundary 3 (sistema con harness); no mezclar cifras cuando se compare con otros modelos publicados.
- La evaluacion ORCA se hizo con `n=24` prompts, tamano muestral pequeno; no extrapolar directamente a produccion a gran escala.
- Requiere contenedor vLLM especifico del autor; otras rutas de despliegue no estan validadas oficialmente.

## Enlaces

- Hugging Face: https://huggingface.co/Asher-Wu/vectaix-c2-flash
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B (referenciado en la model card)
- ORCA 6.1.0: https://www.faccts.de/orca/ (referenciado por el autor; no enlazado explicitamente)
- Otros enlaces (paper, blog, repo de codigo, demo): no disponibles en la informacion proporcionada.
