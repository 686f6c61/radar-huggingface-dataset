# macmacmacmac/Sev-4B

## Resumen

Sev-4B es un adaptador LoRA con cabeza de decisión construido sobre el modelo base Qwen/Qwen3.5-4B-Base, desarrollado por el usuario macmacmacmac. No es un modelo generativo de texto: su función es puntuar respuestas candidatas a preguntas sobre políticas de seguridad, logs de auditoría y programas recuperados, emitiendo una decisión de aprobación o alerta. El checkpoint documentado, v0.3.1-html-contrast-research, continúa la línea v0.3.0-response-policy-research y se centra en distinguir lecturas de HTML permitidas de escrituras sobre `innerText` que requieren aprobación.

La relevancia del modelo reside en su enfoque de "modelo de decisión" para triaje de seguridad: recibe evidencia observada, una política aplicable y opciones de respuesta explícitas, y devuelve probabilidades sobre ellas. Sobre 175 preguntas de política provenientes de 35 programas excluidos del entrenamiento, acierta 158 (90,3%) y, en el umbral de alerta calibrado, detecta 35/35 aprobaciones requeridas con solo 5/140 falsas alertas (3,6%), por debajo del techo del 5%.

El proyecto es de investigación, con licencia Apache 2.0, idioma inglés y un tamaño de repositorio de 0,6 GB. Requiere el runtime propietario Sev (repositorio maceip/Sev) para cargar la cabeza de decisión; una pipeline genérica de generación de texto no es suficiente. El modelo base Qwen3.5-4B-Base no está descrito en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16, todos los targets) sobre Qwen3.5-4B-Base, con cabeza de decisión de 256 dimensiones |
| Parametros totales | no disponible (adaptador LoRA; el backbone tiene 4B según su nombre) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; evaluación reportada en fp32 con autocast bf16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

Se trata de un adaptador PEFT de tipo LoRA (rank 16 sobre todos los targets) acoplado a una cabeza de decisión de 256 dimensiones, sobre el backbone Qwen/Qwen3.5-4B-Base en el commit 1001bb4d826a52d1f399e183466143f4da7b741b. El adaptador no genera texto: puntúa opciones de respuesta suministradas. El entrenamiento usó 6.577 registros y 9.456 preguntas, con 6.438 registros de currículo retenidos y 139 programas fuente y 278 preguntas de política añadidos, durante 1 época con semilla 4, learning rate 2,5e-6, batch 4 con acumulación 2, precisión fp32 en pesos congelados y autocast bf16, 823 actualizaciones y 1.505.379 tokens de forward. No se rechazó ni truncó ningún registro.

El currículo incluye trazas nativas de Sysmon, ExCyTIn, GUIDE, clasificación pública y replay de reglas autoradas, además de 446 registros de programas estáticos de SwarmTraces. Los programas añadidos tienen políticas específicas por API y etiquetas verificadas; su texto fuente es código real recuperado, no una traza de ejecución nativa. Los grupos de cierre de fuente separan entrenamiento, calibración y desarrollo, y no se leyó ningún test bloqueado. La contribución causal aislada de SwarmTraces no está establecida porque no se ejecutó una continuación emparejada sin el nuevo componente. El trial falló la comprobación de aislamiento y empaquetado.

## Capacidades

- Puntuación de decisiones de política de seguridad: recibe evidencia observada, política aplicable y opciones de respuesta explícitas, y devuelve probabilidades sobre las opciones.
- Clasificación de acciones sobre programas recuperados (lectura de HTML frente a escritura en `innerText`, entre otras).
- Triaje sobre paneles de detección: SwarmTraces manual y estático, Sysmon nativo y original, ExCyTIn, GUIDE (triage y detector).
- Lectura de código suministrado sin ejecutarlo.
- Salida de confianza: el campo `confidence` de la API reescala la mayor probabilidad por encima del azar (no es una probabilidad de acierto verificada de forma independiente).
- No soporta generación de texto, tool calling, agentes multi-paso ni capacidades multimodales según la información disponible.
- Solo inglés.

## Casos de uso

- Revisión asistida de políticas de seguridad: el modelo puntúa si una acción observada requiere aprobación según la política suministrada, sirviendo como segunda opinión para analistas antes de autorizar o bloquear una operación.
- Triaje de lecturas y escrituras sobre HTML en pipelines de automatización: con el contraste entrenado en v0.3.1, distingue lecturas de HTML permitidas de escrituras en `innerText` que exigen aprobación, reduciendo alertas falsas en flujos de scraping o manipulación de DOM.
- Clasificación de eventos Sysmon: el panel nativo Sysmon mantiene 409/410 aciertos en v0.3.0, por lo que puede integrarse en un sistema de correlación de eventos de endpoint para priorizar alertas.
- Detección en entornos guiados por GUIDE: los paneles de triage (131/231) y detector (639/1.064) permiten usar el modelo como capa de decisión sobre las salidas de GUIDE en un SOC.
- Análisis de trazas de agentes (SwarmTraces): los paneles manual (66/83) y estático (347/354) lo hacen adecuado para revisar actividad de agentes registrada en formato de traza estática.
- Validación de reglas autoradas y replay: el currículo incluye replay de reglas y clasificación pública, de modo que puede emplearse para comprobar si una regla nueva genera decisiones coherentes con la política antes de desplegarla.
- Investigación en modelos de decisión: como adaptador LoRA pequeño sobre un backbone de 4B, sirve de base para experimentar con cabezas de decisión y calibración de umbrales en dominios de seguridad.

## Benchmarks y rendimiento

