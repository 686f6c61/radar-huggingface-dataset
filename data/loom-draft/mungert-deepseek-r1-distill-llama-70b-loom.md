# loom-draft/Mungert-DeepSeek-R1-Distill-Llama-70B-loom

## Resumen

Mungert-DeepSeek-R1-Distill-Llama-70B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `DeepSeek-R1-Distill-Llama-70B-q4_k_m.gguf` de Mungert, que a su vez deriva del modelo DeepSeek-R1-Distill-Llama-70B de DeepSeek. El paquete lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port`, sin intervención de un LLM en el proceso de generación.

El objetivo no es ofrecer un modelo nuevo, sino un artefacto listo para ejecutar el checkpoint GGUF sobre GPUs AMD mediante el runtime `hrx-loom` (del proyecto ROCm/hrx-system), con una API compatible con OpenAI (`/v1/chat/completions`). Está orientado específicamente a hardware AMD Strix Halo (gfx1151) y se distribuye con licencia MIT.

Su relevancia es acotada pero concreta: permite servir un modelo de razonamiento de 70B cuantizado en Q4_K_M sobre GPUs AMD integradas de gama alta sin depender de llama.cpp, aunque el propio autor advierte de que el runtime es un borrador y de que las mediciones de rendimiento y las puertas de corrección todavía no se han vuelto a medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (el modelo base es un transformer decoder-only de Llama; el paquete Loom no detalla la arquitectura) |
| Parametros totales | 70B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (checkpoint GGUF `DeepSeek-R1-Distill-Llama-70B-q4_k_m.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint de origen) empaquetado como programas `.loom` y `weights.loom` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Tamano del repo | 0,0 GB (segun metadatos de Hugging Face) |

## Arquitectura y entrenamiento

El paquete no entrena ni modifica el modelo: toma el GGUF `DeepSeek-R1-Distill-Llama-70B-q4_k_m.gguf` del repositorio `Mungert/DeepSeek-R1-Distill-Llama-70B-GGUF` (revision `bcdbd5d`) y genera, mediante `loom-port` (commit `85a695125d`), un conjunto de programas `.loom` y un fichero `weights.loom` que el runtime `hrx-loom` ejecuta sobre GPUs AMD. La generación se hace con la herramienta sola, sin un LLM en el bucle.

El modelo base es un distillado de DeepSeek-R1 sobre Llama-70B, por lo que hereda el comportamiento de razonamiento del modelo original de DeepSeek (etiquetas think en la salida). No se proporcionan en la información disponible detalles sobre el dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO. Tampoco se documentan innovaciones técnicas propias del paquete Loom más allá de la generación de kernels y del runtime de servicio; la tarjeta marca como "no aplicable" o "no determinado" características como decodificación especulativa, tool calling, reasoning effort, entrada de imagen y entrada/salida de audio.

## Capacidades

