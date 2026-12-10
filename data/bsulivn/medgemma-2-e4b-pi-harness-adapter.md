# bsulivn/medgemma-2-E4B-pi-harness-adapter

## Resumen

MedGemma 2 E4B Pi Harness Adapter es un adaptador LoRA publicado por el usuario bsulivn sobre el modelo base google/medgemma-2-E4B-it, un modelo médico multimodal de Google (familia Gemma 4) con torres de visión y audio. El adaptador no modifica el conocimiento clínico del modelo base: su objetivo es enseñarle a operar dentro del harness del agente de programación Pi (paquete @earendil-works/pi-coding-agent v1.5.2), que expone herramientas integradas de lectura, escritura, edición de ficheros y ejecución de shell (read/bash/edit/write).

El problema que aborda es la brecha entre un modelo médico capaz de razonar sobre casos clínicos y un agente capaz de ejecutar tareas estructuradas sobre registros FHIR (por ejemplo, consultar laboratorios en ventanas de 24 horas, aplicar guardarraíles condicionales de magnesio o analizar tendencias de glucosa) invocando herramientas de forma fiable. El adaptador se entrenó localmente en un Apple M4 Pro de 48 GB con mlx-lm sobre 328 trayectorias verificadas sin fuga de datos, y se distribuye tanto en pesos PEFT estándar como en pesos MLX nativos para Apple Silicon.

Es relevante ahora porque demuestra un flujo de trabajo completo de ajuste fino de agentes en hardware de consumo, con evaluación controlada frente a un techo no adaptado de 12K tokens y pruebas de olvido catastrófico. El repositorio es pequeño (0,6 GB) y acumula 48 descargas y 3 likes en el momento de la consulta. La licencia es la de Google Health AI Developer Foundations (HAI-DEF), no una licencia open source permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only multimodal (familia Gemma 4) con torres de vision y audio congeladas |
| Parametros totales | No disponible para el modelo base; adaptador con 69,76 M de parametros entrenables (0,94 % del total) |
| Parametros activos | No disponible (el modelo base E4B sugiere arquitectura con parametros efectivos, pero no se detalla en la informacion proporcionada) |
| Longitud de contexto | No disponible de forma explicita; la evaluacion usa una ventana de 12K tokens como techo controlado |
| Tipos de cuantizacion | Pesos base en 8-bit MLX (nativ-community/medgemma-2-E4B-it-8bit); adaptador en safetensors PEFT y MLX nativo |
| Idiomas soportados | Ingles (en) |
| Licencia | health-ai-developer-foundations (HAI-DEF, terminos de Google) |
| Formato de pesos | safetensors (PEFT) y pesos MLX nativos en el subdirectorio mlx/ |

## Arquitectura y entrenamiento

El adaptador aplica LoRA con r=32, lora_alpha=64 (escala 2,0) y dropout 0,05 sobre las proyecciones q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj de las 42 capas del decoder de texto. Las torres de visión y audio del modelo base permanecen congeladas, de modo que el ajuste solo afecta a la generación de texto y a la emisión de llamadas a herramientas. El modelo base emplea el parser de tool-calls gemma4 integrado en mlx-lm.

El entrenamiento se realizó con mlx_lm.lora durante 180 iteraciones, con tamaño de lote efectivo 4, sobre un conjunto de 328 ejemplos de entrenamiento y 37 de validación agrupados por tarea y sin fuga hacia el conjunto de test. La composición es: 108 trayectorias Pi verificadas del split de entrenamiento de MedCalc-Bench-Verified (muestreo por rechazo, enfoque Python-first, con 2 notas PMC solapadas con el test oficial detectadas y excluidas), 76 tareas FHIR sintéticas disjuntas con pacientes SYN1xxxx que cubren los 10 arquetipos de MedAgentBench, y 35 ejemplos de preservación de MedQA generados on-policy por el propio E4B. El enmascaramiento de pérdida se aplicó solo a los turnos del asistente, incluyendo las etiquetas think de Gemma 4 y las llamadas a herramientas, con verificación token a token y cero discrepancias de máscara.

## Capacidades

