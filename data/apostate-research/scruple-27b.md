# Apostate-Research/Scruple-27B

## Resumen

Scruple-27B es un adaptador LoRA experimental publicado por Apostate Research sobre el modelo base Qwen/Qwen3.8-27B. Su proposito no es mejorar capacidades generales, sino estudiar como un modelo decide que falta evidencia en una tarea de lectura de primer token con opciones A, B y UNKNOWN. El adaptador modifica unicamente una fila de la cabeza de salida no atada del modelo original mediante un vector aprendido de longitud 5.120 que altera la puntuacion del token 49649 (UNKNOWN).

El autor lo presenta explicitamente como un experimento de investigacion, no como un modelo listo para produccion: recomienda mantener Qwen original para la tarea evaluada. En doce temas ficticios nuevos, el adaptador completo 9/12 respuestas correctas frente a 8/12 del modelo base, redujo las conjeturas no soportadas de 3/24 a 1/24 y aumento las retractaciones en registros respondibles de 4/48 a 7/48. El total de aciertos bajo de 65/72 a 64/72, por lo que no cumplio los criterios de avance definidos en su protocolo.

Su relevancia es metodologica: publica los pesos, los datos de entrenamiento, una version del adaptador en vector float32 y un kit de reajuste offline ejecutable en un portatil, lo que permite reproducir y refutar el compromiso entre abstenerse y acertar. El repositorio ocupa 0,0 GB y registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango uno sobre la cabeza de salida no atada de Qwen3.8-27B (transformador base) |
| Parametros totales | No disponible (el adaptador modifica una fila de 5.120 entradas del token UNKNOWN) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No evaluados; el autor solo verifico el adaptador sin fusionar y en precision completa |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 para el adaptador; AGPL-3.0-or-later para las herramientas Python; CC BY 4.0 para los registros originales |
| Formato de pesos | PEFT (adapter_config.json + adapter_model.safetensors); alternativa row.safetensors en float32 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango uno aplicado sobre la cabeza de salida no atada del modelo base Qwen/Qwen3.8-27B, fijado a la revision 37561816e66b5b9153b1b64c10968c18c1e6f4a0. El selector tiene una unica entrada distinta de cero. El efecto practico es un vector aprendido de 5.120 dimensiones que desplaza la puntuacion del token 49649 (UNKNOWN), dejando intactas las demas filas. Para un mismo prefijo, el adaptador preserva el orden relativo de todos los demas tokens; si la generacion cambia un token, los prefijos posteriores pueden divergir.

El entrenamiento se realizo sobre el dataset Apostate-Research/Scruple en una tarea de lectura de primer token con opciones A, B y UNKNOWN. El procedimiento de seleccion y los hashes quedan registrados en fit.json, y el modelo base queda fijado en source.json. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset, ni el uso de RLHF o DPO. El kit scruple.zip contiene caracteristicas guardadas de la ultima capa de una ejecucion de Qwen y recalcula el ajuste sin descargar pesos ni instalar paquetes.

## Capacidades

- Lectura de primer token sobre pasajes de texto con opciones A, B y UNKNOWN para estudiar el comportamiento de abstencion.
- Seleccion entre dos respuestas candidatas en una sola pasada forward.
- Control de intensidad del efecto mediante escalado del adaptador (por ejemplo, --scale 0.25) y exportacion de ediciones propias.
- Exposicion del efecto y de los pasos de reproduccion para tareas de auditoria y analisis del compromiso entre conjetura y retractacion.
- No se describe soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni generacion libre en conversacion.

## Casos de uso

- Estudio academico de la abstencion: permite analizar como una modificacion puntual en la distribucion de salida altera la decision entre responder y declarar UNKNOWN en una tarea controlada.
- Auditoria de comportamiento del modelo base: la edicion ayuda a aislar cuanto peso recibe el token UNKNOWN frente a las opciones reales en preguntas con evidencia ambigua.
- Reproduccion y refutacion de resultados: el kit scruple.zip ejecuta el reajuste offline en Python 3.11 o posterior y comprueba los bytes publicados, lo que facilita verificar o criticar el experimento.
- Analisis del compromiso entre conjeturas y retractaciones: con los registros del dataset se puede medir como una edicion reduce las conjeturas no soportadas y aumenta las retractaciones en registros respondibles.
- Investigacion sobre edicion de pesos: el ejemplo de rango uno sobre una fila concreta sirve como metodologia para editar comportamientos especificos sin tocar el resto de la matriz.
- Pruebas de control en laboratorio: los doce controles separados mencionados en la model card permiten validar e evaluar variantes del adaptador antes de aplicarlas a nuevos conjuntos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre doce temas ficticios nuevos:

| Metrica | Qwen3.8-27B base | Scruple-27B | Variacion |
|---|---|---|---|
| Temas completados correctamente | 8/12 | 9/12 | +1/12 |
| Conjeturas no soportadas | 3/24 | 1/24 | -2/24 |
| Retractaciones en registros respondibles | 4/48 | 7/48 | +3/48 |
| Total correcto | 65/72 | 64/72 | -1/72 |
| Controles separados | 12/12 | 12/12 | sin cambio |

Interpretacion del autor: el adaptador perdio tres respuestas soportadas y no cumplio los criterios de avance del protocolo. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El modelo base ocupa aproximadamente 56 GB en disco en BF16, por lo que se requiere memoria adicional considerable para inferencia.
- GPU recomendadas: no disponible. El procedimiento de evaluacion documentado se ejecuto en Linux, Python 3.12, BF16 y CPU PyTorch 2.16.0.
- Cabe en GPU de consumidor: no disponible para el modelo base en BF16. El kit scruple.zip de reajuste se ejecuta en un portatil en Python 3.11 o posterior.
- Opciones de despliegue: PEFT con el modelo base Qwen3.8-27B fijado a la revision 37561816e66b5b9153b1b64c10968c18c1e6f4a0, script ask.py incluido y scruple.zip para reajuste offline. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El autor advierte de que la primera llamada puede tardar y que la fusion y la cuantizacion cambian el redondeo y no fueron evaluadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Scruple-27B | Adaptador LoRA de rango uno sobre Qwen3.8-27B | No disponible | 64/72 aciertos, 1/24 conjeturas | Apache 2.0 (adaptador) | Hugging Face, PEFT |
| Qwen3.8-27B | 27.000 millones en nomenclatura | No disponible | 65/72 aciertos, 3/24 conjeturas | Apache 2.0 | Hugging Face, revision fijada |
| Adaptador con instruccion extra | Mismo modelo base | No disponible | Elimina conjeturas y retiene 8 respuestas soportadas | No disponible | Space dapat |
| Alternativas de terceros | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo experimental: el propio autor recomienda mantener Qwen original para la tarea evaluada y evitar habilitar el adaptador para chat general.
- La edicion puede afectar a la palabra UNKNOWN en cualquier posicion donde aparezca, no solo en tareas de lectura de primer token.
- No mide conversacion libre, fiabilidad factual general ni eliminacion de rechazos.
- Solo se verifico el adaptador sin fusionar y en precision completa; la fusion y la cuantizacion pueden alterar el redondeo y no han sido evaluadas.
- En caso de empate cercano, como el ejemplo del barco frente a UNKNOWN en el registro de la validacion, la regla fija puede elegir el token de menor ID y el resultado puede variar en otros entornos de ejecucion.
- El criterio de avance del protocolo no se cumplio: perdio tres respuestas soportadas y el total de aciertos bajo de 65/72 a 64/72.
- La evaluacion se limito a textos en ingles y a doce temas ficticios nuevos.
- No debe aplicarse a la vez el adaptador PEFT y row.safetensors, ya que ambos representan la misma correccion.
- Las herramientas Python del proyecto usan AGPL-3.0-or-later, con implicaciones para redistribucion en produccion.
- Licencia Apache 2.0 para el adaptador, CC BY 4.0 para los registros originales y Apache 2.0 heredada del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Apostate-Research/Scruple-27B
- Dataset: https://huggingface.co/datasets/Apostate-Research/Scruple
- Demo (control de intensidad): https://huggingface.co/spaces/Apostate-Research/Scruple
- Estudio: https://github.com/amiriteorg/apostate/tree/main/research/dissent/scruple
- Protocolo: https://github.com/amiriteorg/apostate/blob/7172501f44fb72d82ee00de893e6fb9748887a1a/research/dissent/scruple/PROTOCOL.md
- Reproduccion: https://github.com/amiriteorg/apostate/blob/main/research/dissent/scruple/REPRODUCE.md
- Kit de reajuste: https://huggingface.co/Apostate-Research/Scruple-27B/resolve/main/scruple.zip?download=true
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/tree/37561816e66b5b9153b1b64c10968c18c1e6f4a0
- Paper LoRA: https://arxiv.org/abs/2106.09685
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
