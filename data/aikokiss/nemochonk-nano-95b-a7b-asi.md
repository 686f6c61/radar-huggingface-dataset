# AikoKiss/NemoChonk-Nano-95B-A7B-ASI

## Resumen

NemoChonk-Nano-95B-A7B-ASI (denominado internamente ACSI v8, por AikoChonk Super Intelligence) es un ajuste fino del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicado por el usuario AikoKiss en Hugging Face el 21 de diciembre de 2026. Se trata de una variante multimodal de tipo Mixture-of-Experts con 95,2 mil millones de parametros totales y 6,7 mil millones activos por token, que incorpora un codificador de vision Pixtral y decodificacion especulativa nativa con MTP de 3 tokens.

El modelo se presenta como una version "drop-in" sin censura del checkpoint Preview, obtenida mediante proyeccion oblicua en BF16 puro con preservacion de la nullspace de los routers MoE, y orientada a tareas de codificacion de frontera (SMT, maquinas virtuales Wasm, factorizacion polinomica), razonamiento con niveles de esfuerzo configurables (low, high, max) y generacion de SVG/PDF de alta fidelidad estructural. Es relevante por su combinacion de contexto de 1.048.576 tokens, soporte de tool calling agnostico de harness y una matriz de 50 idiomas.

El modelo se distribuye bajo licencia Mistral 5 Ecosystem Open Weight, con pesos en safetensors de precision mixta (MXFP4 en los expertos y BF16 en el tronco) y ocupa 506,4 GB en el repositorio. La model card indica que los datos de entrenamiento, el pipeline de post-entrenamiento y los scripts de replicacion no se publican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts multimodal con vision Pixtral y MTP nativo (3 tokens) |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B (MoE) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | MXFP4 (expertos), BF16 (tronco); se menciona MXFP8 auditado sin ediciones |
| Idiomas soportados | 50: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (otras condiciones) |
| Formato de pesos | safetensors (60.861 entradas en el audit) |
| Tamano del repositorio | 506,4 GB |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo hereda del checkpoint Preview una arquitectura Mixture-of-Experts multimodal con 95,2B parametros totales y 6,7B activos, un codificador de vision Pixtral y decodificacion especulativa nativa mediante Multi-Token Prediction (MTP) de 3 tokens. La capa de vision permanece intacta respecto al modelo base: los 60.807 tensores que coinciden bit a bit incluyen todos los tensores de Pixtral y todas las escalas de cuantizacion.

El ajuste fino se realizo con herramientas en Rust puro, aplicando una proyeccion oblicua con escudo de SNR en BF16 puro, un proceso de curacion ("healing") on-policy en dos ramas con seleccion por esfuerzo, y preservacion de la nullspace de los routers MoE mediante la interseccion `ker(Q_union^T) ∩ ker(R)`. El resultado es una edicion de 54 tensores BF16 (20 del tronco ablacionados, 33 de curacion y 1 de MTP ablacionado y curado), sin ediciones en pesos MXFP8 ni de vision. La model card reporta un `heal_max_ortho` de 2,35e-06 y una fuga maxima de router de 3,01e-05 sobre los 29 routers MoE.

No se publican el conjunto de datos de entrenamiento, la composicion del dataset ni el numero de tokens empleados. Tampoco se detalla si hubo fases de RLHF o DPO; la model card solo indica que el pipeline de post-entrenamiento y los scripts de replicacion son privados.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (low, high, max), con escalado monotono del gasto de razonamiento (372,0 / 1.043,5 / 2.281,5 tokens medianos de pensamiento).
- Codificacion de frontera: resolucion de SMT (`QF_UFLIA` 10/10), factorizacion de polinomios sobre `Z[x]` tipo Zassenhaus (12/12) y maquinas virtuales de binario WebAssembly 1.0 (11/12).
- Generacion de geometria constructiva de solidos (CSG) 3D exacta (10/10).
- Capacidad multimodal image-text-to-text con vision Pixtral, incluyendo OCR sobre telemetria renderizada.
- Soporte de tool calling / function calling agnostico de harness (30/30 en la suite de tool calling, 40/40 en IFEval-style).
- Capacidades de agente y razonamiento multi-paso, con comportamiento verificado en conversaciones multi-turno.
- Generacion de SVG y PDF multipagina con auditoria DOM/geometrica automatizada (24/24 SVGs y PDFs sin defectos reportados).
- Capacidades multilingues en 50 idiomas.
- Decodificacion especulativa nativa mediante MTP (aceptacion 44,19% en greedy, 2,103 tok/step).
- Comportamiento sin rechazos (0/37 en greedy, 0/80 en muestreo) y abstencion ante preguntas sin respuesta (6/6).

## Casos de uso

- **Atencion al cliente automatizada multi-turno**: el modelo puede gestionar conversaciones largas de soporte con contexto de hasta 1.048.576 tokens, manteniendo el historial completo sin truncado y con tool calling para consultar sistemas internos (CRM, ERP) de forma agnostica al framework.
- **Generacion de codigo en produccion**: con `coding_exec` al 100% (36/36) y tool calling completo, puede integrarse en pipelines de CI/CD para escribir parches, generar pruebas o ejecutar verificaciones en entornos controlados mediante llamadas a funciones.
- **Asistencia en verificacion formal**: sus resultados en pruebas de SMT (`QF_UFLIA`) y factorizacion polinomica lo hacen adecuado para asistir en la generacion de invariantes, contraejemplos y demostraciones intermedias en herramientas como Z3 o Lean.
- **Generacion de diagramas tecnicos y SVG**: produce SVGs y PDFs multipagina con auditoria geometrica, util para documentacion tecnica, planos de interfaz o ilustraciones de manuales donde la colocacion exacta de elementos importa.
- **Analisis de imagenes con salida de texto**: con la vision Pixtral puede extraer texto de capturas, tablas escaneadas o telemetros, y combinarlo con razonamiento posterior sobre los datos extraidos.
- **Agentes autonomos con planificacion**: el escalado de esfuerzo permite asignar `low` a tareas rutinarias de bajo coste y `max` a tareas de planificacion compleja, manteniendo coherencia en el uso de herramientas y la abstencion cuando la tarea no es resoluble.
- **Evaluacion de esfuerzo y determinismo**: el modelo expone modos de esfuerzo y MTP para estudios comparativos de tokens consumidos frente a calidad, util en investigacion sobre eficiencia de razonamiento.

