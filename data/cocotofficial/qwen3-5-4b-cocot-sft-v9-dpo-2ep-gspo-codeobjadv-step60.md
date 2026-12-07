# cocotofficial/Qwen3.5-4B-CoCoT-SFT-v9-DPO-2ep-GSPO-CodeObjAdv-Step60

## Resumen

Qwen3.5-4B-CoCoT-SFT-v9-DPO-2ep-GSPO-CodeObjAdv-Step60 es un ajuste fino completo del modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario cocotofficial. El modelo está especializado en razonamiento espacial multimodal y generación de código Three.js: recibe una imagen y texto, razona sobre la escena y produce código JavaScript ejecutable que reconstruye objetos 3D. La pipeline de entrenamiento encadena SFT, DPO y RL con GSPO, una secuencia poco habitual que busca mejorar simultáneamente la calidad del código generado y la coherencia del razonamiento espacial.

El modelo conserva la arquitectura del Qwen3.5-4B original (transformer denso con capacidades de image-text-to-text) y suma 5.174.964.736 parámetros totales según los pesos en safetensors. El contexto, los idiomas y los detalles de arquitectura interna no se especifican en la información disponible; el modelo base Qwen3.5-4B es la referencia para esos datos.

Su relevancia es doble: por un lado, demuestra un pipeline de RL aplicado a código estructurado con ventajas a nivel de objeto (code-object-v1) y verificación determinista mediante Playwright; por otro, ataca un nicho concreto, la reconstrucción 3D desde imagen vía Three.js, con métricas de render_ok y rúbricas de razonamiento espacial. Es un modelo de investigación, sin descargas ni likes en el momento de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text), base Qwen3.5-4B |
| Parametros totales | 5.174.964.736 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta GGUF ni otras) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer denso con entrada image-text-to-text, y se ajusta con parámetros completos en tres etapas. La primera es un SFT v9 de 4 épocas y 140 pasos sobre el dataset cocotofficial/mmsi-hss-qwen4max-threejs-sft-v9 (2.230 ejemplos, batch global 64, learning rate 1e-5 con decaimiento coseno hasta 1e-6). La segunda es un DPO de 2 épocas y 30 pasos con FSDP2 sobre 60 prompts balanceados (30 tipo mmsi y 30 tipo hss, 112 pares de preferencia estrictos, lr 1e-6, beta 0.1), cuyo objetivo declarado es eliminar el bucle de razonamiento truncado a 65k tokens, que baja del 17,33 % al 0,33 %.

La tercera etapa es un RL con GSPO de 60 pasos sobre 480 prompts estrictamente disjuntos de los usados en SFT y en el conjunto spatial-eval100 (320 tipo mmsi y 160 tipo hss, sin solapamiento de ID ni de imagen). El entrenamiento usa una recompensa aditiva a nivel de secuencia (0,25 * render_ok + 0,50 * effective_qa + 0,25 * mean_obj_score, con salvaguardas anti-hacking y penalización de bucle de 0,25), sin puerta de render dura, y asigna ventajas a nivel de token por objeto mediante slicing estático de AST y binding en tiempo de ejecución sobre los spans de código Three.js de cada objeto (std_floor=0.2). El juez es gpt-6.2-sol con reasoning_effort medium, que evalúa el código junto con un geometrySummary determinista de Playwright/Three.js. El currículo alterna exploración (pasos 1-40, T=1.0, top_p=1.0) y explotación (pasos 41-60, T=0.6, top_p=0.95, top_k=20), alcanzando render_ok del 69,6 % y 0,08 % de truncamiento en 3.836 rollouts.

## Capacidades

- Generación de código Three.js: produce escenas 3D ejecutables a partir de una imagen y una instrucción textual.
- Razonamiento espacial multimodal: interpreta relaciones geométricas y de disposición de objetos en la imagen de entrada.
- Razonamiento con etiquetas think: el pipeline de DPO se diseñó explícitamente para reducir bucles de razonamiento truncado.
- Generación de texto y respuesta conversacional multi-turno (tag conversational).
- Evaluación auto-lectora: el modelo puede generar código y responder preguntas sobre su propia reconstrucción (self-reader).
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Capacidades de agente multi-paso: no documentadas explícitamente; el pipeline de RL sí modela razonamiento multi-paso interno.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Reconstrucción 3D desde fotografía: el modelo recibe una imagen de una escena y genera código Three.js que reproduce la disposición y geometría de los objetos; adecuado para prototipado rápido de escenas 3D en herramientas web.
- Generación de contenido para visores web: integración del código Three.js generado en aplicaciones de visualización interactiva, dado que el modelo se entrenó con verificación de render determinista.
- Evaluación de razonamiento espacial: uso como sujeto de prueba en benchmarks tipo MMSI-Bench, BEHAVIOR-Spatial o rúbricas HSS para investigar la relación entre código generado y comprensión espacial.
- Asistente de modelado 3D en educación: generar escenas didácticas a partir de diagramas o fotos para explicar geometría y composición espacial.
- Automatización de tareas de QA visual: responder preguntas sobre una imagen apoyándose en la reconstrucción 3D intermedia como representación explícita.
- Investigación en RL para código estructurado: el pipeline GSPO con ventajas a nivel de objeto sirve como referencia reproducible para entrenar modelos que emiten código con estructura verificable.
- Prototipado de pipelines image-to-code: base para sistemas que transforman bocetos o capturas en artefactos de código ejecutables.

