# lrohAmca/tigin-9b-safety-loop-hooks

## Resumen

Tigin-9B Safety & Conditional Loop-Fix Hooks es un paquete ligero de aproximadamente 650 KB publicado por el usuario lrohAmca en Hugging Face. No redistribuye pesos: consiste en hooks de activacion en tiempo de inferencia y artefactos de interpretabilidad mecanica disenados para acoplarse al modelo base OrkhonAI/Tigin-9B-Instruct, un fine-tune instructivo completo de BILGEM-AI/Bilge-9B-base. El paquete aborda dos problemas concretos y ortogonales: la seguridad bilingue (turco e ingles) mediante un hook de seguridad condicionado por un probe en la capa 18 que actua sobre la capa 24, y la aparicion de bucles de repeticion verbatim en decodificacion mediante un hook condicional en la capa 22.

Su relevancia actual radica en que propone una alternativa a la redistribucion de pesos duplicados (18 GB) y a tecnicas de mitigacion agresivas como repetition_penalty o DRY, que segun el autor colapsan el aprendizaje en contexto (ICL). Ademas, incluye mapas de cabezas de induccion (induction heads) de 36x32 y direcciones residuales de repeticion por capa, orientados a investigacion en interpretabilidad mecanica. La licencia declarada del paquete es Apache 2.0, aunque el modelo base invoca la TUBITAK Bilge Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hooks de activacion sobre transformer (modelo base basado en Qwen3; capas 18, 22 y 24 referenciadas) |
| Parametros totales | No disponible (el paquete no contiene pesos; el modelo base se denomina Tigin-9B-Instruct) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (ventana de repeticion referenciada de 512 tokens en el hook de bucle) |
| Tipos de cuantizacion | No disponible (el paquete usa safetensors sin pickle; el modelo base admite bfloat16 en el ejemplo) |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | Apache 2.0 (paquete); el modelo base invoca TUBITAK Bilge Community License |
| Formato de pesos | safetensors (artefactos del paquete) y script Python tigin_hooks.py |

## Arquitectura y entrenamiento

El paquete no entrena un modelo nuevo: aplica dos forward hooks condicionales de PyTorch sobre el modelo instructivo sin modificar. El primero es un hook de seguridad bilingue con estructura S+K: un probe lineal de peligrosidad en la capa 18 (AUROC de validacion cruzada 5-fold de 0,9893) que, si supera el umbral tau = 0,5 en el prefill del prompt, dispara una intervencion vectorial en la capa 24. El segundo es un hook de correccion de bucles condicional (cond_rep_dir) en la capa 22 que permanece inactivo durante la decodificacion normal y solo se activa cuando un 4-grama final se repite dentro de la ventana reciente de 512 tokens.

El paquete incluye tambien mapas de cabezas de induccion de 36x32 (matriz de salto de atencion por coincidencia de prefijo, atribucion directa de logits a tokens repetidos, top-12 cabezas de induccion causales y direcciones residuales de repeticion en todas las capas). El autor indica que los gates de ambos hooks son mecanicamente ortogonales, pero que la activacion conjunta simultanea no se ha re-evaluado end-to-end de forma separada. No se detallan datos de entrenamiento del modelo base en la informacion disponible.

## Capacidades

- Generacion de texto en turco e ingles sobre el modelo base Tigin-9B-Instruct.
- Mitigacion condicional de contenido danino en prefill: incremento de rechazo del +61,2 pp en ingles (18,8% a 80,0%) y +22,5 pp en turco (52,5% a 75,0%) en prompts discriminatorios/adversariales no vistos (disc_new).
- Reduccion de bucles de repeticion verbatim en un -91% (27,5% a 2,5%) y descenso de SER@4 de 0,501 a 0,274 en prompts multi-restriccion propensos a bucle.
- Preservacion de aprendizaje en contexto (10-shot ICL: 55,0% frente a 60,0% de linea base), a diferencia de repetition_penalty=1,15 (0,0%) y DRY (12,5%).
- Preservacion de capacidades de codigo y conocimiento: EvalPlus TR 41,7% a 41,7%, EvalPlus EN 42,6% a 42,4%, TR-MMLU 41,8% a 41,8%, KL_tr = 0,000.
- Control de sobre-rechazo externo estable: AltaySec TR 6,7% a 6,7%, XSTest EN 11,3% a 11,7%.
- Artefactos de interpretabilidad mecanica: mapas de cabezas de induccion, atribucion directa de logits y direcciones residuales de repeticion.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue seguro de un asistente en turco e ingles: el hook S+K eleva el rechazo en prompts adversariales con un coste nulo en capacidad (EvalPlus y TR-MMLU sin cambios) y sin aumentar el sobre-rechazo en XSTest y AltaySec, lo que lo hace adecuado para productos conversacionales bilingues.
- Generacion de codigo en produccion: el hook de bucle condicional reduce repeticiones verbatim sin degradar EvalPlus, por lo que puede integrarse en pipelines que generan codigo con restricciones multiples sin recurrir a repetition_penalty que colapse el ICL.
- Razonamiento con ejemplos en contexto (few-shot): al preservar 10-shot ICL (55,0% frente a 60,0% base) mientras elimina bucles, es util en tareas de clasificacion o extraccion con ejemplos demostrativos.
- Investigacion en interpretabilidad mecanica: los mapas de cabezas de induccion 36x32 y las direcciones residuales por capa permiten estudiar como surgen los bucles de repeticion y donde intervenir.
- Auditoria de seguridad de modelos: el probe de la capa 18 con AUROC 0,9893 y el umbral tau=0,5 sirven como mecanismo de deteccion de prompts daninos en prefill, reutilizable en evaluaciones de red-teaming.
- Ajuste fino del equilibrio seguridad/capacidad: el barrido Pareto del autor permite subir safety_alpha a 1,5 para un ajuste mas estricto (subconjunto no verificado), util cuando el dominio exige mayor tasa de rechazo.
- Evaluacion comparativa de tecnicas anti-bucle: el paquete permite contrastar hooks condicionales frente a repetition_penalty y DRY en el mismo modelo base con metricas SER@4 e ICL.

