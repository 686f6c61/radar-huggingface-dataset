# jucabala457/inkling-2-mini-chat-templates

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino una colección de plantillas de chat en formato Jinja para el modelo Inkling 2 Mini de Thinking Machines. Lo publica el usuario jucabala457 bajo licencia Apache-2.0 y se distribuye como "template-only release", es decir, sin pesos ni cuantizaciones. Su función es proporcionar una referencia de la plantilla nativa original y una adaptación experimental denominada Sharp v0.4, que añade control opcional sobre el estilo de respuesta y la fidelidad en las llamadas a herramientas.

La relevancia del proyecto es acotada pero práctica: las plantillas de chat determinan cómo se formatean los turnos, el historial de razonamiento y las llamadas a funciones antes de llegar al modelo, y un formato deficiente degrada el rendimiento en tareas de agente. El autor aporta un informe de benchmarks con 63 ejecuciones sobre un conjunto de 13 tareas (NanoBench 0.7.13) comparando brazos de plantilla en varias familias de modelos derivadas de Inkling 2 Mini.

El repositorio ocupa 0,0 GB y se publicó el 8 de diciembre de 2026. No incluye pipeline declarado ni datos sobre el modelo base más allá de su identificador. Toda la información técnica sobre arquitectura, parámetros o contexto del modelo subyacente queda fuera del alcance de esta ficha, que se limita a lo que el repositorio documenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene plantillas Jinja, no pesos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio no incluye cuantizaciones) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | no aplica; los artefactos son archivos `.jinja` y `SHA256SUMS.txt` |

## Arquitectura y entrenamiento

El repositorio no entrena ni publica ningún modelo. Contiene dos plantillas Jinja: `templates/inkling_native.jinja`, una instantánea de la plantilla pública de Thinking Machines, y `templates/inkling_sharp_v0.4.jinja`, una adaptación experimental. La plantilla Sharp incorpora dos parámetros opcionales, `terse` y `tool_fidelity`, ambos con valor por defecto `false`, además de lógica para gestionar el historial de razonamiento y recuperar llamadas a herramientas expresadas en texto. Conserva el formato nativo de tokens de llamada a herramienta de Inkling.

El autor documenta que pidió a GPT Astra auditar la plantilla de Inkling y ayudar a adaptar la configuración Sharp v0.4. Los archivos preparados van acompañados de sumas de verificación en `SHA256SUMS.txt`. No hay información sobre datos de entrenamiento, número de tokens, RLHF o DPO, porque no se trata de un modelo entrenado sino de artefactos de formato.

## Capacidades

- Formateo de conversaciones multi-turno en formato Jinja compatible con el tokenizador de Inkling 2 Mini.
- Soporte del formato nativo de llamadas a herramienta (tool calling) del modelo base.
- Recuperación de llamadas a herramienta expresadas en texto plano, según describe la plantilla Sharp.
- Gestión del historial de razonamiento dentro del prompt.
- Control opcional del estilo de respuesta mediante el parámetro `terse`.
- Control opcional de la fidelidad de las llamadas a herramienta mediante el parámetro `tool_fidelity`.
- Idioma documentado: inglés.
- No incluye capacidades de visión, audio ni generación propia: depende enteramente del modelo base.

## Casos de uso

- Despliegue de agentes con Inkling 2 Mini: usar la plantilla Sharp como plantilla personalizada en un runtime que respete el formato de tokens de Inkling y pase los kwargs de plantilla, para controlar cómo se serializan las llamadas a herramienta.
- Comparación de formatos de prompt: la plantilla nativa sirve como referencia para contrastar el comportamiento del modelo con y sin las instrucciones de Sharp en un mismo conjunto de tareas.
- Optimización de coste y latencia en pipelines de agente: el brazo `terse=true, tool_fidelity=true` mostró el menor tiempo medio de pared (30,9 min) y ningún timeout en la muestra, lo que lo hace candidato para entornos con presupuesto ajustado.
- Depuración de parsers de tool calling: la lógica de recuperación de llamadas en texto ayuda a diagnosticar clientes que no entregan objetos de argumentos ya parseados.
- Evaluación reproducible de plantillas: el repositorio incluye el conjunto de tareas con hash SHA-256 y métricas por ejecución, útil para replicar el protocolo NanoBench en otras familias de modelos.
- Integración en entornos de investigación: al ser solo plantillas con licencia Apache-2.0, se pueden versionar y auditar sin arrastrar pesos ni dependencias de inferencia.

## Benchmarks y rendimiento

El informe cubre 63 ejecuciones de NanoBench 0.7.13 sobre un conjunto fijo de 13 tareas (hash `06ae5cd09abc6135a9245ffb58ba811882ab278c7718ab2b1137585c92140f23`), con tres rondas por brazo. Las puntuaciones son medias observadas, no garantías de tasa de éxito.