- Generación de texto y razonamiento: el modelo base es un distillado de DeepSeek-R1, orientado a tareas de razonamiento paso a paso.
- API compatible con OpenAI: expone `/v1/chat/completions`, lo que facilita la integración con clientes existentes.
- Contexto de 40.960 tokens por petición, suficiente para documentos largos y conversaciones multi-turno extensas.
- Concurrencia limitada a 1 petición simultánea.
- Límite de 4.096 tokens de salida por respuesta (preset `max_tokens`).
- Tool calling: marcado como "no aplicable" en la tarjeta.
- Reasoning effort: marcado como "no aplicable".
- Decodificación especulativa: marcada como "no aplicable".
- Entrada de imagen: "no determinado".
- Entrada/salida de audio: "no determinado".
- Muestreo (sampling): "no determinado".
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Servicio local de razonamiento sobre AMD Strix Halo: el paquete está pensado para ejecutar el modelo en GPUs AMD Ryzen AI Max+ 395 (gfx1151) mediante `loom-serve` o Lemonade, sin depender de CUDA ni de llama.cpp. Es adecuado cuando el objetivo es tener un 70B cuantizado en Q4_K_M funcionando en un equipo con memoria unificada.
- Asistente de razonamiento en un único usuario: con 1 petición concurrente y 40.960 tokens de contexto, encaja en escenarios de escritorio o laboratorio donde un investigador lanza consultas de razonamiento sobre documentos largos de forma secuencial.
- Evaluación de la pila Loom frente a llama.cpp: la tarjeta incluye puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `consistency`, `sampling`, etc.) que permiten comparar la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF. Es un caso de uso claro para quien quiera validar el runtime antes de adoptarlo.
- Integración en pipelines con API OpenAI: al exponer `/v1/chat/completions`, se puede apuntar un cliente compatible con OpenAI al endpoint local `http://127.0.0.1:8080` para tareas de generación de texto y razonamiento en un entorno controlado.
- Prototipado de agentes con razonamiento: aunque el tool calling está marcado como "no aplicable" en esta tarjeta, el modelo base soporta razonamiento multi-paso; el paquete sirve para experimentar con prompts de razonamiento antes de migrar a un runtime con soporte de herramientas.
- Docencia y demostraciones de despliegue en AMD: el flujo `lemonade pull` / `loom-fetch` + `loom-serve` es reproducible y documentado, útil para mostrar cómo se sirve un GGUF de 70B en hardware AMD sin CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La tarjeta indica que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured". No hay cifras de latencia, throughput ni calidad de salida publicadas para este paquete.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El checkpoint es Q4_K_M de un modelo de 70B, por lo que el peso del fichero GGUF ronda las decenas de GB, pero la tarjeta no publica una cifra concreta.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), según la tarjeta.
- GPU recomendadas: no disponibles más allá de Strix Halo.
- Compatibilidad con GPU de consumo: no disponible; el paquete está orientado a AMD Strix Halo con el runtime `hrx-loom`.
- Opciones de despliegue: `lemonade pull loom-draft/Mungert-DeepSeek-R1-Distill-Llama-70B-loom` o `loom-fetch` + `loom-serve` (con `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`). La tarjeta advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servir estos programas; hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Latencia y throughput estimados: no disponibles; las mediciones en Strix Halo no se han vuelto a realizar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mungert-DeepSeek-R1-Distill-Llama-70B-loom (este) | 70B | 40.960 tokens | Loom (`.loom`), runtime `hrx-loom` sobre AMD | MIT | Hugging Face, 33 descargas |
| Mungert/DeepSeek-R1-Distill-Llama-70B-GGUF | 70B | no disponible en esta ficha | GGUF, ejecutable con llama.cpp y derivados | no disponible en esta ficha | Hugging Face (modelo base) |
| DeepSeek-R1-Distill-Llama-70B (original de DeepSeek) | 70B | no disponible en esta ficha | safetensors / GGUF segun distribucion | no disponible en esta ficha | Hugging Face |

La comparativa se limita a los tres artefactos relacionados que aparecen en la información proporcionada. No se dispone de datos de rendimiento ni de contexto de los modelos base en esta ficha, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Runtime en estado de borrador: la tarjeta indica explícitamente que los programas provienen de `loom-port` `85a695125d`, construido contra ROCm/hrx-system `cffb8e5e85`, y que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlos. Hay que compilar `loom-serve` desde ese commit.
- Puertas de corrección sin evidencia: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay evidencia publicada de que la salida coincida con la referencia de llama.cpp.
- Rendimiento sin medir: la tarjeta declara que los resultados en Strix Halo no se han vuelto a medir.
- Concurrencia limitada a 1 petición simultánea, lo que descarta su uso como servicio multiusuario.
- Límite de 4.096 tokens de salida por respuesta.
- Tool calling, reasoning effort y decodificación especulativa marcados como "no aplicable"; entrada de imagen, audio y muestreo marcados como "no determinado".
- Idiomas soportados: no disponibles en la información proporcionada.
- Riesgo de alucinación y sesgos: no documentados en la tarjeta; el modelo base es un distillado de DeepSeek-R1 y hereda los sesgos y riesgos del original, pero no se aportan datos específicos.
- Licencia MIT declarada en la tarjeta; conviene verificar las condiciones del modelo base de DeepSeek antes de un uso comercial en producción.
- El tamaño del repositorio figura como 0,0 GB en los metadatos de Hugging Face, lo que no refleja el tamaño real de los pesos; hay que comprobar los ficheros antes de descargar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/Mungert-DeepSeek-R1-Distill-Llama-70B-loom
- Modelo base GGUF: https://huggingface.co/Mungert/DeepSeek-R1-Distill-Llama-70B-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade Server: https://lemonade-server.ai/docs/guide/install/
