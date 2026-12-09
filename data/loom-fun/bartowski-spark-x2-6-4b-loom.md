# loom-fun/bartowski-Spark-X2.6-4B-loom

## Resumen

El paquete `loom-fun/bartowski-Spark-X2.6-4B-loom` es una distribución empaquetada para el runtime AMD Loom del checkpoint GGUF `bartowski/Spark-X2.6-4B-GGUF`, en su variante Q4_K_M. No se trata de un modelo nuevo ni de un fine-tune: el autor (loom-fun) declara explícitamente que el GGUF subyacente no se ha modificado, y lo que aporta el repositorio son los programas `.loom` y la tarjeta `model.json` necesarios para servir el modelo con `loom-serve` sobre GPUs AMD concretas: el Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la Radeon AI PRO R9700 (gfx1201, 32 GB). El paquete se generó con el flujo de trabajo `loom-skills`.

El modelo base es un transformer de aproximadamente 4 000 millones de parámetros (el sufijo "4B" del nombre), cuantizado a Q4_K_M y publicado originalmente por bartowski. La información disponible no detalla la arquitectura interna, los datos de entrenamiento ni el contexto nativo del modelo original; la model card se centra en el rendimiento del runtime y en las instrucciones de despliegue. El checkpoint soporta un modo de razonamiento opcional, que se desactiva en las peticiones mediante el parámetro `enable_thinking: false`.

La relevancia de este paquete es fundamentalmente de infraestructura: demuestra que un GGUF de 4B en Q4_K_M puede servirse en hardware AMD de consumo y de estación de trabajo con un rendimiento de decodificación que, según las mediciones del autor, supera a llama.cpp ROCm y Vulkan entre un 15 % y un 17 % en contexto corto y 2k, y hasta un 60 % en prefill. Está pensado para desarrolladores que quieran evaluar el stack Loom sobre GPUs AMD sin tener que preparar el empaquetado a mano.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer de ~4B; sin detalle en la model card) |
| Parámetros totales | ~4B (deducido del nombre "4B"; no confirmado en la información) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la información del modelo; las pruebas de rendimiento usan contextos de hasta 32k tokens |
| Tipos de cuantización | Q4_K_M (única variante empaquetada en este repositorio) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF dentro de un paquete Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Spark-X2.6-4B: la model card del paquete Loom no describe capas, atención, tipo de transformer ni innovaciones de diseño, y el autor indica que el GGUF no se ha modificado. Tampoco hay datos sobre el número de tokens de entrenamiento, la composición del corpus ni si se aplicaron etapas de RLHF, DPO u otras técnicas de alineación.

Lo que sí documenta el repositorio es la capa de despliegue. El paquete incluye presets específicos por GPU: uno para Strix Halo (gfx1151) y otro para R9700 (gfx1201), seleccionables mediante las etiquetas `chat` y `chat-r9700` en `loom-fetch`. El servidor se arranca con `loom-serve` y dos opciones destacadas: `completion_spin_ns=4294967295`, que activa la espera activa de finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo, y es la configuración usada en las mediciones), y `--pool_backing=fixed`, que reserva el pool de memoria por adelantado en lugar de hacerlo crecer de forma elástica. El modelo expone una API compatible con OpenAI en `/v1/chat/completions` y acepta `chat_template_kwargs` con `enable_thinking` para activar o desactivar el modo de razonamiento.

## Capacidades

- Generación de texto conversacional mediante una API compatible con OpenAI (`/v1/chat/completions`).
- Modo de razonamiento opcional, controlable por petición con `enable_thinking` (la model card lo muestra desactivado en el ejemplo).
- Servicio multi-stream: las pruebas del autor validan 4 peticiones concurrentes con decodificación agregada.
- Procesamiento de contextos largos: se han medido prefill y decodificación con documentos de hasta 32k tokens.
- Despliegue en hardware AMD consumer y profesional mediante el stack Loom (`hrx-loom`, `loom-serve`, `loom-fetch`).
- Integración con Lemonade mediante `lemonade pull loom-fun/bartowski-Spark-X2.6-4B-loom`.
- Tool calling, function calling, agentes, visión, audio y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Evaluación del runtime Loom frente a llama.cpp: el paquete incluye presets y métricas comparativas ya preparadas, de modo que un equipo puede reproducir las pruebas de decodificación y prefill en Strix Halo o R9700 sin configurar el servidor desde cero.
- Asistente conversacional local en estación de trabajo AMD: con ~71 tok/s de decodificación en contexto corto sobre Strix Halo, el modelo es adecuado para chat interactivo en local sin depender de la nube.
- Procesamiento de documentos de hasta 32k tokens: el prefill medido (2 149 tok/s con 32k de contexto en Strix Halo) permite resumir o extraer información de documentos largos en pocos segundos.
- Servicio multiusuario ligero: con 4 streams agregando 244,9 tok/s, puede atender a un pequeño equipo interno en una única GPU.
- Prototipado de aplicaciones sobre API compatible con OpenAI: al exponer `/v1/chat/completions`, se puede apuntar cualquier cliente OpenAI estándar a `127.0.0.1:8080` y cambiar después a otro backend sin reescribir código.
- Despliegue en Radeon AI PRO R9700 de 32 GB: el preset `chat-r9700` permite servir el modelo en una GPU profesional AMD con memoria de sobra para el Q4_K_M y contextos amplios.
- Integración en flujos con Lemonade: útil para equipos que ya gestionan modelos locales a través de Lemonade y quieren añadir este checkpoint con un solo comando.

