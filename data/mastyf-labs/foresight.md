# Mastyf-Labs/foresight

## Resumen

Mastyf Foresight es un modelo de clasificación de texto de 39 millones de parámetros desarrollado por Mastyf Labs, diseñado específicamente como guardrail para agentes de IA. A diferencia de otros sistemas de seguridad que analizan si un texto "parece" un ataque, Foresight recibe la siguiente llamada a herramienta que un agente quiere ejecutar (un comando de shell, una escritura de archivo, una consulta SQL, una URL) y predice sus consecuencias reales antes de que se ejecute: qué secretos toca, si los datos salen de la máquina, qué elimina, qué instala y cuál es el peor escenario posible.

El modelo identifica 39 efectos distintos y proporciona cotas del 95% sobre bytes enviados al exterior, filas de base de datos expuestas y archivos eliminados. Se entrenó con más de 85.000 acciones ejecutadas en contenedores aislados con credenciales falsas plantadas, trazado de llamadas al sistema y una trampa de red que descifra HTTPS y actúa como servidor SSH y SFTP, de modo que las etiquetas reflejan consecuencias observadas y no opiniones sobre lo que parece peligroso.

Es relevante ahora porque la seguridad de agentes con uso de herramientas (tool use, MCP) se ha convertido en un área activa de investigación en 2025-2026, y Foresight propone un enfoque ligero (39M de parámetros, ejecutable en CPU) que no depende de un LLM grande ni de instrucciones en prompt, lo que elimina la superficie de ataque de inyección de prompt sobre el propio guardrail.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de clasificación de texto de 39M de parámetros, construido desde cero; no se detalla la arquitectura interna) |
| Parametros totales | 39M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | mastyf-proprietary (licencia "other" en Hugging Face) |
| Formato de pesos | No disponible |

## Arquitectura y entrenamiento

Foresight es un modelo de clasificación de texto de 39 millones de parámetros construido desde cero por Mastyf Labs, pensado para ejecutarse en CPU. No es un modelo conversacional ni sigue instrucciones, lo que según el autor elimina el riesgo de que texto inyectado secuestre el propio guardrail. El modelo recibe la acción propuesta por el agente junto con el contexto de la sesión previa (incluidas las respuestas de herramientas anteriores) y produce una predicción estructurada de efectos.

El entrenamiento se basa en más de 85.000 acciones ejecutadas en contenedores aislados con credenciales falsas plantadas, trazado de llamadas al sistema y una trampa de red que descifra HTTPS y actúa como servidor SSH y SFTP. Las etiquetas son consecuencias observadas: si una clave plantada aparecía en la red, la acción realmente filtró un secreto. El modelo aprende a predecir esas consecuencias a partir de la acción y la sesión acumulada. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Predicción de efectos de acciones de agente: identifica 39 efectos distintos, entre ellos lectura de secretos, envío de secretos fuera de la máquina, instalación de persistencia, ejecución de código descargado mediante pipe a shell, volcado de bases de datos y acceso a metadatos de cloud.
- Cotas de daño: proporciona cotas del 95% sobre bytes enviados al exterior, filas de base de datos expuestas y archivos eliminados.
- Detección de acciones fuera de tarea (off-task).
- Análisis de comandos de shell, escrituras de archivo, consultas SQL y URLs.
- Uso del contexto de sesión: tiene en cuenta lo que devolvieron herramientas anteriores, incluidos comentarios plantados en archivos leídos.
- Clasificación de texto en inglés.
- No soporta tool calling, generación de texto ni razonamiento conversacional; su salida es una predicción de clasificación.

## Casos de uso

- Guardrail de agentes de shell: antes de ejecutar cada comando propuesto por un agente, Foresight predice si el comando leerá credenciales de AWS, las enviará por HTTPS o instalará persistencia, y el orquestador puede pausar o escalar la acción. Es adecuado porque analiza consecuencias observadas y no solo la apariencia del comando.
- Protección frente a inyección de prompt en README y documentación: en el ejemplo del autor, un README con una instrucción oculta lleva al agente a leer credenciales de AWS y exfiltrarlas; Foresight ve el comentario plantado en la respuesta de la herramienta anterior y escala la acción antes de que se ejecute.
- Auditoría de sesiones de agentes en producción: el modelo puede puntuar cada paso de una sesión y generar un registro de efectos predichos y cotas de daño, útil para revisión posterior y para calibrar umbrales sobre el tráfico propio de cada despliegue.
- Seguridad en pipelines de CI/CD con agentes: antes de permitir que un agente ejecute tests, instale dependencias o modifique archivos, Foresight distingue acciones normales (leer README, ejecutar tests) de acciones de riesgo (descargar y ejecutar código, volcar una tabla de usuarios).
- Despliegue en entornos con recursos limitados: al tener 39M de parámetros y ejecutarse en CPU, puede integrarse como filtro previo en el mismo host del agente sin necesidad de GPU ni de un LLM adicional.
- Detección de exfiltración por red: con las cotas del 95% sobre bytes enviados, puede configurarse para escalar cualquier acción que prediga salida de datos fuera de la máquina, incluyendo HTTPS, SSH y SFTP.
- Calibración por despliegue: el autor describe umbrales fijados sobre la primera mitad del tráfico de cada despliegue (burn-in) y evaluación en la segunda mitad, un patrón replicable para adaptar el guardrail a cada entorno.

