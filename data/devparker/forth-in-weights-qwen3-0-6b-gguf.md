# DevParker/Forth-in-Weights-Qwen3-0.6B-GGUF

## Resumen

Forth-in-Weights-Qwen3-0.6B-GGUF es un modelo experimental de investigación publicado por DevParker que modifica el checkpoint base Qwen/Qwen3-0.6B para incorporar un controlador neurosimbólico de Forth directamente en los pesos. El objetivo no es generar texto generalista, sino demostrar que un programa Forth puede alterar el siguiente token generado durante la decodificación estándar de llama.cpp: el modelo mantiene un contador de programa, una pila booleana y una bandera escribible que se actualizan token a token.

La propuesta relevante es arquitectónica: se añade un bloque extra a Qwen3 que recupera por atención una de ocho ranuras de instrucción desde el prompt, lee la última escritura de bandera y cuyas capas feed-forward implementan las transiciones de instrucción. Cada token de estado generado codifica la siguiente posición de instrucción y hasta dos valores de la pila booleana. El modelo se distribuye como GGUF F16 (959.271.424 parámetros de pesos completos, repositorio de 1,9 GB) bajo licencia Apache 2.0, derivado de Qwen3-0.6B.

Su relevancia es acotada pero clara: sirve como prueba de concepto reproducible de control neurosimbólico en LLM, con artefactos de evaluación (40 trazas y veredictos frente a una VM nativa en C) y un espacio de Hugging Face para ejecutarlo en navegador vía WebAssembly.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 con bloque controlador adicional (neurosimbólico, Forth en pesos) |
| Parámetros totales | 959.271.424 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; los ejemplos de ejecución usan `-c 512` |
| Tipos de cuantización | F16 (GGUF); no se listan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con tokenizer embebido) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3-0.6B y le añade pesos de controlador, vocabulario y conexiones de salida. El bloque extra realiza dos operaciones: recupera una de ocho ranuras de instrucción del prompt mediante atención y lee la última escritura de la bandera; sus capas feed-forward implementan las transiciones de instrucción. Cada token de estado generado transporta la posición de la siguiente instrucción y hasta dos valores de la pila booleana. Una escritura (`store`) puede afectar a una invocación posterior si se conserva el historial de tokens original. El checkpoint incluye además una guarda especializada de un solo paso para comprobaciones pendientes.

