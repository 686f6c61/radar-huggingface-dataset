# DevParker/Forth-in-Weights-Qwen3-4B-GGUF

## Resumen

Forth in Weights · Qwen3-4B es un experimento de investigacion neurosimbolica publicado por DevParker que parte del modelo base Qwen3-4B (4.963.741.696 parametros) y le anade un bloque extra de controlador capaz de seleccionar y ejecutar instrucciones de un programa Forth embebido en los propios pesos durante la decodificacion. El modelo no se limita a generar texto: cuando se le presenta una pregunta junto con un programa, un historial de eventos y un workspace, puede emitir un token de llamada, ejecutar la instruccion correspondiente y convertir el resultado booleano en su siguiente comando (por ejemplo, pasar de `TEST` a `CLOSE` segun el veredicto).

La relevancia es fundamentalmente investigadora: demuestra un mecanismo de auto-invocacion determinista dentro de un transformer, donde un bloque Qwen3 adicional recupera por atencion uno de ocho slots de instruccion del prompt y lee la ultima escritura de un flag, mientras que las capas feed-forward implementan las transiciones de instruccion. Cada token de estado generado transporta la siguiente posicion de instruccion y hasta dos valores booleanos de pila.

Se distribuye unicamente como GGUF F16 (9,9 GB de repositorio) para llama.cpp, con licencia Apache 2.0 heredada de Qwen3-4B. No es un modelo de proposito general: es un artefacto de laboratorio con un protocolo de workspace de dos comandos y prompts emparejados y autorados, pensado para reproducir el experimento, no para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 con bloque controlador adicional (neurosimbolico, Forth embebido) |
| Parametros totales | 4.963.741.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens en la configuracion de ejecucion documentada (`-c 512`) |
| Tipos de cuantizacion | F16 (unico fichero publicado: `forth-self-invoking-4b-f16.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), tokenizer embebido |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B y le incorpora un bloque Qwen3 extra que actua como controlador. Ese bloque recupera mediante atencion uno de ocho slots de instruccion presentes en el prompt y lee la ultima escritura de un flag; sus pesos feed-forward implementan las transiciones de instruccion del interprete Forth. Cada token de estado generado codifica la siguiente posicion de instruccion y hasta dos valores booleanos de pila, de modo que una escritura en memoria puede afectar a una invocacion posterior si se conserva el historial de tokens original. Ademas se anaden al vocabulario y a los pesos cuatro filas de salida ajustadas que ensenan a Qwen cuando emitir el token de llamada y como actuar sobre el veredicto.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO sobre el modelo base. El ajuste descrito es especifico: filas de salida y pesos del controlador para el protocolo de workspace, con evaluacion sobre preguntas emparejadas y autoradas. El backend de referencia es la build CPU estandar de llama.cpp en el commit 779b413, con `llama-server`, `-ngl 0`, contexto 512 y un unico slot (`-np 1`).

## Capacidades

- Generacion de texto conversacional heredada de Qwen3-4B.
- Auto-invocacion de un programa Forth embebido en los pesos durante la decodificacion.
- Seleccion de instruccion entre ocho slots a partir del prompt y lectura del ultimo flag escrito.
- Ejecucion de transiciones de instruccion implementadas en capas feed-forward.
- Emision de tokens de estado que transportan posicion de instruccion y hasta dos valores booleanos de pila.
- Conversion del veredicto booleano en el siguiente comando del workspace (por ejemplo, `TEST` tras una edicion y `CLOSE` tras una comprobacion).
- Respuesta directa a preguntas informativas sin invocar el programa.
- Soporte de tool calling / function calling: no disponible como capacidad general; la unica "herramienta" es el interprete Forth interno.
- Soporte de agentes y razonamiento multi-paso: limitado al protocolo de workspace de dos comandos descrito.
- Capacidades multilingues: no disponible.
- Capacidades especiales: modo de auto-invocacion con etiquetas think heredadas del modelo base (no documentadas en esta model card).

## Casos de uso

- Reproduccion del experimento de auto-invocacion: descargar el GGUF F16, levantar `llama-server` con `-ngl 0 -c 512 -np 1` y ejecutar `examples/ask_controller.py` con los eventos `edited`, `checked` y la variante con `--word 'flag @ 1 xor'` para observar como cambia el comando generado.
- Investigacion en modelos neurosimbolicos: usar el checkpoint como banco de pruebas para estudiar como un transformer puede implementar un interprete determinista en sus pesos y que fidelidad mantiene bajo historiales de recibos distintos.
- Validacion de mecanismos de control en decodificacion: analizar el bloque controlador (recuperacion por atencion de slots y transiciones en feed-forward) como referencia para disenar arquitecturas hibridas simbolicamente interpretables.
- Docencia y divulgacion tecnica: el Space interactivo y los ejemplos del repositorio permiten mostrar en navegador como un modelo elige entre `TEST` y `CLOSE` segun el veredicto, sin operaciones de fichero ni de shell por parte del cliente.
- Estudio de robustez de invocaciones: los experimentos de coding posteriores documentan llamadas omitidas y prematuras, utiles para medir limites del mecanismo en escenarios menos emparejados que los prompts autorados.
- Pruebas de integracion con llama.cpp: servir el modelo con la build de referencia y verificar la paridad de trazas frente a los resultados publicados (24/24 en trazas esperadas y 24/24 en casos informativos) como test de regresion del runtime.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son los del protocolo interno del experimento, no benchmarks estandar:

| Evaluacion | Resultado |
|---|---|
| Preguntas de handoff retenidas (12) bajo dos historiales de recibo | traza y comando esperados en 24/24 |
| Casos informativos | respuesta directa en 24/24 |
| Intervenciones cambiando solo el veredicto devuelto | inversion del siguiente comando en 6/6 |
| Experimentos de coding posteriores | llamadas omitidas y prematuras observadas |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el unico fichero publicado es F16 de aproximadamente 9,9 GB; en CPU con `-ngl 0` no requiere VRAM y la memoria principal debe cubrir el modelo mas el contexto de 512 tokens.
- GPU recomendadas: no disponibles en la informacion; al ser F16 y con backend CPU de referencia, cualquier GPU con al menos 10-12 GB libres podria alojarlo si se habilitan capas en GPU, aunque no esta documentado.
- Cabe en GPU de consumo: previsiblemente en tarjetas con 12 GB o mas en F16 (por ejemplo, RTX 3060 12 GB, RTX 4070 Ti, RTX 4090), si bien el autor no lo certifica; no se han publicado cuantizaciones menores (Q8, Q4) que reducirian el requisito.
- Opciones de despliegue: llama.cpp con `llama-server` (build 779b413 documentada), descarga via Hugging Face CLI; no se mencionan vLLM, TGI, Ollama ni otros runtimes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Forth in Weights · Qwen3-4B | 4,96 B | 512 (config documentada) | Neurosimbolico con interprete Forth embebido | Apache 2.0 | GGUF F16 en HF |
| Qwen/Qwen3-4B | 4 B aprox. | no disponible en esta ficha | LLM generalista | Apache 2.0 | safetensors y GGUF en HF |
| DevParker/Forth-in-Weights-Hexaforth16 | no disponible | no disponible | Procesador Hexaforth-16 separado (Mandelbrot) | no disponible | HF |

La comparacion con modelos generalistas de 4 B no es directa: este checkpoint no compite en benchmarks de lenguaje, sino que anade un mecanismo de control determinista sobre Qwen3-4B. Frente al modelo base, la diferencia practica es el bloque controlador, el vocabulario ampliado y las filas de salida ajustadas; el resto de capacidades linguisticas se heredan sin evaluacion publicada en esta ficha.

## Limitaciones y advertencias

- Modelo de investigacion: el propio autor lo etiqueta como `research` y lo describe como experimento, no como modelo de produccion.
- Protocolo restringido: funciona con prompts emparejados y autorados en un workspace de dos comandos; fuera de ese formato no hay garantias.
- Llamadas omitidas y prematuras: documentadas en los experimentos de coding posteriores.
- Dependencia de checkpoint externo: el seguimiento del primer token cambia entre checkpoints separados en un wrapper del host; no es una capacidad unica del GGUF.
- Contexto corto en la configuracion de referencia (512 tokens) y un solo slot (`-np 1`).
- Unica cuantizacion F16: sin alternativas Q4/Q8 publicadas, el despliegue en hardware limitado no esta cubierto.
- Idiomas soportados no declarados; no hay evaluacion multilingue.
- Riesgo de alucinacion: inherente al modelo base Qwen3-4B; el controlador no elimina errores linguisticos fuera del protocolo.
- Sesgos: no documentados en la informacion disponible; se heredan los del modelo base.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero el valor practico fuera de investigacion es muy limitado y el autor no ofrece garantias.
- El cliente de ejemplo no realiza operaciones de fichero ni de shell; cualquier extension que las anada queda fuera del alcance disenado.

## Enlaces

- Hugging Face: https://huggingface.co/DevParker/Forth-in-Weights-Qwen3-4B-GGUF
- Demo en navegador: https://huggingface.co/spaces/DevParker/forth-in-weights
- Repositorio del proyecto: https://github.com/BANTAM-ADMIN/forth-in-weights-lab
- Experimentos de auto-invocacion: https://github.com/BANTAM-ADMIN/forth-in-weights-lab/tree/main/experiments/self-invocation
- Constructor del modelo: https://github.com/BANTAM-ADMIN/forth-in-weights-lab/blob/main/experiments/llama-harness/build_model.py
- Registro de investigacion: https://github.com/BANTAM-ADMIN/forth-in-weights-lab/blob/main/docs/WRITEUP.md
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Procesador Hexaforth-16: https://huggingface.co/DevParker/Forth-in-Weights-Hexaforth16
- llama.cpp (commit de referencia): https://github.com/ggml-org/llama.cpp/tree/779b413a673d8c05b3be7c7108bf5d5e45841f9b
