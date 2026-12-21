# fsiddiqui2/qwen3-8b-assetopsgym-t12-lora

## Resumen

`fsiddiqui2/qwen3-8b-assetopsgym-t12-lora` es un adaptador LoRA de rango 16 entrenado sobre el modelo base Qwen/Qwen3-8B (8.000 millones de parametros) por el usuario fsiddiqui2. Su objetivo es imitar una politica experta que monitoriza un chiller simulado mediante llamadas a herramientas (tool calling) durante 60 dias y programa mantenimiento antes de que falle, dentro del entorno AssetOpsGym.

El adaptador se publica como resultado negativo: no completa la tarea y puntua al nivel de no hacer nada. En 30 episodios de test obtiene una puntuacion media de -0,11 frente a -0,10 del Qwen3-8B base y -0,06 de la politica "do nothing", mientras que el experto imitado alcanza 0,87. El autor lo libera para permitir la reproduccion del resultado; existe una version corregida separada que obtiene 0,79.

Su relevancia es metodologica: documenta con detalle el fallo (primer turno incorrecto en todos los episodios, estancamiento en el segundo turno en 24 de 30 episodios) y el procedimiento de entrenamiento, incluyendo una interrupcion y reanudacion a mitad de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3-8B (transformer denso del modelo base) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3-8B tiene 8.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens (requerido para los episodios) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16, alpha 32, dropout 0,05, aplicado a todas las proyecciones de atencion y MLP del modelo base Qwen3-8B. La perdida se calcula unicamente sobre los turnos del asistente. Se entreno con 164 episodios expertos de aproximadamente 38.000 tokens cada uno, 2 epocas, 41 pasos, batch 1 con acumulacion de 8 y tasa de aprendizaje 1e-4 con decaimiento coseno, sobre una unica A100 de 80 GB.

El entrenamiento no fue una ejecucion ininterrumpida: se corto en el paso 38 y se reanudo desde el adaptador del paso 30 con estado AdamW nuevo, coincidiendo las perdidas de los pasos repetidos con una diferencia de 0,001. La perdida media en los ultimos 8 pasos fue 0,009. El adaptador se entreno con un bloque think vacio en cada turno del asistente; la plantilla de chat de Qwen3 elimina ese bloque de turnos pasados, por lo que se debe usar el `chat_template.jinja` incluido en el repositorio y desactivar el razonamiento.

## Capacidades

- Generacion de texto conversacional con tool calling en el dominio del entorno AssetOpsGym.
- Seguimiento de una politica experta en un entorno simulado de mantenimiento de chiller durante 60 dias.
- No completa la tarea objetivo: su primer turno es incorrecto en todos los episodios y en 24 de 30 episodios se estanca en el segundo turno sin emitir llamadas a herramientas.
- Capacidades multilingues: no disponible.
- Capacidades de vision, audio o razonamiento extendido: no disponibles.

## Casos de uso

- Reproduccion de resultados negativos: util como referencia para validar pipeline de evaluacion de agentes con tool calling en entornos simulados.
- Estudio de fallos en agentes: permite analizar patrones de estancamiento (segundo turno sin accion) y de invencion de reglas de alerta.
- Comparacion de tecnicas de correccion: sirve de linea base frente al adaptador corregido `qwen3-8b-assetopsgym-t12-lora-corrected` (0,79).
- Analisis de plantillas de chat: el repo incluye `chat_template.jinja` y trazas de `torch.profiler`, utiles para depurar el manejo del bloque think en Qwen3.
- Investigacion sobre interrupcion y reanudacion de entrenamiento LoRA: documenta la reanudacion desde el paso 30 con estado de optimizador nuevo.
- Docencia y formacion en evaluacion de agentes: ejemplo concreto de como un adaptador puede puntuar peor que el modelo base.

## Benchmarks y rendimiento

| Agente | Episodios de test | Puntuacion media |
|---|---|---|
| Experto imitado | 100 | 0,87 |
| No hacer nada | 30 | -0,06 |
| Qwen3-8B base | 30 | -0,10 |
| Este adaptador | 30 | -0,11 |

Las puntuaciones se miden con 1 = oraculo que conoce el fallo y 0 = regla de umbral simple, en diez escenarios, semillas 2000-2002 y temperatura 0. Tras la correccion de la plantilla de chat (17 de diciembre), el adaptador obtuvo -0,06 en 20 episodios de desarrollo, estancandose en todos ellos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base Qwen3-8B requiere un contexto de 40.960 tokens, lo que incrementa el consumo de memoria KV.
- GPU recomendadas: el entrenamiento se realizo en una A100 de 80 GB. Para inferencia con contexto completo se recomienda A100/H100 o GPU consumer de alta gama con cuantizacion.
- Cabe en GPU consumer: no confirmado; el contexto de 40.960 tokens dificulta el despliegue en GPUs de 24 GB sin cuantizacion.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 16 --max-model-len 40960 --enable-auto-tool-choice --tool-call-parser hermes` y `--default-chat-template-kwargs '{"enable_thinking": false}'`. No se documentan otras opciones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Puntuacion AssetOpsGym | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (t12-lora) | LoRA r=16 sobre 8B | 40.960 | -0,11 | Apache-2.0 | Hugging Face |
| t12-lora-corrected | LoRA r=16 sobre 8B | 40.960 | 0,79 | No disponible | Hugging Face |
| Qwen3-8B base | 8B | No disponible | -0,10 | Apache-2.0 | Hugging Face |

No se dispone de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Resultado negativo: el adaptador no realiza la tarea y puntua al nivel de no hacer nada (-0,11 frente a -0,06).
- Primer turno incorrecto en todos los episodios: omite una regla de alerta e inventa otra.
- Estancamiento en el segundo turno en 24 de 30 episodios, sin emitir llamadas a herramientas.
- Requiere el `chat_template.jinja` del repositorio y desactivar el razonamiento; con la plantilla estandar de Qwen3 el comportamiento empeora.
- Entrenamiento interrumpido y reanudado, lo que introduce incertidumbre sobre la reproducibilidad exacta.
- Sesgos conocidos y riesgo de alucinacion: no documentados mas alla de la invencion de reglas de alerta.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el adaptador no es funcional para la tarea.
- No apto para produccion en el dominio objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/fsiddiqui2/qwen3-8b-assetopsgym-t12-lora
- Adaptador corregido: https://huggingface.co/fsiddiqui2/qwen3-8b-assetopsgym-t12-lora-corrected
- Repositorio AssetOpsGym: https://github.com/fsiddiqui2/AssetOpsGym
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
