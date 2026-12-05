# MuXue1230/Withy1.0-4B

## Resumen

Withy1.0-4B es un adaptador LoRA experimental de tipo text-only publicado por el usuario MuXue1230 sobre el modelo base `nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16` de NVIDIA. No se trata de un modelo completo, sino de un adaptador PEFT que modifica el comportamiento del modelo base para ajustarlo a lo que el autor denomina "Y character runtime", un entorno de agente conversacional con canales separados para respuestas externas y memoria. El adaptador se entrenó con un LoRA de rango 8 y alpha 16 sobre las proyecciones `q_proj` y `v_proj`, en un checkpoint identificado como `dory-bidir-messages-v1-987`.

El modelo está orientado exclusivamente al chino (tag `zh`) y su propósito declarado es servir como vista previa de desarrollo para el sistema Y, no como un modelo de propósito general. La model card es explícita al respecto: la aceptación conductual está marcada como "NOT PASSED", y se documentan fallos recurrentes en la lectura de referencias, la retención de restricciones, la atribución de acciones y la escritura de memorias. Es, por tanto, un artefacto de investigación y desarrollo interno, no un modelo listo para producción.

Su relevancia actual es limitada y muy específica: interesa a quienes sigan el ecosistema de modelos Nemotron/Dory de NVIDIA o el proyecto Y, y sirve como ejemplo de adaptación LoRA sobre un base de 4B con evaluación conductual detallada por suite. No hay descargas ni likes en el momento de redactar esta ficha, lo que confirma su carácter incipiente y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only (base Dory1.0-4B) |
| Parametros totales | 4B en el modelo base; el adaptador LoRA es de rango 8 (parametros del adaptador no disponibles) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se entrenó sobre base BF16 no cuantizado) |
| Idiomas soportados | chino (zh) |
| Licencia | OpenMDW License 1.1 |
| Formato de pesos | safetensors (PEFT LoRA: `adapter_model.safetensors` + `adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador se construye sobre `nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16` en la revisión `ee517dd388a9b348890ae1e00dacc5eb4d0c750d`. Se trata de un LoRA de rango 8 con alpha 16 aplicado únicamente a las proyecciones `q_proj` y `v_proj` de la atención. El entrenamiento parte de un LoRA nuevo ("fresh LoRA"), sin pesos base incluidos en el repositorio, y el checkpoint final es `dory-bidir-messages-v1-987` (actualización 987). El adaptador se distribuye en dos formatos: el estándar PEFT y una copia con los nombres de tensor exactos que espera el cargador del Space de Y.

El entrenamiento se orientó a un corpus en chino y a un formato de prompt específico: las entradas deben usar la vista de modelo del Y Harness envuelta en la plantilla de chat de Dory con el modo de razonamiento desactivado. La model card reporta una mejora sustancial en la NLL de tokens de SMS chinos en held-out: de 5,071 (base) a 3,830 tras el entrenamiento, lo que corresponde a una perplejidad de 159,3 a 46,0. No se detalla el número de tokens de entrenamiento ni la composición completa del dataset, más allá de la referencia a `training/dory.py` y `training/d3_corpus.py` en el código del Space. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto en chino, orientada a conversaciones multi-turno dentro del runtime Y.
- Gestión de un canal de memoria separado del canal de respuestas externas (dos rutas servidas por un mismo adaptador).
- Ejecución de turnos a través de un harness en C# real, con commits aceptados por el harness (224/228 en el total de suites).
- Seguimiento de conversaciones con referencias y restricciones, aunque con fallos documentados.
- Escritura de memorias, con errores reconocidos por el propio autor.
- No se documentan capacidades de tool calling, function calling, visión, audio ni modo de razonamiento explícito; de hecho, el prompt debe usar la plantilla de chat con el razonamiento desactivado.
- Capacidad multilingüe limitada al chino.

## Casos de uso

- Desarrollo y depuración del runtime Y: el adaptador sirve para probar el harness en C# y las rutas de respuesta externa y memoria dentro del propio proyecto, ya que está entrenado contra ese entorno concreto.
- Investigación sobre adaptación LoRA de bajo rango: útil para estudiar cómo un LoRA de rango 8 sobre `q_proj`/`v_proj` altera el comportamiento conversacional de un base de 4B, con métricas por suite publicadas.
- Evaluación de sistemas de memoria conversacional: las suites "memory channel" permiten analizar aciertos y fallos en la escritura y recuperación de memorias en chino.
- Experimentos de post-entrenamiento en chino: la mejora de perplejidad en SMS chinos (159,3 a 46,0) lo hace útil como punto de partida para estudiar especialización lingüística con LoRA.
- Reproducción de evaluaciones conductuales: la model card incluye números por suite y comparación con una línea base Qwen3.5-2B, lo que facilita replicar el protocolo de revisión semántica.
- Docencia y prototipado interno: como artefacto experimental sin garantías, puede usarse en entornos controlados para ilustrar el ciclo completo de entrenamiento, evaluación y despliegue de un adaptador PEFT.

## Benchmarks y rendimiento

Los datos publicados no son benchmarks estándar (MMLU, HumanEval, GSM8K), sino evaluaciones conductuales por suite ejecutadas sobre el harness real. Se comparan con la línea base Qwen3.5-2B (R24 · 540) reevaluada en la misma build.

| Suite | Respuestas externas | Canal de memoria | Commits aceptados | Trayectorias completas |
|---|---|---|---|---|
| continuous | 19/25 (16) | 19/25 (17) | 50/50 | 3/8 (0) |
| transfer | 14/18 (13) | 13/18 (13) | 36/36 | 2/6 (1) |
| fresh | 26/33 (21) | 21/33 (18) | 64/66 | 0/8 (0) |
| multi | 10/18 (10) | 11/18 (8) | 34/36 | 0/3 (0) |
| reserved | 9/20 (8) | 12/20 (7) | 40/40 | 0/4 (0) |
| **Total** | **78/114** (68) | **76/114** (63) | 224/228 | 5/29 (1) |

Entre paréntesis, resultados de la línea base Qwen3.5-2B. Además, la NLL de tokens de SMS chinos en held-out pasó de 5,071 (base) a 3,830 tras el entrenamiento (perplejidad 159,3 → 46,0). No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- El adaptador LoRA es de tamaño reducido (el repositorio ocupa 0,0 GB según Hugging Face, es decir, solo contiene los tensores del adaptador), pero requiere cargar el modelo base Dory1.0-4B en BF16 para funcionar.
- VRAM estimada para el base en BF16: aproximadamente 8 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, 10-12 GB para inferencia cómoda.
- GPU recomendadas: A100, H100 o L40S para despliegue; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) son suficientes para el base en BF16. En GPUs de 16 GB puede requerirse cuantización del base, aunque el adaptador se entrenó sobre base sin cuantizar.
- Opciones de despliegue: carga mediante PEFT sobre el base con Transformers; el autor referencia un Space de Hugging Face con un cargador propio. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Withy1.0-4B | 4B (base) + LoRA r8 | no disponible | Adaptador experimental para runtime Y en chino | OpenMDW 1.1 | Hugging Face, 0 descargas |
| nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16 | 4B | no disponible | Modelo base generalista de NVIDIA | OpenMDW 1.1 | Hugging Face |
| Qwen3.5-2B (línea base del autor) | 2B | no disponible | Modelo generalista, referencia de comparación | no disponible | Hugging Face |

La comparación con Qwen3.5-2B solo es posible en los resultados conductuales del harness, donde Withy1.0-4B supera a la línea base en la mayoría de suites (78/114 frente a 68/114 en respuestas externas; 76/114 frente a 63/114 en memoria). No hay datos de benchmarks estándar que permitan comparar con otros modelos de 4B.

## Limitaciones y advertencias

- Aceptación conductual marcada explícitamente como "NOT PASSED": el modelo puede malinterpretar referencias, perder restricciones, atribuir mal las acciones y escribir memorias erróneas o ausentes.
- Las suites de evaluación son holdouts de desarrollo reutilizados, no un benchmark ciego independiente; los números pueden estar sobreajustados al protocolo.
- Solo soporta chino; no hay evidencia de funcionamiento en otros idiomas.
- Requiere un formato de prompt muy específico (vista del Y Harness con plantilla de chat de Dory y razonamiento desactivado); usarlo fuera de ese contexto degradará los resultados.
- No incluye pesos base: es imprescindible descargar el modelo Dory1.0-4B de NVIDIA y respetar su licencia.
- Licencia OpenMDW 1.1: conviene revisar sus términos antes de cualquier uso comercial, ya que no es una licencia permisiva estándar tipo Apache o MIT.
- Riesgo de alucinación y de pérdida de contexto en trayectorias largas: solo 5 de 29 trayectorias completas fueron correctas.
- Proyecto experimental con 0 descargas y 0 likes; sin garantías de mantenimiento ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MuXue1230/Withy1.0-4B
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16
- Space del cargador Y: https://huggingface.co/spaces/MuXue1230/Y
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
