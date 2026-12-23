# cglab-org/NemoChonk-Flash-422B-Warp-EXL3-1.99bpw

## Resumen

NemoChonk-Flash-422B-Warp-EXL3-1.99bpw es una cuantizacion EXL3 de muy baja precision (1,99 bits por peso de media) del modelo MoE mistralai/NemoChonk-Flash-422B-A24B-Preview, publicada por el usuario cglab-org. El checkpoint ocupa 89,0 GiB en disco y esta disenado para caber en una unica maquina con 128 GB de memoria unificada (NVIDIA DGX Spark, AMD Strix Halo o Apple Silicon de gama alta), manteniendo los 512 expertos enrutados por capa sin podar ninguno.

La receta combina compactacion sin perdidas de neuronas muertas (dead-neuron compaction) por experto, con asignacion de bits guiada por saliencia y un codebook EXL3 v1.7.5. El resultado es un modelo de texto conversacional con soporte de tool calling y modo de razonamiento (etiquetas think), orientado a despliegues locales de gran tamano que no pueden permitirse el checkpoint original en precision completa.

Su relevancia actual radica en que demuestra que un MoE de cientos de miles de millones de parametros puede servirse en hardware de escritorio o estaciones compactas con memoria unificada, a costa de requerir un motor especifico (WarpGrid) que soporte el formato EXL3 con dimension oculta variable por experto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (36 capas MoE, 512 expertos enrutados por capa, expertos compartidos) |
| Parametros totales | 47.323.413.803 (metadatos del Hub); el nombre del checkpoint indica 422B en el modelo base |
| Parametros activos | 24B (segun el nombre del modelo base, A24B) |
| Longitud de contexto | 65.536 tokens (configuracion de servido `--max-seq-len 65536`) |
| Tipos de cuantizacion | EXL3 trellis v1.7.5, mixed-bit por experto: `lm_head` 6,0 bpw; atencion, FFN densa y expertos compartidos 3,5 bpw; expertos enrutados 2,5 / 2,0 / 1,5 bpw segun saliencia; media 1,99 bpw |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como `other` en el Hub) |
| Formato de pesos | safetensors con trellis EXL3 (`custom_code`), tamano de repo 94,8 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 36 capas MoE y 512 expertos enrutados por capa, mas expertos compartidos y una FFN densa. Esta cuantizacion no reentrena pesos: parte del checkpoint original de Mistral y aplica un proceso de compactacion y cuantizacion. Se auditaron los 18.432 expertos enrutados (36 capas x 512) sobre los pesos MXFP4 oficiales, detectando hasta un 75,35% de neuronas muertas en la capa 16 y un 73,21% en la capa 12. Se compactaron 7.496 de los 18.432 expertos, eliminando 15,33% (20,25 millones) de neuronas ocultas muertas sin perdida, manteniendo cada experto superviviente con anchura `I_e >= 128` y multiplo de 128 para alinear con tiles Hadamard-128.

Tras la compactacion se aplica cuantizacion EXL3 con codebook `mul1`, `out_scales: auto`, `moe_router_bias_space: logit` y `per_expert_hidden_dim: true`. La asignacion de bits es desigual: `lm_head` a 6,0 bpw, atencion y capas densas a 3,5 bpw, y los expertos enrutados en tres niveles de saliencia (152 expertos a 2,5 bpw, 152 a 2,0 bpw y 208 a 1,5 bpw). El checkpoint es solo de texto: el codificador de vision y el modulo MTP del modelo base se omitieron para ajustarse a 128 GB de memoria unificada.

## Capacidades

- Generacion de texto conversacional en un solo turno y multi-turno, con ventana de contexto de hasta 65.536 tokens.
- Modo de razonamiento (etiquetas think) activado en evaluacion con `--eval-thinking`.
- Tool calling y function calling: evaluado con `tool-eval-bench` v3.3.1 Hardmode (109 escenarios), con 94/100.
- Razonamiento y conocimiento general: 86,0% en MMLU-Pro (50 items).
- Generacion y ejecucion de codigo: 68,0% en LiveCodeBench-150 (`n=1`), con 100% en ejecucion de codigo y 96,0% en prediccion de salida de tests.
- Seguimiento de instrucciones: 100,0% en IFEVAL (50 items).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no soportados (codificador de vision omitido en esta cuantizacion).
- Agentes y razonamiento multi-paso: soportado implicitamente por tool calling y modo de razonamiento, aunque no hay evaluacion especifica de agentes multi-paso publicada.

## Casos de uso

- Asistente de programacion local: el modelo puede generar codigo (68,0% en LCB-150) y ejecutar/razonar sobre el en un entorno de desarrollo integrado con 65K de contexto, lo que permite incluir repositorios o ficheros largos en el prompt sin truncar.
- Agente de automatizacion con tool calling: con 94/100 en TEB Hardmode, es adecuado para orquestar llamadas a APIs y funciones en pipelines de agentes donde el modelo decide que herramienta invocar y con que argumentos.
- Atencion al cliente o soporte tecnico multi-turno: la ventana de 65K tokens y el 100% en IFEVAL permiten mantener conversaciones largas respetando instrucciones de formato y politica de la empresa.
- Analisis de codigo y revision de pull requests: el modelo puede recibir un diff o varios ficheros completos dentro del contexto y predecir la salida esperada de tests (96,0% en esa subtarea), util en revisiones automatizadas.
- Razonamiento sobre documentacion tecnica extensa: el 86,0% en MMLU-Pro y el modo de razonamiento permiten responder preguntas de dominio sobre manuales o especificaciones que quepan en 65K tokens.
- Despliegue en estacion de trabajo con memoria unificada: al ocupar 89,0 GiB en disco y unos 95,0 GB de VRAM con cache KV de 65K, encaja en una maquina DGX Spark o Strix Halo de 128 GB, habilitando inferencia privada sin GPU de datacenter.
- Evaluacion comparativa de cuantizaciones: util como referencia para investigadores que quieran medir el impacto de la compactacion de neuronas muertas y el mixed-bit EXL3 frente al checkpoint original.

