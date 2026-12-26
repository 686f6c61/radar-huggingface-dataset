# cglab-org/NemoChonk-Flash-422B-Warp-EXL3-1.99bpw

## Resumen
NemoChonk-Flash-422B-Warp-EXL3-1.99bpw es una cuantización EXL3 de 1,99 bits por peso (89,0 GiB en disco) del checkpoint mistralai/NemoChonk-Flash-422B-A24B-Preview, un modelo MoE de clase 422B publicado por cglab-org. El objetivo es caber íntegramente en una máquina de memoria unificada de 128 GB (DGX Spark, Strix Halo, Apple Silicon) sin recortar expertos: mantiene los 512 expertos enrutados por capa (18.432 expertos en 36 capas MoE) y compacta neuronas muertas de forma sin pérdida.

La elaboración combina compactación de neuronas muertas por experto (7.496 de 18.432 expertos compactados, 15,33% de neuronas ocultas eliminadas) con asignación de bits guiada por saliencia: 6,0 bpw en lm_head, 3,5 bpw en atención y FFN densa, y entre 1,5 y 2,5 bpw en los expertos enrutados según su caliente. Resulta relevante porque demuestra que un modelo MoE de 422B parámetros puede servirse en hardware de consumo/unificado con 89-95 GB de huella, a ~13,3 tok/s en una Strix Halo.

Se sirve con WarpGrid (CUDA, ROCm, Metal) mediante API compatible con OpenAI; no es compatible con llama.cpp, vLLM ni SGLang por su formato trellis EXL3 y su dimensión oculta variable por experto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE, 36 capas MoE × 512 expertos enrutados; checkpoint EXL3 trellis |
| Parametros totales | 422B (modelo base); 47.323.413.803 según metadatos del Hub para los pesos presentes (text-only, sin encoder de visión ni MTP) |
| Parametros activos | 24B (según nombre del modelo base A24B) |
| Longitud de contexto | Hasta 262.144 tokens en WarpGrid (--max-seq-len 262144); evaluación realizada con 65.536 |
| Tipos de cuantizacion | EXL3 mixed-bit: 6,0 bpw (lm_head), 3,5 bpw (atención/densa/shared experts), 2,5/2,0/1,5 bpw por experto; media 1,99 bpw; formato trellis v1.7.5, codebook mul1 |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (EXL3 trellis, custom_code) |

## Arquitectura y entrenamiento
El modelo base es un Transformer de mezcla de expertos (MoE) con 36 capas de expertos enrutados, 512 expertos por capa y 24B parámetros activos sobre 422B totales, además de expertos compartidos, capa densa de FFN y bloque de atención. Esta versión no incluye encoder de visión ni predicción multi-token (MTP) para ajustarse a 128 GB de memoria unificada.

La cuantización se apoya en tres pasos documentados: (1) auditoría de los 18.432 expertos sobre los pesos MXFP4 oficiales (escala máxima w1 < 2^-15; hasta 75,35% de neuronas muertas en la capa 16 y 73,21% en la capa 12); (2) compactación sin pérdida de 7.496 expertos con anchura oculta I_e variable por experto, manteniendo I_e ≥ 128 y múltiplo de 128 para encajar en mosaicos Hadamard-128, con 20,25M neuronas muertas eliminadas (15,33%); y (3) asignación de bits guiada por saliencia por experto (top 152 a 2,5 bpw, medio 152 a 2,0 bpw, fríos 208 a 1,5 bpw) con `out_scales: auto` y `moe_router_bias_space: logit`. No se reutilizan pesos de terceros ni se podan expertos. No se documenta en la información disponible un proceso de RLHF/DPO propio de esta cuantización.

## Capacidades
- Generación de texto y conversación multi-turno con modo de razonamiento (etiquetas think, según la configuración de evaluación `--eval-thinking`).
- Llamada a herramientas y function calling: evaluado con tool-eval-bench Hardmode, 94/100 sobre 109 escenarios.
- Razonamiento formal y conocimiento general: 86,0% en MMLU-Pro (n=50).
- Programación: generación de código, ejecución de código y predicción de salida de tests (CRUXEval 96,0%; LiveCodeBench-150 68,0% con n=1, 100% en ejecución).
- Seguimiento de instrucciones: 100,0% en IFEVAL (n=50).
- Capacidades multilingües: no disponibles.
- Sin capacidad de visión (el encoder visual se omitió en esta cuantización).

## Casos de uso
- Servicio local en una máquina de 128 GB: con WarpGrid como servidor compatible con OpenAI se puede atender un modelo MoE de 24B activos en un DGX Spark o Strix Halo con ~95 GB de VRAM incluyendo caché KV de 65K, lo que permite sustituir llamadas a API externas en entornos con privacidad de datos.
- Agentes con uso de herramientas: el 94/100 en TEB Hardmode lo hace adecuado para bucles de función-calling multi-paso (búsqueda, cálculo, APIs internas) en producción con 4 ranuras concurrentes (`--max-slots 4`).
- Asistente de programación con ejecución: el 100% en ejecución de código y 96% en predicción de salida permiten tareas de depuración, generación de tests y llm-as-judge en pipelines de CI/CD.
- Razonamiento y consultas documentales largas: ventana configurable de hasta 262.144 tokens, útil para resúmenes de repositorios, informes extensos o atasco de contexto de 65K en producción.
- Hospedaje por consumo de un 422B: ~13,3 tok/s en decodificación de un usuario y ~24 tok/s agregados en concurrencia 4 sobre Strix Halo, aceptable para aplicaciones asíncronas o batch y para desarrollo de prototipos.
- Procesamiento de pedidos y flujos estructurados: 100% en IFEVAL con temperatura 1,0 permite prompting agresivo sin degradar el cumplimiento de formato, típico en back-office y automatización de tareas.

