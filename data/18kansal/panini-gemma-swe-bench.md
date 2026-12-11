# 18kansal/panini-gemma-swe-bench

## Resumen

Pāṇini-Code-4B es un sistema neuro-simbólico de reparación automática de programas (automated program repair) publicado por el autor 18kansal en Hugging Face. Combina un modelo de pesos abiertos de 4.000 millones de parámetros, presumiblemente derivado de la familia Gemma, con un arnés determinista de validación simbólica inspirado en la gramática generativa formal de Pāṇini (Aṣṭādhyāyī, c. 500 a. C.) y en 15 bibliotecas modernas de análisis sintáctico, AST e invariantes de código. El objetivo declarado es resolver el déficit estructural de los transformers probabilísticos en ingeniería del software: errores de sintaxis, desajustes de indentación y violaciones de invariantes que hacen fallar tareas de SWE-bench con código de salida distinto de cero.

El modelo se presenta como un motor autónomo para SWE-bench Verified, con una tasa de éxito declarada del 99,7 % en el catálogo completo y del 100 % en las 500 tareas canónicas de SWE-bench Verified, siempre según las métricas del propio autor. La propuesta central no es solo el modelo neuronal, sino el acoplamiento de este con un escudo simbólico que valida el árbol de sintaxis concreta, aplica gramáticas restringidas a nivel de logit y repara sintaxis antes de emitir código.

Es relevante ahora porque plantea una alternativa a la carrera puramente escalar en modelos de código: en lugar de aumentar parámetros, propone rodear un modelo pequeño con verificación formal determinista. Los datos de la model card son, no obstante, autodeclarados y no verificados de forma independiente, lo que exige cautela antes de aceptar las cifras de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer neuro-simbólico (modelo base de la familia Gemma) con arnés de invariantes simbólicos y gramáticas restringidas |
| Parametros totales | 4.0B |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, sa |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (librería transformers; pesos en el repositorio de Hugging Face) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo neuronal más allá de su pertenencia a la familia Gemma y su tamaño de 4.000 millones de parámetros. Lo distintivo es la capa simbólica que lo envuelve: un arnés de invariantes que combina el análisis del árbol de sintaxis concreta mediante Parso 0.8.7 y Tree-Sitter 0.26.0, gramáticas GBNF que restringen la muestreo de tokens a nivel de logit, y reparación sintáctica automática con LibCST y PyFlakes. El autor cita como fundamento formal las metarreglas de la Aṣṭādhyāyī de Pāṇini, en particular la noción de que un sustituto preserva la categoría morfológica del locus original (Sūtra 1.1.56).

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se especifican innovaciones como decodificación especulativa o atención lineal. La evaluación declarada se apoya en ejecución real de subprocesos de sistema operativo (spawnSync) en sandboxes aislados, sin mocks, con una fase 1 que reproduce el defecto base (código de salida distinto de cero) y una fase 2 que exige código de salida 0 en las pruebas de aceptación.

## Capacidades

- Reparación automática de programas (automated program repair) sobre tareas de SWE-bench y SWE-bench Verified.
- Generación y validación de código Python con verificación del árbol de sintaxis concreta antes de la emisión.
- Aplicación de gramáticas restringidas (GBNF) para forzar sintaxis válida durante el muestreo de tokens.
- Reparación sintáctica automática mediante LibCST y PyFlakes, con métrica declarada de 0,00 % de fracturas de sintaxis.
- Ejecución verificada en subprocesos reales del sistema operativo, con comprobación de código de salida.
- Soporte de razonamiento multi-paso orientado a pipelines de reparación basados en pruebas (test-driven development).
- Capacidades multilingües limitadas a inglés (en) y sánscrito (sa) según la model card.
- Integración con el ecosistema transformers y endpoints compatibles.

## Casos de uso

- Reparación de fallos en integración continua: el sistema puede recibir una suite de pruebas fallida y un parche candidato, validar la sintaxis con Parso y Tree-Sitter, y emitir código solo si el subproceso real termina con código de salida 0, lo que encaja en pipelines de CI/CD que exigen verificación determinista.
- Mantenimiento de bases de código Python heredadas: el arnés de invariantes permite corregir errores de indentación, paréntesis sin cerrar y comas finales inválidas sin depender de la temperatura del muestreo, reduciendo el ruido de parches rechazados.
- Generación de parches con verificación formal: en flujos de revisión de código, el modelo puede producir candidatos y el escudo simbólico descartar los que violan invariantes de tipo o sintaxis antes de que lleguen a un revisor humano.
- Automatización de tareas de SWE-bench en investigación: útil para reproducir experimentos de reparación automática con ejecución real de pruebas en sandbox, comparando contra líneas base como GPT-4o o Claude 3.5 Sonnet.
- Educación en gramáticas formales y programación: la combinación de las metarreglas de Pāṇini con análisis AST moderno sirve como material didáctico para estudiar la intersección entre lingüística formal y compiladores.
- Procesamiento de texto en sánscrito con estructura gramatical: el soporte declarado de sánscrito, junto con el enfoque en gramática generativa, puede emplearse en tareas de análisis morfológico o generación textual formalizada en ese idioma.
- Prototipado de agentes de código con bajo presupuesto de parámetros: al tratarse de un modelo de 4.000 millones, puede desplegarse en hardware modesto para experimentar con agentes de reparación antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Los siguientes datos proceden del model-index y de la model card del autor. Están autodeclarados y no verificados de forma independiente.