- Generación de texto y razonamiento clínico cerrado sobre el modelo base MedGemma 2 E4B.
- Ejecución de tareas agénticas sobre FHIR mediante las herramientas read, bash, edit y write del harness Pi.
- Emisión estructurada de llamadas a herramientas con parser gemma4, sin errores de parseo JSON registrados en la evaluación.
- Soporte de razonamiento multi-paso con etiquetas think de Gemma 4 y finalización explícita mediante FINISH([...]).
- Capacidades multimodales heredadas del modelo base (visión y audio), aunque no se documenta su uso en la evaluación del adaptador.
- Preservación del conocimiento médico de libro cerrado (MedQA y PubMedQA) gracias a los ejemplos de retención on-policy.
- Capacidad de cálculo clínico mediante ejecución de código Python dentro del harness (enfoque Python-first en las trayectorias de MedCalc).
- Idioma: únicamente inglés.

## Casos de uso

- Automatización de consultas FHIR en entornos de investigación: el adaptador puede encadenar lecturas de recursos FHIR y ejecutar comandos para extraer ventanas de laboratorio de 24 horas, un patrón en el que la evaluación muestra una mejora de 3/9 a 8/9 en la tarea task4 de MedAgentBench.
- Guardarraíles clínicos condicionales: aplicar reglas como la verificación de magnesio antes de ciertas órdenes, donde la tarea task5 alcanzó 3/3 frente al comportamiento previo del modelo base.
- Análisis de tendencias de glucosa: consultar series temporales de glucemia y resumir tendencias mediante herramientas de shell y lectura de ficheros, aprovechando el soporte de trayectorias multi-paso.
- Prototipado de agentes médicos en Apple Silicon: el subdirectorio mlx/ permite servir el adaptador con mlx_lm.server en un M4 Pro de 48 GB sin GPU dedicada, útil para investigación y demos locales.
- Evaluación de pipelines de cálculo clínico: usar el adaptador como componente de un agente que ejecuta calculadoras médicas en Python, si bien los resultados en MedCalc-Bench (48,0 %) no superan el techo no adaptado (54,0 %), por lo que es adecuado para experimentación y no para producción clínica.
- Investigación sobre olvido catastrófico: servir de referencia para estudiar cómo el SFT estático sobre tareas de agente preserva el conocimiento de libro cerrado (MedQA 61,0 %, +0,5 pp) mientras degrada ligeramente otras métricas (PubMedQA −2,5 pp).
- Desarrollo de harnesses de agentes de código aplicados a dominios regulados: reutilizar la receta de LoRA sobre las 42 capas del decoder con enmascaramiento de pérdida solo en turnos del asistente para adaptar otros modelos base a harnesses con herramientas integradas.

## Benchmarks y rendimiento

| Benchmark / guarda | Google publicado (test completo) | E4B base 4K | E4B techo 12K | E4B Pi LoRA (12K) | Delta vs techo 12K (McNemar p) | Referencia 26B-A4B 12K |
|---|---|---|---|---|---|---|
| MedAgentBench (30 tareas FHIR) | 53,3 % / 86,3 % | 16/30 (53,3 %) | 19/30 (63,3 %) | 21/30 (70,0 %) | +6,7 pp (p = 0,75; +6 / −4) | 27/30 (90,0 %) |
| MedCalc-Bench Verified (50 tareas) | 59,1 % / 72,8 % | 23/50 (46,0 %) | 27/50 (54,0 %) | 24/50 (48,0 %) | −6,0 pp (p = 0,45; +2 / −5) | 32/50 (64,0 %) |
| Agéntico combinado (80 tareas) | No disponible | 39/80 (48,8 %) | 46/80 (57,5 %) | 45/80 (56,3 %) | −1,3 pp (p = 1,00; +8 / −9) | 59/80 (73,8 %) |
| Guarda de olvido: MedQA (200) | No disponible | No disponible | 121/200 (60,5 %) | 122/200 (61,0 %) | +0,5 pp | No disponible |
| Guarda de olvido: PubMedQA (200) | No disponible | No disponible | 84/200 (42,0 %) | 79/200 (39,5 %) | −2,5 pp | No disponible |
| Alucinaciones de herramientas en chat plano (20) | No disponible | No disponible | 0/20 | 0/20 | 0 | No disponible |

Todas las ejecuciones se realizaron dentro de Pi v1.5.2 mediante mlx_lm.server (mlx-lm 0.32.2) con muestreo temp=1,0, top_p=0,95, top_k=64 y timeout de 300 segundos. En MedCalc-50, el adaptador no redujo la mediana de tokens de salida (1.776,5 frente a 1.657,0 del techo). El autor señala que un RL online con AsyncGRPO de Hugging Face probablemente mejoraría los resultados en cálculo clínico.