## Benchmarks y rendimiento

Evaluado bajo WarpGrid ROCm (`origin/main`, `--max-slots 4 --max-seq-len 65536 --draft-k 0 --default-temp 1.0 --default-top-p 1.0 --default-min-p 0.005`).

| Modelo | Tamano | Media ponderada | TEB Hardmode (109) | CRUXEval (50) | IFEVAL (50) | MMLU-Pro (50) | LCB-150 (`n=1`) |
|---|---:|---:|---:|---:|---:|---:|---:|
| NemoChonk-Flash-422B-Warp-EXL3-1.99bpw | 89,0 GiB | 87,7 | 94 / 100 (204/218) | 96,0% | 100,0% | 86,0% | 68,0% |

La media ponderada se compone de 35% coding (20% LCB-150 + 15% CRUXEval), 30% tool calling (TEB), 25% razonamiento (MMLU-Pro) y 10% seguimiento de instrucciones (IFEVAL). Desglose de LCB-150: 68,0% generacion de codigo (34/50, 100% en nivel facil), 100,0% ejecucion de codigo (50/50), 96,0% prediccion de salida de tests (48/50) y 88,0% combinado sobre los 150 items. No se han publicado resultados comparativos con otros modelos en la informacion disponible.

Rendimiento medido en AMD Strix Halo de 128 GB con WarpGrid ROCm: 13,3 tok/s de mediana en decodificacion de un usuario (13,6 tok/s de pico), 6,0 tok/s por flujo con 4 usuarios concurrentes (~24 tok/s agregados), huella de VRAM de 95,0 GB incluyendo cache KV de 65K y tiempo de carga desde NVMe de ~79 s.

## Requisitos de hardware

- VRAM estimada: 89,0 GiB en disco y 95,0 GB en VRAM incluyendo cache KV de 65.536 tokens.
- GPU recomendadas: NVIDIA DGX Spark (128 GB memoria unificada), AMD Strix Halo (128 GB), Apple Silicon M-series con 128 GB o superior.
- No cabe en GPU de consumo con VRAM dedicada habitual (24 GB, 48 GB): el checkpoint requiere ~95 GB en memoria.
- Motor de despliegue: WarpGrid v0.10.5+ u `origin/main` (necesario por soporte de `expert_hidden_dim` variable por experto y claves EXL3 del Hub). No es compatible con llama.cpp (solo GGUF), vLLM ni SGLang, que no soportan nativamente checkpoints EXL3 trellis.
- Latencia y throughput: 13,3 tok/s de mediana en decodificacion individual (13,6 tok/s pico) y 6,0 tok/s por flujo con 4 concurrentes en Strix Halo 128 GB.
- El servidor se expone como endpoint compatible con OpenAI (`/v1/chat/completions`) con `--max-slots 4`, `--max-seq-len 65536` y `--max-chunk 2048`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-Warp-EXL3-1.99bpw | 422B totales / 24B activos (segun nombre base) | 65.536 tokens | Media ponderada 87,7; TEB 94/100; MMLU-Pro 86,0% | mistral-5-ecosystem-open-weight-license | Hugging Face, solo WarpGrid |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (modelo base) | 422B / 24B activos | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Otros modelos cuantizados de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de otros modelos comparables en la informacion proporcionada; la unica comparacion disponible es frente a su propio modelo base, del que no constan resultados de benchmarks en esta ficha.

## Limitaciones y advertencias

- Cuantizacion agresiva a 1,99 bpw de media: los expertos frios estan a 1,5 bpw, lo que previsiblemente degrada tareas fuera de las evaluadas; no hay evaluacion de perdida de calidad frente al modelo base.
- Solo texto: el codificador de vision y el modulo MTP se omitieron, por lo que no hay capacidades multimodales.
- Requiere WarpGrid v0.10.5+ u `origin/main`; no funciona en llama.cpp, vLLM ni SGLang, lo que limita la portabilidad y el ecosistema de herramientas disponibles.
- La licencia `mistral-5-ecosystem-open-weight-license` es de tipo `other`; es necesario revisar `LICENSE.md` antes de cualquier uso comercial.
- El modelo es una cuantizacion de terceros (cglab-org) sobre pesos de Mistral; no hay garantia de soporte ni de actualizaciones por parte del autor original.
- Riesgo de alucinacion propio de modelos de lenguaje; no se han publicado evaluaciones de calibracion ni de seguridad.
- Idiomas soportados no declarados; no se garantiza un rendimiento multilingue homogeneo.
- El contexto maximo de 65.536 tokens y la cache KV de 65K consumen ~95 GB de VRAM, por lo que reducir el contexto libera memoria pero no reduce el peso de los pesos.
- El checkpoint se evaluo con `n=1` en LCB-150 y 50 items en MMLU-Pro e IFEVAL; las cifras tienen alta varianza por tamano de muestra pequeno.

## Enlaces

- Hugging Face: https://huggingface.co/cglab-org/NemoChonk-Flash-422B-Warp-EXL3-1.99bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Licencia (referenciada en la model card): LICENSE.md del repositorio del modelo
- Motor de servido WarpGrid: no disponible como enlace en la informacion proporcionada (se menciona WarpGrid v0.10.5+ / `origin/main`)
