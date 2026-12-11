# JRamirez-UAB/ThinkingCap-Qwen4-35B-A3B-Basalt-NVFP4-48GB

## Resumen

ThinkingCap-Qwen4-35B-A3B-Basalt-NVFP4-48GB es un pack de cuantización no oficial publicado por JRamirez-UAB sobre el modelo base bottlecapai/ThinkingCap-Qwen4-35B-A3B, a su vez un fine-tune Apache-2.0 de Qwen/Qwen4-35B-A3B. El pack está empaquetado en formato Basalt (no safetensors ni GGUF) y está diseñado específicamente para ejecutarse en una única GPU Blackwell de 48 GB, en concreto una RTX PRO 5000, con el motor Basalt 0.7.3 y un parche que permite servir la tabla n-gram externa mediante el servicio service-ple.

El modelo resuelve un caso de uso muy concreto: un agente local de administración de sistemas Linux (opencode con tool calling) para un departamento de TI universitario, usado en castellano. La cuantización aplica NVFP4 a todos los expertos enrutados del MoE, INT8 a las proyecciones densas y a la cabeza, y FP8 a las hyper-connections, e incorpora el drafter DFlash2 para decodificación especulativa (MTP) y la torre de visión.

La relevancia actual del pack es que demuestra que un MoE de 35B con visión, contexto de 524.288 tokens y ocho sesiones concurrentes cabe en una GPU profesional de 48 GB con un rendimiento de decodificación de 1.440 tok/s con ocho peticiones. El coste es una pérdida de calidad medible: KLD de 0,0733 frente al modelo BF16, superior a la de los otros packs del mismo autor (0,0580 en EXL3 4 bpw y 0,0594 en NVFP4 con MXFP8).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con visión, hyper-connections y decodificación especulativa MTP (DFlash2) |
| Parametros totales | 35B (según el nombre del modelo base; no se detalla en la model card) |
| Parametros activos | A3B (aproximadamente 3B activos, según el nombre del modelo base) |
| Longitud de contexto | 524.288 tokens por sesión (configuración probada) |
| Tipos de cuantizacion | NVFP4 en expertos enrutados, INT8 en proyecciones densas y cabeza, FP8 en hyper-connections, KV int8 |
| Idiomas soportados | Español (es) e inglés (en) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | Pack Basalt (`.basalt`, 22.864.610.251 bytes; 21,3 GiB) |
| Vision | Torre de visión embebida, modo dinámico |
| Drafter especulativo | DFlash2 embebido, MTP 8 |
| Tabla n-gram (PLE) | Externa al pack, 41 GB, servida por service-ple |
| Motor requerido | Basalt 0.7.3 con parche `basalt-073-ple.diff`, solo Blackwell |
| VRAM pico | 41,4 GB en RTX PRO 5000 48 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con aproximadamente 35B de parámetros totales y unos 3B activos por token, según la nomenclatura A3B. Incorpora una torre de visión para entrada image-text-to-text, hyper-connections (cuantizadas a FP8 en este pack) y un módulo MTP de decodificación especulativa basado en el drafter DFlash2 de RadixArk, que se embebe en el pack para acelerar la generación. El contexto soportado en la configuración de producción es de 524.288 tokens por sesión, con caché KV en int8.

El pack en sí no entrena el modelo: aplica cuantización post-entrenamiento. Los expertos enrutados se redondean a NVFP4 usando estadísticas de expertos derivadas de la calibración del autor, mientras que las proyecciones densas y la cabeza quedan en INT8 y las hyper-connections en FP8. La calibración se realizó con trazas reales de conversaciones de administración de sistemas y agentes en español, orientadas al caso de uso de opencode con tool calling. El autor advierte que los números de calidad pueden diferir en otros dominios o idiomas. No se detalla en la información disponible el volumen de tokens de entrenamiento del modelo base ni la composición de su dataset original.

Una innovación destacable del despliegue es la separación de la tabla n-gram (PLE) de 41 GB fuera del pack, servida por service-ple a través de un proxy local respaldado por un servidor central, lo que permite mantener el pack en 21,3 GiB y liberar VRAM para KV y buffers.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) evaluado en 18/18 pruebas de razonamiento.
- Tool calling y function calling: 30/30 en la petición real de opencode.
- Capacidades de agente: 10/10 en tareas de agente; soporte de sesiones paralelas (8 sesiones de 30k tokens, 8/8).
- Visión image-text-to-text: 14/15 en la batería de visión, con torre de visión dinámica.
- Contexto largo: needles encontrados a 64k, 128k y 482k tokens (8/8 en cada uno); needle a 487k localizado en 25 s.
- Multilingüe limitado a español e inglés, sin fugas de CJK según las pruebas del autor.
- Decodificación especulativa MTP 8 mediante DFlash2 embebido.
- Orientación específica a administración de sistemas Linux y flujos de opencode.

## Casos de uso

- Agente de administración de sistemas Linux: el modelo puede gestionar tareas de sysadmin con tool calling sobre opencode, ejecutando comandos y razonando sobre su salida; es el caso de uso para el que se calibró y evaluó el pack.
- Atención al cliente o soporte técnico multi-turno en español: con 524.288 tokens de contexto por sesión y ocho sesiones concurrentes, puede mantener conversaciones largas con historial extenso sin truncar.
- Análisis de documentación técnica extensa: la ventana de contexto permite cargar manuales, logs o repositorios completos y hacer preguntas sobre ellos (needles a 482k verificados).
- Procesamiento de capturas de pantalla o diagramas de infraestructura: la torre de visión embebida permite interpretar imágenes en flujos de diagnóstico o documentación.
- Automatización de pipelines de operaciones: el soporte de tool calling y agentes multi-paso permite encadenar acciones de comprobación, diagnóstico y remediación.
- Asistente de código y scripting en entornos locales: integrable en herramientas tipo opencode para generar y revisar scripts de shell y configuración.
- Despliegue en una sola GPU profesional: adecuado para equipos que necesitan un agente local con visión y contexto largo sin infraestructura multi-GPU.