## Requisitos de hardware

- Entrenamiento realizado en un Apple M4 Pro con 48 GB de memoria unificada mediante mlx-lm, sin GPU dedicada.
- El repositorio del adaptador ocupa 0,6 GB; el modelo base en 8-bit MLX debe cargarse aparte, por lo que el requisito real de memoria lo determina el modelo base y no el adaptador.
- Inferencia verificada con mlx_lm.server (mlx-lm 0.32.2) en Apple Silicon; no se documentan pruebas en GPU NVIDIA.
- Despliegue posible con mlx-lm en Mac; para CUDA serían necesarias herramientas como vLLM o TGI con soporte del modelo base, aunque no se proporcionan datos de compatibilidad ni de rendimiento en esas plataformas.
- No se publican cifras de latencia ni de throughput.
- El adaptador PEFT en safetensors puede combinarse con el modelo base según el flujo estándar de PEFT, pero no se detallan requisitos de VRAM para esa configuración.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MedAgentBench | MedCalc-Bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MedGemma 2 E4B Pi Harness Adapter (este) | Adaptador de 69,76 M sobre E4B | 12K en evaluacion | 70,0 % (21/30) | 48,0 % (24/50) | HAI-DEF | Hugging Face (PEFT y MLX) |
| google/medgemma-2-E4B-it (base sin adaptar) | E4B | 12K en evaluacion | 63,3 % (19/30) | 54,0 % (27/50) | HAI-DEF | Hugging Face |
| Referencia 26B-A4B 4-bit (profesor local) | 26B (A4B) | 12K en evaluacion | 90,0 % (27/30) | 64,0 % (32/50) | No disponible | No disponible |

El adaptador mejora el uso estructurado de herramientas frente al modelo base pero no supera al profesor de 26B en ninguna de las dos tareas, y en MedCalc-Bench rinde por debajo del techo no adaptado del propio E4B.

## Limitaciones y advertencias

- No validado para diagnóstico clínico, tratamiento ni atención al paciente; el autor lo declara explícitamente como material de investigación.
- La licencia HAI-DEF de Google impone condiciones específicas de uso; no es una licencia open source permisiva y debe revisarse antes de cualquier uso comercial.
- Solo soporta inglés, lo que limita su uso en entornos clínicos hispanohablantes sin trabajo adicional.
- El SFT estático no mejoró el cálculo clínico: en MedCalc-Bench Verified el adaptador obtiene 48,0 % frente al 54,0 % del techo no adaptado, con una diferencia no significativa (p = 0,45) pero en dirección negativa.
- No redujo la verbosidad en tokens de salida en tareas de cálculo (mediana de 1.776,5 frente a 1.657,0).
- Ligera degradación en PubMedQA (−2,5 pp) respecto al techo de 12K, aunque MedQA se mantiene estable (+0,5 pp).
- El conjunto de entrenamiento es pequeño (328 ejemplos) y en gran parte sintético, con 76 tareas FHIR generadas sobre pacientes SYN1xxxx; la generalización a datos FHIR reales no está demostrada.
- Las mejoras en MedAgentBench no alcanzan significación estadística con la muestra de 30 tareas (p = 0,75).
- Riesgo de alucinación en contenido clínico inherente al modelo base, no corregido por el adaptador; las alucinaciones de herramientas en chat plano se mantienen en 0/20 en la muestra evaluada.
- No se documentan sesgos demográficos ni su comportamiento fuera de los conjuntos de evaluación empleados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bsulivn/medgemma-2-E4B-pi-harness-adapter
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Repositorio del harness Pi: https://github.com/earendil-works/pi
- Terminos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Conjunto MedCalc-Bench-Verified: https://huggingface.co/datasets/nsk7153/MedCalc-Bench-Verified
- Conjunto MedQA-USMLE-4-options: https://huggingface.co/datasets/GBaker/MedQA-USMLE-4-options
- Modelo base cuantizado en 8-bit MLX: https://huggingface.co/nativ-community/medgemma-2-E4B-it-8bit
- Documento de evaluacion del autor: https://huggingface.co/bsulivn/medgemma-2-E4B-pi-harness-adapter/blob/main/EVALUATION.md