## Benchmarks y rendimiento

Los datos publicados corresponden al rendimiento del runtime Loom frente a llama.cpp sirviendo el mismo GGUF, no a benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros). No se han publicado resultados de benchmarks de calidad en la información disponible.

Strix Halo (gfx1151), Loom frente al mejor llama.cpp:

| Métrica | Loom (tok/s) | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode, prompt corto | 71,3 | +15 % | 86 % |
| Decode, contexto 2k | 67,2 | +16 % | 85 % |
| Decode, contexto 32k | 50,0 | +17 % | 89 % |
| Prefill, documento 1k | 2 782,2 | +59 % | 37 % |
| Prefill, documento 2k | 2 799,7 | +51 % | 38 % |
| Prefill, documento 8k | 2 744,1 | +52 % | 39 % |
| Prefill, documento 16k | 2 517,9 | +54 % | 38 % |
| Prefill, documento 32k | 2 149,5 | +60 % | 37 % |
| 4 streams, decode agregado | 244,9 | +49 % | 83 % |
| Decodificación especulativa (tokens aceptados) | n/a | n/a | n/a |

Metodología declarada por el autor: comparación contra llama.cpp ROCm `llamacpp-rocm/b1374` y Vulkan `llamacpp-vulkan/b12211`, mismo GGUF y mismos prompts; valores medianos de 3 sesiones (2 en el caso de 4 streams); Loom medido el 2026-12-01 y llama.cpp el 2026-11-13 en runners AMD DevLab Dispatch del mismo tipo pero jobs distintos; sin barrido de tuning en ninguno de los dos motores; sin drafting en ninguna de las filas de un solo stream (no hay cabeza MTP en el GGUF ni drafter publicado para este modelo). El roofline se calcula para Strix Halo a 216 GB/s y 59 TFLOP/s. La tabla de la Radeon AI PRO R9700 aparece truncada en la información disponible, por lo que no se reproducen sus cifras.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Un GGUF de ~4B en Q4_K_M ocupa del orden de 2,5-3 GB de pesos, pero la información no confirma la cifra exacta ni el overhead del pool de Loom.
- GPUs soportadas oficialmente por el paquete: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- GPU consumer: no se documenta soporte para GPUs de consumo convencionales (por ejemplo, RTX 4090); el paquete está orientado a las dos plataformas AMD indicadas.
- Despliegue: `loom-serve` (instalación con `pipx install "hrx-loom[hf]==0.3.0"`), `loom-fetch` para descargar el preset, y Lemonade como gestor alternativo.
- Throughput medido en Strix Halo: 71,3 tok/s de decodificación en contexto corto, 50,0 tok/s a 32k de contexto, 2 149-2 800 tok/s de prefill y 244,9 tok/s agregados con 4 streams.
- Opciones de despliegue adicionales (vLLM, llama.cpp, Ollama, TGI): no documentadas para este paquete; llama.cpp se usa únicamente como referencia de comparación.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de otros modelos de ~4B comparables en parámetros, contexto, calidad o licencia. La única comparación publicada es de rendimiento del runtime (Loom frente a llama.cpp ROCm y Vulkan) sirviendo el mismo checkpoint, que no constituye una comparativa entre modelos.

## Limitaciones y advertencias

- La model card no documenta sesgos, tasas de alucinación ni evaluación de calidad del modelo base; no hay datos para valorar su fiabilidad en producción.
- El contexto nativo del modelo no se indica; las pruebas llegan a 32k tokens, pero no se confirma que esa sea la ventana soportada ni que la calidad se mantenga en ese rango.
- Idiomas soportados no disponibles: no se puede asumir un buen rendimiento en castellano sin evaluarlo.
- El paquete está atado a hardware AMD específico (gfx1151 y gfx1201) y a la versión `hrx-loom 0.3.0`; en otras GPUs o versiones del runtime el soporte no está garantizado.
- Las métricas de rendimiento provienen del propio autor, con jobs de medición distintos para Loom y llama.cpp y sin barrido de tuning; deben tomarse como orientativas y no como una comparación controlada al milímetro.
- La espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en GPU; en servidores con CPU limitada puede ser preferible otra configuración.
- No hay drafter publicado ni cabeza MTP en el GGUF, por lo que no se puede usar decodificación especulativa con este checkpoint.
- Licencia MIT: permisiva para uso comercial, pero conviene verificar la licencia del modelo base original (Spark-X2.6-4B) antes de redistribuirlo en productos.
- El repositorio tiene 78 descargas y 0 likes en el momento de la consulta: es un paquete reciente y con poca validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-fun/bartowski-Spark-X2.6-4B-loom
- Modelo base GGUF: https://huggingface.co/bartowski/Spark-X2.6-4B-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de referencia llama.cpp (DevLab Dispatch): https://github.com/loom-fun/loom-skills/actions/runs/43390795404/job/131769975630
- Ejecución de referencia Loom (DevLab Dispatch): https://github.com/loom-fun/loom-skills/actions/runs/46561557215
