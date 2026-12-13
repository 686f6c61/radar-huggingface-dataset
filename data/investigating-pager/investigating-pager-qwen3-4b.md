# investigating-pager/investigating-pager-qwen3-4b

## Resumen

Investigating Pager (Qwen3-4B, v5b) es un ajuste fino supervisado (SFT) del modelo Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario investigating-pager para la competición White Circle Halo, en la pista `ft-hf`. El modelo está especializado en una tarea muy concreta: la investigación de incidentes en sistemas distribuidos mediante el uso de herramientas y el razonamiento multi-paso con presupuesto acotado.

El modelo recibe un incidente y debe investigarlo invocando cuatro herramientas (`read_logs`, `read_metrics`, `read_events`, `list_dependencies`) dentro de un límite de 8 llamadas y 12 turnos. A continuación responde con el par `service|fault` y cita los identificadores de las líneas de log que respaldan su conclusión. Es, por tanto, un modelo orientado a agentes de respuesta a incidentes y análisis de causa raíz, no un modelo de propósito general.

Con 4.022.468.096 parámetros y una licencia Apache-2.0, el modelo parte de una base de 4B de Qwen3 y se distribuye en formato safetensors con el adaptador LoRA ya fusionado en los pesos. Su relevancia radica en el salto de rendimiento frente al modelo base en tareas de diagnóstico fundamentado, aunque con matices importantes sobre su generalización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), ajuste fino LoRA SFT fusionado |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3-4B-Instruct-2507, un transformer de 4B de parámetros de la familia Qwen3. Sobre esta base se aplicó un ajuste fino supervisado con LoRA en el entorno Halo, ejecutado en una única GPU H100 en Modal durante 726 segundos, con una pérdida final de entrenamiento de 0,330. El adaptador LoRA resultante se fusionó en los pesos publicados, de modo que el repositorio contiene un modelo monolítico listo para inferencia.

Los datos de entrenamiento provienen del dataset investigating-pager/investigating-pager-sft-v5b, compuesto por 1.740 filas. La model card indica que la tarjeta del dataset detalla las fuentes y licencias, e incluye 95 filas derivadas de telemetría de OpenRCA, con licencia CC BY-NC 4.0. La selección del checkpoint se realizó exclusivamente sobre particiones de validación, eligiendo entre dos candidatos. No se documentan innovaciones arquitectónicas adicionales más allá del ajuste fino y la fusión del adaptador.

## Capacidades

- Investigación de incidentes mediante tool calling con cuatro herramientas específicas: `read_logs`, `read_metrics`, `read_events` y `list_dependencies`.
- Razonamiento multi-paso con presupuesto acotado: máximo de 8 llamadas a herramientas y 12 turnos por incidente.
- Diagnóstico de causa raíz con respuesta en formato `service|fault`.
- Citación de evidencia: el modelo cita los identificadores de las líneas de log que respaldan su respuesta (grounded-correct).
- Capacidad de operar sobre sistemas no vistos en entrenamiento, con rendimiento limitado (ver benchmarks).
- Idioma: únicamente inglés.
- No se documentan capacidades de visión, audio, matemáticas avanzadas ni generación de código general.

## Casos de uso

- Triaje automatizado de incidentes en producción: el modelo recibe una alerta, consulta logs, métricas, eventos y dependencias dentro de su presupuesto de 8 llamadas y devuelve el servicio afectado y la familia de fallo, lo que permite enrutar el incidente al equipo correcto sin intervención humana inicial.
- Análisis de causa raíz asistido: integrado en un pipeline de post-mortem, el modelo genera una hipótesis de causa raíz citando las líneas de log concretas que la respaldan, lo que facilita la revisión por parte de ingenieros de guardia.
- Enriquecimiento de alertas: dado un evento de monitorización, el modelo produce un diagnóstico estructurado `service|fault` que puede adjuntarse automáticamente a la alerta en herramientas como PagerDuty u Opsgenie.
- Detección de fallos a nivel de nodo: según los resultados en OpenRCA Market, el modelo es especialmente eficaz en fallos de host (75 de 153 episodios correctos), por lo que encaja en escenarios de diagnóstico de infraestructura a nivel de máquina.
- Automatización de runbooks de diagnóstico: el modelo puede sustituir pasos manuales repetitivos de consulta de logs y métricas en procedimientos operativos, reduciendo el tiempo medio de resolución.
- Evaluación y formación de equipos SRE: al generar diagnósticos fundamentados y citar evidencia, puede usarse como herramienta de apoyo en simulacros de incidentes y en la formación de ingenieros junior.

