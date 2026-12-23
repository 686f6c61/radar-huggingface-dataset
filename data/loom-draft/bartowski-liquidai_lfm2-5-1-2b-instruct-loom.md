# loom-draft/bartowski-LiquidAI_LFM2.5-1.2B-Instruct-loom

## Resumen

Este repositorio no contiene un modelo entrenado nuevo, sino un paquete de despliegue en formato Loom (`.loom` y un `model.json`) generado a partir del checkpoint GGUF `LiquidAI_LFM2.5-1.2B-Instruct-Q4_K_M.gguf`, publicado por bartowski. El paquete lo produce el autor `loom-draft` mediante la herramienta `loom-port` (commit `85a695125d`), sin intervención de un LLM en el bucle de generación, y está orientado a la ejecución del modelo sobre GPUs AMD Strix Halo a través del runtime `hrx-loom`/`loom-serve`.

El modelo subyacente es LiquidAI LFM2.5-1.2B-Instruct, un modelo de instrucciones de 1.200 millones de parámetros de la familia LFM de Liquid AI, cuantizado en Q4_K_M. La relevancia de este paquete es que ofrece una vía de inferencia alternativa a llama.cpp en hardware AMD, con mediciones publicadas de throughput y una API compatible con OpenAI (`/v1/chat/completions`).

Conviene señalar que se trata de un runtime en estado de borrador: la model card indica que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servir estos programas y que es necesario compilar `loom-serve` desde el mismo commit de `loom-port`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM2.5 de Liquid AI; detalles de arquitectura no incluidos en la información proporcionada) |
| Parametros totales | 1,2 B (según el nombre del checkpoint base, LFM2.5-1.2B-Instruct) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición (límite del preset de Loom); el contexto nativo del modelo base no se detalla |
| Tipos de cuantizacion | Q4_K_M (GGUF), empaquetado en formato Loom |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado como programas `.loom` más `model.json` |
| Modelo base | bartowski/LiquidAI_LFM2.5-1.2B-Instruct-GGUF |
| Concurrencia | 1 petición concurrente |
| Máximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` |
| Descargas / likes | 82 descargas, 0 likes |
| Fecha de creación / actualización | 2026-12-15 / 2026-12-19 |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base ni su proceso de entrenamiento: no se indican número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO. Lo que sí se documenta es la capa de despliegue: `loom-port` traduce el GGUF sin modificar a programas `.loom` con kernels generados, y el paquete se sirve con `loom-serve` sobre `hrx-system` (ROCm), con opciones de ejecución como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, usada en las mediciones de rendimiento) y `--pool_backing=fixed` (reserva fija del pool de memoria).

En cuanto a innovaciones técnicas del runtime, la model card documenta el soporte de decodificación especulativa como no aplicable en este paquete (no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto), y el modo de razonamiento y el "reasoning effort" también figuran como no aplicables. El soporte de tool calling y de muestreo aparece como "no determinado".

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición, suficiente para documentos largos en una sola pasada.
- Salida limitada a 4.096 tokens por respuesta según el preset.
- Concurrencia limitada a una petición simultánea.
- Tool calling / function calling: no determinado en la información disponible.
- Razonamiento con modo "thinking": no aplicable según la model card.
- Decodificación especulativa: no aplicable en este paquete.
- Entrada de imagen: no aplicable. Entrada/salida de audio: no aplicable.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Soporte de agentes y razonamiento multi-paso: no documentado.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo con GPU AMD Strix Halo: el paquete expone un endpoint compatible con OpenAI, de modo que clientes existentes pueden apuntar a `http://127.0.0.1:8080/v1/chat/completions` sin cambios de código.
- Procesamiento de documentos de hasta 40.960 tokens: el límite de contexto por petición permite resumir, extraer información o responder preguntas sobre contratos, informes o transcripciones en una sola llamada, con un prefill medido de 9.966 tok/s en documentos de 1k y 10.456 tok/s en documentos de 8k.
- Evaluación comparativa de runtimes de inferencia: el paquete incluye metodología y cifras frente a llama.cpp ROCm (`llamacpp-rocm/b1412`) sobre el mismo GGUF, lo que lo hace útil como banco de pruebas reproducible para medir el rendimiento de Loom en hardware AMD.
- Generación interactiva de baja latencia: con 229,6 tok/s de decodificación en prompt corto y 220,9 tok/s tras 2k de contexto, es adecuado para chat en tiempo real en un único flujo.
- Prototipado de aplicaciones con modelo pequeño y licencia MIT: al ser un modelo de 1,2 B con licencia permisiva, puede integrarse en prototipos internos y entornos de desarrollo sin restricciones de uso comercial derivadas de la licencia.
- Despliegue en entornos con memoria limitada: la cuantización Q4_K_M reduce la huella de un modelo de 1,2 B, lo que permite ejecutarlo en GPUs de gama integrada o en equipos con VRAM modesta.
- Integración con Lemonade: el paquete se puede obtener con `lemonade pull loom-draft/bartowski-LiquidAI_LFM2.5-1.2B-Instruct-loom`, aunque la model card advierte de que las versiones publicadas de Lemonade todavía no pueden servirlo.

