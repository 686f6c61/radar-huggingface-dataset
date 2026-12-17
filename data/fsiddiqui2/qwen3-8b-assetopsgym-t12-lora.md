# fsiddiqui2/qwen3-8b-assetopsgym-t12-lora

## Resumen

`fsiddiqui2/qwen3-8b-assetopsgym-t12-lora` es un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen3-8B para imitar una politica experta en el entorno simulado AssetOpsGym, en el que un agente monitoriza un chiller industrial mediante tool calling durante 60 dias y programa mantenimiento antes de que falle. El autor lo publica explicitamente como un resultado negativo: el adaptador no aprende la tarea y puntua al nivel de no hacer nada.

El interes de esta ficha no reside en el rendimiento del adaptador, sino en su valor como caso reproducible de fallo en el ajuste fino con LoRA sobre tareas de tool calling de horizonte largo. El repositorio ocupa 0,2 GB y contiene unicamente los pesos del adaptador, la plantilla de chat modificada y el perfil de `torch.profiler` del entrenamiento; los pesos completos del modelo base deben descargarse por separado.

La relevancia actual es metodologica: documenta con detalle como un LoRA con perdida muy baja en entrenamiento (0,009 en los ultimos 8 pasos) puede degradar el comportamiento del modelo base en evaluacion, y proporciona artefactos (perfil, scripts de evaluacion, resultados) para reproducir el diagnostico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (modelo base Qwen/Qwen3-8B) |
| Parametros totales | No disponible (adaptador LoRA r=16 sobre Qwen3-8B; el repo pesa 0,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens requeridos para los episodios de evaluacion |
| Tipos de cuantizacion | No disponible (el adaptador se sirve en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA con r=16, alpha=32 y dropout 0,05 aplicado a todas las proyecciones de atencion y MLP de Qwen3-8B. La perdida se calcula unicamente sobre los turnos del asistente. El entrenamiento uso 164 episodios expertos de aproximadamente 38.000 tokens cada uno, durante 2 epocas, 41 pasos con batch efectivo de 8 (batch 1 x 8 de acumulacion), learning rate 1e-4 con scheduler coseno, sobre una unica A100 de 80 GB.

Un detalle relevante es que el entrenamiento no fue una ejecucion ininterrumpida: se corto en el paso 38 y se reanudo desde el adaptador del paso 30 con un estado de AdamW nuevo. El autor indica que las perdidas en los pasos repetidos coinciden con una diferencia inferior a 0,001, y que la perdida media en los ultimos 8 pasos fue de 0,009. El modelo se entreno con un bloque think vacio en cada turno del asistente, lo que obliga a usar la plantilla `chat_template.jinja` incluida en el repositorio y a desactivar el modo thinking en Qwen3, ya que la plantilla nativa de Qwen3 elimina ese bloque de los turnos pasados.

## Capacidades

- Generacion de texto conversacional en el formato de chat de Qwen3, con el bloque think vacio.
- Tool calling en el formato Hermes, tal y como se configura en el ejemplo de despliegue con vLLM (`--tool-call-parser hermes`).
- Capacidad teorica de razonamiento multi-paso sobre historiales largos de hasta 40.960 tokens, heredada del modelo base.
- Capacidades multilingues del modelo base Qwen3-8B (no detalladas en la model card).
- **Advertencia**: en la evaluacion realizada, el adaptador no ejecuta correctamente la tarea para la que fue entrenado. Su primer turno es incorrecto en todos los episodios (omite una regla de alerta e inventa otra) y en 24 de 30 episodios su segundo turno anuncia que avanzara el tiempo sin emitir ninguna llamada a herramienta, terminando el episodio poco despues. Cuando se le proporciona el historial del experto, si llama a herramientas en los 6 turnos probados.

## Casos de uso

- Reproduccion de resultados negativos en ajuste fino: el adaptador permite replicar el experimento completo (164 episodios, 41 pasos, A100 80 GB) y verificar que un LoRA con perdida de entrenamiento muy baja puede no transferir a la tarea objetivo.
- Diagnostico de fallos en tool calling: los patrones de error documentados (omision de reglas, invencion de reglas, anuncio de acciones sin llamada a herramienta) sirven como referencia para disenar baterias de evaluacion que detecten este tipo de degeneracion.
- Estudio de sensibilidad a la plantilla de chat: el caso ilustra como la eliminacion del bloque think en turnos pasados por parte de la plantilla nativa de Qwen3 puede romper la coherencia del historial, y como una plantilla modificada corrige el formato.
- Analisis de rendimiento de entrenamiento: el repositorio incluye la traza de `torch.profiler` en `profile/`, util para estudiar el coste de entrenar LoRA sobre secuencias de 38.000 tokens en una A100 80 GB.
- Comparacion de politicas en entornos simulados: los resultados del autor (experto 0,87; no hacer nada -0,06; Qwen3-8B base -0,10; adaptador -0,11 sobre 30 episodios, 10 escenarios, semillas 2000-2002, temperatura 0) permiten calibrar metricas de evaluacion en tareas de mantenimiento predictivo simulado.
- Referencia para investigacion sobre agentes de horizonte largo: el requisito de 40.960 tokens de contexto y el fallo en el segundo turno son un punto de partida para estudiar por que los agentes pierden consistencia en horizontes largos.

## Benchmarks y rendimiento

| Agente | Episodios de test | Puntuacion media |
|---|---|---|
| Experto imitado | 100 | 0,87 |
| No hacer nada | 30 | -0,06 |
| Qwen3-8B base | 30 | -0,10 |
| Este adaptador | 30 | -0,11 |

Las puntuaciones se definen con 1 para un oraculo que conoce el fallo y 0 para una regla de umbral simple. La evaluacion cubre 10 escenarios, semillas 2000-2002 y temperatura 0. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el adaptador pesa 0,2 GB y se suma al modelo base Qwen3-8B. Con contexto de 40.960 tokens, la memoria de la cache KV es el factor dominante y excede lo que cabe en GPUs de consumo.
- GPU recomendadas: el entrenamiento se realizo en una A100 de 80 GB. Para servir episodios de 40.960 tokens se recomienda A100 80 GB o H100; no se especifican alternativas.
- GPU de consumo: no cabe con el contexto completo de 40.960 tokens; el adaptador en si es ligero, pero la ventana de contexto requerida lo descarta en GPUs de consumo.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 16 --lora-modules expert=t12-lora --max-model-len 40960`, plantilla `chat_template.jinja` del repositorio, `--default-chat-template-kwargs '{"enable_thinking": false}'`, `--enable-auto-tool-choice` y `--tool-call-parser hermes`. No se documentan otras opciones (llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en AssetOpsGym | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (LoRA sobre Qwen3-8B) | Adaptador r=16 sobre 8B | 40.960 tokens | -0,11 (30 episodios) | Apache 2.0 | Hugging Face |
| Qwen3-8B base | 8B | No disponible en la informacion | -0,10 (30 episodios) | Apache 2.0 | Hugging Face |
| Politica experta imitada | No disponible | No disponible | 0,87 (100 episodios) | No disponible | No disponible |
| Regla de umbral simple | No aplica | No aplica | 0 (referencia) | No aplica | No disponible |

No se han identificado en la informacion disponible otros adaptadores LoRA comparables para AssetOpsGym.

## Limitaciones y advertencias

- El adaptador es un resultado negativo: no realiza la tarea y puntua al nivel de no hacer nada (-0,11 frente a -0,06 de la politica nula).
- Su primer turno es incorrecto en todos los episodios evaluados: omite una regla de alerta e inventa otra.
- En 24 de 30 episodios anuncia que avanzara el tiempo sin emitir llamada a herramienta, lo que termina el episodio.
- Requiere la plantilla `chat_template.jinja` del repositorio y el modo thinking desactivado; con la plantilla nativa de Qwen3 el comportamiento puede diferir.
- Requiere un contexto de 40.960 tokens para reproducir los episodios, lo que limita su despliegue a GPUs de gran memoria.
- El entrenamiento se interrumpio en el paso 38 y se reanudo desde el paso 30 con estado de AdamW nuevo; aunque el autor reporta consistencia de perdidas, la ejecucion no fue continua.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinacion especificos del adaptador; el modelo base Qwen3-8B conserva los suyos propios.
- Licencia Apache 2.0 permite uso comercial, pero el adaptador no es funcional para la tarea entrenada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fsiddiqui2/qwen3-8b-assetopsgym-t12-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio AssetOpsGym: https://github.com/fsiddiqui2/AssetOpsGym
- Analisis completo y perfil de entrenamiento: `t12/PROFILE.md` y `T12_RESULTS.md` en el repositorio AssetOpsGym
- Traza de `torch.profiler`: carpeta `profile/` del repositorio del adaptador
