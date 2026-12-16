# da-z/Inkling-2-Mini-Uncensored-NVFP4-Basalt

## Resumen

Inkling 2 Mini Uncensored NVFP4 Basalt es un paquete de pesos cuantizados en formato `.basalt` (un unico archivo de 16,47 GiB) para el motor de inferencia Basalt, orientado a GPU NVIDIA Blackwell (sm_120). Deriva de OpenUncensored/Inkling-2-Mini-Uncensored, una edicion "abliterated" (con los mecanismos de rechazo reducidos deliberadamente) de thinkingmachines/Inkling-2-Mini, un modelo de arquitectura MoE con transformer en bucle (looped transformer) y capacidad de vision. El trabajo de este repositorio es de conversion y cuantizacion, no de entrenamiento: almacena todos los expertos enrutados en NVFP4 para que quepan mas en una tarjeta de 16 GB y anade un drafter DFlash 2 para decodificacion especulativa.

La relevancia practica reside en el compromiso memoria/rendimiento: al redondear a NVFP4 las cuatro ultimas capas de expertos (20 a 23), que el checkpoint original guarda en MXFP8, los expertos pasan de 14,59 GiB a 12,81 GiB, lo que permite mantener unos 250 expertos menos en RAM y ejecutar mas en GPU. En pruebas con una RTX 5080 de 16 GB, esto se traduce en mejoras de entre el 10 % y el 20 % en velocidad de decodificacion frente a la misma build en MXFP8.

El modelo esta pensado para despliegue local en hardware de consumo con capacidad de vision y salida estructurada, pero con advertencias serias: es un modelo sin censura, solo funciona con el motor Basalt y la licencia Apache 2.0 no exime de responsabilidad sobre el contenido generado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con looped transformer; incluye encoder de vision y proyector, mas drafter DFlash 2 para decodificacion especulativa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las pruebas de rendimiento usan prompts de 16K tokens y un preset comunitario de 63.233 tokens de contexto) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), Q8_0 (proyecciones de atencion, gate, convolucion corta y salida), BF16 (cabeza de salida, embeddings, controladores de bucle, vision), F32 (normas, router, sesgos, taps de convolucion) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (un unico archivo de 17.681.192.429 bytes / 16,47 GiB, SHA-256 `0c511975dadf77a888654789ba6642e719a1b37329eea6424d528a12a62a5f70`) |

## Arquitectura y entrenamiento

El modelo base es un MoE con transformer en bucle (looped transformer), lo que implica que un bloque de capas se ejecuta repetidamente bajo el control de tensores de control de bucle (loop controllers, almacenados en BF16 en este paquete). El checkpoint incluye 24 capas de expertos enrutados (bloques 0 a 23), proyecciones de atencion, gate y convolucion corta, y un encoder de vision con su proyector. Este repositorio no entrena nada: convierte el checkpoint de OpenUncensored (revision `4e5f06d7`) con `tools/convert/convert.py` de Basalt v0.7.3 y una rama fork que anade la opcion `--mxfp8-as-nvfp4`.

La cuantizacion aplica NVFP4 a todos los expertos enrutados. Las capas 0 a 19 se copian bit a bit desde el checkpoint; las capas 20 a 23 se redondean una vez desde los valores MXFP8 originales siguiendo la regla de Model Optimizer (escala FP32 por matriz de experto, amax/2688, escala de bloque UE4M3 de minimo error cuadratico, E2M1 al mas cercano). El drafter DFlash 2 proviene de incoai/Inkling-2-Mini-DFlash2 (revision `4f9088ea`), con proyecciones en Q8_0, y fue entrenado sobre el modelo original. La edicion "abliterated" (eliminacion de direcciones de rechazo) es trabajo de OpenUncensored, no de este repositorio; las unicas diferencias byte a byte frente al pack oficial son 20 tensores `blk.4.attn_output` a `blk.23.attn_output`.

## Capacidades

