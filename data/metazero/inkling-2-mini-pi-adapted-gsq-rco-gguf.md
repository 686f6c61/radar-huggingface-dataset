# metazero/Inkling-2-Mini-pi-adapted-GSQ-RCO-GGUF

## Resumen

Inkling-2-Mini-pi-adapted-GSQ-RCO-GGUF es una distribución de cuantizaciones GGUF del modelo Inkling-2-Mini-pi-adapted, publicado por el usuario metazero en Hugging Face. El modelo subyacente procede de thinkingmachines/Inkling-2-Mini, un transformer de tipo MoE con 26.070.385.152 parámetros totales, adaptado posteriormente mediante un LoRA de refuerzo (RL) por harness-hub. Esta ficha concreta combina las cuantizaciones sensibles al experto GSQ-RCO de ISTA-DASLab con 96 tensores de atención adaptados por LoRA en precisión Q8_0, preservando la señal del adaptador RL.

El modelo resuelve el problema de ejecutar un MoE de 26B parámetros en GPU de consumo (12-16 GB de VRAM) sin degradar en exceso la fidelidad respecto al Q8_0 de referencia. Para ello aplica una asignación de bits diferenciada: los expertos MoE usan cuantización GSQ-RCO (IQ2_S a IQ3_S), mientras que las 96 proyecciones de atención (attn_q, attn_k, attn_v, attn_output en blk.0-blk.23) se copian byte a byte desde el Q8_0 oficial. El resultado son ficheros de entre 9,19 GB y 11,57 GB que mantienen entre el 85,2% y el 91,3% de coincidencia top-1 con el Q8_0 en WikiText-2.

La relevancia actual reside en su orientación a agentes de código: el modelo incluye benchmarks sobre trayectorias reales de Terminal-Bench 2.1 con tool calling y reasoning_effort="high", lo que lo sitúa como una opción práctica para pipelines de agentes en hardware modesto. La licencia Apache 2.0 facilita su uso comercial, y el soporte de imagen-texto (con proyector de visión opcional) amplía sus aplicaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), con etiqueta inkling2_loop y basalt |
| Parametros totales | 26.070.385.152 (26,07 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los benchmarks usan 64k de contexto objetivo de VRAM; no se especifica el máximo nativo) |
| Tipos de cuantizacion | GSQ-RCO IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S (con atención Q8_0); KV cache f16, q8_0, q4_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de visión separado en GGUF BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE). La adaptación pi-adapted de harness-hub introduce un LoRA de refuerzo con rango r=32 y alpha=64 que modifica únicamente 96 tensores: las proyecciones attn_q, attn_k, attn_v y attn_output de los bloques blk.0 a blk.23. Todos los tensores de expertos MoE permanecen idénticos entre thinkingmachines/Inkling-2-Mini y la versión pi-adapted, lo que implica que la adaptación RL actúa exclusivamente sobre el mecanismo de atención y no sobre la capacidad de los expertos.

La innovación técnica de esta distribución es el empalme selectivo de precisión: los expertos MoE se cuantizan con GSQ-RCO (asignación de bits sensible a la importancia de cada experto, desarrollada por ISTA-DASLab), mientras que las 96 matrices de atención se mantienen en Q8_0 copiadas byte a byte desde el Q8_0 oficial fusionado en BF16. El autor justifica esta decisión porque el delta de pesos del LoRA RL es muy pequeño (aproximadamente el 0,15% de la norma de cada matriz), y la cuantización de baja precisión lo perdería por redondeo. El script de empalme reproducible está incluido en scripts/splice_q8_attn.py. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO más allá de la mención al adaptador RL.

## Capacidades

