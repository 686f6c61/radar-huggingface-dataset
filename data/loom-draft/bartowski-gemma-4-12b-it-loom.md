# loom-draft/bartowski-gemma-4-12B-it-loom

## Resumen

loom-draft/bartowski-gemma-4-12B-it-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado automáticamente por la herramienta loom-port a partir del checkpoint GGUF sin modificar `bartowski/gemma-4-12B-it-GGUF` (concretamente la cuantización `gemma-4-12B-it-Q4_K_M.gguf`). No es un modelo nuevo ni un fine-tune: es una conversión de empaquetado que adapta los pesos de Gemma 4 12B instruct (familia desarrollada por Google) al runtime Loom de ROCm/hrx-system, orientado a aceleradores AMD, en particular Strix Halo.

El paquete es relevante porque demuestra la ruta de portabilidad de modelos GGUF a un runtime alternativo a llama.cpp con soporte de API compatible con OpenAI (`/v1/chat/completions`). El autor publica mediciones comparativas frente a llama.cpp ROCm en hardware Strix Halo a 85 W, con mejoras de prefill de hasta el 49 % en documentos de 1k tokens y mejoras de decode de hasta el 9 % con contexto de 2k, aunque con una caída del 19 % en decode con 32k de contexto.

Se trata de un artefacto en estado de borrador (draft runtime): requiere compilar `loom-serve` desde un commit concreto de loom-port, ya que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo. El repositorio ocupa 0,1 GB y tiene 117 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base Gemma 4 12B it; el paquete solo contiene la conversión Loom) |
| Parametros totales | 12B (según el nombre del modelo base; no se detalla en la información proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición (límite del preset Loom); el GGUF base se ejecuta con `-c 65536` en la comparativa con llama.cpp |
| Tipos de cuantizacion | Q4_K_M (única incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado como programa Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El paquete no incluye información sobre la arquitectura interna ni el entrenamiento del modelo base. Lo que sí se documenta es el proceso de generación: loom-port (commit `85a695125d`) compilado contra ROCm/hrx-system (`cffb8e5e85`) genera los programas `.loom` a partir del GGUF `gemma-4-12B-it-Q4_K_M.gguf` de bartowski, sin bucle de LLM en el proceso ("the generator alone, no LLM in the loop"). Los pesos no se modifican; el trabajo de loom-port es traducir el grafo de inferencia del GGUF a kernels y programas ejecutables por el runtime Loom.

El runtime Loom expone una API compatible con OpenAI y permite ajustes de ejecución como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo y que se usó en las mediciones de rendimiento) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elástico). No hay datos sobre datos de entrenamiento, RLHF/DPO ni innovaciones de arquitectura del modelo base en la información proporcionada.

## Capacidades

- Generación de texto conversacional a través de una API estilo OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición según el preset del paquete.
- Salida máxima de 4.096 tokens (valor `max_tokens` del preset).
- Concurrencia de 1 petición simultánea.
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / modo thinking: estado "no determinado" en la model card.
- Decodificación especulativa: no aplicable (no hay cabecera MTP en el GGUF ni drafter publicado para este modelo exacto).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la tiene.
- Entrada/salida de audio: no soportada por Loom, aunque el modelo upstream sí la tiene.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Servicio de chat local en equipos con AMD Strix Halo: el paquete está optimizado para este acelerador y se sirve con `loom-serve` o vía Lemonade, ofreciendo una API compatible con OpenAI para integrar un asistente conversacional en local sin depender de la nube.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un prefill medido de 969,5 tok/s en documentos de 1k y 553,9 tok/s en documentos de 32k, es adecuado para resumir o responder preguntas sobre informes extensos en una máquina de escritorio con GPU AMD.
- Evaluación de runtimes alternativos a llama.cpp: el paquete incluye metodología y resultados comparativos (mismo GGUF, mismo runner, mismos prompts) que lo convierten en un banco de pruebas reproducible para medir el rendimiento de Loom frente a llama.cpp ROCm y Vulkan.
- Integración en pipelines de desarrollo con Lemonade: `lemonade pull loom-draft/bartowski-gemma-4-12B-it-loom` permite incorporar el modelo a un flujo de herramientas locales con interfaz OpenAI, útil para prototipos de asistentes de código o documentación.
- Generación de texto por lotes de baja concurrencia: al soportar 1 petición concurrente y 4.096 tokens de salida máxima, encaja en tareas secuenciales como redacción de borradores, clasificación o extracción de información donde no se requiere paralelismo.
- Investigación sobre portabilidad de GGUF a nuevos runtimes: el paquete documenta el commit exacto del generador y del runtime, lo que permite reproducir la conversión y estudiar cómo se traducen los grafos GGUF a kernels Loom.