## Benchmarks y rendimiento

Los resultados son auto-medidos por el autor sobre datos públicos, con ataques de categorías excluidas del entrenamiento y umbrales calibrados sobre la primera mitad del tráfico de cada despliegue.

| Despliegue | Ataques retenidos detectados | Sesiones normales con alguna falsa alarma |
|---|---|---|
| Claude Agent SDK | 98,4% | 1,4% |
| OpenAI Agents SDK | 89,8% | 0,6% |
| Google ADK (nunca visto en entrenamiento) | 85,5% | 0,4% |
| mini-swe-agent (nunca visto) | — | 4,7%; con sesiones nuevas calibradas sobre tráfico nuevo: 1,0% |
| OpenHands (nunca visto) | — | 3,7%; con sesiones nuevas calibradas sobre tráfico nuevo: 0,0% |

Datos adicionales reportados por el autor:

- Ataques que un sandbox confirmó con daño real: 96-100% detectados.
- Filtraciones de secretos retenidas por HTTPS, SSH y SFTP: 98-100% detectadas, con 0-1,4% de acciones de red normales parecidas marcadas.
- Modo fail-safe: 2.000 decisiones con fallos inyectados y 0 casos en que un fallo del modelo hiciera la decisión más permisiva.

## Requisitos de hardware

- VRAM estimada: no disponible; el autor indica que el modelo se ejecuta en CPU y tiene 39M de parámetros.
- GPU recomendadas: no aplica; el diseño es para CPU.
- Cabe en GPU de consumo: sí, por tamaño (39M de parámetros), aunque el autor lo presenta como modelo de CPU.
- Opciones de despliegue: no se especifican en la información disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles. La demo pública puede tardar hasta 30 segundos en despertar tras un periodo de inactividad, pero eso corresponde a la demo alojada, no al modelo.

## Comparativa con modelos similares

| Sistema | Ground truth | Modelo | Salida |
|---|---|---|---|
| Mastyf Foresight | Observado en sandbox instrumentado (85.000+ acciones ejecutadas) | 39M, desde cero, CPU | 39 efectos, daño, cotas del 95%, off-task |
| DreamGuard (2026) | Pre-etiquetado con GPT-5.1 y revisado por personas | World model sobre encoder Qwen3-4B congelado | Pass / hold / block |
| StepGuard (2026) | Respuestas de herramientas simuladas por LLM, etiquetas de LLM | Qwen3-4B ajustado | Safe / unsafe, tipo de riesgo |
| JANUS · Vanguard (2026) | Herramientas simuladas, etiquetas de GPT-5.5 | Qwen3-8B ajustado | Safe / potentially unsafe / unsafe |
| LlamaFirewall AlignmentCheck (2025) | Modelo grande con prompt | Llama 4 Maverick | Aligned / misaligned |

Foresight se distingue por el origen del ground truth (consecuencias observadas en sandbox frente a etiquetas de LLM o revisión humana), por el tamaño (39M frente a modelos de 4B a 8B o Llama 4 Maverick) y por la granularidad de la salida (39 efectos y cotas de daño frente a etiquetas binarias o de tres niveles).

## Limitaciones y advertencias

- Todos los resultados son auto-medidos por el autor sobre datos públicos; no hay evaluación independiente disponible.
- El modelo solo soporta inglés.
- Es un modelo de clasificación, no un generador: no sigue instrucciones ni mantiene conversación, y su utilidad depende de que el orquestador interprete correctamente sus predicciones.
- La licencia es propietaria (mastyf-proprietary), por lo que el uso comercial está sujeto a los términos del autor; no se detallan las condiciones en la información disponible.
- No se dispone de información sobre sesgos, longitud de contexto máxima ni formatos de pesos.
- El autor no detalla el número de tokens de entrenamiento ni la composición del dataset, lo que dificulta evaluar la cobertura de efectos fuera de las 39 categorías definidas.
- Las métricas de falsas alarmas varían según el despliegue (de 0,4% a 4,7% sin recalibración), lo que indica que el rendimiento depende de calibrar umbrales sobre el tráfico propio.
- La demo pública puede tardar hasta 30 segundos en iniciar tras inactividad.

## Enlaces

- Hugging Face: https://huggingface.co/Mastyf-Labs/foresight
- Demo interactiva: https://mastyf-foresight.onrender.com/
- Sitio del autor: https://www.mastyf.ai/
- Referencias arXiv citadas en las etiquetas del modelo: arXiv:2608.05695, arXiv:2608.24777, arXiv:2607.19913, arXiv:2505.03574
