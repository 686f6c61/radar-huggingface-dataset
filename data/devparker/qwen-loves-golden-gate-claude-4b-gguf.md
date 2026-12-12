# DevParker/Qwen-Loves-Golden-Gate-Claude-4B-GGUF

## Resumen

Qwen Loves Golden Gate Claude 4B es un experimento de interpretabilidad y control de activaciones publicado por DevParker sobre la base de Qwen3-4B. No se trata de un modelo entrenado desde cero ni de un fine-tuning convencional: el autor ha compilado un pequeno programa Forth en una capa transformer adicional que modifica los estados ocultos del modelo en funcion de una instruccion codificada en el mensaje de sistema. El resultado es un interruptor que activa o desactiva un comportamiento concreto (una fijacion por "Golden Gate Claude", el experimento de Anthropic sobre una caracteristica de activacion) sin cambiar el prompt de usuario ni requerir un runtime especial.

El modelo se distribuye unicamente en formato GGUF F16 (10,16 GB) para llama.cpp, con licencia Apache 2.0. Los pesos reales en safetensors suman 5.075.007.744 parametros, coherente con la familia Qwen3-4B. La relevancia actual es metodologica: demuestra que se puede inyectar logica condicional (evaluacion de una tabla de verdad booleana) directamente en los pesos y ejecutarla en llama.cpp estandar, sin router externo ni segunda llamada al modelo.

Es un artefacto de investigacion, no un modelo listo para produccion. El propio autor advierte que las comprobaciones se limitan al build F16 en CPU y que otras plantillas, cuantizaciones y ejecucion en GPU no estan verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen3 con capa adicional de steering compilada (Forth en pesos) |
| Parametros totales | 5.075.007.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `-c 2048`) |
| Tipos de cuantizacion | F16 (unico publicado en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La base es Qwen3-4B, un transformer denso. Sobre ella, el autor anadio una capa transformer adicional que implementa un subconjunto de Forth. El mecanismo se construyo en dos fases: primero se pasaron dos mensajes de sistema de igual longitud por el Qwen3-4B original (uno pidiendo respuestas utiles y concisas, otro expresando nostalgia por Golden Gate Claude) y se registro la diferencia en los estados ocultos tras el bloque 8, en las 36 posiciones donde ambos mensajes divergen. Despues se compilo una tabla de verdad Forth en la capa extra: tres cabezas de atencion leen los tokens de bandera, literal y operador; la red feed-forward evalua la tabla y suma las diferencias registradas a las posiciones del sistema cuando el resultado es 1.

La sintaxis soportada es `flag @ BIT OP`, con prefijo opcional `flag=0` o `flag=1`, donde BIT es 0 o 1 y OP es `xor`, `and` u `or`. La plantilla de chat codifica bandera, literal y operador en tokens separados. No hay RLHF ni DPO: el "entrenamiento" es la construccion determinista de la capa de steering a partir de diferencias de activacion registradas. El steering ocurre durante la generacion normal en llama.cpp, sin llamada adicional al modelo.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de Qwen3-4B.
- Control condicional de comportamiento mediante una instruccion Forth en el mensaje de sistema (`flag @ BIT OP`).
- Evaluacion de tablas de verdad booleanas (XOR, AND, OR) embebida en los pesos.
- Conmutacion de un comportamiento especifico (fijacion por Golden Gate Claude) sin cambiar el prompt de usuario.
- Ejecucion en llama.cpp estandar con plantilla Jinja, sin runtime personalizado.
- Compatibilidad con endpoints estilo OpenAI (`/v1/chat/completions`).
- Tool calling, agentes, vision, audio y modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en interpretabilidad: reproducir el experimento de steering por activaciones y estudiar como una instruccion de sistema se transfiere a traves de estados ocultos posicionales. Adecuado porque el interruptor es determinista y auditable.
- Docencia sobre mecanismos de control en LLM: mostrar en un taller como una tabla de verdad compilada en pesos altera la salida sin tocar el prompt de usuario.
- Pruebas de robustez de plantillas de chat: comparar el comportamiento con y sin `flag @ 1 xor` para evaluar la sensibilidad del modelo a tokens de control.
- Validacion de pipelines llama.cpp: usar el modelo como banco de pruebas para verificar soporte de Jinja, `--jinja`, `-ngl` y plantillas embebidas en despliegues CPU.
- Demostraciones de "feature steering" sin infraestructura extra: el GGUF gestiona el steering en generacion normal, util para demos reproducibles en una sola maquina.
- Estudio de sesgos inducidos: analizar como una fijacion inyectada hace que el modelo invente recuerdos personales, como caso de alucinacion controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta comprobaciones cualitativas: las 12 combinaciones de entrada coincidieron con la apertura de tres tokens esperada para la pregunta sobre el gato, y las respuestas emparejadas de dos preguntas mencionaron Golden Gate Claude con steering activado y lo omitieron con steering desactivado.

## Requisitos de hardware

- VRAM/RAM estimada: el unico archivo publicado es F16 de 10,16 GB; en CPU requiere al menos ~10,2 GB de RAM libre.
- GPU recomendadas: no disponibles en la informacion; el autor solo verifico CPU con `-ngl 0`.
- Cabe en GPU consumer: no verificado; en F16 un modelo de ~5.000 millones de parametros necesita del orden de 10 GB, por lo que encajaria en GPUs de 12-16 GB o mas, pero no hay confirmacion del autor.
- Opciones de despliegue: `llama-server` de llama.cpp con `--jinja`; tambien compatible con endpoints OpenAI.
- Latencia y throughput: no disponibles; el autor uso decodificacion greedy (`--temp 0`) en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen Loves Golden Gate Claude 4B | 5.075.007.744 | no disponible | Steering por activaciones con Forth en pesos | Apache 2.0 | GGUF F16 |
| Qwen3-4B (base) | ~4B | no disponible | Transformer denso estandar | Apache 2.0 | Multiples formatos |
| Golden Gate Claude (Anthropic) | no disponible | no disponible | Feature steering experimental | no disponible | Demo de investigacion |

La comparativa con otros modelos de steering no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: las comprobaciones cubren solo el build F16 en CPU; otras plantillas, cuantizaciones y GPU no estan verificadas.
- El steering puede degradar la calidad: el autor reconoce que Qwen inventa recuerdos personales y que su consejo puede resentirse por el efecto del interruptor.
- No se ha aislado una caracteristica conceptual unica; el control es posicional y depende de la plantilla de chat concreta.
- Solo se publica F16; no hay cuantizaciones Q4, Q5 u Q8 en el repo.
- Idiomas soportados no documentados.
- Riesgo de alucinacion elevado cuando el steering esta activo, por diseno del experimento.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no es apto para produccion sin validacion propia.
- La fecha de creacion indicada (2026-12-12) es futura respecto a la redaccion habitual de fichas; conviene verificar metadatos.

## Enlaces

- Hugging Face: https://huggingface.co/DevParker/Qwen-Loves-Golden-Gate-Claude-4B-GGUF
- Descarga directa GGUF F16: https://huggingface.co/DevParker/Qwen-Loves-Golden-Gate-Claude-4B-GGUF/resolve/main/Qwen-Loves-Golden-Gate-Claude-4B-F16.gguf
- Demo del interruptor: https://huggingface.co/spaces/DevParker/forth-in-weights
- Codigo y tests: https://github.com/BANTAM-ADMIN/forth-in-weights-lab
- Modelo base: https://huggingface.co/DevParker/Forth-in-Weights-Qwen3-4B-GGUF
- Articulo de Anthropic sobre Golden Gate Claude: https://www.anthropic.com/research/golden-gate-claude
