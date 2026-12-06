# jello-diffusion/jello-minit2i-meanflow

## Resumen

JELLO for MiniT2I B/16 MeanFlow es un checkpoint de ajuste fino por preferencias humanas sobre el modelo de difusion MiniT2I-B-16-MF-jax, desarrollado por el colectivo jello-diffusion. El modelo base es un Diffusion Transformer (DiT) de generacion texto-a-imagen en espacio de pixeles con destilacion MeanFlow, que produce imagenes de 512x512 en tan solo 4 pasos de denoising. JELLO lo alinea con recompensas de preferencia humana mediante la optimizacion conjunta de un horario de bucles por paso y por bloque, adaptadores NoRA ligeros y compuertas residuales por bucle.

La innovacion principal es que el resultado se obtiene sin modelo de recompensa, busqueda ni reranking en inferencia: basta un unico forward pass con el horario aprendido. El checkpoint reduce el coste computacional de 4 pasos (68 llamadas a bloque, 0.82 TMACs) a 3 pasos (57 llamadas, 0.69 TMACs) mientras mejora todas las metricas de evaluacion reportadas, incluida DPG-Bench, ImageReward, HPSv3, PickScore, GenEval y GenEval 2.

Es relevante ahora porque demuestra que la destilacion por alineacion de preferencias puede reducir el coste de inferencia de un modelo de difusion de texto a imagen sin sacrificar calidad, un objetivo central para el despliegue en produccion. El modelo se distribuye con licencia MIT y pesos en formato safetensors, con el backbone base convertido de JAX a PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) conjunta imagen/texto MMJiT, espacio de pixeles, destilacion MeanFlow |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (prompt de texto via Flan-T5-Large) |
| Tipos de cuantizacion | no disponible; el checkpoint se publica en FP32 |
| Idiomas soportados | no disponible (condicionamiento de texto Flan-T5-Large, multilingue de facto) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptadores NoRA FP32 y base SVD congelada) |
| Resolucion de generacion | 512x512 |
| Pasos de denoising | 3 |
| Llamadas a bloque por muestra | 57 |
| Computo (TMACs) | 0.69 (adaptadores fusionados) |
| Bloques transformer | 17 |
| Condicionamiento de texto | Flan-T5-Large |
| Guidance | Condicionada por guidance (omega=12, 1 forward pass por paso) |
| Parametrizacion del adaptador | NoRA (rango externo 192, rango interno 4 / 48 dim interna) + compuertas por bucle |
| Modelo base | MiniT2I/MiniT2I-B-16-MF-jax @ 922ce3b5 |
| Tamano del repo | 0.4 GB |

## Arquitectura y entrenamiento

El backbone es un Diffusion Transformer de 17 bloques conjuntos imagen/texto (MMJiT) que opera en espacio de pixeles con parches de 16x16, derivado del estudiante MeanFlow MiniT2I-B-16-MF-jax. El condicionamiento textual se realiza con Flan-T5-Large y la generacion usa guidance condicionada con omega=12 en un unico forward pass por paso. El checkpoint JELLO no reentrena el DiT: lo congela y optimiza dos componentes acoplados. Por un lado, un horario de bucles por paso y por bloque (schedule.json) que determina cuantas veces se repite cada bloque en cada paso de denoising, con actualizaciones residuales amortiguadas de la forma h^(r+1) = h^(r) + s/(1+l) * Delta(h^(r)) y escalares aprendidos. Por otro, adaptadores NoRA de bajo rango (rango externo 192, rango interno 4 sobre 48 dimensiones internas) junto con compuertas residuales por bucle que se heredan entre generaciones.

El entrenamiento se enmarca en la optimizacion lamarckiana conjunta de bucles (Jointly Evolving Loops via Lamarckian Optimization), que alinea el modelo con recompensas de preferencia humana. No se detalla en la informacion disponible el numero de tokens, la composicion del dataset ni si se empleo RLHF o DPO de forma explicita; la model card solo indica alineacion con recompensas de preferencia. Los adaptadores entrenados dependen de una base SVD congelada (learned_states/nora_basis/) necesaria para reconstruir las actualizaciones NoRA, y el tensor del adaptador tiene SHA-256 e74b1cc6bfac426d2c641e48aec1fc10780aa7b03c857ad4f3d96a898cc53a6e.

## Capacidades

- Generacion de imagenes texto-a-imagen a 512x512 en espacio de pixeles con solo 3 pasos de denoising.
- Alineacion con preferencias humanas sin modelo de recompensa, busqueda ni reranking en inferencia.
- Condicionamiento de texto mediante Flan-T5-Large, lo que aporta cobertura multilingue heredada del codificador.
- Generacion determinista por semilla (seeds) para reproducibilidad.
- Inferencia de un unico forward pass por paso con guidance condicionada (omega=12).
- Soporte de CLI y API de Python (JelloInference) para integracion en pipelines.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada, audio ni modo thinking.

## Casos de uso

