# keio-csg/tsumiki-27b-fp8

## Resumen

TSUMIKI-27B (v2, Standalone Block-FP8) es un modelo de lenguaje especializado en generación de código para diseno de layout de circuitos integrados analógicos, desarrollado por el grupo Keio-CSG (Keio University, Computer Systems Group). Se trata de un ajuste fino mediante LoRA del modelo base Qwen/Qwen3.8-27B, fusionado en fp32 y posteriormente cuantizado a formato nativo Block-FP8 de Qwen, lo que permite servirlo de forma autónoma con un único comando `vllm serve` sin necesidad de cargar adaptadores LoRA.

El modelo aborda un problema muy concreto: la automatización del layout físico de circuitos analógicos en el nodo abierto SKY130, una tarea tradicionalmente manual y experta. Para ello, el modelo genera scripts y estructuras de layout a partir de una API unificada (TSUMIKI API v1.0) y se evaluá con un verificador independiente que combina DRC de Magic, LVS de Netgen, comprobaciones estructurales y simulación post-layout con ngspice.

Con 27.781 millones de parámetros y un peso cargado de 27,64 GiB en FP8, el modelo cabe en una única GPU de 32-48 GB, lo que lo hace relevante para entornos con restricciones de infraestructura o que operan "detrás del cortafuegos de la fundición" (sin acceso a APIs en la nube). Su licencia Apache-2.0 y el conjunto de benchmarks abiertos de 195 tareas SKY130 refuerzan su utilidad como referencia reproducible en EDA con IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.8-27B), cuantizacion Block-FP8 128x128 |
| Parametros totales | 27.781.427.952 (27,78 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de despliegue usa `max-model-len 16384`) |
| Tipos de cuantizacion | Block-FP8 fine-grained 128x128 (`float8_e4m3fn`, activaciones dinamicas; 407 capas lineales cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP8 nativo) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer denso de aproximadamente 27,8 mil millones de parámetros. Sobre esa base se aplicó un ajuste fino con LoRA (adaptador `keio-csg/tsumiki-27b-lora`) orientado a la generación de código de layout de circuitos integrados analógicos. El adaptador se fusionó en precisión fp32 y el modelo resultante se cuantizó al formato nativo Block-FP8 de Qwen3.8-27B, con bloques de 128x128 y escala dinámica de activaciones, dando lugar a 407 capas lineales cuantizadas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación técnica destacable es la cuantización Block-FP8 que preserva la paridad funcional con la versión BF16: según la model card, el modelo FP8 alcanza 33/48 (68,8%) en el canary de 48 tareas, idéntico al BF16, con cero degradación por cuantización. El modelo se sirve con `--language-model-only`, lo que sugiere que el checkpoint base podría incluir componentes multimodales no utilizados en esta variante.

## Capacidades