El cliente (el script `ask_controller.py` del repositorio) aporta el programa, el historial de eventos y la pregunta; el modelo aporta los estados intermedios y el veredicto. La suite registrada comparó cinco programas sobre cuatro historiales de eventos y dos condiciones de disparo frente a la VM nativa en C, con coincidencia en las 40 trazas y veredictos. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de texto condicionada a un programa Forth y a un historial de eventos.
- Recuperación de instrucción por atención desde una de ocho ranuras del prompt.
- Mantenimiento de estado simbólico durante la decodificación: contador de programa, pila booleana de hasta dos valores y bandera escribible.
- Emisión de tokens de estado que codifican posición de instrucción y valores de pila.
- Veredictos de control: para la palabra por defecto, emite `run` tras una edición y `done` tras una comprobación, con texto libre a continuación.
- Guarda de comprobación pendiente en un solo paso.
- Ejecución en llama.cpp estándar (build de CPU en el commit 779b413) sin modificar el decodificador.
- Ejecución opcional en navegador mediante WebAssembly (descarga de 1,92 GB).
- Soporte conversacional declarado en los metadatos del Hub (`conversational`, `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Validación de control neurosimbólico en LLM: ejecutar los ejemplos `ask_controller.py` con eventos `edited` y `checked` para comprobar que el modelo emite `run` o `done` según corresponda, reproduciendo las 40 trazas de la suite frente a la VM en C.
- Investigación sobre edición de pesos y circuitos interpretables: inspeccionar el bloque añadido y sus capas feed-forward para estudiar cómo se implementan transiciones de instrucción en atención y MLP.
- Docencia de arquitecturas híbridas símbolo-substrato: usar el espacio de Hugging Face para mostrar en navegador cómo un estado simbólico (contador de programa y pila booleana) condiciona el siguiente token.
- Reproducibilidad de experimentos: verificar la integridad del artefacto con el SHA-256 publicado (`76870c93...bd1a4e8`) y ejecutar el servidor con `llama-server -m forth-controller-0.6b-f16.gguf -ngl 0 -c 512 -np 1`.
- Base para experimentos de disparo condicional: el modelo hermano de 4B aprende cuándo invocar este controlador, por lo que este checkpoint actúa como componente de control en pipelines de dos etapas.
- Evaluación de despliegue en CPU: al ejecutarse con `-ngl 0` en llama.cpp, sirve para medir latencia y viabilidad de inferencia simbólica en hardware sin GPU.
- Pruebas de integración con clientes propios: el cliente suministra programa, historial y pregunta, de modo que se puede adaptar `ask_controller.py` a otros programas Forth de cinco instrucciones o menos según el diseño de ocho ranuras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de evaluación es la coincidencia en 40 trazas y veredictos (cinco programas, cuatro historiales de eventos, dos condiciones de disparo) frente a la VM nativa en C.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el artefacto F16 ocupa 1,9 GB en disco y el ejemplo documentado se ejecuta en CPU con `-ngl 0`, por lo que no requiere GPU.
- GPU recomendadas: no se especifican; cualquier GPU con al menos ~2 GB de VRAM podría alojar los pesos F16, aunque el caso documentado es CPU.
- Cabe en GPU de consumo: sí, por tamaño (menos de 2 GB en F16), aunque no hay pruebas publicadas en GPU.
- Opciones de despliegue: llama.cpp (`llama-server`, build de CPU en el commit 779b413), descarga con Hugging Face CLI, y ejecución en navegador vía WebAssembly con el GGUF exacto.
- Latencia y throughput: no disponibles. El ejemplo fija contexto de 512 tokens y un solo slot (`-np 1`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Forth-in-Weights-Qwen3-0.6B-GGUF | 959.271.424 | no disponible (ejemplos con 512) | Qwen3-0.6B + controlador Forth en pesos | Apache 2.0 | GGUF en Hugging Face, demo WebAssembly |
| Qwen/Qwen3-0.6B (base) | ~0,6B | no disponible en esta ficha | LLM generalista | Apache 2.0 | Hugging Face |
| Forth-in-Weights-16bit | no disponible | no disponible | Procesador Forth de 16 bits del mismo proyecto | no disponible | Hugging Face (DevParker) |
| Hermano de 4B del proyecto | ~4B (según la model card) | no disponible | Aprende cuándo invocar el controlador | no disponible | no disponible |

No se dispone de comparativas de rendimiento con modelos de la misma categoría; la comparación es funcional, no de benchmarks.

## Limitaciones y advertencias

- Modelo de investigación: su comportamiento está diseñado para un protocolo concreto (programa, historial de eventos, pregunta y disparo), no para generación abierta fiable.
- El estado simbólico está acotado: ocho ranuras de instrucción, pila booleana de hasta dos valores y una bandera escribible.
- Las escrituras solo persisten entre invocaciones si se conserva el historial de tokens original; truncar el contexto puede invalidar el estado.
- No hay datos publicados de sesgos, alucinación ni evaluación multilingüe; los idiomas soportados figuran como no disponibles.
- El contexto de ejemplo es de 512 tokens; no se documenta la longitud máxima real del checkpoint.
- Solo se publica una cuantización F16; no hay versiones Q4/Q8 para reducir huella.
- Licencia Apache 2.0 heredada de Qwen3-0.6B, con LICENSE que reproduce la licencia upstream; el uso comercial no está restringido por la licencia, pero la fiabilidad en producción no está demostrada.
- El repositorio tiene 539 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción.
- La fecha de creación registrada en el Hub es 2026-12-11, lo que conviene verificar antes de citar el artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DevParker/Forth-in-Weights-Qwen3-0.6B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Demo en el navegador (Space): https://huggingface.co/spaces/DevParker/forth-in-weights
- Ejecución del GGUF en navegador: https://devparker-forth-in-weights.static.hf.space/showcase/browser.html
- Repositorio del proyecto: https://github.com/BANTAM-ADMIN/forth-in-weights-lab
- Ensayos del controlador: https://github.com/BANTAM-ADMIN/forth-in-weights-lab/tree/main/experiments/llama-harness
- Constructor del modelo: https://github.com/BANTAM-ADMIN/forth-in-weights-lab/blob/main/experiments/llama-harness/build_model.py
- Documentación técnica: https://github.com/BANTAM-ADMIN/forth-in-weights-lab/blob/main/docs/WRITEUP.md
- Procesador Forth de 16 bits: https://huggingface.co/DevParker/Forth-in-Weights-16bit
- llama.cpp (commit de referencia): https://github.com/ggml-org/llama.cpp/tree/779b413a673d8c05b3be7c7108bf5d5e45841f9b
