# loom-fun-staging/unsloth-Ornith-1.0-9B-loom

## Resumen

Ornith-1.0-9B es un modelo multimodal de tipo image-text-to-text desarrollado por deepreinforce-ai, distribuido en formato GGUF a través del repositorio de unsloth. Esta ficha concreta, publicada por loom-fun-staging, no contiene los pesos originales, sino un paquete de despliegue para el runtime Loom sobre GPUs AMD: el checkpoint GGUF sin modificar (`Ornith-1.0-9B-Q4_K_M.gguf`) junto con programas `.loom` y una tarjeta `model.json` que permiten servirlo mediante `loom-serve`.

El interés de esta publicación es fundamentalmente de infraestructura: demuestra cómo ejecutar un modelo de 9B parámetros cuantizado en Q4_K_M sobre hardware AMD de consumo y estación de trabajo, concretamente el AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la Radeon AI PRO R9700 (gfx1201, 32 GB). El paquete incluye mediciones comparativas frente a llama.cpp en ROCm y Vulkan, con mejoras de hasta el 65 % en prefill y del 8 % en decodificación.

La relevancia actual radica en que el ecosistema de inferencia para GPUs AMD sigue siendo menos maduro que el de NVIDIA, y propuestas como Loom tratan de cerrar esa brecha con un runtime nativo ROCm que alcanza entre el 87 % y el 96 % del techo teórico de rendimiento (roofline) del hardware en decodificación. El modelo subyacente, Ornith-1.0-9B, es un transformer multimodal de 9B parámetros con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 9B (según nomenclatura del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens en la configuración ROCm de llama.cpp; 36.864 en la configuración Vulkan (valores de referencia del benchmark, no límite oficial confirmado) |
| Tipos de cuantizacion | Q4_K_M (GGUF); otras cuantizaciones no disponibles en esta ficha |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` y `model.json` para el runtime Loom) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Ornith-1.0-9B más allá de su naturaleza multimodal (procesa imagen y texto y genera texto) y su tamaño de 9B parámetros. La model card de esta ficha no documenta el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se detallan innovaciones arquitectónicas específicas.

Lo que sí está documentado es la capa de despliegue. El paquete Loom incluye un preset de ejecución con pool de memoria de asignación fija (`--pool_backing=fixed`), espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y un servidor compatible con la API de chat completions de OpenAI. El GGUF no incorpora cabeza MTP (multi-token prediction), por lo que la decodificación especulativa no está disponible en esta configuración; la model card lo indica explícitamente como "n/a" en la fila correspondiente del benchmark.

## Capacidades

- Generación de texto conversacional multi-turno mediante una API compatible con `/v1/chat/completions`.
- Procesamiento de imagen y texto (pipeline image-text-to-text): el modelo acepta entradas visuales junto con instrucciones en lenguaje natural.
- Modo de razonamiento opcional, controlable mediante el parámetro `enable_thinking` de la plantilla de chat (etiquetas think).
- Servicio concurrente: el benchmark valida 4 peticiones paralelas con decodificación agregada.
- Contexto largo: las pruebas de prefill llegan hasta documentos de 32k tokens.
- Tool calling y soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Audio: no disponible.

## Casos de uso

- Asistente visual local sobre estación de trabajo AMD: desplegar el modelo con `loom-serve` en una Radeon AI PRO R9700 para responder preguntas sobre capturas, diagramas o documentos escaneados sin salir de la máquina, aprovechando los 32 GB de VRAM y el formato Q4_K_M.
- Procesamiento por lotes de documentos largos: con un prefill de 1.510 tok/s a 32k tokens de contexto en Strix Halo, el modelo es adecuado para ingerir informes extensos y extraer resúmenes o respuestas estructuradas en pipelines offline.
- Chatbot de atención al cliente autoalojado: la API compatible con OpenAI permite integrarlo en aplicaciones existentes sin cambiar el cliente; el modo de razonamiento se puede desactivar (`enable_thinking: false`) para reducir latencia en respuestas simples.
- Servicio multiusuario ligero: el rendimiento agregado de 144,8 tok/s con 4 streams en Strix Halo permite atender a varios usuarios concurrentes en un equipo compacto de tipo mini-PC.
- Prototipado de aplicaciones multimodales en hardware AMD: útil para equipos que desarrollan sobre ROCm y necesitan un modelo de 9B con visión sin depender de CUDA.
- Evaluación comparativa de runtimes de inferencia: el paquete incluye metodología reproducible frente a llama.cpp, lo que lo convierte en una referencia para medir el rendimiento de Loom en nuevas GPUs AMD.
- Inferencia en el borde con memoria unificada: Strix Halo comparte memoria entre CPU y GPU, y el pool de asignación fija del preset evita crecimiento elástico impredecible en entornos con RAM limitada.

## Benchmarks y rendimiento

Mediciones del paquete Loom frente a llama.cpp con el mismo GGUF en AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151, 216 GB/s de ancho de banda, 59 TFLOP/s). Valores en tokens por segundo, mediana de 3 sesiones (4 streams: mediana de 2).

| Métrica | llama.cpp ROCm | llama.cpp Vulkan | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|---|---|
| Decode, prompt corto | 37,2 | 35,4 | 40,1 | +8 % | 95 % |
| Decode, contexto 2k | 36,6 | 35,4 | 39,4 | +8 % | 94 % |
| Decode, contexto 32k | 31,0 | 29,8 | 33,4 | +8 % | 96 % |
| Prefill, documento 1k | 1046,1 | 846,7 | 1698,5 | +62 % | 40 % |
| Prefill, documento 2k | 1082,6 | 873,6 | 1713,2 | +58 % | 41 % |
| Prefill, documento 8k | 1089,5 | 876,5 | 1735,9 | +59 % | 42 % |
| Prefill, documento 16k | 1029,7 | 834,1 | 1657,8 | +61 % | 42 % |
| Prefill, documento 32k | 915,5 | 750,4 | 1510,3 | +65 % | 41 % |
| 4 streams, decode agregado | 111,0 | 110,0 | 144,8 | +30 % | 87 % |
| Decodificación especulativa | n/a | n/a | n/a | n/a | n/a |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: un GGUF Q4_K_M de 9B parámetros ocupa aproximadamente 5,5-6 GB de pesos; el preset de Loom reserva un pool de memoria fijo, por lo que el consumo real será algo superior. El dato exacto del pool no está disponible en la información proporcionada.
- GPU validadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151, memoria unificada) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- GPU de consumo: no se han validado otras GPU en la documentación; el soporte depende del runtime Loom y de ROCm, no de CUDA. No hay datos para RTX 4090, A100 o H100 en esta ficha.
- Despliegue: `pipx install "hrx-loom[hf]==0.3.0"`, seguido de `loom-fetch` para descargar el paquete y `loom-serve` para servir la API. El GGUF subyacente también puede ejecutarse con llama.cpp (ROCm o Vulkan), según la metodología del benchmark.
- Throughput medido: 40,1 tok/s en decodificación de prompt corto y 1.698,5 tok/s de prefill en Strix Halo; 144,8 tok/s agregados con 4 streams.
- Latencia: no se publican cifras de latencia por petición (time-to-first-token); solo throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ornith-1.0-9B (esta ficha) | 9B | hasta 65.536 en la config. de referencia | MIT | GGUF Q4_K_M, paquete Loom | Multimodal; validado en GPUs AMD |
| Alternativas de 9B comparables | no disponible | no disponible | no disponible | no disponible | No se han identificado modelos comparables en la información proporcionada |

No se dispone de datos de benchmarks de calidad que permitan una comparación objetiva con otros modelos de la misma categoría. La comparativa disponible en la documentación es exclusivamente de rendimiento de inferencia frente a llama.cpp sobre el mismo checkpoint.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes, y el tamaño del repo figura como 0.0 GB: es un paquete de staging recién creado, sin validación comunitaria.
- La model card no documenta sesgos, composición del dataset ni evaluación de seguridad; no hay base para estimar el riesgo de alucinación más allá de lo habitual en modelos de 9B.
- Idiomas soportados no declarados: no se puede garantizar un rendimiento aceptable fuera del inglés sin evaluación previa.
- El contexto de 65.536 tokens proviene de los argumentos de configuración de llama.cpp en el benchmark, no de una especificación oficial del modelo; conviene verificar el límite real antes de diseñar aplicaciones con contexto largo.
- La licencia MIT permite uso comercial, pero se aplica al paquete de despliegue; conviene confirmar la licencia del checkpoint base en el repositorio de unsloth.
- El rendimiento medido corresponde exclusivamente a Strix Halo; no hay datos para R9700 ni para otras GPU, pese a que la tarjeta incluye comandos para ambas.
- Sin cabeza MTP en el GGUF: no hay decodificación especulativa, lo que limita la reducción de latencia en decodificación.
- El paquete depende de `hrx-loom==0.3.0` y de un commit de hrx-system no registrado, lo que puede complicar la reproducibilidad a medio plazo.
- El prefill alcanza solo el 40-42 % del roofline teórico, frente al 94-96 % de la decodificación: los flujos dominados por prompts largos seguirán limitados por el procesamiento de entrada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-fun-staging/unsloth-Ornith-1.0-9B-loom
- Checkpoint base GGUF: https://huggingface.co/unsloth/Ornith-1.0-9B-GGUF
- Runtime Loom (hrx-system): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Ejecución de benchmark Loom (DevLab Dispatch): https://github.com/loom-fun/loom-skills/actions/runs/46560683264
- Ejecución de benchmark llama.cpp (DevLab Dispatch): https://github.com/loom-fun/loom-skills/actions/runs/43376548212/job/131724300499
