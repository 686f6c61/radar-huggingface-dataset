# DevParker/Forth-in-Weights-Qwen3-4B-GGUF

## Resumen

Forth-in-Weights-Qwen3-4B-GGUF es un checkpoint experimental publicado por DevParker que parte del modelo base Qwen/Qwen3-4B (4.963.741.696 parametros segun los metadatos del Hub) y le anade un bloque extra de control que actua como controlador neurosimbolico en pesos. La idea central es que el modelo pueda invocar un programa Forth almacenado en sus propios pesos, ejecutar instrucciones durante la decodificacion y convertir el resultado en su siguiente comando. Es un trabajo de investigacion sobre neurosimbolismo y autoinvocacion, no un modelo de proposito general.

El autor documenta un protocolo de dos comandos en el que el modelo, ante una pregunta de aprobacion ("sign-off"), decide llamar al programa Forth embebido, ejecutarlo y responder con un veredicto (`TEST` o `CLOSE` en el ejemplo del autor). Segun la model card, en 12 preguntas de handoff retenidas y bajo dos historiales de recibo distintos produjo la traza y el comando esperados en 24/24 casos, y respondio directamente en 24/24 casos informativos. Cambiando solo el veredicto devuelto se invirtio el siguiente comando en 6 de 6 intervenciones.

La relevancia es metodologica: demuestra que se pueden insertar pesos de control interpretables dentro de un transformer y obtener comportamiento de llamada a herramienta determinista en un dominio acotado. La distribucion es un unico GGUF F16 (9,9 GB de repositorio) con tokenizer embebido, licencia Apache 2.0 heredada de Qwen3-4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 (bloque base) mas un bloque Qwen3 adicional de control neurosimbolico con pesos de feed-forward que implementan transiciones de instrucciones Forth |
| Parametros totales | 4.963.741.696 (metadatos del Hub, incluye pesos del controlador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de ejecucion usa `-c 512` en llama-server |
| Tipos de cuantizacion | F16 (unico fichero publicado: `forth-self-invoking-4b-f16.gguf`) |
| Idiomas soportados | no disponible (la model card no declara idiomas; el base es Qwen3-4B) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), tokenizer embebido |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3-4B y anade un bloque Qwen3 extra. Ese bloque recupera mediante atencion uno de ocho slots de instruccion del prompt y lee la ultima escritura de flag; sus pesos de feed-forward implementan las transiciones de instrucciones Forth. Cada token de estado generado transporta la posicion de la siguiente instruccion y hasta dos valores booleanos de pila. Un almacenamiento puede afectar a una invocacion posterior si se conserva el historial de tokens original. Ademas se anaden vocabulario y cuatro filas de salida ajustadas que ensenan a Qwen cuando emitir el token de llamada y como actuar ante el veredicto.

No se documenta en la informacion disponible el numero de tokens de entrenamiento del modelo base ni el proceso de RLHF/DPO de Qwen3-4B. El autor describe el ajuste del controlador como "fitted output rows" y presenta experimentos de autoinvocacion, builder del modelo y un writeup tecnico en el repositorio `BANTAM-ADMIN/forth-in-weights-lab`. El backend de referencia es la build de CPU de llama.cpp en el commit `779b413`. El ejemplo de Mandelbrot mencionado en la model card usa un procesador Forth de 16 bits separado, no este checkpoint.

## Capacidades

- Generacion de texto conversacional heredada de Qwen3-4B.
- Autoinvocacion de un programa Forth embebido en los pesos durante la decodificacion.
- Ejecucion de instrucciones Forth con pila booleana y estado de flag, con hasta dos valores booleanos por token de estado.
- Emision de un token de llamada cuando el modelo decide invocar el programa, y actuacion sobre el veredicto devuelto (`TEST` / `CLOSE` en el ejemplo).
- Protocolo de workspace de dos comandos con historial de eventos y de recibos.
- Respuesta directa a preguntas informativas sin invocar el programa (24/24 en las pruebas del autor).
- Soporte de tool calling generico: no disponible; el mecanismo documentado es especifico del controlador Forth.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion en neurosimbolismo: usar el checkpoint como banco de pruebas para estudiar como un transformer puede alojar un interprete de instrucciones en sus pesos y decidir cuando invocarlo, reproduciendo los experimentos de autoinvocacion del repositorio.
- Validacion de protocolos de handoff: ejecutar el cliente `ask_controller.py` con eventos `edited` y `checked` para comprobar que el modelo emite `run TEST` tras una edicion y `done CLOSE` tras una comprobacion, y que invertir el veredicto invierte el siguiente comando.
- Pruebas de determinismo y trazabilidad: el modelo emite estados intermedios con posicion de instruccion y valores de pila, lo que permite auditar cada paso de la ejecucion en lugar de inspeccionar solo la salida final.
- Demostraciones interactivas: el autor publica un Space en el navegador y una UI web local en Docker para probar preguntas de sign-off nuevas y editar la palabra Forth sin tocar el modelo base.
- Estudio de edicion de pesos y control de activaciones: el checkpoint sirve de base para el experimento derivado "Qwen Loves Golden Gate Claude", que anade un parche de activaciones controlado por Forth, util para comparar respuestas con y sin parche.
- Evaluacion de despliegue en CPU: al ser un GGUF F16 ejecutable con `llama-server -ngl 0`, permite medir latencia y comportamiento en un entorno sin GPU con un contexto pequeno (512 tokens en el ejemplo).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de evaluacion son los del autor en su dominio acotado:

| Prueba | Resultado |
|---|---|
| Preguntas de handoff retenidas (12, bajo dos historiales de recibo) | traza y comando esperados en 24/24 |
| Preguntas informativas | respuesta directa en 24/24 |
| Intervenciones cambiando solo el veredicto | siguiente comando invertido en 6/6 |

No hay datos de MMLU, HumanEval, GSM8K ni comparativas con otros modelos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: el unico fichero publicado es F16 de aproximadamente 9,9 GB, por lo que la inferencia completa en GPU requiere del orden de 10 GB de VRAM mas overhead de contexto.
- GPU recomendadas: no disponibles en la informacion; por tamano, encaja en GPUs consumer de 12 GB o mas (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4090) y en A100/H100 sin problema.
- Ejecucion en CPU: el backend de referencia documentado es la build de CPU de llama.cpp con `-ngl 0`, de modo que funciona sin GPU.
- Opciones de despliegue: llama.cpp (`llama-server`), con los comandos exactos de la model card; no se documentan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Forth-in-Weights-Qwen3-4B-GGUF | 4.963.741.696 | no disponible | Qwen3-4B + controlador Forth en pesos | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3-4B | ~4B | no disponible en esta ficha | LLM generalista | Apache 2.0 | Hugging Face |
| DevParker/Forth-in-Weights-16bit | no disponible | no disponible | Procesador Forth de 16 bits separado (Mandelbrot) | no disponible | Hugging Face |
| DevParker/Qwen-Loves-Golden-Gate-Claude-4B-GGUF | no disponible | no disponible | Checkpoint derivado con parche de activaciones controlado por Forth | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El comportamiento documentado se limita a un protocolo de dos comandos con prompts emparejados y escritos por el autor; no hay evidencia de generalizacion fuera de ese dominio.
- Los resultados 24/24 y 6/6 provienen de pruebas del propio autor sobre 12 preguntas retenidas y no de un benchmark independiente.
- El modelo no declara idiomas soportados; no se debe asumir multilingue sin verificar.
- No hay datos de sesgos, tasas de alucinacion ni evaluaciones de seguridad.
- La licencia Apache 2.0 se hereda de Qwen3-4B; el autor indica que el LICENSE incluido reproduce la licencia upstream, pero conviene revisar la atribucion al redistribuir.
- El contexto de ejecucion del ejemplo es de 512 tokens; no se documenta el contexto maximo real del checkpoint.
- El bloque de control anade vocabulario y filas de salida ajustadas, por lo que el tokenizer y el comportamiento no son intercambiables con Qwen3-4B estandar.
- Uso en produccion: no recomendado fuera de investigacion; es un artefacto experimental con 1320 descargas y 0 likes en el momento de la consulta.
- El fichero F16 ocupa aproximadamente 9,9 GB; no hay cuantizaciones mas ligeras publicadas en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/DevParker/Forth-in-Weights-Qwen3-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Space de demostracion: https://huggingface.co/spaces/DevParker/forth-in-weights
- Repositorio de codigo, ejecuciones y evidencia: https://github.com/BANTAM-ADMIN/forth-in-weights-lab
- UI web local en Docker: https://github.com/BANTAM-ADMIN/forth-in-weights-lab/tree/main/live
- Experimentos de autoinvocacion: https://github.com/BANTAM-ADMIN/forth-in-weights-lab/tree/main/experiments/self-invocation
- Builder del modelo: https://github.com/BANTAM-ADMIN/forth-in-weights-lab/blob/main/experiments/llama-harness/build_model.py
- Writeup tecnico: https://github.com/BANTAM-ADMIN/forth-in-weights-lab/blob/main/docs/WRITEUP.md
- Checkpoint derivado con parche de activaciones: https://huggingface.co/DevParker/Qwen-Loves-Golden-Gate-Claude-4B-GGUF
- Procesador Forth de 16 bits: https://huggingface.co/DevParker/Forth-in-Weights-16bit
- Build de llama.cpp de referencia: https://github.com/ggml-org/llama.cpp/tree/779b413a673d8c05b3be7c7108bf5d5e45841f9b