- Generacion de texto y razonamiento con bloque de pensamiento: el modelo escribe siempre un bloque corto de razonamiento, incluso con `reasoning_effort` en `none`, por lo que conviene reservar al menos 1.024 tokens de `max_tokens`.
- Entrada de imagen y texto (pipeline `image-text-to-text`) mediante encoder de vision y proyector propios en BF16, con vision dinamica (`--vision dynamic`).
- Salida estructurada: el benchmark incluye una prueba especifica de `structured output`, con velocidades superiores a las de prosa y conversacion.
- Decodificacion especulativa integrada mediante el drafter DFlash 2.
- Conversacion multi-turno y prompts largos (probado con 16K tokens de prompt y un preset de 63.233 tokens de contexto).
- Capacidades multilingues: no disponible.
- Tool calling, function calling y uso como agente: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local con vision en GPU de consumo: con 16 GB de VRAM (por ejemplo, RTX 5080) el motor mantiene los expertos mas usados en tarjeta y el resto en RAM, permitiendo conversaciones con imagenes y prompts de 16K tokens sin servidor remoto.
- Generacion de salida estructurada (JSON, esquemas) en pipelines locales: la prueba de `structured output` rinde a 362-385 tok/s frente a 169-180 en prosa, lo que lo hace adecuado para extraccion de campos y transformacion de datos en lote.
- Procesamiento de documentos con imagenes: el encoder de vision en BF16 permite pasar capturas, formularios o diagramas junto con texto para resumen o extraccion, siempre que el caso de uso no requiera filtros de contenido.
- Investigacion sobre seguridad y alineacion: al ser un modelo abliterated, sirve para estudiar comportamientos de rechazo reducido, evaluar taxonomias de dano y comparar con la version original de thinkingmachines.
- Evaluacion de cuantizacion NVFP4 en arquitecturas MoE: el paquete incluye comparativas directas contra la misma build en MXFP8, util para medir el impacto de redondear capas 20-23 en calidad y velocidad.
- Prototipado de decodificacion especulativa: la integracion de DFlash 2 con Basalt sirve para medir ganancias de throughput con drafter frente a decodificacion sin el (113-120 tok/s sin drafter frente a 150-180 tok/s con drafter en pruebas separadas).
- Despliegue offline en entornos sin conectividad: un unico archivo `.basalt` descargable con `hf download` simplifica la distribucion en maquinas aisladas con GPU Blackwell.

## Benchmarks y rendimiento

Rendimiento medido por el autor con `basalt-bench -p 16384 -t conv,struct,prose -r 2 --seed 1 --kv int8` en RTX 5080 16 GB a 360 W (PCIe 5.0 x16), Ryzen 7 9800X3D, 60 GB de RAM, Basalt 0.7.3. Tokens por segundo, dos ejecuciones por configuracion:

| Prueba | Este archivo (NVFP4 en capas 20-23) | Capas 20-23 en MXFP8 |
|---|---|---|
| Prompt, 16K tokens | 9,63K / 9,84K | 9,24K / 9,09K |
| Conversacion | 198 / 205 | 172 / 163 |
| Salida estructurada | 362 / 385 | 331 / 333 |
| Prosa | 169 / 180 | 151 / 158 |
| Expertos en RAM | 933 / 918 | 1.177 / 1.173 |