## Benchmarks y rendimiento

Mediciones del autor en AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom frente a la mejor variante de llama.cpp (ROCm `llamacpp-rocm/b1412` o Vulkan), mismo GGUF y mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 26,9 | +4 % |
| Decode tok/s, contexto 2k | 25,6 | +9 % |
| Decode tok/s, contexto 32k | 17,5 | -19 % |
| Prefill tok/s, documento 1k | 969,5 | +49 % |
| Prefill tok/s, documento 2k | 995,7 | +41 % |
| Prefill tok/s, documento 8k | 886,1 | +27 % |
| Prefill tok/s, documento 16k | 738,9 | +16 % |
| Prefill tok/s, documento 32k | 553,9 | +4 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa, tokens aceptados | no aplicable | no aplicable |

Metodología: mediana de 3 sesiones, sin tuning en ninguno de los dos motores, sin drafting en ambas partes (no hay cabecera MTP ni drafter para este modelo), llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`, Loom con espera activa. Un margen dentro de ±3 % se considera empate. Roofline no calculado.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el GGUF Q4_K_M de un modelo de 12B ocupa aproximadamente 7-8 GB, pero la información proporcionada no detalla el consumo real del runtime Loom.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), en runners AMD DevLab Dispatch; las mediciones se hicieron a 85 W.
- Otras GPU AMD: el runtime es ROCm/hrx-system, por lo que se espera compatibilidad con GPUs AMD con ROCm, aunque no hay datos de rendimiento fuera de Strix Halo.
- GPU NVIDIA y consumer GPU: no disponible; no se documenta soporte.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `85a695125d` de loom-port, ya que hrx-loom 0.3.0 publicado no sirve estos programas) y Lemonade (`lemonade pull`); llama.cpp se usa solo como referencia comparativa, no como runtime del paquete.
- Latencia y throughput: decode de 26,9 tok/s con prompt corto y prefill de hasta 995,7 tok/s en documentos de 2k en Strix Halo a 85 W.
- Concurrencia: 1 petición simultánea en el preset.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/bartowski-gemma-4-12B-it-loom | 12B | 40.960 tokens (preset Loom) | Decode 26,9 tok/s y prefill 969,5 tok/s en Strix Halo a 85 W | MIT | Hugging Face, runtime Loom en borrador |
| bartowski/gemma-4-12B-it-GGUF | 12B | hasta 65.536 tokens en llama.cpp (`-c 65536`) | Referencia de la comparativa; Loom supera su prefill hasta un 49 % y pierde hasta un 19 % en decode a 32k | MIT (según el paquete derivado) | Hugging Face, GGUF estándar |
| Gemma 4 12B it (modelo upstream de Google) | 12B | no disponible en la información | no disponible | no disponible | no disponible en la información |

La comparativa se limita al propio GGUF base y al modelo upstream citado; no se dispone de datos de otros modelos de 12B en la información proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con loom-port `85a695125d` y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de corrección: las puertas de calidad `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card, por lo que no hay garantía publicada de que la salida coincida con la de llama.cpp o con la matemática exacta del modelo.
- Funcionalidades sin determinar: tool calling, razonamiento/thinking y muestreo aparecen como "not determined".
- Modalidades recortadas: Loom no soporta entrada de imagen ni audio, aunque el modelo upstream sí; no se puede usar como modelo multimodal en este paquete.
- Concurrencia limitada a 1 petición y salida máxima de 4.096 tokens por defecto.
- Caída de rendimiento en contextos largos: el decode a 32k es un 19 % más lento que llama.cpp.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingüe sin verificar.
- Riesgo de alucinación y sesgos: no hay información específica en la documentación proporcionada; son los propios del modelo base Gemma 4 12B it.
- Licencia MIT declarada por el empaquetador; conviene verificar las condiciones del modelo base de Google antes de uso comercial en producción.
- Repositorio de 0,1 GB: el paquete no incluye los pesos completos en el repo de Hugging Face, por lo que el despliegue depende de `loom-fetch` o Lemonade para descargar el preset.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/bartowski-gemma-4-12B-it-loom
- Modelo base GGUF: https://huggingface.co/bartowski/gemma-4-12B-it-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de referencia (DevLab Dispatch run 50529181546): https://github.com/loom-fun/loom-port/actions/runs/50529181546