## Benchmarks y rendimiento

Rendimiento de cuantización (frente al modelo BF16, 417 conversaciones, 204.170 tokens de respuesta, top-256):

| Metrica | Valor |
|---|---|
| KLD media | 0,073328 ± 0,003862 |
| KLD mediana / p90 / p95 / p99 | 0,000421 / 0,172213 / 0,374561 / 1,234315 |
| Mismo token top | 93,42 % |
| PPL (cuantizado) / PPL (base) | 1,2356 / 1,1760 (ratio 1,0506) |

Comparativa de packs del mismo autor sobre el mismo conjunto KLD:

| Pack | KLD | Tamano |
|---|---|---|
| NVFP4 en todos los expertos (este) | 0,0733 | 21,3 GiB |
| NVFP4 + MXFP8 capas 16-31 (mx16b) | 0,0594 | 26,9 GiB |
| EXL3 4 bpw, denso 8 bpw | 0,0580 | 20,8 GiB |

Rendimiento en producción (RTX PRO 5000 48 GB, Basalt 0.7.3):

| Metrica | Valor |
|---|---|
| Prefill | 22,5-26,2k tok/s (de 17k a 500k tokens) |
| Decode 8.192 tokens, 1 / 2 / 4 / 8 peticiones | 491 / 773 / 1.055 / 1.440 tok/s |
| Needle a 487k | 25 s |
| VRAM pico | 41,4 GB |

Batería de pruebas del pack servido: tools 30/30, razonamiento 18/18, visión 14/15, needles 64k/128k/482k 8/8 cada uno, 8 sesiones paralelas de 30k 8/8, tareas de agente 10/10, sin fugas CJK, estrés de caídas 24/24 sin crashes. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 21,3 GiB para el pack, con pico de 41,4 GB en la configuración de producción (KV int8, 524.288 tokens por sesión, 8 sesiones, visión, MTP 8).
- GPU recomendada: NVIDIA RTX PRO 5000 Blackwell de 48 GB, único entorno probado.
- GPU de 32 GB (clase RTX 5090): no probado; el pack de 21,3 GiB deja unos 8 GB para KV y buffers, insuficiente para la configuración de producción.
- Solo Blackwell: el motor Basalt 0.7.3 con el parche PLE es exclusivo de esta generación.
- Opciones de despliegue: Basalt 0.7.3 con `basalt-073-ple.diff`, CUDA 13.2, más service-ple (servidor y proxy) para la tabla n-gram externa de 41 GB.
- Latencia y throughput: prefill 22,5-26,2k tok/s; decode 491-1.440 tok/s según concurrencia; needle a 487k en 25 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD / calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (NVFP4, 21,3 GiB) | 35B (3B activos) | 524.288 | 0,0733 | Apache-2.0 | Hugging Face, experimental |
| Pack NVFP4 + MXFP8 mx16b (mismo autor) | 35B (3B activos) | 524.288 | 0,0594 | Apache-2.0 | Hugging Face |
| Pack EXL3 4 bpw (mismo autor) | 35B (3B activos) | 524.288 | 0,0580 | Apache-2.0 | Hugging Face |
| Modelo base BF16 (bottlecapai) | 35B (3B activos) | no disponible | referencia | Apache-2.0 | Hugging Face |

No se dispone en la información proporcionada de comparaciones con modelos de otros autores de la misma categoría.

## Limitaciones y advertencias

- Pack experimental y no oficial: no es un lanzamiento de Qwen, BottleCap AI ni RadixArk.
- Pérdida de calidad frente a las alternativas del mismo autor: KLD 0,0733 frente a 0,0580-0,0594; el autor recomienda los packs EXL3 o mx16b si prima la calidad sobre la velocidad.
- Dependencia estricta de Basalt 0.7.3 con parche y de GPU Blackwell; no funciona con vLLM, llama.cpp, Ollama ni TGI.
- La tabla n-gram de 41 GB no está incluida y requiere desplegar service-ple (servidor más proxy), lo que añade complejidad operativa.
- Solo probado en RTX PRO 5000 48 GB; el comportamiento en GPUs de 32 GB es desconocido y probablemente inviable en la configuración de producción.
- Calibrado con trazas de sysadmin en español; el rendimiento en otros dominios o idiomas puede degradarse.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones específicas de sesgos.
- Idiomas limitados a español e inglés según la model card.
- La licencia Apache-2.0 permite uso comercial, pero el pack hereda las condiciones del modelo base y no está respaldado oficialmente.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/JRamirez-UAB/ThinkingCap-Qwen4-35B-A3B-Basalt-NVFP4-48GB
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Servicio service-ple: https://github.com/jramirez-uab/service-ple
- Pack EXL3 4.0 bpw: https://huggingface.co/JRamirez-UAB/ThinkingCap-Qwen4-35B-A3B-Basalt-EXL3-4.0bpw-48GB
- Pack NVFP4 + MXFP8 mx16b: https://huggingface.co/JRamirez-UAB/ThinkingCap-Qwen4-35B-A3B-Basalt-NVFP4-mx16b-48GB