- Generación de texto conversacional (etiqueta conversational).
- Razonamiento multi-paso con modo reasoning_effort="high", evaluado sobre trayectorias de agente.
- Tool calling y ejecución de comandos en terminal: validado sobre las 89 tareas de Terminal-Bench 2.1.
- Capacidades de agente de código (tags coding-agent, agents, harness-adapter).
- Procesamiento de imagen y texto (pipeline image-text-to-text), mediante el proyector de visión opcional mmproj-Inkling-2-Mini-BF16.gguf.
- Compatibilidad con endpoints (tag endpoints_compatible) y despliegue en llama.cpp.
- Decodificación especulativa: se menciona un borrador dspark-Inkling-2-Mini-Q8_0.gguf con 28,9% de tasa de aceptación.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Agentes de terminal automatizados: el modelo está evaluado específicamente sobre Terminal-Bench 2.1 con tool calling y reasoning_effort="high", por lo que puede integrarse en harness de ejecución de comandos y resolución de tareas de sistema en entornos controlados.
- Asistencia de código en local: con 9,19-11,57 GB de peso, cabe en GPU de 12-16 GB y permite autocompletado, refactorización y generación de scripts sin depender de la nube, manteniendo el 85-91% de fidelidad top-1 respecto al Q8_0.
- Pipelines de CI/CD con verificación automática: el soporte de tool calling y la compatibilidad con endpoints permiten conectarlo a flujos que ejecutan tests, leen logs y proponen parches dentro de un runner.
- Análisis de capturas y documentación técnica: gracias al pipeline image-text-to-text y al proyector de visión opcional, puede procesar diagramas, pantallazos de errores o documentación escaneada junto a instrucciones textuales.
- Despliegue en estaciones de trabajo con GPU de consumo: las variantes IQ3_XXS e IQ3_S caben en 16 GB (incluyendo visión) y las IQ2_S/Q2_K_XL en 12 GB, lo que permite prototipar agentes en RTX 4090, RTX 4080 o L4 sin infraestructura de datacenter.
- Servicio de atención técnica con contexto largo: el objetivo de 64k de contexto y la KV cache q8_0 sin pérdida (KLD 0,0277 idéntico a f16) permiten mantener conversaciones multi-turno extensas con historial de herramientas.
- Evaluación comparativa de cuantizaciones: los ficheros incluyen hashes SHA-256, KLD y PPL medidos, lo que facilita reproducir estudios de degradación por cuantización en entornos de investigación.

## Benchmarks y rendimiento

Resultados de KLD frente al Q8_0 de referencia (WikiText-2, 64 chunks × 512 de contexto, PPL base Q8_0 = 7,1416):

| Cuantizacion | Tamano | KLD vs Q8_0 | Top-1 coincidente | PPL |
|---|---:|---:|---:|---:|
| GSQ-RCO-IQ2_S | 9,19 GB | 0,1218 | 85,2% | 7,8398 |
| GSQ-RCO-Q2_K_XL | 9,99 GB | 0,0814 | 87,7% | 7,5320 |
| GSQ-RCO-IQ3_XXS | 10,79 GB | 0,0576 | 89,8% | 7,3956 |
| GSQ-RCO-IQ3_S | 11,57 GB | 0,0403 | 91,3% | 7,3179 |

Resultados sobre trayectorias de agente (Terminal-Bench 2.1, 89 tareas retenidas, reasoning_effort="high"):

| Cuantizacion | Tamano | KLD vs Q8_0 | Top-1 coincidente | PPL |
|---|---:|---:|---:|---:|
| GSQ-RCO-IQ3_S + atención Q8_0 | 11,57 GB | 0,0277 | 92,9% | 4,2871 |
| GSQ-RCO-IQ3_S base (sin LoRA pi) | 11,43 GB | 0,0287 | 92,9% | 4,2843 |
| GSQ-RCO-IQ3_XXS + atención Q8_0 | 10,79 GB | 0,0393 | 91,8% | 4,2996 |

KV cache sobre GSQ-RCO-IQ3_S (mismas 89 tareas): f16 = 0,0277 (92,9%); q8_0 = 0,0277 (92,9%, sin pérdida); q4_0 = 0,0307 (92,6%).