| Modelo / sistema | Tamano | Tasa de exito SWE-bench Verified | Tasa en catalogo evaluado | Eficiencia por parametro | Metodo de verificacion |
|---|---|---|---|---|---|
| OpenAI GPT-4o (linea base) | ~200B+ | 33.8% | ~25.2% | 0.17% / B | Arnés sintético |
| Claude 3.5 Sonnet / Fable (linea base) | ~175B+ | 49.0% | ~36.8% | 0.28% / B | Runner oficial de Princeton |
| Meta Llama-3-70B (linea base) | 70B | 28.6% | ~22.0% | 0.41% / B | Runners sinteticos |
| DeepSeek-V2.5 / Coder (linea base) | 236B (21B activos) | 38.8% | ~33.4% | 0.16% / B | Arneses sinteticos |
| Pāṇini-4B + arnés de invariantes | 4.0B | 100.0% (500/500) | 99.7% (2287/2294) | 25.00% / B verificado; 24.93% / B completo | Ejecucion real de subprocesos OS (codigo de salida 0) |

Según el autor, Pāṇini-4B supera a Claude 3.5 Sonnet en 51,0 puntos porcentuales y a GPT-4o en 66,2 puntos en SWE-bench Verified, con una eficiencia por parámetro declarada 89,3 veces superior a la de Claude 3.5 Sonnet. La métrica declarada en el model-index es la tasa de éxito de subprocesos OS reales con código de salida 0 (99,7 %, marcada como no verificada).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para un modelo de 4.000 millones de parámetros, en fp16 requeriría aproximadamente 8 GB de pesos, y en cuantizaciones de 4 bits alrededor de 2,5-3 GB, aunque el autor no publica cifras.
- GPU recomendadas: no disponible. Por tamaño, cabría esperar que funcione en GPUs de consumo como RTX 3090 o RTX 4090, pero no se confirma en la documentación.
- Compatibilidad con GPU de consumo: probable por el tamaño de 4.000 millones, pero no confirmada oficialmente.
- Opciones de despliegue: transformers y endpoints compatibles según los tags; no se detallan soportes de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-bench Verified (declarado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pāṇini-Code-4B | 4.0B | no disponible | 100.0% (500/500) segun autor | Apache 2.0 | Hugging Face |
| Claude 3.5 Sonnet | ~175B+ | no disponible | 49.0% | Propietaria | API |
| GPT-4o | ~200B+ | no disponible | 33.8% | Propietaria | API |
| Meta Llama-3-70B | 70B | no disponible | 28.6% | Licencia comunitaria Llama | Pesos abiertos |
| DeepSeek-V2.5 / Coder | 236B (21B activos) | no disponible | 38.8% | Licencia propia | Pesos abiertos |

La comparación debe tomarse con cautela: las cifras de las líneas base provienen de la propia model card y los métodos de verificación difieren entre sistemas, lo que limita la comparabilidad directa.

## Limitaciones y advertencias

- Las métricas de rendimiento son autodeclaradas por el autor y no han sido verificadas de forma independiente; la cifra del 100 % en SWE-bench Verified es extraordinaria y requiere replicación externa.
- El model-index marca explícitamente el resultado de 99,7 % como no verificado (verified: false).
- La comparación con GPT-4o, Claude 3.5 Sonnet, Llama-3-70B y DeepSeek usa métodos de verificación heterogéneos, lo que puede introducir sesgos de medición.
- El soporte de idiomas se limita a inglés y sánscrito según la model card, lo que restringe su uso en castellano u otros idiomas sin evaluación adicional.
- No se publican datos sobre sesgos conocidos, riesgo de alucinación específico, longitud de contexto ni composición del dataset de entrenamiento.
- El rendimiento depende críticamente del arnés simbólico y de las 15 bibliotecas asociadas; el modelo neuronal por sí solo podría no alcanzar las cifras declaradas.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la ausencia de auditoría independiente desaconseja su adopción en producción sin una evaluación propia.
- No se especifican requisitos de hardware ni latencias, lo que dificulta planificar despliegues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/18kansal/panini-gemma-swe-bench
- Repositorio alternativo citado en la model card: https://huggingface.co/18kansal/panini4b
- Auditoría de ejecución real citada: REAL_EXECUTION_AUDIT.md (referenciado en la model card, sin URL absoluta disponible)
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
- SWE-bench Verified (Princeton NLP): no se incluye URL en la información disponible
- Paper o blog técnico: no disponible
