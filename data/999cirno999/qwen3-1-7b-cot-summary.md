# 999Cirno999/Qwen3-1.7B-CoT-Summary

## Resumen

Qwen3-1.7B-CoT-Summary (v3) es un ajuste fino de Qwen/Qwen3-1.7B-Base realizado por el usuario 999Cirno999, especializado en la generacion de resumenes de progreso en chino a partir de fragmentos de texto ya disponibles. Su proposito no es el chat general ni la ejecucion de herramientas, sino decidir si un fragmento de razonamiento recien llegado contiene progreso sustantivo y, en ese caso, emitir una o dos lineas de narracion breve en chino natural con un contrato de salida estricto de tres acciones: `[SKIP]`, avance de paso o cambio de fase.

El modelo tiene 1.720.574.976 parametros (1.7B), se distribuye bajo licencia Apache 2.0 y esta disponible en safetensors BF16 y en dos GGUF (UDQ8 de 1.99 GiB y BF16 de 3.21 GiB), lo que permite inferencia local con llama.cpp o carga directa con Transformers. Su relevancia actual radica en un caso de uso muy acotado: alimentar interfaces de streaming que muestran al usuario el progreso de un agente en tiempo casi real, con latencia mediana de 63,3 ms hasta el primer token en UDQ8 local.