## Benchmarks y rendimiento

Mediciones publicadas en la model card frente a llama.cpp ROCm `llamacpp-rocm/b1412`, sobre el mismo GGUF, en runners AMD DevLab Dispatch Strix Halo con límite de potencia de 85 W. La mediana corresponde a 6 sesiones (con 3 muestras para `decode_32k` y `prefill_8k`, 4 para `decode_2k` y una para el resto). El margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`. Un margen dentro de ±3 % se considera empate.

| Métrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 229,6 | -3 % (empate) |
| Decode tras ~2k de contexto | 220,9 | -2 % (empate) |
| Decode tras ~32k de contexto | 126,3 | -20 % |
| Prefill, documento de 1k | 9.966,2 | +26 % |
| Prefill, documento de 2k | 9.633,8 | +18 % |
| Prefill, documento de 8k | 10.456,8 | +43 % |
| Prefill, documento de 16k | 7.660,5 | +27 % |
| Prefill, documento de 32k | 3.290,2 | -33 % |
| 4 flujos, decode agregado | no medido | no medido |
| Decodificación especulativa, tokens aceptados | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las compuertas de corrección del paquete (`kernel_tests`, `golden`, `compare`, `kl`) aparecen como "sin evidencia" en el fragmento disponible de la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; un modelo de 1,2 B en Q4_K_M ocupa del orden de 0,7-0,8 GB de pesos, más el pool de memoria fijado con `--pool_backing=fixed` y la caché KV para hasta 40.960 tokens.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), validada en runners AMD DevLab Dispatch (por ejemplo, X2-LA03-S04-D04).
- Compatibilidad con GPU de consumo: no se documenta soporte para GPUs NVIDIA ni para otras arquitecturas AMD en esta información; el runtime es específico de ROCm/hrx-system.
- Opciones de despliegue: `loom-serve` (instalable con `pipx install "hrx-loom[hf]==0.3.0"`, aunque la model card recomienda compilar desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) y Lemonade (`lemonade pull`), con la advertencia de que las versiones publicadas de Lemonade aún no sirven estos programas.
- Descarga del paquete: `loom-fetch huggingface:loom-draft/bartowski-LiquidAI_LFM2.5-1.2B-Instruct-loom:chat --output=LFM2.5-1.2B-Instruct`.
- Latencia y throughput: 229,6 tok/s de decodificación en prompt corto; 126,3 tok/s tras 32k de contexto; prefill entre 3.290 y 10.456 tok/s según la longitud del documento (ver tabla de benchmarks).
- Concurrencia: 1 petición simultánea; no hay medición de 4 flujos publicada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / runtime | Rendimiento documentado |
|---|---|---|---|---|---|
| Loom LFM2.5-1.2B-Instruct (este paquete) | 1,2 B | 40.960 tokens por petición | MIT | `.loom` sobre `loom-serve` (ROCm) | 229,6 tok/s decode corto; 9.966 tok/s prefill 1k |
| bartowski/LiquidAI_LFM2.5-1.2B-Instruct-GGUF | 1,2 B | no disponible | MIT (según este paquete) | GGUF Q4_K_M sobre llama.cpp | Referencia de comparación en la model card (`llamacpp-rocm/b1412`) |
| LiquidAI LFM2.5-1.2B-Instruct (modelo original) | 1,2 B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos en la información proporcionada para comparar con otras familias de modelos de tamaño similar (por ejemplo, modelos de 1-2 B de otros desarrolladores) en parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con `loom-port` `85a695125d` y requieren compilar `loom-serve` desde ese commit; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavía.
- Sin evidencia de corrección: las compuertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia" en el fragmento disponible de la model card, por lo que no hay garantía publicada de equivalencia numérica con la referencia de llama.cpp.
- Concurrencia limitada a una petición simultánea, lo que restringe su uso en servicios con varios usuarios.
- Caída de rendimiento en contextos largos: -20 % en decodificación a 32k y -33 % en prefill de 32k frente a llama.cpp.
- Sin decodificación especulativa ni cabeza MTP disponible para este modelo.
- Tool calling y muestreo sin determinar; no se debe asumir su funcionamiento en producción sin verificación previa.
- Idiomas soportados no declarados; no hay información sobre cobertura multilingüe.
- Sin datos de sesgos, tasa de alucinación ni evaluación de calidad en benchmarks estándar.
- Dependencia de hardware AMD con ROCm: no se documenta funcionamiento en GPUs NVIDIA ni en CPU.
- La licencia MIT se declara para el paquete; la licencia del modelo base no se detalla de forma independiente en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-LiquidAI_LFM2.5-1.2B-Instruct-loom
- Modelo base (GGUF): https://huggingface.co/bartowski/LiquidAI_LFM2.5-1.2B-Instruct-GGUF
- Runtime hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de referencia (DevLab Dispatch run 50518394591): https://github.com/loom-fun/loom-port/actions/runs/50518394591
- Fichero `info.json` del paquete: https://huggingface.co/loom-draft/bartowski-LiquidAI_LFM2.5-1.2B-Instruct-loom/blob/main/info.json