| Configuracion observada | Puntuacion media / 100 | Tiempo medio de pared | Generacion local media | Notas |
|---|---:|---:|---:|---|
| UD + `terse=true`, `tool_fidelity=false` | 100,0 | 59,2 min | 122k tokens | 100 en todas las rondas; una ronda tardó 65,5 min |
| Prime + shell v0.4 (`false`, `false`) | 100,0 | 52,4 min | 94k tokens | 100 en todas las rondas; instrucciones Sharp desactivadas |
| Prime nativo, control a temperatura 1,0 | 99,4 | 50,2 min | 91k tokens | Sin intervenciones; 0,6 puntos por debajo del shell Prime |
| Caveling + shell v0.4 (`false`, `false`) | 97,8 | 32,6 min | 61k tokens | Media más rápida con puntuación ≥97,5; una intervención por timeout |
| Caveling + `terse=true`, `tool_fidelity=false` | 98,1 | 40,1 min | 68k tokens | Mayor media con `terse=true`; una ronda de 65,4 min requirió rescate |
| Caveling + `terse=true`, `tool_fidelity=true` | 96,7 | 30,9 min | 62k tokens | Sin intervenciones humanas; menor puntuación media |

El autor señala que la receta habitual de llama.cpp para Prime usa temperatura 0,6 y que, en esta muestra, el control nativo a temperatura 1,0 obtuvo 99,4 frente a 98,2 a 0,6 (+1,2 puntos), con 50,2 frente a 41,8 minutos y 91k frente a 72k tokens locales. Los brazos Sharp se ejecutaron a temperatura 1,0; los brazos nativos de UD, Caveling y Swift también, mientras que el nativo de Prime se ejecutó a 0,6.

## Requisitos de hardware

- No aplica al repositorio: no contiene pesos ni requiere GPU para su uso directo.
- Los requisitos de inferencia dependen del modelo base `thinkingmachines/Inkling-2-Mini`, cuyas especificaciones no se detallan en esta información.
- Las plantillas se cargan en el runtime de servicio; el coste computacional lo determina el modelo, no la plantilla.
- El benchmark se ejecutó con sesiones de OpenCode, sin que se documenten GPU, latencias por token ni throughput.
- El autor advierte que el benchmark no establece compatibilidad con todos los runtimes de servicio ni parsers; conviene verificar que el cliente pase objetos de argumentos de tool call ya parseados y las variables de plantilla requeridas.

## Comparativa con modelos similares

| Artefacto | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jucabala457/inkling-2-mini-chat-templates` | Plantillas Jinja (nativa y Sharp v0.4) | no aplica | no disponible | Apache-2.0 | Hugging Face, 0 descargas, 1 like |
| `thinkingmachines/Inkling-2-Mini` | Modelo base | no disponible | no disponible | Apache-2.0 según la model card citada | Hugging Face |
| `nokeepai/Inkling-2-Mini-Prime-GGUF` | Fine-tune en GGUF | no disponible | no disponible | no disponible en esta información | Hugging Face |

La comparación con modelos de la misma categoría no procede: este repositorio compite con otras plantillas de chat, no con modelos. No se dispone de datos de parámetros, contexto ni rendimiento de las alternativas más allá de lo citado.

## Limitaciones y advertencias

- El repositorio no contiene pesos; no puede usarse para inferencia por sí solo.
- La plantilla Sharp v0.4 es experimental y sus resultados proceden de una muestra de tres rondas por brazo, no de una validación estadística amplia.
- El brazo `terse=true` mostró una gran dispersión de tiempo de pared entre rondas, con casos de 65,4 y 65,5 minutos que requirieron rescate o intervención.
- El benchmark se hizo con sesiones de OpenCode; no garantiza compatibilidad con vLLM, llama.cpp, TGI, Ollama u otros runtimes.
- El idioma documentado es únicamente inglés.
- El autor advierte que el cliente debe pasar los objetos de argumentos de tool call ya parseados y las variables de plantilla necesarias; de lo contrario, el formato puede romperse.
- La licencia Apache-2.0 permite uso comercial, pero se aplica a las plantillas, no al modelo base, cuya licencia debe verificarse por separado.
- No se documentan sesgos, tasas de alucinación ni comportamiento multilingüe, al no ser artefactos del modelo.
- El repositorio tiene 0 descargas y 1 like, por lo que no cuenta con validación de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jucabala457/inkling-2-mini-chat-templates
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Plantilla nativa de Thinking Machines: https://huggingface.co/thinkingmachines/Inkling-2-Mini/blob/main/chat_template.jinja
- Fine-tune Prime en GGUF: https://huggingface.co/nokeepai/Inkling-2-Mini-Prime-GGUF
- Informe completo de benchmarks: `benchmarks/nanobench_0.7.13.md` (dentro del repositorio)
- Resumen de configuración: `benchmarks/configuration_summary.csv`
- Métricas por ejecución: `benchmarks/per_run_metrics.csv`
- Resultados por tarea: `benchmarks/per_task_scores.csv`
- Sumas de verificación: `SHA256SUMS.txt`
