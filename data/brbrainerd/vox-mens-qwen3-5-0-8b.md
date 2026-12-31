# brbrainerd/vox-mens-qwen3.5-0.8b

## Resumen

Vox Mens 0.8B es un ajuste fino (finetune) de Qwen/Qwen3.5-0.8B desarrollado por la organizacion vox-foundation (publicado en el Hub bajo la cuenta brbrainerd) para generar codigo en Vox (`.vox`), un lenguaje de programacion que compila a Rust y TypeScript. Su objetivo es resolver un fallo concreto de los modelos pequenos generalistas: al pedirles codigo en un lenguaje poco representado, alucinan sintaxis de Rust o TypeScript. Este checkpoint esta entrenado especificamente para emitir codigo Vox que pase `vox check`.

El modelo tiene 0,8B parametros (la ficha del autor no detalla parametros activos) y se distribuye como safetensors independientes acompanados de adaptadores PEFT, bajo licencia Apache 2.0. Segun el autor, es el modelo mas pequeno de la linea Vox Mens y esta pensado para ejecutarse en una pestana de navegador o en un portatil sin GPU, con feedback de compilador offline y latencia baja.

Es relevante ahora porque el autor declara una mejora de 0/52 a 43/52 (82,7% pass@1) en su banco held-out de generacion de codigo Vox, un salto que situa a un modelo de menos de mil millones de parametros como util para tareas de generacion de funciones cortas, tablas y consultas en un lenguaje de nicho, donde los modelos generalistas de ese tamano fallan sistematicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con gated delta networks (familia Qwen3.5, segun tags `qwen3_5_text` y `gated-delta-networks`) |
| Parametros totales | 0,8B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor menciona ejecucion en CPU y navegador; pesos publicados en safetensors y PEFT) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors + adaptadores PEFT |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B (revision `2fc06364715b967f1860aea9cf38778875588b17`), un transformer de la familia Qwen3.5 que incorpora gated delta networks como mecanismo de atencion eficiente. El ajuste se realizo con QLoRA y RS-LoRA sobre datos del dataset `vox-foundation/vox-mens-data-vox-lang`, con entrenamiento guiado por el compilador: el autor indica que el ajuste esta "compilador-verificado", de modo que las muestras de entrenamiento son programas Vox que pasan `vox check`.

El autor documenta un pico de memoria de 13341 MiB durante el entrenamiento QLoRA de este checkpoint (`run_summary`). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset, ni si se aplico RLHF o DPO. El modelo conserva el modo de razonamiento de la base (etiquetas think), que el autor recomienda desactivar (`enable_thinking=False`) para generacion de codigo y mantener activo para preguntas de planificacion. El checkpoint aparece marcado como `gate-passed` en la evaluacion de la linea Vox Mens.

## Capacidades

- Generacion de codigo en Vox (`.vox`): funciones, tablas, consultas, mutaciones y helpers cortos que pasan `vox check`.
- Generacion de texto conversacional en ingles, con los ejemplos del widget centrados en tareas de programacion.
- Modo de razonamiento con etiquetas think activable o desactivable segun la tarea (desactivado para codegen, activado para planificacion).
- Ajuste especializado para evitar sintaxis alucinada de Rust o TypeScript al pedir codigo Vox.
- Integracion con la API de Inferencia de Hugging Face mediante clientes compatibles con OpenAI (`:auto` o `:featherless-ai`).
- Compatibilidad declarada con vLLM, Transformers, Candle y endpoints compatibles.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado; el codigo Vox es independiente del idioma natural.
- Vision, audio: no disponible.

## Casos de uso

- Generacion de helpers Vox en un editor o IDE: el modelo produce funciones cortas que pasan `vox check` inmediatamente, lo que permite dar feedback en el momento sin salir del editor ni depender de un modelo en la nube.
- Relleno de tablas y consultas en aplicaciones Vox: con el modo think desactivado, el modelo emite codigo limpio para definiciones de tablas y mutaciones, adecuado para prototipado rapido de esquemas.
- Asistente de limpieza de dictado: el autor cita explicitamente la limpieza de dictado entre los usos del 0.8B, donde un modelo pequeno en CPU procesa el texto sin latencia de red.
- Playground en navegador: el modelo esta disenado para caber en una pestana y alimentar el espacio `vox-foundation/vox-mens-playground`, util para demostraciones y pruebas de sintaxis sin instalacion.
- Feedback de compilador offline: en un portatil sin GPU, el modelo sugiere correcciones de codigo Vox en un bucle de comprobacion local hasta que el programa pasa `vox check`.
- Generacion de codigo en pipelines de integracion: via la API compatible con OpenAI de Hugging Face Inference Providers o con vLLM, el modelo puede servir peticiones de generacion de codigo Vox en un servicio interno con coste bajo.
- Filtrado previo antes de escalar a modelos mayores: el 0.8B resuelve tareas simples de una sola funcion y solo las peticiones de ficheros con multiples handlers se derivan al 2B o 4B, reduciendo coste computacional.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Tarea / dataset | Metrica | Valor |
|---|---|---|
| Vox code generation — Vox held-out bench (52 items) | pass@1 (`qwen3_non_thinking_codegen_v1`) | 0,8269 (43/52) |
| Reasoning regression check (thinking mode) — gsm8k_think (128-item slice) | accuracy | 0,3594 |
| Reasoning regression check (thinking mode) — math500_think (128-item slice) | accuracy | 0,1641 |
| Reasoning regression check (thinking mode) — vox_think (128-item slice) | accuracy | 0,2188 |

