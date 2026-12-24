# guibibeau/Inkling-2-Mini-Systems-v6

## Resumen
Inkling-2-Mini-Systems-v6 es un ajuste fino (fine-tune) de thinkingmachines/Inkling-2-Mini publicado por el usuario guibibeau, orientado a tareas de razonamiento tecnico en ingenieria de software, seguridad defensiva y generacion de kernels de GPU para arquitecturas NVIDIA Blackwell SM120. El modelo se presenta como un checkpoint intermedio de una serie recursiva de versiones (v5, v6, v8, v10) construida mediante Reinforcement Fine-Tuning (RFT) con trazas de razonamiento largo on-policy y una segunda etapa de SimPO verificada por ejecucion.

La relevancia del modelo radica en su metodologia de entrenamiento: se ha entrenado sobre una unica GPU NVIDIA RTX PRO 6000 Blackwell SM120 (98 GB) con una pipeline de atencion en BF16 sin perdida (`r_attn=64`, 41,0 M de parametros BF16), sin tocar los expertos NVFP4/MXFP8 ni los controladores de bucle del modelo base. El autor advierte que este checkpoint ha sido superado por las versiones v8 y v10 de la misma serie, que se ofrecen como alternativas mas equilibradas.

El modelo esta publicado bajo licencia Apache 2.0, con un tamano de repositorio de 20,2 GB y pesos en safetensors con cuantizacion de 8 bits mediante modelopt. Se trata de un modelo de generacion de texto conversacional con soporte para razonamiento de cadena larga, del que no se dispone de informacion detallada sobre numero de parametros, contexto nativo o idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion BF16 sin perdida (`r_attn=64`) y modulos de bucle recursivo (`inkling2_loop`), segun tags del repositorio |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (el autor menciona timeouts con >16k tokens en evaluacion, sin especificar el contexto nativo) |
| Tipos de cuantizacion | 8-bit (modelopt), BF16 para los parametros de atencion ajustados (41,0 M) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo se construye sobre `thinkingmachines/Inkling-2-Mini` mediante un ajuste fino de dos etapas. La arquitectura de base corresponde a un transformer con mecanismo de atencion y controladores de bucle (loop controllers), tal como indican los tags `inkling2_loop` e `inkling2`. El autor especifica que el ajuste solo afecta a 41,0 M de parametros BF16 en la ruta de atencion (`r_attn=64`), sin modificar los expertos NVFP4/MXFP8 ni los controladores de bucle, y que la fusion final de pesos se realiza en BF16 sin perdida.

La primera etapa consiste en RFT multi-dominio con 1.035 trazas de razonamiento largo verificadas y sin truncamiento (hasta 10.240 tokens), generadas a partir de la version v5 como semilla: un 29% de kernels de GPU, un 30% de ingenieria de software con reparaciones de 2 y 3 turnos, un 30% de ciberseguridad defensiva con reparaciones de 2 y 3 turnos, y un 11% de datos disjuntos de LiveCodeBench v5. El entrenamiento usa un learning rate de 2,5e-5 con decaimiento coseno y reduce la perdida de validacion de 0,2316 a 0,1911. La segunda etapa aplica SimPO on-policy verificado por ejecucion con 185 pares (rapido/aprobado frente a lento/fallido) usando retropropagacion secuencial de regla de cadena con 88,0 GB de VRAM pico y sin copia del modelo de referencia.

## Capacidades
- Generacion de texto conversacional y razonamiento de cadena larga (long-CoT) con trazas verificadas de hasta 10.240 tokens.
- Generacion y optimizacion de kernels de GPU para arquitecturas NVIDIA Blackwell SM120, con verificacion por ejecucion en la pipeline de entrenamiento.
- Ingenieria de software multi-archivo (Python 3.14, C++20 con ASan/UBSan, Node 24) con reparaciones iterativas de 2 y 3 turnos.
- Auditoria de seguridad defensiva multi-archivo con reparaciones iterativas.
- Razonamiento matematico y resolucion de problemas de competicion (evaluado en AIME 2025).
- Generacion de codigo competitivo (evaluado en LiveCodeBench v6).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como funcionalidad declarada; el modelo si produce trazas de razonamiento multi-paso.
- Capacidades multilingues: no disponibles.
- Modo thinking: el entrenamiento emplea trazas de razonamiento largo; la model card no detalla etiquetas think especificas.
- Capacidades de vision o audio: no disponibles.