Preset comunitario (`basalt-bench --community`, una ejecucion en frio, 63.233 tokens de contexto): 322 tok/s de decodificacion frente a 307 de la forma MXFP8. En una sesion anterior sin drafter, la forma MXFP8 decodifico a 113-120 tok/s, igual que el pack oficial; con drafter propio, las medias de dos ejecuciones fueron 169 frente a 164 en conversacion, 150 frente a 134 en prosa y 318 frente a 335 en salida estructurada (no comparable con la tabla anterior por ser otra sesion). En calidad, ambas formas puntuaron igual en el fixture de prefill de 8.192 tokens de Basalt (8.190 posiciones puntuadas), con evaluacion teacher-forced.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: el archivo pesa 16,47 GiB, por lo que no cabe completo en una GPU de 16 GB; el motor Basalt descarga a RAM los expertos menos usados y los ejecuta en CPU, recargando en tarjeta los mas usados segun espacio disponible. Con las capas 20-23 en NVFP4 se mantienen unos 250 expertos menos en RAM que en la variante MXFP8.
- GPU: requiere NVIDIA Blackwell (sm_120), segun la documentacion de Basalt; probado en RTX 5080 de 16 GB. No hay datos para A100, H100 ni otras arquitecturas.
- RAM del sistema: la configuracion de prueba usa 60 GB de RAM, necesarios para alojar los expertos desplazados.
- Despliegue: exclusivamente mediante el motor Basalt (version 0.7.3 probada; `main` lee el formato pero no fue verificado). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificacion de 169-205 tok/s en conversacion y prosa, 362-385 tok/s en salida estructurada, y prefill de aproximadamente 9,6K-9,8K tok/s con prompts de 16K tokens en el hardware citado.
- Limitaciones de medida: el benchmark usa prompts cortos de decodificacion y una peticion a la vez; no se midieron contextos largos, peticiones en paralelo ni una tarjeta que aloje todos los expertos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Inkling-2-Mini-Uncensored NVFP4 Basalt) | no disponible | no disponible | 198-205 tok/s conv., 362-385 tok/s estructurado (RTX 5080) | Apache 2.0 | un archivo `.basalt`, solo motor Basalt |
| Inkling-2-Mini-Basalt oficial (jesdga) | no disponible | no disponible | 113-120 tok/s sin drafter; con DSpark, 164 conv. / 134 prosa / 335 estructurado | no disponible en la informacion | pack `.basalt` oficial |
| Inkling-2-Mini-Uncensored (OpenUncensored, checkpoint original) | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face, pesos sin cuantizar NVFP4 |
| Inkling-2-Mini (thinkingmachines) | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face |

No se dispone de datos de parametros ni de benchmarks estandar para ninguno de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura por diseno: la abliteration reduce los rechazos de forma intencionada y puede producir contenido danino, ofensivo o falso. La responsabilidad de uso recae en el operador.
- Riesgo de alulcinacion elevado por la combinacion de cuantizacion agresiva (NVFP4 en expertos) y eliminacion de mecanismos de rechazo; no hay evaluaciones de calidad publicadas mas alla del fixture de prefill.
- La cuantizacion NVFP4 de las capas 20-23 es un redondeo adicional sobre valores ya cuantizados en MXFP8, con posible perdida acumulada no medida fuera del fixture citado.
- Dependencia total del motor Basalt y de GPU NVIDIA Blackwell (sm_120): no hay ruta de despliegue alternativa documentada.
- El modelo siempre emite un bloque de razonamiento, incluso con `reasoning_effort` en `none`; si se limita `max_tokens` por debajo de 1.024 se pueden truncar respuestas.
- No cabe en 16 GB de VRAM completos; el rendimiento depende de la RAM del sistema y del intercambio de expertos entre CPU y GPU.
- Licencia Apache 2.0: permite uso comercial, pero no incluye garantias ni clausulas de uso responsable; el cumplimiento normativo sobre contenido generado es responsabilidad del usuario.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue.
- Formato `.basalt` de version concreta (0.7.3): la rama `main` del motor lee el formato pero no fue probada con este archivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/da-z/Inkling-2-Mini-Uncensored-NVFP4-Basalt
- Modelo base (uncensored): https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter DFlash 2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Pack oficial Basalt: https://huggingface.co/jesdga/Inkling-2-Mini-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
- Fork con soporte `--mxfp8-as-nvfp4`: https://github.com/da-z/basalt-fork/tree/inkling-coda-nvfp4