- Generación de código especializado en layout de circuitos integrados analógicos para el nodo SKY130.
- Generación de scripts y estructuras conforme a la TSUMIKI API v1.0 (documentación de API incluida en el prompt).
- Razonamiento multi-paso y reparación iterativa de layouts (modo `repair_only` recomendado para rondas de reparación).
- Cumplimiento de restricciones de diseno verificables: DRC (Magic), LVS (Netgen), comprobaciones estructurales, de densidad y de constraint.
- Simulación post-layout con ngspice y extracción RC-PEX (track RC-PEX).
- Generación de texto y conversación (pipeline `text-generation`, tags `conversational`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking: la model card menciona modos de razonamiento (`--thinking-mode repair_only`), implementados mediante etiquetas think.

## Casos de uso

- Generación automatizada de layouts analógicos en SKY130: el modelo produce estructuras de layout a partir de una especificación de tarea JSON y la API v1.0, sustituyendo trabajo manual experto en bloques como espejos de corriente, pares diferenciales o amplificadores operacionales.
- Reparación iterativa de layouts que fallan DRC/LVS: con el modo `repair_only`, el modelo recibe los errores del verificador y propone correcciones en rondas sucesivas, integrándose en un bucle de verificación automatizado.
- Asistente de diseno dentro del cortafuegos de la fundición: al ejecutarse en una sola GPU local (32-48 GB), permite usar el modelo sin enviar propiedad intelectual a APIs en la nube, requisito habitual en empresas de semiconductores.
- Evaluación y benchmarking de EDA con IA: el harness abierto de 195 tareas SKY130 y el verificador independiente permiten reproducir resultados y comparar modelos de forma estandarizada.
- Docencia e investigación en automatización de diseno analógico: el modelo y su benchmark sirven como referencia reproducible para estudiar la aplicación de LLM al layout físico.
- Prototipado rápido de celdas analógicas: generación de candidatos de layout best-of-4 que luego un ingeniero revisa y refina, reduciendo el tiempo de exploración inicial.
- Integración en pipelines CI/CD de diseno de chips: el servidor vLLM expone una API compatible con OpenAI que puede invocarse desde scripts de verificación automática tras cada cambio de netlist.

## Benchmarks y rendimiento

Resultados del benchmark abierto SKY130 (verificador independiente GDS-only: Magic DRC + Netgen LVS + signoff estructural/constraint/densidad, más ngspice RC-PEX en el track RC-PEX). Presupuesto de 4 ejecuciones x ≤5 rondas, best-of-4 salvo donde se indica.

| Modelo | Despliegue | Easy (108) | Medium (36) | RC-PEX (20) | Pooled (164) single-run | Pooled (164) best-of-4 | Hard (16) |
|---|---|---|---|---|---|---|---|
| Greedy-Row (no LLM) | Local | 38/108 (35,2%) | 10/36 (27,8%) | 6/20 (30,0%) | 216/656 (32,9%) | 54/164 (32,9%) | 0/16 (0,0%) |
| claude-haiku | API nube | 75/108 (69,4%) | 25/36 (69,4%) | 14/20 (70,0%) | 347/656 (52,9%) | 114/164 (69,5%) | 3/16 (18,8%) |
| gpt-6.1-terra (med) | API nube | 101/108 (93,5%) | 34/36 (94,4%) | 19/20 (95,0%) | 519/656 (79,1%) | 154/164 (93,9%) | 10/16 (62,5%) |
| gpt-6.1-sol (med) | API nube | 103/108 (95,4%) | 35/36 (97,2%) | 19/20 (95,0%) | 583/656 (88,9%) | 157/164 (95,7%) | 15/16 (93,8%) |
| TSUMIKI-9B (v2) | Local (1 GPU) | 75/108 (69,4%) | 28/36 (77,8%) | 15/20 (75,0%) | 341/656 (52,0%) | 118/164 (72,0%) | – |
| TSUMIKI-27B (v2) | Local (1 GPU FP8 / 2 GPU BF16) | 103/108 (95,4%) | 34/36 (94,4%) | 18/20 (90,0%) | 473/656 (72,1%) | 155/164 (94,5%) | 13/16 (81,2%) |

Verificación FP8 y throughput medido (1x NVIDIA RTX PRO 6000 Blackwell):

| Metrica | Valor |
|---|---|
| Canary-48 (1x5, repair_only, 0 infra) | 33/48 (68,8%); 28/40 leaf + 5/8 RC-PEX; 84,6% pass rate post-ejecución |
| Degradación por cuantización vs BF16 | 0 (paridad) |
| VRAM de pesos cargados | 27,64 GiB (carga en 5,3 s) |
| Generación single-stream | 34,8 tok/s |
| Generación batched (4 concurrentes) | 102,8 tok/s agregado (25,7 tok/s por stream) |

## Requisitos de hardware

- VRAM estimada para inferencia: 27,64 GiB solo de pesos en FP8; el resto se destina a caché KV. Cabe en una GPU de 32-48 GB y deja más de 50 GiB libres en una GPU de 96 GB.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (medido), A100 80 GB, H100, L40S 48 GB; en general cualquier GPU con ≥32 GB de VRAM y soporte FP8.
- Cabe en GPU de consumo: no en RTX 4090 (24 GB) con el checkpoint FP8 completo; requiere al menos 32 GB. Alternativa de menor tamano: TSUMIKI-9B.
- Opciones de despliegue: vLLM con `vllm serve keio-csg/tsumiki-27b-fp8 --language-model-only --max-model-len 16384`. No requiere `--enable-lora`. No se mencionan otras opciones (llama.cpp, Ollama, TGI) en la información disponible.
- Latencia y throughput: 34,8 tok/s en single-stream y 102,8 tok/s agregados con 4 peticiones concurrentes en una RTX PRO 6000 Blackwell con `max-model-len 16384`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Pooled best-of-4) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TSUMIKI-27B (v2) FP8 | 27,78 B | no disponible | 155/164 (94,5%) | Apache-2.0 | Pesos abiertos en HF, 1 GPU |
| TSUMIKI-9B (v2) | 9 B (aprox., variante LoRA) | no disponible | 118/164 (72,0%) | no disponible | Pesos abiertos en HF, 1 GPU |
| gpt-6.1-sol (med) | no disponible | no disponible | 157/164 (95,7%) | propietaria | API en la nube |
| gpt-6.1-terra (med) | no disponible | no disponible | 154/164 (93,9%) | propietaria | API en la nube |
| claude-haiku | no disponible | no disponible | 114/164 (69,5%) | propietaria | API en la nube |

## Limitaciones y advertencias

- Especialización estrecha: el modelo está ajustado para layout analógico en SKY130 con la API TSUMIKI v1.0; su rendimiento fuera de ese dominio no está caracterizado.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: como todo LLM generativo, puede producir código de layout sintácticamente válido pero eléctricamente incorrecto; el propio pipeline exige verificación con DRC/LVS/ngspice, de modo que nunca debe desplegarse sin el verificador independiente.
- Limitaciones de contexto: la longitud de contexto nativa no se especifica; el ejemplo de despliegue limita a 16.384 tokens, lo que puede restringir tareas con netlists o documentación de API muy extensas.
- Idiomas: no especificados; la documentación y benchmarks están en inglés.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3.8-27B (no detalladas aquí) y las de las herramientas EDA empleadas (Magic, Netgen, ngspice).
- Dependencia de cuantización FP8: el rendimiento medido se obtuvo en una RTX PRO 6000 Blackwell; en GPUs sin soporte FP8 nativo puede degradarse el throughput o requerir conversión.
- Resultado pooled single-run de 72,1% frente al 94,5% best-of-4: el modelo requiere reintentos y reparación iterativa; una sola pasada no alcanza el rendimiento reportado.
- Métricas de adopción nulas en el momento de la ficha (0 descargas, 0 likes): ecosistema y validación comunitaria aún inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/keio-csg/tsumiki-27b-fp8
- Paper arXiv: https://arxiv.org/abs/2612.03056
- Página del proyecto: https://keio-csg.github.io/tsumiki/
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/keio-csg/tsumiki-demo
- Código, API v1.0, verificador y benchmark SKY130 de 195 tareas: https://github.com/Keio-CSG/tsumiki
- Adaptador LoRA BF16: https://huggingface.co/keio-csg/tsumiki-27b-lora
- Variante LoRA 9B para una sola GPU: https://huggingface.co/keio-csg/tsumiki-9b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
