# DevParker/Forth-in-Weights-Qwen3-0.6B-GGUF

## Resumen

Forth-in-Weights-Qwen3-0.6B es un checkpoint de investigacion derivado de Qwen/Qwen3-0.6B que incorpora un controlador Forth neurosimbolico dentro de los propios pesos del modelo. Lo desarrolla DevParker y su objetivo no es la generacion de texto generalista, sino demostrar que un programa Forth puede alterar el siguiente token que emite el modelo durante la decodificacion estandar de llama.cpp. El checkpoint anade un bloque Qwen3 extra que recupera una de ocho ranuras de instruccion desde el prompt y lee la ultima escritura de flag mediante atencion, implementando las transiciones de instruccion en los pesos de la feed-forward.

El modelo mantiene la base de Qwen3-0.6B (959.271.424 parametros segun safetensors) y se distribuye unicamente como GGUF F16 (1,9 GB de repositorio). Su relevancia es acotada y experimental: sirve como evidencia reproducible de control neurosimbolico sobre un transformer pequeno, con una suite que compara cinco programas sobre cuatro historias de eventos y dos condiciones de disparo contra una VM nativa en C, con 40 trazas y veredictos coincidentes.

No es un modelo de proposito general ni un sustituto de Qwen3-0.6B para tareas de texto: es un artefacto de investigacion con un protocolo de uso muy especifico (cliente que aporta programa, historial de eventos y pregunta; el modelo aporta estados intermedios y veredicto).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 con bloque controlador adicional (neurosimbolico, atencion sobre ranuras de instruccion) |
| Parametros totales | 959.271.424 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens en la configuracion de referencia (`-c 512`) |
| Tipos de cuantizacion | F16 (unico archivo publicado: `forth-controller-0.6b-f16.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), tokenizer embebido |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B y le anade un bloque Qwen3 extra que actua como controlador. Ese bloque recupera una de ocho ranuras de instruccion desde el prompt y lee la ultima escritura de flag mediante atencion; sus pesos de feed-forward implementan las transiciones de instruccion. Cada token de estado generado transporta la siguiente posicion de instruccion y hasta dos valores de pila booleana. Una escritura (store) puede afectar a una invocacion posterior si se conserva el historial de tokens original. El checkpoint incluye ademas un guard de comprobacion pendiente especializado en una sola pasada.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La validacion reportada es una suite que compara cinco programas sobre cuatro historias de eventos y dos condiciones de disparo contra la VM nativa en C, con coincidencia en las 40 trazas y veredictos. El modelo se ejecuta con la build estandar de CPU de llama.cpp en el commit 779b413, sin capas en GPU (`-ngl 0`).

## Capacidades

- Control neurosimbolico: ejecuta transiciones de instruccion Forth dentro de la decodificacion, emitiendo tokens de estado con posicion de instruccion y valores de pila booleana.
- Veredicto de control: produce `run` tras una edicion y `done` tras una comprobacion para la palabra por defecto, pudiendo ir seguido de texto.
- Disparo por prompt: la opcion `--prompt-trigger` hace que Qwen inicie la llamada al controlador.
- Persistencia de estado: una escritura de flag puede afectar a una invocacion posterior si se retiene el historial de tokens original.
- Guard de comprobacion pendiente en una sola pasada.
- Generacion de texto base heredada de Qwen3-0.6B (no es el foco del checkpoint).
- No se documentan tool calling, function calling, soporte de agentes generico, vision, audio ni modo de razonamiento extendido mas alla del controlador descrito.

## Casos de uso

- Investigacion en modelos neurosimbolicos: reproducir el experimento cargando el GGUF en `llama-server` y ejecutando `examples/ask_controller.py` con los eventos `edited` y `checked` para observar los estados intermedios y el veredicto.
- Validacion de control de bajo nivel sobre LLM: comparar las trazas del modelo con la VM nativa en C en las 40 combinaciones de la suite (cinco programas, cuatro historias, dos condiciones de disparo).
- Docencia sobre interpretabilidad y control: usar el checkpoint como ejemplo tangible de como pesos de feed-forward pueden implementar una maquina de estados y una pila booleana.
- Pruebas de integracion con llama.cpp: verificar el comportamiento de `llama-server` con un modelo que requiere contexto corto (512) y ejecucion en CPU (`-ngl 0`).
- Experimentos de estado persistente entre invocaciones: estudiar como una escritura de flag afecta a llamadas posteriores cuando se conserva el historial de tokens.
- Base para el modelo hermano de 4B: el checkpoint de 4B aprende cuando invocar este controlador, por lo que este modelo sirve como componente de un sistema mayor de enrutamiento.
- Entorno de demostracion: el Space de Hugging Face permite reproducir el experimento en navegador sin infraestructura local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la coincidencia con la VM nativa en C: 40 de 40 trazas y veredictos en la suite de cinco programas, cuatro historias de eventos y dos condiciones de disparo.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU en la configuracion de referencia (`-ngl 0`); el archivo F16 ocupa aproximadamente 1,9 GB en disco y se ejecuta en CPU.
- GPU recomendadas: no disponible; el autor documenta explicitamente ejecucion en CPU con llama.cpp.
- Cabe en GPU consumer: si, en cualquier GPU con al menos unos 2-3 GB de memoria libre si se descargan capas, aunque no es la configuracion validada.
- Opciones de despliegue: `llama-server` de llama.cpp (build 779b413 documentada), con `-c 512 -np 1`; cliente Python `examples/ask_controller.py` del repositorio del laboratorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Forth-in-Weights-Qwen3-0.6B | 959.271.424 | 512 (config. de referencia) | Control neurosimbolico Forth en pesos | Apache 2.0 | GGUF en HF |
| Qwen/Qwen3-0.6B | ~0,6B | no disponible en esta ficha | LLM generalista | Apache 2.0 | safetensors y derivados |
| Forth-in-Weights-Hexaforth16 | no disponible | no disponible | Procesador Hexaforth-16 (Mandelbrot) | no disponible | HF (DevParker) |
| Hermano de 4B (Forth in Weights) | ~4B (segun model card) | no disponible | Aprende cuando invocar el controlador | no disponible | HF (DevParker) |

La comparacion con modelos generalistas de 0,6B no es homogenea: este checkpoint no compite en tareas de texto, sino que anade una capa de control que los modelos base no tienen. Los datos de los modelos alternativos no estan detallados en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: no esta pensado para produccion ni para generacion de texto generalista.
- Protocolo de uso estricto: requiere un cliente que aporte programa, historial de eventos y pregunta; el modelo solo aporta estados intermedios y veredicto.
- Contexto muy corto en la configuracion validada (512 tokens), lo que limita historiales largos.
- Un unico formato publicado (F16 GGUF); no hay cuantizaciones ligeras para despliegue con poca memoria.
- Idiomas soportados no documentados.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de robustez fuera de la suite de control.
- La validez del controlador esta acotada a los cinco programas y cuatro historias de la suite reportada; no hay evidencia de generalizacion a otros programas Forth.
- Licencia Apache 2.0 heredada de Qwen3-0.6B, con LICENSE que reproduce la licencia upstream; el uso comercial no esta restringido por la licencia, pero la madurez del artefacto desaconseja su uso en produccion.
- Dependencia de una build concreta de llama.cpp (779b413) para reproducir los resultados registrados.

## Enlaces

- Hugging Face: https://huggingface.co/DevParker/Forth-in-Weights-Qwen3-0.6B-GGUF
- Demo en navegador (Space): https://huggingface.co/spaces/DevParker/forth-in-weights
- Repositorio del laboratorio: https://github.com/BANTAM-ADMIN/forth-in-weights-lab
- Ensayos del controlador: https://github.com/BANTAM-ADMIN/forth-in-weights-lab/tree/main/experiments/llama-harness
- Constructor del modelo: https://github.com/BANTAM-ADMIN/forth-in-weights-lab/blob/main/experiments/llama-harness/build_model.py
- Registro de investigacion: https://github.com/BANTAM-ADMIN/forth-in-weights-lab/blob/main/docs/WRITEUP.md
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Procesador Hexaforth-16: https://huggingface.co/DevParker/Forth-in-Weights-Hexaforth16
- llama.cpp (commit de referencia): https://github.com/ggml-org/llama.cpp/tree/779b413a673d8c05b3be7c7108bf5d5e45841f9b