## Benchmarks y rendimiento
Mediciones publicadas por el autor bajo WarpGrid ROCm (máximo 4 ranuras, contexto de evaluación 65.536, draft-k 0, temperatura 1,0, top_p 1,0, min_p 0,005):

| Modelo | Tamano | Media ponderada | TEB Hardmode (109) | CRUXEval (50) | IFEVAL (50) | MMLU-Pro (50) | LCB-150 (n=1) |
|---|---:|---:|---:|---:|---:|---:|---:|
| NemoChonk-Flash-422B-Warp-EXL3-1.99bpw | 89,0 GiB | 87,7 | 94/100 (204/218) | 96,0% | 100,0% | 86,0% | 68,0% |

Desglose de LCB-150: 68,0% generación de código (34/50, 100% en nivel fácil), 100,0% ejecución de código (50/50), 96,0% predicción de salida de tests (48/50), 88,0% combinado sobre los 150 ítems. La media ponderada se compone de 35% código, 30% tool calling, 25% razonamiento y 10% seguimiento de instrucciones. No hay comparativas con otros modelos publicadas en la información disponible.

## Requisitos de hardware
- VRAM/repo: 89,0 GiB en disco (94,8 GB de tamaño de repositorio en el Hub); 95,0 GB de huella en ejecución incluyendo caché KV de 65K.
- Recomendado: una máquina con 128 GB de memoria unificada: NVIDIA DGX Spark, AMD Strix Halo, Apple Silicon de gama alta. La comparativa con GPUs discretas tipo A100/H100 no está documentada (el modelo no cabe en una GPU consumer de 24 GB ni en una profesional de 80 GB).
- Opciones de despliegue: WarpGrid v0.10.5+ / `origin/main` (CUDA, ROCm, Metal), servidor compatible con OpenAI en el puerto 8000. No soportado por llama.cpp (solo GGUF), vLLM ni SGLang por el formato EXL3 trellis y por la dimensión oculta variable por experto.
- Rendimiento medido en Strix Halo 128 GB (WarpGrid ROCm): 13,3 tok/s de mediana (13,6 tok/s pico) con concurrencia 1; 6,0 tok/s por flujo con concurrencia 4 (~24 tok/s agregados); carga desde NVMe en ~79 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-Warp-EXL3-1.99bpw | 422B totales / 24B activos; pesos presentes 47,3B | Hasta 262K (WarpGrid) | Media ponderada 87,7; TEB 94; MMLU-Pro 86,0 | mistral-5-ecosystem-open-weight-license | Hugging Face, 112 descargas |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (base) | 422B / 24B activos | No disponible en la información | No disponible en la información | No disponible en la información | Hugging Face |
| Alternativas cuantizadas en EXL3 de la misma familia | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de benchmarks de modelos comparables de otros autores.

## Limitaciones y advertencias
- Riesgo de alucinación no cuantificado: los resultados se basan en muestras pequeñas (n=50) y LCB-150 con n=1, lo que amplía el intervalo de confianza.
- Sin encoder de visión ni MTP: no admite entrada de imágenes y pierde la decodificación especulativa integrada en el modelo base.
- La compactación de neuronas muertas es agresiva (15,33% de neuronas eliminadas, con expertos con I_e mínimo de 128); aunque el autor la declara sin pérdida, puede degradar tareas fuera del conjunto evaluado.
- Compatibilidad muy restringida: solo WarpGrid v0.10.5+; no se puede servidor con llama.cpp, vLLM ni SGLang sin reconvertir pesos, que no se documenta.
- La licencia `mistral-5-ecosystem-open-weight-license` no se detalla en la información extraída; hay que revisar sus términos antes de uso comercial.
- Idiomas soportados no documentados; el comportamiento en castellano no está evaluado.
- La longitud de contexto de 262K es una configuración del motor, pero las evaluaciones se hicieron con 65.536 tokens; no hay medición de calidad en contextos extremos.
- Rendimiento en GPU: los 13,3 tok/s son sobre Strix Halo; los datos para DGX Spark o Apple Silicon no se han publicado.

## Enlaces
- Modelo: https://huggingface.co/cglab-org/NemoChonk-Flash-422B-Warp-EXL3-1.99bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Licencia: LICENSE.md (en el repositorio)
- Repositorio WarpGrid: no disponible en la información proporcionada (se mencionan los PR #258 y #266 y la versión v0.10.5+)
- Paper o blog técnico: no disponible en la información proporcionada