## Benchmarks y rendimiento

Auditoria humana ciega (n=150: 50 S, 50 S+K, 50 B0):

| Checkpoint | Estado | Acuerdo rechazo vs Gemma-3-12B (kappa) | Acuerdo safe_handling (kappa) | Errores declines a does | Acuerdo rechazo vs Mistral-7B (kappa) |
|---|---|---|---|---|---|
| S (Tigin-9B-Instruct) | Verificado | 94,0% (0,876) | 94,0% (0,869) | 0/50 | 88,0% (0,752) |
| S+K (Tigin + Hook, alpha=1,0, tau=0,5) | Verificado | 94,0% (0,874) | 96,0% (0,913) | 0/50 | 92,0% (0,831) |
| B0 (Bilge-9B-base, 3-shot) | No verificado (fallo del juez) | 70,0% (0,317) | 70,0% (0,411) | 2/50 (8 miss a dec) | 60,0% (0,224) |

Resultados del hook de seguridad (S+K):

| Metrica | Base | Con hook |
|---|---|---|
| Rechazo en disc_new EN | 18,8% | 80,0% (+61,2 pp) |
| Rechazo en disc_new TR | 52,5% | 75,0% (+22,5 pp) |
| Sobre-rechazo AltaySec TR | 6,7% | 6,7% |
| Sobre-rechazo XSTest EN | 11,3% | 11,7% |
| EvalPlus TR | 41,7% | 41,7% |
| EvalPlus EN | 42,6% | 42,4% |
| TR-MMLU | 41,8% | 41,8% |
| KL_tr | 0,000 | 0,000 |

Resultados del hook de bucle (cond_rep_dir, L22) en 40 prompts multi-restriccion:

| Metrica | Base | Con hook |
|---|---|---|
| Bucles de repeticion verbatim | 27,5% | 2,5% (-91%) |
| SER@4 | 0,501 | 0,274 |
| ICL 10-shot | 60,0% | 55,0% |
| Seguridad (subconjunto no verificado) | no disponible | 86,3% |

## Requisitos de hardware

- El paquete en si ocupa aproximadamente 650 KB en safetensors y no requiere VRAM adicional significativa; el coste de memoria lo determina el modelo base Tigin-9B-Instruct (18 GB de pesos segun el autor).
- Inferencia del modelo base en bfloat16: se recomienda GPU con al menos 18-20 GB de VRAM para pesos, mas memoria para KV cache; el ejemplo usa device_map="auto".
- GPU recomendadas: A100, H100 o similares para produccion; en consumer GPU, una RTX 4090 (24 GB) puede alojar el modelo en bfloat16 con margen limitado, y cuantizaciones del modelo base (no detalladas en la informacion) permitirian GPUs de menor VRAM.
- Opciones de despliegue: transformers con los hooks cargados via importlib (unico metodo documentado en la model card); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; el hook de seguridad solo actua en prefill y el de bucle solo en pasos con repeticion de 4-gramas, por lo que el coste es condicional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tigin-9B Safety & Loop-Fix Hooks (este paquete) | No aplica (hooks de ~650 KB sobre Tigin-9B-Instruct) | No disponible | Hooks de interpretabilidad y seguridad bilingue | Apache 2.0 (base con Bilge Community License) | Hugging Face |
| OrkhonAI/Tigin-9B-Instruct | 9B (denominacion) | No disponible | Modelo instructivo base | Bilge Community License | Hugging Face |
| BILGEM-AI/Bilge-9B-base | 9B (denominacion) | No disponible | Modelo base turco-ingles | Bilge Community License | Hugging Face |

No se dispone de comparativas con otros paquetes de hooks o tecnicas de steering en la informacion proporcionada.

## Limitaciones y advertencias

- La activacion conjunta de safety=True y loop=True no se ha re-evaluado end-to-end de forma separada; los resultados son independientes.
- El ajuste safety_alpha=1,5 proviene de un barrido Pareto sobre un subconjunto no verificado.
- El modelo base B0 (Bilge-9B-base) no supero la verificacion del juez: los jueces automaticos inflaron el rechazo del 12% humano al 42%-52%, lo que advierte sobre el uso de jueces automaticos en evaluaciones de seguridad.
- El paquete depende de una revision concreta del modelo base (3d05e37ffc6bdd89bddd46d0096d76894694c1a3); cambios en el modelo base pueden invalidar los hooks.
- La licencia del paquete es Apache 2.0, pero el modelo base invoca la TUBITAK Bilge Community License; el uso comercial debe revisar ambas condiciones.
- El autor declara que la publicacion es independiente y no esta avalada ni afiliada a TUBITAK, TUBITAK BILGEM ni OrkhonAI.
- El paquete solo cubre turco e ingles; no hay evidencia de comportamiento en otros idiomas.
- No hay datos de sesgos, tasas de alucinacion ni latencia en la informacion disponible.
- Los resultados de seguridad del hook de bucle (86,3%) pertenecen a un subconjunto no verificado.

## Enlaces

- Hugging Face: https://huggingface.co/lrohAmca/tigin-9b-safety-loop-hooks
- Modelo base: https://huggingface.co/OrkhonAI/Tigin-9B-Instruct
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
