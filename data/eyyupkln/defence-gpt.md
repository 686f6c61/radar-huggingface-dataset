# eyyupkln/defence-gpt

## Resumen
Defence-GPT es un modelo de lenguaje de tipo decoder-only Transformer entrenado desde cero por el usuario de Hugging Face eyyupkln. Su propósito es explicar en turco las líneas de telemetría de vehículos aéreos no tripulados (UAV), manteniendo los valores numéricos del registro original. Con 4,3 millones de parámetros y un peso de aproximadamente 17 MB, está diseñado para ejecutarse en CPU convencional, lo que lo hace accesible para entornos con recursos muy limitados.

El modelo resuelve un problema muy acotado: interpretar registros de vuelo de un dron eléctrico pequeño con batería 3S, 17 tipos de fallos y avisos, y como máximo dos eventos por línea. No es un asistente generalista ni un sistema de seguridad, sino una ayuda de lectura que traduce y contextualiza cada línea de log en una explicación en turco. Su relevancia radica en que demuestra que un transformer de 4,3 M de parámetros puede obtener una precisión de coincidencia exacta del 99,5% en el conjunto de test cuando los formatos coinciden con los datos de entrenamiento, aunque su generalización a formatos nuevos es limitada (56,5% en el test externo).

La arquitectura es un transformer decoder-only, sin datos disponibles sobre el número exacto de capas o cabezas de atención. El contexto máximo está limitado a 128 tokens, que deben cubrir tanto la línea de log como su explicación. El modelo se distribuye con licencia MIT y soporta únicamente el idioma turco.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT), entrenado desde cero |
| Parámetros totales | 4,3 millones |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantización | No disponible (pesos en precisión original; no se mencionan cuantizaciones) |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT |
| Formato de pesos | Probablemente PyTorch (.pt/.pth), no disponible de forma explícita; no compatible con `transformers` de forma directa |

## Arquitectura y entrenamiento
El modelo es un transformer decoder-only de 4,3 millones de parámetros entrenado desde cero. No se dispone de información detallada sobre el número de capas, cabezas de atención, dimensión del modelo o función de activación. El entrenamiento se realizó sobre 44.126 líneas de log sintéticas con explicaciones en turco, durante 15 épocas, en aproximadamente 14 minutos con una GPU RTX 3050 Ti de portátil. El conjunto de datos no contiene registros de vuelo reales ni datos personales; se generó de forma sintética para cubrir un dron eléctrico pequeño con batería 3S, 17 fallos y avisos, y hasta dos eventos por línea.

No se menciona el uso de RLHF, DPO u otras técnicas de alineación. Tampoco se describen innovaciones técnicas como decodificación especulativa o atención lineal. El modelo debe cargarse mediante el código del repositorio de GitHub, ya que no es compatible con la librería `transformers` de forma estándar.

## Capacidades
- Generación de explicaciones en turco a partir de líneas de telemetría de UAV.
- Preservación de los valores numéricos presentes en el log (voltaje, altitud, porcentaje de combustible, etc.).
- Identificación de eventos conocidos: batería crítica, batería baja, altitud, combustible, entre otros.
- Respuesta controlada ante sensores desconocidos: devuelve "TANIMSIZ KAYIT" (registro no reconocido).
- Detección de advertencias cuando el texto generado incluye un número que no aparece en el log (campo `warnings` vacío o con valores).
- Manejo de hasta dos eventos por línea de log.
- Soporte de líneas en varios formatos (se evaluaron ocho diseños no vistos en entrenamiento).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidad multilingüe limitada exclusivamente al turco.

