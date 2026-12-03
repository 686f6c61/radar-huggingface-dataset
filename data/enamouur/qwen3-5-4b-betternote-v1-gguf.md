# EnAmouur/Qwen3.5-4B-BetterNote-v1-GGUF

## Resumen

Qwen3.5-4B BetterNote v1 es un ajuste fino mediante LoRA (posteriormente fusionado) del modelo base Qwen3.5-4B, desarrollado por el usuario EnAmouur para la aplicación local BetterNote. Su propósito es convertir transcripciones de reuniones y clases en frances en resúmenes estructurados que incluyen puntos de acción, decisiones, preguntas abiertas y un glosario de términos técnicos. El modelo se distribuye cuantizado en Q4_K_M con formato GGUF, lo que reduce su huella a 2,58 GB y permite ejecutarlo íntegramente en local sin enviar datos a servicios en la nube.

El modelo resuelve un problema concreto: la summarización estructurada de actas en frances con alta fidelidad de contenido y baja tasa de falsos positivos en glosarios. Según la model card, frente al modelo de propósito general usado anteriormente, mejora el recall de contenido del 50 % al 77 %, la detección de decisiones del 78 % al 89 %, la detección de preguntas del 46 % al 75 % y reduce los términos falsos de glosario de 77 a 2 sobre un benchmark de transcripciones reales.

Con 4.326.350.848 parámetros totales y licencia Apache 2.0, heredada del modelo base, es relevante para desarrolladores que necesiten un componente de summarización de actas en frances ejecutable en hardware de consumo (unos 3 GB de VRAM según el autor). No está pensado como modelo de chat general, sino como un especialista de tarea única.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B); ajuste LoRA fusionado |
| Parámetros totales | 4.326.350.848 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (única publicada en el repo) |
| Idiomas soportados | frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp); repo de 2,8 GB, archivo Q4_K_M de 2,58 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer de aproximadamente 4.300 millones de parámetros. Sobre esa base se aplicó un ajuste fino con LoRA que posteriormente se fusionó en los pesos del modelo, según indica la model card. El resultado se exportó a GGUF con cuantización Q4_K_M para su uso con llama.cpp. La model card menciona que el modelo base incorpora un modo de "thinking" que puede desactivarse mediante `chat_template_kwargs: { "enable_thinking": false }` en la petición, lo que sugiere que la arquitectura conserva el mecanismo de razonamiento extendido del modelo original.

El entrenamiento se realizó exclusivamente con datos sintéticos (reuniones y clases inventadas), sin reuniones reales ni datos personales. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo fases de RLHF o DPO. La especialización se orienta a una tarea de extracción estructurada: resumen, puntos de acción, decisiones, preguntas abiertas y glosario a partir de una transcripción en frances.

## Capacidades

- Generación de resúmenes de sesiones (reuniones y clases) a partir de transcripciones en frances.
- Extracción de puntos de acción (tareas posteriores a la sesión).
- Extracción de decisiones firmes que comprometen pasos siguientes.
- Detección de preguntas abiertas planteadas durante la sesión.
- Generación de un glosario de términos técnicos explicados en la sesión.
- Modo de razonamiento ("thinking") desactivable por petición mediante `chat_template_kwargs`.
- Compatible con endpoints (tag `endpoints_compatible`) y con llama.cpp / llama-server.
- Capacidades multilingües: limitadas al frances según la model card.
- Tool calling, function calling y uso como agente: no disponible en la información proporcionada.

## Casos de uso

- Resumen automático de reuniones de equipo: el modelo recibe la transcripción en frances y devuelve un resumen estructurado con decisiones y puntos de acción, lo que permite distribuir actas sin revisión manual extensa.
- Actas de clases y seminarios: a partir de la transcripción de una clase, genera resumen y glosario de términos técnicos explicados, útil para material de repaso de estudiantes.
- Extracción de decisiones en entornos de gobernanza: identifica las decisiones firmes tomadas en una sesión, lo que facilita el seguimiento de compromisos en proyectos.
- Seguimiento de tareas post-reunión: los puntos de acción extraídos pueden volcarse a un gestor de tareas (Jira, Trello) mediante un pipeline que consuma la salida estructurada del modelo.
- Detección de preguntas abiertas para seguimiento: permite identificar temas pendientes que requieren respuesta en la siguiente sesión, reduciendo el riesgo de olvidos.
- Despliegue local con privacidad estricta: al ejecutarse con llama.cpp en el propio equipo (unos 3 GB de VRAM), es adecuado para organizaciones que no pueden enviar transcripciones a servicios en la nube.
- Integración en la aplicación BetterNote: el instalador de BetterNote descarga y arranca el modelo automáticamente, de modo que sirve como motor de summarización embebido en la app.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre un benchmark de transcripciones reales, comparando con el modelo de propósito general usado previamente:

| Métrica | Antes | BetterNote v1 |
|---|---|---|
| Recall de contenido | 50 % | 77 % |
| Decisiones | 78 % | 89 % |
| Preguntas | 46 % | 75 % |
| Términos falsos de glosario | 77 | 2 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card indica que el modelo es "también más rápido", pero no se aportan cifras de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3 GB según el autor (archivo Q4_K_M de 2,58 GB).
- GPU recomendadas: no se especifican modelos concretos en la información disponible; por el tamaño, cabe en GPUs de consumo con al menos 4 GB de VRAM.
- Cabe en GPU de consumo: sí, con la cuantización Q4_K_M y unos 3 GB de VRAM.
- Opciones de despliegue: llama.cpp mediante `llama-server -m Qwen3.5-4B-BetterNote-v1-Q4_K_M.gguf --port 8080 --no-mmproj`; también puede usarse con otras herramientas compatibles con GGUF (por ejemplo, Ollama), aunque no se confirman en la información disponible.
- Latencia y throughput: no disponibles; la model card solo afirma que es más rápido que el modelo usado anteriormente.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos de summarización de actas en la información proporcionada. La única comparación disponible es contra el modelo de propósito general usado previamente por el autor (ver sección de benchmarks). Como referencia estructural:

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Qwen3.5-4B BetterNote v1 | 4.326.350.848 | no disponible | Apache 2.0 | GGUF (Q4_K_M) |
| Qwen3.5-4B (base) | 4.326.350.848 | no disponible | Apache 2.0 | no disponible en esta ficha |
| Alternativas de summarización especializadas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado únicamente para frances; no se garantiza un rendimiento adecuado en otros idiomas.
- Diseñado para reuniones y clases, no para chat general; su uso fuera de ese dominio puede degradar la calidad.
- Entrenado solo con datos sintéticos: puede no generalizar bien a jergas, acentos transcritos o dominios muy específicos no representados en los datos sintéticos.
- Riesgo de alucinación inherente a los modelos de lenguaje; la model card recomienda verificar manualmente los resúmenes importantes.
- No se documentan sesgos conocidos en la información disponible.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento con transcripciones muy largas.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda conservar los avisos de licencia del modelo base Qwen3.5-4B.
- El repo solo publica la cuantización Q4_K_M; no hay variantes de mayor precisión en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EnAmouur/Qwen3.5-4B-BetterNote-v1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Aplicación BetterNote: no disponible en la información proporcionada
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