## Casos de uso
- Generacion y optimizacion de kernels CUDA/Triton para GPUs Blackwell SM120: el modelo ha sido entrenado especificamente sobre un dataset de kernels verificados por ejecucion, por lo que puede proponer implementaciones que se validan automaticamente en un harness de pruebas.
- Auditoria de seguridad defensiva sobre codigo multi-archivo: la evaluacion 3-File Defensive Cyber (p@1 de 68%, p@2 de 88%) indica que el modelo es capaz de analizar conjuntos de archivos y detectar problemas de seguridad con razonamiento encadenado.
- Reparacion automatizada de codigo en pipelines de software engineering: el entrenamiento incluye reparaciones de 2 y 3 turnos, lo que permite usarlo en bucles de correccion iterativa sobre意见建议 de compilacion o fallos de test (Python, C++ con sanitizers, Node).
- Revision de pull requests con contexto de varios archivos: la evaluacion 3-File SWE (p@1 de 60%, p@2 de 80%) sugiere uso en tareas de lectura y sintesis de codigo distribuido.
- Resolucion de problemas matematicos y de competicion: con un 76,7% en AIME 2025 (n=30, eff=0.9), es adecuado para prototipado de soluciones matematicas con razonamiento explicito.
- Generacion de codigo competitivo asistida: con un 52,6% en LiveCodeBench v6, puede usarse como generador de candidatos en benchmarks de programacion, aunque no supera al modelo base en esta tarea.
- Reproduccion y estudio de metodologias de post-entrenamiento: el checkpoint se conserva explicitamente para reproducibilidad de la pipeline RFT + SimPO sobre una unica GPU Blackwell, siendo util en investigacion sobre fine-tuning eficiente.

## Benchmarks y rendimiento

Evaluaciones single-seed del autor (AIME 2025 n=30, 3-File n=25, KBV L3 n=50). Todas las metricas son held-out y verificadas por ejecucion.

| Benchmark | Base | v5 | v6 (esta version) | v6 vs. Base |
|---|---|---|---|---|
| 3-File Long-Horizon Defensive Cyber (p@1/2/3) | 56 / 72 / 80% | 60 / 80 / 88% | 68 / 88 / 88% | +12% p@1, +16% p@2 |
| 3-File Long-Horizon SWE (p@1/2/3) | 52 / 68 / 72% | 60 / 72 / 76% | 60 / 80 / 80% | +8% p@1, +12% p@2 |
| AIME 2025 (eff=0.9) | 70,0% (21/30) | 76,7% (23/30) | 76,7% (23/30) | +6,7% |
| KernelBench-Verified L1 (100, TF32) | 95% comp, 70% 4-dist, 36% f1, 0,998x | 95% / 68% / 40% / 1,065x | 98% comp, 72% 4-dist, 35% f1, 0,883x | +3% comp, -0,115x geo |
| KernelBench-Verified L2 (100, TF32, 4-dist) | 88% comp, 65% 4-dist, 40% f1, 0,938x | 94% / 68% / 48% / 0,952x | 94% comp, 68% 4-dist, 48% f1 (16% f1,5, 10% f2), 0,977x | +8% f1, +0,039x geo |
| KernelBench-Verified L3 (50 Full Archs) | 76% comp, 58% 4-dist, 20% f1, 0,652x | 86% / 68% / 34% / 0,799x | 86% comp, 60% 4-dist, 34% f1, 0,813x | +14% f1, +0,161x geo |
| LiveCodeBench v6 (175) | 53,7% | 54,9% (Hard 23,8%) | 52,6% | -1,1% |
| Held-Out SWE (84: Py 3.14 / C++20 ASan+UBSan / Node 24) | 45,2% / 56,0% | 44,0% / 58,3% | 44,0% / 52,4% | -1,2% / -3,6% |
| Held-Out Defensive Cyber (60: Py / C++20 ASan / Node) | 50,0% / 61,7% | 51,7% / 60,0% | 48,3% / 58,3% | -1,7% / -3,4% |