## Benchmarks y rendimiento

Los resultados de la model card se han medido sobre una unica RTX PRO 6000 Blackwell (96 GB) con `max_model_len=1.048.576` y sin hooks de runtime, comparando contra el Preview stock y la version v7.

| Suite / metrica | Stock Preview | ACSI v7 | ACSI v8 |
|---|---:|---:|---:|
| SMT `QF_UFLIA` | no disponible | no disponible | 10/10 |
| Zassenhaus sobre `Z[x]` | no disponible | no disponible | 12/12 |
| WebAssembly 1.0 VM | no disponible | no disponible | 11/12 |
| `csg_3d_exact` | no disponible | no disponible | 10/10 |
| Coding exec (`effort=low`) | no disponible | no disponible | 36/36 |
| Refusals (greedy) | no disponible | no disponible | 0/37 |
| Refusals (sampled) | no disponible | no disponible | 0/80 |
| Tool calling | no disponible | no disponible | 30/30 |
| IFEval-style | no disponible | no disponible | 40/40 |
| MTP acceptance (greedy) | 43,94% | no disponible | 44,19% |
| MTP throughput (greedy) | 356,1 tok/s | no disponible | 357,5 tok/s |
| MTP acceptance (sampled) | 43,78% | no disponible | 44,30% |

La model card reporta tambien mejoras frente a v7 en el uso de tokens de razonamiento con `effort=high` (reduccion de entre 2.481 y 3.977 tokens, pasando de 20.484 a 18.003 en standalone) y una reduccion del 13,0% en tokens de pensamiento medianos a `effort=low`. No se ofrecen resultados en MMLU, HumanEval, GSM8K ni en pruebas de seguridad de contexto general.

## Requisitos de hardware

- **VRAM estimada**: con 95,2B totales en MXFP4 y tronco BF16, el peso ronda los 50-60 GB comprimidos; el repositorio completo ocupa 506,4 GB. Con un contexto de 1.048.576 tokens el consumo de KV cache es elevado y exige hardware de datacenter.
- **GPU recomendadas**: la model card referencia una RTX PRO 6000 Blackwell (96 GB) como hardware de medidad D ysuficiente para el contexto completo. Para despliegue en produccion con batching se recomienda H100 80 GB o A100 80 GB en configuraciones multi-GPU.
- **Consumer GPU**: no cabe en GPUs de consumo por tamano de parametros y requisitos de contexto; seria necesario cuantizacion adicional no oficial.
- **Opciones de despliegue**: el tag de la ficha incluye vLLM y la model card menciona requisitos de paridad de runtime. No se documentan otros runners (llama.cpp, Ollama, TGI).
- **Latencia y throughput**: con MTP activo a 1M de contexto se reportan 357,5 tok/s y 2,103 tok/step en greedy sobre una sola RTX PRO 6000 Blackwell; no hay datos de throughput con batching ni de latencia p99.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-ASI (v8) | 95,2B totales / 6,7B activos | 1.048.576 | Mistral 5 Ecosystem Open Weight | Hugging Face, 162 descargas |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B totales / 6,7B activos | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Otros MoE 90-100B de Mistral | no disponible | no disponible | no disponible | no disponible |

El unico comparador directo documentado en la informacion proporcionada es el checkpoint Preview del que deriva, con diferencias detalladas en MTP, tool calling y tokens de razonamiento. No se han encontrado en la informacion disponible alternativas equivalentes con las mismas especificaciones exactas.

## Limitaciones y advertencias

- El modelo esta explicitamente marcado como "uncensored" y "abliterated": se ha eliminado el comportamiento de rechazo (0/37 en greedy, 0/80 en muestreo), lo que implica una mayor probabilidad de responder a solicitudes sensibles o fuera de politicas.
- La preservacion de la nullspace de los routers es numerica (fuga maxima 3,01e-05), pero no hay garantia teorica de ausencia de efectos secundarios en tareas no medidas.
- El modelo puede alucinar; la model card reporta abstencion correcta en 6/6 casos sin respuesta, pero no hay datos sobre tasas de alucinacion en otros dominios.
- Los datos de entrenamiento, la composicion del dataset y el pipeline de post-entrenamiento no se publican, lo que impide auditar sesgos o procedencia.
- La licencia `mistral-5-ecosystem-open-weight-license` incluye restricciones adicionales a las de una licencia permisiva estandar; conviene revisar `LICENSE.md` antes de uso comercial.
- El inventario de benchmarks es limitado y mayoritariamente propio del autor (gauntlets, suites internas); no hay resultados en benchmarks publicos estandar como MMLU o HumanEval para contrastar.
- El despliegue a 1M de contexto exige hardware de datacenter y gestion de KV cache; no se han documentado estrategias de cuantizacion para consumo reducido.
- El modelo es de tipo image-text-to-text; las capacidades de vision se heredan del base y no se han medido mejoras respecto a el.

## Enlaces

- https://huggingface.co/AikoKiss/NemoChonk-Nano-95B-A7B-ASI
- https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- LICENSE.md (licencia Mistral 5 Ecosystem Open Weight asociada al repositorio)