## Casos de uso
- **Análisis de registros de vuelo en taller o campo**: el modelo traduce cada línea de telemetría a una explicación legible en turco, lo que facilita la revisión rápida de incidentes por parte de operadores no expertos en formatos de log.
- **Herramienta de diagnóstico embebida en una aplicación local**: al ejecutarse en CPU con 17 MB de pesos, puede integrarse en una aplicación de escritorio o web local (como la demo del repositorio) para explicar logs en tiempo real sin conexión a internet.
- **Formación de operadores de UAV**: sirve como ayuda didáctica para mostrar qué significa cada evento de telemetría (batería crítica, altitud, combustible) y qué acción se espera del vehículo.
- **Preprocesamiento de logs para sistemas de mantenimiento**: el modelo puede generar resúmenes en turco de cada línea que después se almacenan en una base de datos o se muestran en un panel de control.
- **Validación de pipelines de telemetría sintética**: el generador de datos y el evaluador del repositorio permiten comprobar que las líneas de log generadas se interpretan correctamente, lo que es útil para probar sistemas de registro antes de desplegarlos.
- **Filtrado de registros no reconocidos**: ante sensores o formatos desconocidos, el modelo devuelve explícitamente "TANIMSIZ KAYIT", lo que permite marcar líneas que requieren revisión manual.
- **Evaluación de robustez ante formatos nuevos**: el conjunto de test externo con diez formatos de logging nuevos y mensajes de ArduPilot permite medir la capacidad de generalización del modelo en entornos reales, aunque con tasas de acierto moderadas (53,8%–80,6%).

## Benchmarks y rendimiento
Los resultados publicados en la model card son los siguientes:

| Conjunto de evaluación | Líneas | Coincidencia exacta |
|---|---:|---:|
| Test split con formatos del entrenamiento | 5.268 | 99,5% |
| Ocho diseños no vistos en entrenamiento | 8 × 200 | 84,0% |
| Test externo: diez formatos nuevos, eventos conocidos | 46 | 56,5% |
| Test externo: mensajes de ArduPilot sobre evento conocido | 13 | 53,8% |
| Test externo: otros mensajes de ArduPilot, respuesta correcta "unknown" | 180 | 80,6% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- **VRAM estimada**: inferior a 1 GB en inferencia; el modelo pesa aproximadamente 17 MB y puede ejecutarse en CPU.
- **GPU recomendadas**: no requiere GPU; la model card indica que funciona en CPU convencional. El entrenamiento se realizó en una RTX 3050 Ti de portátil.
- **Consumer GPU**: cabe en cualquier GPU consumer, incluso integradas, y también en CPU.
- **Opciones de despliegue**: aplicación web local incluida en el repositorio (`python -m app.app`); carga mediante el código de `app.app` y `src.evaluate`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles. Dado el tamaño (4,3 M de parámetros) y el contexto de 128 tokens, se espera una latencia muy baja en CPU, pero no se han publicado cifras.

## Comparativa con modelos similares
No se dispone de información sobre modelos comparables en la documentación proporcionada. Se puede señalar que existen modelos de lenguaje pequeños (por debajo de 10 M de parámetros) orientados a tareas específicas, pero no se han identificado alternativas concretas con las que comparar parámetros, contexto, rendimiento y licencia. Por tanto, la comparativa se considera **no disponible**.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Defence-GPT | 4,3 M | 128 tokens | MIT | Hugging Face + GitHub |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- **Dominio muy restringido**: el modelo solo conoce un dron eléctrico pequeño con batería 3S, 17 fallos y avisos, y como máximo dos eventos por línea. No debe usarse con otros vehículos o configuraciones.
- **Contexto limitado a 128 tokens**: la línea de log y su explicación deben caber en ese límite; líneas más largas o explicaciones más extensas se truncarán.
- **Generalización limitada a formatos nuevos**: la coincidencia exacta cae al 56,5% en formatos de logging no vistos y al 53,8% en mensajes de ArduPilot sobre eventos conocidos.
- **Riesgo de alucinación numérica**: el modelo puede generar números que no aparecen en el log; el campo `warnings` de la API ayuda a detectarlo, pero no lo elimina.
- **No es un sistema de seguridad**: la model card indica explícitamente que es una ayuda de lectura y que el log original sigue siendo la referencia.
- **Idioma único**: solo genera respuestas en turco; no hay soporte para castellano ni otros idiomas.
- **Sesgos**: no se documentan sesgos específicos, pero al entrenarse con datos sintéticos generados por el autor, puede reflejar las suposiciones de ese generador.
- **Compatibilidad**: no carga con `transformers`; requiere el código del repositorio de GitHub para funcionar.
- **Licencia MIT**: permite uso comercial, modificación y redistribución con atribución, sin restricciones adicionales conocidas.

## Enlaces
- Hugging Face: https://huggingface.co/eyyupkln/defence-gpt
- Demo en navegador: https://eyyupkln.github.io/Defence-GPT/
- Repositorio GitHub: https://github.com/eyyupkln/Defence-GPT
- No se han encontrado papers, blogs adicionales ni otros enlaces en la información disponible.