## Benchmarks y rendimiento

Resultados con temperatura 0,7, top_p 0,8, top_k 20 y 1.024 tokens nuevos; medias sobre 3 semillas. Grounded-correct significa que la respuesta es correcta y las líneas citadas la demuestran.

| Evaluación | Qwen3-4B base | Este modelo |
|---|---:|---:|
| Incidentes de test simulados (100), grounded-correct | 1,7% | 90,7% |
| Incidentes heldout simulados (500), familias de fallo no vistas en entrenamiento, grounded-correct | 1,9% | 48,1% |
| Incidentes escritos a mano (30), grounded-correct | 3,3% | 82,2% |
| OpenRCA Market, sistema real no visto (294 episodios), componente raíz correcto | 8 / 294 | 75 / 294 |

Notas de la model card: en los incidentes escritos a mano este modelo rinde por debajo del checkpoint anterior v3 (82,2% frente a 95,6%). En OpenRCA Market, todas las respuestas correctas son fallos a nivel de nodo (75 de 153 episodios de host, 0 de 141 episodios de pod). La configuración de OpenRCA es una variante guiada (ventana de media hora, línea de resumen y lista de causas posibles) y no es comparable con la tabla oficial de OpenRCA.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4B de parámetros, en fp16 requiere aproximadamente 8 GB de pesos, y en cuantizaciones de 8 o 4 bits cabría en GPUs de consumo con 8-16 GB, aunque el autor no publica cifras.
- GPU recomendadas: el entrenamiento se realizó en una H100; para inferencia no se especifican GPUs concretas.
- Cabe en GPU de consumo: probablemente sí para cuantizaciones bajas, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: no se documentan (vLLM, llama.cpp, Ollama, TGI u otras).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Investigating Pager (Qwen3-4B, v5b) | 4,02B | no disponible | 90,7% grounded-correct en test simulado | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | 1,7% grounded-correct en test simulado | Apache-2.0 | Hugging Face |
| Checkpoint anterior v3 (Investigating Pager) | no disponible | no disponible | 95,6% en incidentes escritos a mano | no disponible | no disponible |

No se dispone de información sobre otros modelos especializados en respuesta a incidentes comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Generalización limitada: en incidentes con familias de fallo no vistas en entrenamiento el rendimiento cae al 48,1%, frente al 90,7% en el conjunto de test simulado.
- Sesgo hacia fallos a nivel de nodo: en OpenRCA Market no acierta ningún episodio a nivel de pod (0 de 141), lo que limita su uso en diagnósticos de contenedores o servicios.
- Regresión respecto a v3: en incidentes escritos a mano rinde peor que el checkpoint anterior (82,2% frente a 95,6%).
- Idioma: solo inglés; no soporta castellano ni otros idiomas.
- Riesgo de alucinación: aunque el modelo cita evidencia, no se documentan mecanismos de verificación de que las líneas citadas existan realmente en los logs proporcionados.
- Restricciones de licencia: los pesos son Apache-2.0, pero los datos de entrenamiento incluyen 95 filas derivadas de OpenRCA con licencia CC BY-NC 4.0, lo que puede afectar a usos comerciales; debe revisarse la tarjeta del dataset.
- Presupuesto acotado: diseñado para 8 llamadas y 12 turnos; su comportamiento fuera de ese régimen no está documentado.
- Sin datos de cuantización ni de despliegue: no se publican instrucciones ni formatos alternativos a safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/investigating-pager/investigating-pager-qwen3-4b
- Dataset de entrenamiento: https://huggingface.co/datasets/investigating-pager/investigating-pager-sft-v5b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