Rendimiento en NVIDIA L4 24 GB con 5 prompts de TB-2.1 y temp=0.0: 47,5 tok/s en baseline (la más rápida de todas las cuantizaciones probadas); 44,2 tok/s con decodificación especulativa dspark-Inkling-2-Mini-Q8_0.gguf (28,9% de aceptación).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia a 64k de contexto: 12 GB (IQ2_S), 12-16 GB (Q2_K_XL), 16 GB con visión (IQ3_XXS e IQ3_S).
- Huella empaquetada de IQ3_S con visión: 11,95 GiB; el autor indica que es 1,24 GiB menor que un IQ3_S estándar de llama-quantize y aproximadamente 1,93 GiB menor en memoria de expertos Basalt.
- GPU recomendadas: NVIDIA L4 24 GB (medida por el autor), RTX 4090/4080 de 16 GB o superior para las variantes IQ3, GPUs de 12 GB para IQ2_S y Q2_K_XL.
- Cabe en GPU de consumo: sí, en tarjetas de 12-16 GB con las cuantizaciones inferiores; para visión se recomienda 16 GB.
- Opciones de despliegue: llama.cpp (librería declarada), con compatibilidad de endpoints; proyector de visión separado mmproj-Inkling-2-Mini-BF16.gguf.
- Decodificación especulativa con dspark-Inkling-2-Mini-Q8_0.gguf: 44,2 tok/s en L4 (28,9% de aceptación).
- KV cache recomendada: q8_0 o fp8 (sin pérdida medida); evitar q4_0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-pi-adapted GSQ-RCO (esta ficha) | 26,07 B (MoE) | no disponible (objetivo 64k) | Apache 2.0 | GGUF, 9,19-11,57 GB | Atención Q8_0 + expertos GSQ-RCO; orientado a agentes |
| metazero/Inkling-2-Mini-pi-adapted-GGUF | 26,07 B (MoE) | no disponible | Apache 2.0 | GGUF, 8,56-23,60 GB | Cuantizaciones estándar ggml-org/unsloth UD, Q4_K_M-Q6_K, NVFP4 |
| ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF | 26,07 B (MoE) | no disponible | no disponible | GGUF | Cuantización GSQ-RCO sin el empalme de atención pi-adapted |
| thinkingmachines/Inkling-2-Mini | 26,07 B (MoE) | no disponible | no disponible | Pesos originales | Modelo base sin adaptación RL |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- El delta del LoRA RL es muy pequeño (~0,15% de la norma de cada matriz); cuantizar las atenciones por debajo de Q8_0 degrada la fidelidad de la adaptación, por lo que no se recomienda sustituir esos tensores por cuantizaciones menores.
- Las cuantizaciones IQ2_S y Q2_K_XL pierden entre el 12,3% y el 14,8% de coincidencia top-1 frente al Q8_0 en WikiText-2; su uso en tareas de razonamiento sensible puede verse afectado.
- La KV cache q4_0 introduce degradación medible (KLD 0,0307 frente a 0,0277); se recomienda q8_0 o fp16.
- No se especifican los idiomas soportados; no hay garantía documentada de calidad multilingüe.
- No se detalla la longitud máxima de contexto nativa, solo el objetivo de VRAM a 64k.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan evaluaciones de factualidad en la información disponible.
- Sesgos conocidos: no disponibles.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones de los modelos base (thinkingmachines/Inkling-2-Mini y harness-hub/Inkling-2-Mini-pi-adapted) antes de un despliegue comercial, ya que la información disponible no detalla sus licencias.
- El proyector de visión es un fichero separado; los usuarios solo-texto no necesitan descargarlo, pero sin él no hay capacidades multimodales.
- La información de benchmarks se limita a KLD/PPL y Terminal-Bench 2.1; no hay MMLU, HumanEval ni GSM8K publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/metazero/Inkling-2-Mini-pi-adapted-GSQ-RCO-GGUF
- Modelo base adaptado: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizaciones GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- Cuantizaciones GGUF estándar del mismo autor: https://huggingface.co/metazero/Inkling-2-Mini-pi-adapted-GGUF
- Q8_0 de referencia (harness-hub): https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted-GGUF
- Proyector de visión (origen): https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Dataset de evaluación Terminal-Bench 2.1: https://huggingface.co/datasets/harborframework/terminal-bench-2.1
- Script de empalme de atención Q8_0: https://huggingface.co/metazero/Inkling-2-Mini-pi-adapted-GSQ-RCO-GGUF/blob/main/scripts/splice_q8_attn.py