El autor compara el 0.8B consigo mismo antes y despues del ajuste (0/52 a 43/52, es decir, 0,0% a 82,7% de pass@1 en el banco held-out), no con modelos externos. Los resultados de razonamiento en modo think son bajos y se presentan como comprobacion de regresion, no como fortaleza del modelo. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K completo) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; en fp16, un modelo de 0,8B ronda los 1,6 GB de pesos mas overhead, y con cuantizacion de 4 bits baja de 1 GB.
- Memoria de entrenamiento medida por el autor: pico de 13341 MiB con QLoRA.
- GPU recomendadas: el autor enfatiza ejecucion en CPU y en navegador; no se publican GPU recomendadas para inferencia.
- Consumer GPU: por tamano, cabe en cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4060 o superiores) y, segun el autor, tambien en un portatil solo con CPU.
- Opciones de despliegue: Transformers, vLLM, Candle (etiqueta `candle`), PEFT para cargar los adaptadores, y Hugging Face Inference Providers (`:auto` o `:featherless-ai`) con API compatible con OpenAI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

El autor propone una escalera propia (0.8B, 2B, 4B) segun complejidad de la tarea; el 0.8B cubre funciones cortas y tablas, el 2B o 4B ficheros con multiples handlers, y los modelos en la nube el diseno entre repositorios. No se publican resultados detallados de los modelos 2B y 4B en la informacion disponible.

| Modelo | Parametros | Contexto | pass@1 Vox (held-out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vox Mens 0.8B | 0,8B | no disponible | 82,7% (43/52, autor) | apache-2.0 | Hugging Face, Playground, HF Inference Providers |
| Qwen3.5-0.8B (base) | 0,8B | no disponible | 0,0% (0/52, autor, antes del ajuste) | no disponible | Hugging Face |
| Vox Mens 2B | no disponible | no disponible | no disponible | no disponible | no disponible |
| Vox Mens 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay en la informacion proporcionada comparativa frente a modelos generalistas de tamano similar (Llama, Gemma, Phi o Qwen de 0,5B a 1B) en generacion de codigo Vox.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; el modelo esta ajustado sobre un dataset de un lenguaje de nicho y esta orientado a codigo, lo que limita su comportamiento fuera de ese dominio.
- Riesgo de alucinacion: el autor reconoce que los modelos pequenos generalistas inventan sintaxis de Rust o TypeScript al pedir Vox; el ajuste reduce este problema en el banco held-out, pero no hay garantia de ausencia de errores en entradas fuera de distribucion.
- Modo think: los resultados de razonamiento declarados son bajos (gsm8k_think 35,9%, math500_think 16,4%, vox_think 21,9%); el modo de razonamiento no debe considerarse una fortaleza de este checkpoint.
- Idioma: solo ingles declarado; no hay soporte multilingue confirmado.
- Contexto: la longitud de contexto no esta documentada, por lo que no conviene asumir ventanas largas en produccion sin verificar con el tokenizador de la base.
- Licencia: Apache 2.0, sin restricciones documentadas para uso comercial; debe verificarse la licencia de la base Qwen3.5-0.8B, no incluida en la informacion proporcionada.
- Verificacion: todos los valores de benchmark estan marcados como `verified: false`; el recuento de parametros es no verificado; el estado `gate-passed` es una declaracion del propio autor.
- Producion: no se publican datos de latencia, throughput ni contexto, y los adaptadores PEFT deben cargarse junto con la base en la revision indicada; usar la version de Qwen3.5-0.8B incorrecta podria degradar los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brbrainerd/vox-mens-qwen3.5-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Documentacion de la linea Vox Mens: https://voxlang.org/reference/mens-models/
- Documentacion de Vox: https://voxlang.org
- Playground: https://huggingface.co/spaces/vox-foundation/vox-mens-playground
- Dataset de evaluacion: https://huggingface.co/datasets/vox-foundation/vox-mens-eval-vox-lang-bench
- Dataset de entrenamiento: https://huggingface.co/datasets/vox-foundation/vox-mens-data-vox-lang
