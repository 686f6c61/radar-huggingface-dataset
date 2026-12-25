# moinonin/roso-0.5b

## Resumen

Roso-0.5B es un modelo de lenguaje de 494 millones de parámetros desarrollado por Karakana Labs (usuario `moinonin` en Hugging Face) como estudiante destilado de `Qwen/Qwen2.5-Coder-0.5B-Instruct`. Su propósito específico es emitir llamadas a herramientas del ecosistema Rosolver (RSRC) para análisis dimensional y formulación científica, es decir, tareas de razonamiento científico simbólico y uso de herramientas verificadas.

Se distribuye como checkpoint fusionado ("merged-weights") sin adaptador LoRA ni política auxiliar en inferencia, bajo licencia Apache 2.0 y con pesos en formato safetensors. Su relevancia radica en demostrar que un modelo de tamaño sub-1B puede alcanzar tasas de éxito verificadas muy altas en dominios científicos acotados (99,2 % en el conjunto simbólico de retención y 88,3 % en el conjunto agéntico de retención), lo que lo hace interesante para despliegues locales, entornos con recursos limitados y pipelines de verificación formal.

El modelo está orientado al inglés y no dispone de ventana de contexto documentada en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2, derivado de Qwen2.5-Coder-0.5B-Instruct) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Roso-0.5B es un estudiante destilado y fusionado a partir de `Qwen/Qwen2.5-Coder-0.5B-Instruct`. La arquitectura subyacente es la de Qwen2 (transformer denso) con 494.032.768 parámetros codificados en los metadatos del Hub. Al tratarse de una fusión de pesos ("standalone merged-weights release `roso-0.5b-0.1.0`"), en inferencia no requiere adaptador LoRA ni una "System One policy" adicional: el checkpoint se carga directamente con `transformers`.

El entrenamiento combina destilación desde el modelo base con una especialización en la emisión de llamadas de herramienta del ecosistema Rosolver (RSRC) para formulación y análisis dimensional. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO; esos datos figuran como no disponibles. Sí se documenta la inclusión de un `scorecard.json` con hashes SHA-256 por artefacto de evaluación, lo que permite reproducir de forma determinista cada medición sobre las mismas entradas.

## Capacidades

- Generación de texto conversacional en inglés con salida estructurada orientada a llamadas de herramienta de Rosolver.
- Razonamiento científico simbólico y análisis dimensional en dominios como mecánica, termodinámica, electromagnetismo, química, circuitos, acústica, biología, sistemas dinámicos, mecánica de fluidos, cálculo, economía, finanzas, banca y ciencias actuariales.
- Uso de herramientas verificadas mediante el protocolo RSRC/Rosolver con artefactos comprobables.
- Resolución de problemas de formulación ("Level-C observation-free") con aceptación dimensional y estructural.
- Soporte de conversación multi-turno (etiqueta `conversational`).
- Capacidades multilingües: limitadas al inglés; no hay evidencia de otros idiomas.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think no mencionadas en la model card).

## Casos de uso

- Asistencia a estudiantes de ingeniería en análisis dimensional: el modelo emite llamadas a Rosolver para comprobar ecuaciones de mecánica, termodinámica o electromagnetismo y verificar consistencia dimensional antes de devolver la formulación.
- Generación de código o expresiones simbólicas para cuadernos de cálculo científico: integrado en un entorno que interpreta las llamadas a herramientas, produce ecuaciones verificadas para circuitos o sistemas dinámicos.
- Pipelines de verificación formal en investigación: al contar con artefactos deterministas con hash SHA-256, se puede usar como validador barato de formulaciones antes de pasar a un modelo mayor.
- Despliegue en entornos con recursos muy limitados (edge, portátil, contenedor pequeño): con 494M parámetros cabe en GPUs de consumo modesta y permite ejecutar el flujo científico sin conexión a servicios en la nube.
- Prototipado de agentes científicos multi-paso: el modelo actúa como capa de emisión de tool calls dentro de un agente mayor que orquesta el Solver, aprovechando la tasa de éxito del 88,3 % en el conjunto agéntico de retención.
- Educación y tutoría en áreas cuantitativas (banca, finanzas, actuarial): usando las tasas del 80–90 % documentadas en los conjuntos Level-C, puede servir de primer filtro para problemas formulados en esos dominios.
- Evaluación comparativa de técnicas de destilación: al ser un estudiante documentado con scorecard reproducible, sirve como referencia experimental para medir el efecto de la destilación en modelos de 0,5B.

## Benchmarks y rendimiento

Resultados publicados en la model card (protocolos independientes; no agregados en una única métrica):