## Benchmarks y rendimiento

Evaluación sobre spatial-eval100 (3 semillas, 300 trayectorias), con juez gpt-6.2-sol (medium) en rúbricas HSS y matching determinista en MMSI-Bench y BEHAVIOR-Spatial:

| Etapa (self-reader) | Has code | MMSI-Bench (45) | BEHAVIOR-Spatial (15) | HSS Pass@1 (40) | HSS Rubric (40) | Total (/100) |
|---|---:|---:|---:|---:|---:|---:|
| SFT v9 (4ep) | 83,33 % | 38,52 ± 8,41 % | 62,22 ± 10,18 % | 25,83 ± 2,89 % | 31,39 ± 3,55 % | 37,00 ± 3,61 |
| + DPO (2ep) | 99,67 % | 31,85 ± 1,28 % | 66,67 ± 6,67 % | 35,00 ± 2,50 % | 39,58 ± 3,07 % | 38,33 ± 0,58 |
| + GSPO CodeObjAdv (Step 60) | 100,00 % | 34,81 ± 4,63 % | 68,89 ± 3,85 % | 40,83 ± 7,64 % | 45,21 ± 7,71 % | 42,33 ± 3,79 |

No se han publicado comparaciones con otros modelos en la información disponible. Las cifras son del propio autor y corresponden a su conjunto de evaluación interno.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 5.174.964.736 parámetros, en FP16 se requieren aproximadamente 10,3 GB solo para pesos; en cuantización de 8 bits unos 5,2 GB y en 4 bits unos 2,6 GB, más overhead de activaciones y del codificador visual.
- GPU recomendadas: no documentadas por el autor. Por tamaño, una A100 40 GB, H100 o L40S cubren el modelo en FP16 con holgura; una RTX 4090 (24 GB) es suficiente en FP16 para pesos, con margen para contexto moderado.
- Cabe en GPU de consumo: probablemente sí en RTX 3090/4090 (24 GB) en FP16 y en GPUs de 8-12 GB si se cuantiza, aunque el autor no publica pesos GGUF ni cuantizados.
- Opciones de despliegue: transformers (librería declarada); vLLM, TGI, llama.cpp u Ollama no están verificados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-CoCoT-...-Step60 | 5,17 B | no disponible | Razonamiento espacial + código Three.js | apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-4B (base) | ~4 B (nominal) | no disponible | Multimodal generalista | no disponible en la información | Hugging Face |
| Alternativas de image-to-3D code | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación con 0 descargas y 0 likes: no hay validación externa de su comportamiento.
- El conjunto de evaluación es interno (spatial-eval100) y el juez es un modelo propietario (gpt-6.2-sol); los resultados pueden no ser reproducibles ni directamente comparables con otros benchmarks públicos.
- MMSI-Bench empeora tras el DPO (de 38,52 % a 31,85 %) y solo se recupera parcialmente con GSPO (34,81 %), por debajo del SFT inicial.
- El pipeline de RL usa recompensas heurísticas (render_ok, penalización de bucle) que pueden introducir sesgos hacia soluciones que renderizan bien sin ser semánticamente correctas.
- Riesgo de alucinación en la interpretación de la imagen y en la geometría generada; el propio autor reporta render_ok del 69,6 %, es decir, un 30,4 % de rollouts que no renderizan correctamente.
- Idiomas soportados no documentados; el ajuste fino se realizó sobre un dataset específico en inglés presumiblemente, lo que puede degradar el rendimiento en castellano.
- El contexto máximo no está documentado; el DPO menciona truncamiento a 65k tokens, lo que sugiere ventanas muy largas pero sin confirmación oficial.
- Licencia apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-4B puede tener condiciones adicionales que el autor no detalla.
- No hay pesos cuantizados publicados, lo que limita el despliegue en hardware modesto.

## Enlaces

- Hugging Face: https://huggingface.co/cocotofficial/Qwen3.5-4B-CoCoT-SFT-v9-DPO-2ep-GSPO-CodeObjAdv-Step60
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de SFT: https://huggingface.co/datasets/cocotofficial/mmsi-hss-qwen4max-threejs-sft-v9
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