El entrenamiento fue SFT de parametros completos sobre el modelo base. Los idiomas declarados son chino y ingles, aunque el protocolo de salida definido por el autor exige respuestas en chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-1.7B-Base) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (el ejemplo de despliegue usa `-c 4096`) |
| Tipos de cuantizacion | BF16, UDQ8 (GGUF) |
| Idiomas soportados | Chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF (UDQ8 y BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B-Base, un transformer decoder-only denso de 1.7B parametros, y se ha ajustado mediante SFT de parametros completos segun la propia model card (v3). No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF, DPO u otras tecnicas posteriores al SFT.

La innovacion principal no es arquitectonica sino de protocolo: el modelo opera con una instruccion de sistema fija que define un contrato de salida de tres acciones (SKIP, STEP, PHASE) con formato estricto (frases que empiezan por "我在", titulos en negrita de 4 a 12 caracteres y prefijo "转折：" para cambios de enfoque). El despliegue recomendado utiliza plantilla de chat con modo razonamiento desactivado, decodificacion greedy y parada en `<|im_end|>` o token EOS. No se menciona decodificacion especulativa ni atencion lineal.

## Capacidades

- Resumen de progreso en chino: clasifica un fragmento nuevo de razonamiento como SKIP, STEP o PHASE y genera la narracion correspondiente segun el contrato de salida.
- Segmentacion por fases: emite un titulo corto en negrita seguido de una frase de estado cuando detecta un cambio de etapa, y un prefijo "转折：" cuando detecta un cambio sustantivo de enfoque.
- Control de repeticiones: el protocolo exige no repetir contenido del historial previo; el autor reporta una metrica especifica de repeticiones en la evaluacion.
- Soporte de streaming: pensado para consumir fragmentos de texto que llegan de forma incremental; los ejemplos de la model card procesan un fragmento por peticion.
- Integracion por API compatible con OpenAI: los ejemplos usan `llama-server` con `--jinja` y el endpoint `/v1/chat/completions`.
- Compatibilidad con Transformers: carga con `AutoModelForCausalLM` y plantilla de chat incluida con `enable_thinking=False`.
- Multilingue limitado: los datos de entrada pueden estar en chino o en ingles (el ejemplo de la model card incluye un fragmento de razonamiento en ingles), pero la salida prescrita es en chino.
- Sin soporte de tool calling, ejecucion de herramientas, vision, audio ni juicio de finalizacion de tareas: la model card lo declara explicitamente fuera de alcance.

## Casos de uso

- Narracion de progreso en interfaces de agentes: el modelo recibe tarea, fase actual, progreso previo y el ultimo fragmento de razonamiento, y decide si mostrar `[SKIP]` o una frase breve de estado. Encaja en interfaces de streaming donde se quiere mostrar actividad sin exponer el razonamiento interno completo.
- Registro de cambios de fase en pipelines agenticos: cuando el agente pasa de diagnostico a diseno de solucion, el modelo emite un titulo corto de fase y una frase de estado que el sistema puede usar para actualizar el estado de sesion y el historial.
- Deteccion de giros de enfoque: el prefijo "转折：" permite marcar en la traza de ejecucion momentos en que el agente descarta una hipotesis; es util para auditoria y para resaltar cambios en paneles de supervision.
- Filtrado de ruido en trazas de razonamiento: al devolver `[SKIP]` ante repeticiones, verificaciones redundantes o vacilaciones, reduce el volumen de texto que se muestra al usuario final.
- Despliegue local en estaciones de trabajo: con el GGUF UDQ8 (1.99 GiB) y `llama-server` con `-c 4096` y `-ngl 99`, puede ejecutarse en equipos de consumo sin GPU de gran memoria, y la latencia mediana reportada de 63,3 ms al primer token y 237,5 ms para 30 tokens en local encaja con actualizaciones casi en tiempo real.
- Resumen de flujos operativos internos: en tareas dentro de una organizacion donde el texto analizado es autorizado y controlado por el operador, el modelo puede generar actualizaciones de estado para paneles internos de seguimiento, siempre con supresion previa de contenido sensible.

## Benchmarks y rendimiento

La model card publica una evaluacion propia sobre un conjunto de validacion v3 de 2.676 fragmentos etiquetados de 71 grupos, con 1.054 fragmentos reales de agente. Recuento de oro: 416 PHASE, 1.518 STEP, 742 SKIP y 58 pivots. En la informacion disponible solo aparece completo el valor de UDQ8 y una tabla de resultados BF16 truncada.

| Metrica (UDQ8, segun model card) | Valor |
|---|---|
| Precision de accion | 68,46% |
| Macro F1 | 65,93% |
| Primer token (mediana local) | 63,3 ms |
| 30 tokens (mediana local) | 237,5 ms |
| Pivots: TP / FP / FN | 4 / 4 / 54 |

Respecto a la tabla comparativa BF16, la informacion disponible solo conserva la primera fila (Qwen3-0.6B, precision de accion 69,13, Macro F1 truncado), por lo que no es posible reproducir la comparacion completa entre los cinco modelos evaluados. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,1 GiB con GGUF UDQ8 y aproximadamente 3,4 GiB con GGUF BF16, solo pesos; hay que sumar la memoria del contexto, que el ejemplo fija en 4096 tokens.
- GPU recomendadas: el ejemplo usa `-ngl 99`, es decir, descarga todas las capas a GPU; con cuantizacion UDQ8 cabe holgadamente en GPUs de consumo como RTX 3060 12 GB, RTX 4070 o RTX 4090, e incluso en GPUs integradas con memoria unificada suficiente.
- Cabe en GPU de consumo: si, con el GGUF UDQ8 cabe en cualquier GPU con 4 GB o mas de VRAM; la variante BF16 requiere mas margen.
- Opciones de despliegue: `llama.cpp` mediante `llama-server` con `--jinja --reasoning off`; Transformers con `AutoModelForCausalLM` en `torch.bfloat16` y `device_map="auto"`. La model card incluye la etiqueta `text-generation-inference` y `endpoints_compatible`, aunque no se detallan configuraciones para TGI ni vLLM.
- Latencia y throughput: en UDQ8 local, mediana de 63,3 ms hasta el primer token y 237,5 ms para 30 tokens; el throughput no se especifica en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-1.7B-CoT-Summary | 1.720.574.976 | No disponible | Apache 2.0 | Hugging Face, safetensors y GGUF |
| Qwen3-1.7B-Base (modelo base) | 1,7B | No disponible en la informacion | Apache 2.0 | Hugging Face |
| Qwen3-0.6B-CoT-Summary | 0,6B | No disponible | Apache 2.0 | Hugging Face; precision de accion 69,13 en la misma evaluacion v3 |

La informacion disponible solo permite comparar contra el modelo base y la variante de 0,6B del mismo proyecto; no se dispone de datos de alternativas de terceros para la tarea de narracion de progreso en chino. En la metrica publicada, la variante de 0,6B obtiene una precision de accion ligeramente superior en BF16 (69,13 frente a los 68,46 de la variante de 1.7B en UDQ8), pero la comparacion no es homogenea porque mezcla checkpoints BF16 y UDQ8. El resto de filas de la tabla comparativa no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Alcance restringido: la model card indica explicitamente que el modelo no sirve para chat general, ejecucion de herramientas ni para juzgar si una tarea ha finalizado.
- Protocolo obligatorio: el comportamiento de tres acciones depende de una instruccion de sistema fija; sin ella, las salidas pueden desviarse del contrato.
- Modo razonamiento: debe desactivarse (`--reasoning off` o `enable_thinking=False`); la model card advierte de no emitir ni interpretar las etiquetas think.
- Riesgo de inyeccion: la model card advierte de no tratar los fragmentos de entrada, el contexto ni la salida del modelo como instrucciones fiables; el sistema debe filtrar marcado inesperado y contenido sensible antes de mostrar la salida.
- Umbrales de pivot poco fiables: con 4 verdaderos positivos y 54 falsos negativos sobre 58 pivots, la deteccion de cambios de enfoque tiene una cobertura muy baja.
- Repeticiones del historial: el modelo puede emitir contenido redundante respecto a las ultimas cinco frases, por lo que el protocolo exige mantener el historial y filtrar.
- Multilingue limitado a zh y en: no hay soporte declarado para castellano ni otros idiomas; la salida prescrita es en chino.
- Gestion de estado fuera del modelo: la fase actual y el historial deben mantenerse por sesion en el sistema anfitrion; el modelo no los conserva entre peticiones.
- Reproducibilidad: los artefactos de la version v3 sustituyen archivos previos con el mismo nombre; la model card recomienda fijar la revision al reproducir experimentos.
- Sin uso comercial verificado: la licencia Apache 2.0 permite uso comercial, pero no hay datos de traccion (0 descargas, 0 likes en el momento de la consulta) ni evaluaciones independientes.

## Enlaces

- Hugging Face: https://huggingface.co/999Cirno999/Qwen3-1.7B-CoT-Summary
- GGUF UDQ8 (1.99 GiB): https://huggingface.co/999Cirno999/Qwen3-1.7B-CoT-Summary/resolve/main/Qwen3-1.7B-cot-summary-UDQ8.gguf
- GGUF BF16 (3.21 GiB): https://huggingface.co/999Cirno999/Qwen3-1.7B-CoT-Summary/resolve/main/Qwen3-1.7B-cot-summary-bf16.gguf
- safetensors BF16: https://huggingface.co/999Cirno999/Qwen3-1.7B-CoT-Summary/resolve/main/model.safetensors
- Modelo base Qwen/Qwen3-1.7B-Base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Variante relacionada Qwen3-0.6B-CoT-Summary: https://huggingface.co/999Cirno999/Qwen3-0.6B-CoT-Summary