| Conjunto | Dominio / campo | n | Aceptados | Tasa |
|---|---|---:|---:|---:|
| Gate 4 agéntico (retención) | total | 120 | 106 | 88,3 % |
| Gate 3 agéntico (test sellado) | total | 125 | 60 | 48,0 % |
| Level-C observation-free (extendido) | total | 20 | 16 | 80,0 % |
| Level-C bio/quantum | total | 20 | 18 | 90,0 % |
| Level-C business/econ/fin/actuarial | total | 40 | 35 | 87,5 % |
| Symbolic holdout v1 | total | 120 | 119 | 99,2 % |

Desglose parcial por campo:

| Conjunto | Campo | n | Aceptados | Tasa |
|---|---|---:|---:|---:|
| Gate 4 | química | 10 | 10 | 100,0 % |
| Gate 4 | sistemas dinámicos | 10 | 10 | 100,0 % |
| Gate 4 | electromagnetismo | 30 | 20 | 66,7 % |
| Gate 4 | cálculo | 10 | 6 | 60,0 % |
| Gate 3 | sistemas dinámicos | 30 | 30 | 100,0 % |
| Gate 3 | mecánica | 30 | 30 | 100,0 % |
| Gate 3 | mecánica de fluidos | 30 | 0 | 0,0 % |
| Gate 3 | termodinámica | 35 | 0 | 0,0 % |
| Symbolic v1 | circuitos | 20 | 20 | 100,0 % |
| Symbolic v1 | termodinámica | 30 | 30 | 100,0 % |
| Symbolic v1 | mecánica | 20 | 20 | 100,0 % |
| Symbolic v1 | mecánica cuántica | 10 | 9 | 90,0 % |

Nota metodológica del autor: los conjuntos son protocolos separados y nunca se agregan en un único número; la aceptación en Level-C es dimensional/estructural, no de verificación exacta de leyes físicas. Los controles subdeterminados cuentan como "inconcluso" y se incluyen en sus denominadores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como dato oficial; por el tamaño de 494M parámetros y el repo de 1,0 GB, una estimación razonable es ~1 GB en fp16/BF16 y algo menos en cuantizaciones de 8 o 4 bits (sin cifras oficiales).
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU con ≥ 2 GB de VRAM es candidata.
- Cabe en GPU de consumo: sí, esperable en tarjetas tipo GTX 1650/RTX 3050 con 4 GB o superiores; también en Apple Silicon vía MPS (la model card menciona un subconjunto de humo de 12 ítems ejecutado en MPS).
- Opciones de despliegue: `transformers` (librería declarada), además de compatibilidad con text-generation-inference y endpoints (etiquetas del Hub). vLLM, llama.cpp u Ollama no están confirmados por el autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---:|---|---|---|---|
| Roso-0.5B | 494M | no disponible | Apache 2.0 | Destilado para razonamiento científico y tool use en Rosolver | Hugging Face `moinonin/roso-0.5b` |
| Qwen2.5-Coder-0.5B-Instruct | ~494M | no disponible en la información | Apache 2.0 | Modelo base general de código e instrucciones | Hugging Face `Qwen/Qwen2.5-Coder-0.5B-Instruct` |
| Otros destilados científicos < 1B | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base es el punto de comparación natural: Roso-0.5B lo especializa en emisión de llamadas de herramienta para razonamiento científico verificable. No se proporcionan datos de benchmark del modelo base en la información disponible, por lo que no se puede cuantificar la mejora en dominios externos al ecosistema Rosolver.

## Limitaciones y advertencias

- El conjunto sellado Gate 3 muestra un rendimiento del 48,0 % (60/125), con 0 % en mecánica de fluidos y 0 % en termodinámica: la generalización fuera del conjunto de retención es limitada y muy dependiente del dominio.
- El campo de cálculo en Gate 4 solo alcanza el 60 % y el de electromagnetismo el 66,7 %, lo que indica fragilidad en dominios concretos.
- La evaluación publicada está orientada al ecosistema Rosolver/RSRC; no se han publicado resultados en benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.
- La "aceptación" en Level-C es dimensional y estructural, no verificación exacta de leyes; no debe confundirse con corrección física.
- Los resultados de cada conjunto no deben agregarse en un único número; el autor lo advierte explícitamente.
- Solo soporta inglés; no hay evidencia de cobertura multilingüe.
- Riesgo de alucinación en formulaciones fuera de los dominios evaluados; la model card también señala que un resultado inconcluso en un caso bien planteado se reporta como fallo del modelo.
- La licencia Apache 2.0 permite uso comercial con atribución y aviso de cambios; conviene revisar la documentación del proyecto RSRC para dependencias adicionales (protocolo Rosolver).

## Enlaces

- Hugging Face: https://huggingface.co/moinonin/roso-0.5b
- Proyecto RSRC / Rosolver (GitHub): https://github.com/moinonin/rsrc
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