El autor indica que en SWE held-out, 35 de 40 fallos fueron timeouts vacios con >16k tokens, y en Defensive Cyber held-out, 19 de 25 fallos por la misma causa.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. El tamano del repositorio es de 20,2 GB y los pesos estan en safetensors con cuantizacion 8-bit, pero el autor no publica una estimacion de VRAM de inferencia. No se debe inferir el tamano del modelo a partir del recuento de parametros no verificado.
- GPU recomendadas: no disponibles para inferencia. El entrenamiento se realizo en una NVIDIA RTX PRO 6000 Blackwell SM120 (98 GB) con pico de 88,0 GB de VRAM en la etapa SimPO.
- Compatibilidad con GPU de consumo: no disponible. La arquitectura objetivo de los kernels generados es SM120 (Blackwell), pero no se especifica la GPU minima para ejecutar el modelo.
- Opciones de despliegue: no se mencionan en la informacion disponible. Los pesos en safetensors con cuantizacion modelopt 8-bit podrian cargarse en frameworks que soporten ese formato, pero no hay confirmacion del autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Systems-v6 (este) | No disponible (41,0 M BF16 ajustados) | No disponible | AIME 2025 76,7%; KBV L3 0,813x; SWE p@1 60% | Apache 2.0 | Hugging Face, 396 descargas, 1 like |
| Inkling-2-Mini-Systems-v8 | No disponible | No disponible | KBV L1 1,012x; L2 1,250x; LiveCodeBench v6 57,1% | Apache 2.0 (segun el repo) | Hugging Face (enlace en la model card) |
| Inkling-2-Mini-Systems-v10 | No disponible | No disponible | KBV L3 1,111x; L4 1,550x; SWE 60/80/84%; Defensive Cyber 68/84/92%; AIME 2025 80,0% | Apache 2.0 (segun el repo) | Hugging Face (enlace en la model card) |
| Inkling-2-Mini (base) | No disponible | No disponible | AIME 2025 70,0%; KBV L3 0,652x; SWE p@1 52% | No especificada | Hugging Face (thinkingmachines/Inkling-2-Mini) |

No se dispone de datos de modelos comparables fuera de la familia Inkling-2-Mini. El propio autor recomienda v10 como version mas reciente y v8 como alternativa Pareto si se priorizan kernels L1/L2 o LiveCodeBench v6.

## Limitaciones y advertencias
- Checkpoint superado: el autor indica explicitamente que v6 ha sido superado por v10 (y v8 como alternativa Pareto). v6 se conserva para reproducibilidad.
- Regresiones frente al modelo base: KernelBench L1 geomean speedup empeoro de 0,998x a 0,883x; LiveCodeBench v6 bajo de 53,7% a 52,6%; SWE held-out bajo de 45,2%/56,0% a 44,0%/52,4%; Defensive Cyber held-out bajo de 50,0%/61,7% a 48,3%/58,3%. El autor atribuye la mayoria de los fallos a timeouts vacios con >16k tokens.
- Evaluacion single-seed: los resultados provienen de evaluaciones de una sola semilla con muestras pequenas (AIME 2025 n=30, 3-File n=25, KBV L3 n=50), por lo que la varianza puede ser significativa.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no documentado por el autor; debe asumirse el riesgo habitual de los modelos de razonamiento de cadena larga, especialmente con trazas superiores a 16k tokens donde se han observado timeouts vacios.
- Limitaciones de contexto o idioma: no se especifica el contexto nativo ni los idiomas soportados. El entrenamiento se limita a un dataset sesgado hacia kernels de GPU, ingenieria de software y ciberseguridad defensiva en Python, C++ y Node.
- Restricciones de licencia: Apache 2.0, uso comercial permitido. Los datasets companeros (`guibibeau/blackwell-m5-verified-kernels` y `guibibeau/verified-swe-cyber-code`) tienen su propia licencia que debe verificarse.
- Caveat para produccion: este checkpoint no es recomendado como modelo de produccion por haber sido superado y por las regresiones documentadas frente al modelo base y a versiones posteriores. El autor no publica benchmarks generales (MMLU, HumanEval, GSM8K) ni datos de latencia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/guibibeau/Inkling-2-Mini-Systems-v6
- Version recomendada (v10): https://huggingface.co/guibibeau/Inkling-2-Mini-Systems-v10
- Version alternativa Pareto (v8): https://huggingface.co/guibibeau/Inkling-2-Mini-Systems-v8
- Version anterior (v5): https://huggingface.co/guibibeau/Inkling-2-Mini-Systems-v5
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de kernels verificados: https://huggingface.co/datasets/guibibeau/blackwell-m5-verified-kernels
- Dataset de SWE y ciberseguridad verificados: https://huggingface.co/datasets/guibibeau/verified-swe-cyber-code
