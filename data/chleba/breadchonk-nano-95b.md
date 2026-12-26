# chleba/breadchonk-nano-95b

## Resumen

`breadchonk-nano-95b` es un fine-tune del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` desarrollado por el usuario chleba, publicado en Hugging Face el 20 de diciembre de 2026. Se trata de un modelo Mixture-of-Experts (MoE) de 95.000 millones de parametros totales con 7.000 millones activos, disenado para razonamiento y agentes sobre tareas de codigo, sistemas y uso de herramientas. Su relevancia principal es que el post-entrenamiento se ha horneado directamente en los pesos estandar en safetensors, sin plugins ni hooks de inferencia personalizados.

El modelo parte de una arquitectura Mistral Large 5 con 1M de tokens de contexto, vision Pixtral de 30 capas y un drafter MTP-3 nativo para decodificacion especulativa. El autor anade una capa de post-entrenamiento basada en RLVR (reinforcement learning con recompensas verificables), un world model temporal JEPA entrenado solo durante el entrenamiento y alineacion con DPO contrastivo centrado en derivas de razonamiento.

El resultado reportado es una mejora marginal en una bateria propia (Matilda-24) y una mejora notable en Terminal-Bench 2.1 sobre el modelo base. La licencia es la `mistral-5-ecosystem-open-weight-license`, con restricciones que conviene revisar antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (Mistral Large 5) con 32 GDP + 8 Global DSA Sparse MQA, 512 expertos ruteados en formato MXFP4 Shortcut Latent MoE, vision ViT Pixtral de 30 capas y drafter MTP-3 nativo |
| Parametros totales | 95B |
| Parametros activos | 7B (A7B) |
| Longitud de contexto | 1M tokens (segun model card) |
| Tipos de cuantizacion | MXFP4 para expertos ruteados; BF16 nativo en 88 matrices Global DSA y Shared Experts; cuantizaciones adicionales no disponibles |
| Idiomas soportados | no disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | Safetensors estandar compatible con Mistral/HF |

## Arquitectura y entrenamiento

El modelo base es un MoE disperso con 95B de parametros totales y 7B activos: 32 expertos GDP mas 8 expertos Global DSA con recuperacion dispersa (Sparse MQA) y 512 expertos ruteados almacenados en MXFP4 con Shortcut Latent MoE. Incorpora un ViT Pixtral de 30 capas para vision, un drafter MTP-3 nativo para decodificacion especulativa y una ventana de contexto de 1M de tokens.

Sobre ese base, el autor aplica un pipeline de post-entrenamiento en tres piezas. Primero, un world model temporal JEPA (`z_t -> z_hat_{t+64,128,256}`) entrenado solo durante el entrenamiento sobre 38.451 bloques densos de 64 tokens con etiquetas `think`, con EMA multivariada y regularizacion VICReg, que alcanza AUROC de 0,957-0,982 para deteccion de espirales de razonamiento y 0,898 para prediccion de fallo. Segundo, un reward de proceso a nivel de paso (`Delta U_k`) que pondera breakthroughs genuinos (hasta 1,75x) frente a detours (0,55x), con cierre condicional de etiquetas think (2,5x) a partir de 900 tokens de thinking, preservando la profundidad en dominios cortos como BFCL, LegalBench, MedQA o MMLU-Pro. Tercero, DPO contrastivo enfocado en derivas, dirigido al bloque de 64 tokens exacto donde divergen las trazas fallidas, mas una alineacion latente con doble sonda antigoodhart (97,9% de transferencia independiente reportada).

El merge final es lossless verificado bit a bit (88/88, `max_abs_diff = 0.0`) en las 88 matrices BF16 nativas del Shard 1 (32 Global DSA + 56 Shared Experts), con redondeo BF16 IEEE-RNE en FP32. Los shards 2, 3 y 4, que contienen los 512 expertos ruteados MXFP4, el ViT de vision y el MTP-3, quedan identicos al base. Se distribuye ademas un adaptador PEFT rsLoRA companero de 69,5 MB.

## Capacidades

- Generacion de texto, razonamiento de largo alcance y resolucion de problemas matematicos, con ventana de 1M tokens.
- Razonamiento encapsulated en etiquetas think, con control de longitud de thinking horneado en los pesos.
- Generacion de codigo y tareas de ingenieria de software dentro de sandboxes (evaluado en Terminal-Bench 2.1).
- Tool calling y uso de agentes multi-paso con entorno shell, evaluado con el harness Harbor `terminus-2`.
- Capacidades de vision a traves del ViT Pixtral de 30 capas (heredadas del base, sin verificar en esta ficha).
- Decodificacion especulativa nativa mediante drafter MTP-3.
- Capacidades multilingues: no disponibles; la ficha no reporta evaluacion por idioma.

## Casos de uso

- Atencion al cliente automatizada multi-turno: la ventana de 1M tokens permite mantener historiales largos sin truncado agresivo, y la reduccion de tokens de salida reportada (-32,5% en Matilda-24) baja el coste por conversacion.
- Agentes de codigo autonomos en CI/CD: el modelo resuelve tareas de depuracion, optimizacion de queries y scripts de administracion de sistemas dentro de contenedores; el aumento de 50% a 87,5% en Terminal-Bench 2.1 y la caida de timeouts de 12 a 3 lo hacen viable en entornos donde el reloj de pared importa.
- Revision y edicion masiva de documentos tecnicos: la tarea `large-scale-text-editing` y el contexto de 1M facilitan operaciones sobre ficheros y corpus extensos sin troceado.
- Orquestacion de herramientas en pipelines empresariales: con tool calling y agentes multi-paso, el modelo encadena llamadas a APIs internas y verificacion de resultados en flujos de data engineering (`multi-source-data-merger`).
- Analisis de seguridad y administracion de sistemas: las tareas de la categoria security y systems admin de Terminal-Bench 2.1 (por ejemplo `nginx-request-logging`) muestran uso realista en entornos de infraestructura.
- Formulacion de SQL y optimizacion de consultas: la tarea `query-optimize` y la resolucion de consultas SPARQL (`sparql-university`) indican idoneidad para asistentes de bases de datos y grafos.
- Investigacion en tecnicas de RLVR y alineacion latente: el repo expone el pipeline JEPA temporal, DPO de derivas y sonda antigoodhart como referencia reproducible.
- Asistente de vision para aplicaciones con imagen: aunque el caso no se evalua en la ficha, el ViT Pixtral de 30 capas heredado del base permite clasificacion y preguntas visuales.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre bateria propia (Matilda-24, `n=2.396`, 24 benchmarks, `temp=1.0`, sin juez LLM):

| Modelo | Macro-24 | Micro (`n=2.396`) | Net extra solved | Fail cap-hits | Avg tokens | Code & Tools (5) | Fixed 3D-55 | Terminal-Bench 2.1 (`TB21-24`) |
|---|---|---|---|---|---|---|---|---|
| Base `mistralai/NemoChonk-Nano-95B-A7B-Preview` | 83,74% | 83,60% | 0 | 176 | 1.446 | 84,8% | 96,4% (53/55) | 50,0% (12/24) |
| `breadchonk-nano-95b` v2.0 | 84,88% (+1,14%) | 84,56% (+0,96%) | +23 | 97 (-44,9%) | 1.012 (-30,0%) | 87,2% | 94,5% (52/55) | no evaluado |
| `breadchonk-nano-95b` v3.0 | 84,90% (+1,16%) | 84,85% (+1,25%) | +30 | 93 (-47,2%) | 975 (-32,5%) | 89,2% (+4,4%) | 96,4% (53/55) | 87,5% (21/24, +37,5%) |

Detalle de Terminal-Bench 2.1 (Harbor `v0.31.0`, agente `terminus-2`, `reasoning_effort="max"`, `temperature=1.0`, `max_input_tokens=131072`, 24 tareas de 13 categorias, juez `pytest` determinista):

| Modelo | Pass rate | Delta | Wins/Losses | Timeouts | Wrong answers | Output tokens | Wall-clock |
|---|---|---|---|---|---|---|---|
| Base `NemoChonk-Nano-95B-A7B-Preview` | 12/24 (50,0%) | baseline | — | 12 | 0 | 298.451 | 58m 17s |
| `breadchonk-nano-95b` v3.0 | 21/24 (87,5%) | +37,5% | 9W / 0L / 15T | 3 (-75%) | 0 | 255.854 (-14,3%) | ~35m (1,66x mas rapido) |

McNemar bilateral exacto `p = 0,0039`, bootstrap emparejado de 10.000 muestras con intervalo de confianza al 95% de [+16,7%, +58,3%]. Tareas nuevas resueltas: `count-dataset-tokens`, `large-scale-text-editing`, `multi-source-data-merger`, `nginx-request-logging`, `overfull-hbox`, `pytorch-model-cli`, `pytorch-model-recovery`, `query-optimize`, `sparql-university`. No hay resultados de MMLU, HumanEval o GSM8K publicados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 95B de parametros totales en BF16, el modelo completo requiere aproximadamente 190 GB de memoria mas overhead de KV cache; el repo ocupa 103,3 GB, lo que sugiere despliegue en BF16 o MXFP4 nativo combinado y requiere al menos 110-120 GB en configuracion de servidor.
- GPU recomendadas: multiples A100 80GB (por ejemplo, 2x o 4x) o H100 80GB para despliegue completo en BF16; no cabe en una unica GPU consumer.
- Cuantizaciones adicionales a MXFP4 para reducir requisitos: la ficha no publica variantes GGUF, AWQ ni GPTQ, por lo que no se puede garantizar su existencia.
- Opciones de despliegue documentadas: vLLM, SGLang, Transformers y BreadGin (repositorio del autor). Por tener pesos estandar en safetensors, son compatibles con las herramientas de servidor Mistral/HF.
- Latencia y throughput: no disponibles de forma aislada; en el harness Harbor, `breadchonk-nano-95b` v3.0 ejecuto 24 tareas en aproximadamente 35 minutos frente a 58m 17s del base, con un 14,3% menos de tokens de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (TB2.1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `breadchonk-nano-95b` v3.0 | 95B totales / 7B activos | 1M tokens | 21/24 (87,5%) | mistral-5-ecosystem-open-weight-license | Hugging Face, safetensors |
| Base `mistralai/NemoChonk-Nano-95B-A7B-Preview` | 95B / 7B activos | 1M tokens | 12/24 (50,0%) | igual que el anterior | Hugging Face |
| `breadchonk-nano-95b` v2.0 | 95B / 7B activos | 1M tokens | no evaluado | igual que el anterior | Hugging Face |
| Alternativas de 95B MoE (Llama, Qwen, etc.) | no disponible | no disponible | no disponible | no disponible | no disponibles en la informacion |

No hay datos comparativos publicados frente a otros modelos de la misma categoria en la informacion disponible; la unica comparativa directa reportada es contra el base y contra la version v2.0 del propio modelo.

## Limitaciones y advertencias

- La licencia `mistral-5-ecosystem-open-weight-license` no es abierta al uso comercial sin condiciones; hay que revisar `LICENSE.md` en el repositorio antes de integrarlo en producto.
- Todos los resultados se apoyan en benchmarks propios (Matilda-24) y en 24 tareas de Terminal-Bench 2.1; el `n` es pequeno y las tareas pueden no representar dominios de produccion ajenos al autor.
- Los aumentos macro sobre el base en Matilda-24 (+1,16%) son pequenos y el intervalo de confianza para TB2.1 es amplio [+16,7%, +58,3%].
- Riesgo de alucinacion: no evaluado de forma independiente; la ficha menciona explicitamente `0` respuestas erroneas en TB2.1, pero en tareas abiertas el riesgo sigue sin cuantificar.
- No hay evaluacion por idioma ni datos de sesgos; se asume comportamiento igual al base, sin verificar.
- El pipeline de alineacion JEPA, reward de proceso y DPO es no oficial de Mistral, por lo que diferencias de calidad frente al base en dominios fuera del benchmark pueden ser adversas.
- La ventana de 1M tokens es la heredada del base; no hay evaluacion especifica de rendimiento del fine-tune a esa longitud.
- El modelo ocupa 103,3 GB en el repo, lo que exige infraestructura de servidor para su despliegue productivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chleba/breadchonk-nano-95b
- Adaptador LoRA companero: https://huggingface.co/chleba/breadchonk-nano-95b-lora
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio BreadGin: https://github.com/Chleba/breadgin
- Harness Harbor: https://github.com/harbor-framework/harbor
- Terminal-Bench 2.1: https://github.com/terminal-bench/terminal-bench-2-1