- Generacion rapida de ilustraciones conceptuales: con 3 pasos y 0.69 TMACs, el modelo permite iterar sobre prompts como "a red bicycle leaning against a stone wall" en segundos, adecuado para lluvias de ideas y prototipado visual.
- Creacion de assets para videojuegos y prototipos: la resolucion de 512x512 y el coste reducido permiten generar variaciones de personajes u objetos por semilla en pipelines automatizados.
- Generacion por lotes en servidores modestos: al requerir un unico forward pass por paso y FP32 sobre un backbone de 0.4 GB, puede desplegarse en GPUs de consumo para produccion de catalogos de imagenes.
- Investigacion en destilacion y alineacion de difusion: el checkpoint sirve como referencia reproducible para comparar horarios de bucles aprendidos frente a pasos fijos, con schedule.json y state.json inspeccionables.
- Integracion en herramientas creativas: la API JelloInference.from_checkpoint permite incorporar generacion texto-a-imagen en aplicaciones de escritorio o web con control de semilla.
- Evaluacion comparativa de metodos de preferencia: al mejorar DPG-Bench, ImageReward, HPSv3, PickScore y GenEval con menos computo, es util como baseline en estudios de alineacion de modelos generativos.
- Generacion de material educativo o divulgativo: prompts descriptivos producen escenas como astronautas en planetas desiertos, utiles para ilustrar articulos y presentaciones.

## Benchmarks y rendimiento

Evaluado a 512x512 en DPG-Bench, HPDv3 (subconjunto equilibrado de 1.200 prompts para ImageReward, HPSv3 y PickScore), GenEval y GenEval 2.

| Metodo | Pasos (T) | Llamadas a bloque | TMACs | DPG | ImageReward | HPSv3 | PickScore | GenEval | GenEval 2 (AM / GM) |
|---|---|---|---|---|---|---|---|---|---|
| 4-Step MeanFlow (base) | 4 | 68 | 0.82 | 83.24 | 0.787 | 9.15 | 21.05 | 0.829 | 0.701 / 0.226 |
| MeanFlow + JELLO (este checkpoint) | 3 | 57 | 0.69 | 84.60 | 1.030 | 11.17 | 21.25 | 0.848 | 0.709 / 0.246 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint se publica en FP32 y el repo pesa 0.4 GB, por lo que el backbone completo mas los estados aprendidos requiere espacio adicional no cuantificado en la informacion.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el tamano reducido del repo sugiere que podria caber en GPUs de consumo, pero no se aportan cifras de VRAM.
- Opciones de despliegue: CLI scripts/infer.py, API de Python jello.JelloInference y descarga via hf o scripts/download_checkpoints.py. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se conoce el coste computacional de 0.69 TMACs con 57 llamadas a bloque por muestra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/prompt | Pasos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JELLO MiniT2I B/16 MeanFlow | no disponible | Flan-T5-Large | 3 (57 llamadas, 0.69 TMACs) | MIT | Hugging Face (jello-diffusion) |
| MiniT2I-B-16-MF-jax (base) | no disponible | Flan-T5-Large | 4 (68 llamadas, 0.82 TMACs) | no disponible | Hugging Face (MiniT2I) |
| Otros DiT texto-a-imagen de 512x512 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos de terceros en la informacion proporcionada para una comparacion cuantitativa adicional.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al heredar el codificador Flan-T5-Large y datos de preferencia humana, es probable que reproduzca sesgos de esos corpus.
- Riesgo de alucinacion visual: como modelo generativo, puede producir imagenes incoherentes o no fieles al prompt, especialmente con prompts ambiguos o composiciones complejas.
- Limitaciones de contexto e idioma: no se especifican idiomas soportados ni longitud maxima de prompt; la cobertura depende de Flan-T5-Large.
- Restricciones de licencia: licencia MIT, que permite uso comercial, pero conviene verificar las condiciones del modelo base MiniT2I y de Flan-T5-Large.
- Dependencia de artefactos: los adaptadores NoRA requieren la base SVD congelada en learned_states/nora_basis/ para reconstruirse; sin ella el checkpoint no funciona.
- Requiere conversion previa del backbone JAX a PyTorch con scripts/prepare_minit2i_mf_weights.py antes de la inferencia.
- Paper, GitHub y web del proyecto aparecen como "coming soon", por lo que no hay documentacion tecnica completa ni resultados reproducibles externos.
- Sin datos publicados sobre latencia, VRAM ni comportamiento en produccion a gran escala.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/jello-diffusion/jello-minit2i-meanflow
- Coleccion de checkpoints JELLO: https://huggingface.co/JELLO-Loop-DiTs
- Modelo base: https://huggingface.co/MiniT2I/MiniT2I-B-16-MF-jax
- Paper: no disponible (anunciado como "coming soon")
- GitHub: no disponible (anunciado como "coming soon")
- Web del proyecto: no disponible (anunciada como "coming soon")
- Referencia arXiv citada en tags: arXiv:2408.13296