Resultados de desarrollo emparejados (panel de 175 preguntas de política de 35 programas excluidos del entrenamiento):

| Decisión de política | v0.3.0 | v0.3.1 |
|---|---:|---:|
| Respuestas argmax correctas | 147/175 | 158/175 |
| Aprobaciones requeridas detectadas en el umbral de alerta | 25/35 | 35/35 |
| Falsas alertas en ese umbral | 14/140 | 5/140 |
| Preguntas de HTML permitido marcadas | 12/21 | 0/21 |

Paneles retenidos (medidos en v0.3.0, no repetidos en v0.3.1):

| Panel retenido | v0.2.0 | v0.3.0 |
|---|---:|---:|
| SwarmTraces manual | 65/83 | 66/83 |
| SwarmTraces estático | 345/354 | 347/354 |
| Sysmon nativo | 409/410 | 409/410 |
| ExCyTIn | 398/398 | 398/398 |
| Sysmon original | 62/64 | 62/64 |
| General | 86/105 | 86/105 |
| GUIDE triage | 130/231 | 131/231 |
| GUIDE detector | 638/1.064 | 639/1.064 |

Las 25 comprobaciones de retención de corrección pasan. El detector GUIDE empeora en log loss negativo calibrado (+0,0116) y Brier (+0,0077). El diagnóstico DNS en v0.3.0 fue 21/32 y falló la comprobación de cero errores nuevos; v0.3.1 no lo repitió. Las 5 falsas alertas restantes son 4 preguntas de consola y 1 de texto plano. Son decisiones de política sobre un panel de desarrollo, no tasas de detección medidas en redes reales.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el backbone es de 4B parámetros y la evaluación se ejecutó en fp32 con autocast bf16 en CUDA, lo que sugiere del orden de 16 GB o más para el backbone en fp32, aunque no se confirma.
- GPU recomendadas: no disponible; la evaluación reportada usa CUDA sin especificar modelo de GPU.
- Cabe en GPU de consumo: no confirmado en la información disponible.
- Despliegue: requiere el runtime Sev (`uv sync --extra serve`, `uv run python -m kev.serve --run macmacmacmac/Sev-4B@v0.3.1-html-contrast-research --port 8009`). No es compatible con pipelines genéricas de generación de texto ni se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El autor advierte que el serving acelerado puede diferir numéricamente de la evaluación reportada con `KEV_BACKEND=torch KEV_DTYPE=fp32 KEV_MERGE=1`.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (modelos de decisión de política de seguridad basados en adaptadores LoRA). El único punto de referencia interno es la versión anterior v0.3.0 del mismo modelo, comparada en la sección de benchmarks.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto y no funciona con pipelines estándar de generación; requiere el runtime Sev y su cabeza de decisión.
- Los resultados son decisiones de política sobre paneles de desarrollo, no tasas de detección medidas en redes reales.
- Las puntuaciones apoyan la revisión humana; no demuestran que un programa se ejecutara, no identifican a su propietario humano ni prueban el origen del agente.
- El campo `confidence` de la API reescala la mayor probabilidad por encima del azar y no es una probabilidad de acierto verificada independientemente.
- El umbral de alerta (1,0 sobre la probabilidad bruta de aprobación) se eligió sobre 140 preguntas de calibración con un presupuesto de falsas alertas del 5% y luego se aplicó a desarrollo; puede no generalizar a otros dominios.
- El trial falló la comprobación de aislamiento y empaquetado.
- El diagnóstico DNS falló en v0.3.0 (21/32) y no se repitió en v0.3.1; la comprobación de cero errores nuevos sigue pendiente.
- No se ejecutó una continuación emparejada sin SwarmTraces, por lo que la contribución causal aislada de ese componente no está establecida.
- El detector GUIDE empeora en métricas de calibración (log loss y Brier) respecto a la versión anterior.
- Solo soporta inglés.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción y el modelo se presenta como investigación.
- Riesgo de sesgo y alucinación: no documentado en la información disponible; al ser un modelo de decisión con opciones cerradas, el riesgo de invención se manifiesta como asignación errónea de probabilidad entre opciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/macmacmacmac/Sev-4B
- Runtime Sev: https://github.com/maceip/Sev
- Configuración de entrenamiento (v0.3.0): https://huggingface.co/macmacmacmac/Sev-4B/blob/v0.3.0-response-policy-research/training_config.json
- Procedencia (v0.3.0): https://huggingface.co/macmacmacmac/Sev-4B/blob/v0.3.0-response-policy-research/provenance.json
- Linaje de datos (v0.3.0): https://huggingface.co/macmacmacmac/Sev-4B/blob/v0.3.0-response-policy-research/DATA_PROVENANCE.md
- Evaluación de política (v0.3.0): https://huggingface.co/macmacmacmac/Sev-4B/blob/v0.3.0-response-policy-research/evaluation.json
- Evaluación DNS (v0.3.0): https://huggingface.co/macmacmacmac/Sev-4B/blob/v0.3.0-response-policy-research/dns-evaluation.json
- Preview histórico v0.1.0: https://huggingface.co/macmacmacmac/Sev-4B/tree/v0.1.0-research
- Release anterior v0.2.0: https://huggingface.co/macmacmacmac/Sev-4B/tree/v0.2.0-swarmtraces-research
- Dataset de investigación conductual: https://huggingface.co/datasets/macmacmacmac/Sev-behavioral-research-v1
- Dataset de trazas de agentes: https://huggingface.co/datasets/macmacmacmac/openai-agent-swarmtraces
