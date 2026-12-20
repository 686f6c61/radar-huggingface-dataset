# loom-draft/mradermacher-DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-loom

## Resumen

Este repositorio no contiene un modelo entrenado por su autor, sino un paquete de despliegue en formato Loom (`.loom` y un `model.json`) generado por la herramienta `loom-port` a partir de un checkpoint GGUF cuantizado en Q4_K_M del modelo `DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1`, publicado por mradermacher. El paquete está orientado a ejecutarse sobre la pila ROCm/hrx-system en GPUs AMD Strix Halo (APU con memoria unificada), y expone una API compatible con OpenAI en `/v1/chat/completions`.

El interés del repositorio es de infraestructura más que de modelado: demuestra la conversión de un GGUF existente a un formato de runtime propio y publica mediciones comparativas frente a llama.cpp ROCm en el mismo hardware, con mejoras de hasta el 57 % en prefill y prácticamente paridad en decodificación. El modelo subyacente tiene 9B parámetros nominales según su nombre, está cuantizado en Q4_K_M y la configuración del preset fija un contexto de 40.960 tokens por petición y un máximo de 4.096 tokens de salida.

Es relevante ahora porque documenta un runtime alternativo para inferencia local en hardware AMD con memoria unificada, un nicho donde llama.cpp es el estándar de facto, y porque el paquete es explícitamente un borrador: requiere compilar `loom-serve` desde un commit concreto de loom-port para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el GGUF subyacente deriva de un modelo de 9B; no se detalla la arquitectura en la informacion disponible) |
| Parametros totales | 9B (segun el nombre del modelo base; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como `.loom` + `model.json` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion simultanea |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Hardware objetivo | AMD Strix Halo (ROCm/hrx-system) |
| Descargas | 102 |
| Likes | 0 |
| Tamano del repo | 0,0 GB (segun metadatos de Hugging Face) |
| Fecha de creacion | 2026-12-17 |
| Ultima actualizacion | 2026-12-20 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo subyacente ni su proceso de entrenamiento: no hay informacion sobre tipo de transformer, datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO. Lo único que se deduce del nombre del checkpoint es que se trata de una variante de 9B parámetros etiquetada como "UNCENSORED" y "heretic", lo que en la práctica indica un ajuste fino orientado a eliminar o reducir los rechazos del modelo original, aunque no se documenta el método.

La contribución técnica documentada es el propio runtime Loom: el paquete se genera con `loom-port` (commit `85a695125d`) contra ROCm/hrx-system (`cffb8e5e85`) e incluye kernels generados y un preset de memoria (`--pool_backing=fixed`) que reserva el pool por adelantado en lugar de crecer de forma elástica. Se activa además espera activa para las finalizaciones de GPU (`completion_spin_ns=4294967295`), que consume CPU mientras hay trabajo en vuelo a cambio de menor latencia. No se usa decodificación especulativa: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI.
- Contexto de 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno extensas.
- Tool calling: estado "no determinado" en la model card; no hay evidencia de que funcione.
- Razonamiento / modo thinking: estado "no determinado"; no se confirma soporte de etiquetas think.
- Sampling: estado "no determinado".
- Entrada de imagen: no soportada por Loom, aunque el modelo original sí la admite segun la model card.
- Entrada y salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable en esta configuracion.
- Concurrencia: limitada a 1 peticion simultanea en el preset publicado.
- Multilingue: no disponible; no se declaran idiomas soportados.

## Casos de uso

- Inferencia local en APUs AMD Strix Halo: el paquete está pensado para ejecutarse en equipos con memoria unificada y GPU AMD mediante ROCm, sin depender de CUDA ni de GPUs discretas. Es el escenario principal para el que se publica este repositorio.
- Evaluacion comparativa de runtimes: sirve para reproducir la comparación Loom frente a llama.cpp ROCm con el mismo GGUF y los mismos prompts, útil para decidir qué motor desplegar en producción sobre hardware AMD.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto por petición y un prefill medido de 1.056 tok/s a 32k, es viable resumir o extraer información de documentos extensos en una máquina de escritorio.
- Asistente conversacional de un solo usuario: la limitación a 1 petición concurrente encaja con uso personal o de estación de trabajo, no con servicio multiusuario.
- Prototipado de integraciones OpenAI-compatible: al exponer `/v1/chat/completions`, se puede apuntar un cliente existente al endpoint local cambiando la URL base, sin reescribir el código de integración.
- Experimentación con modelos sin censura: la variante "UNCENSORED" del checkpoint base permite estudiar el comportamiento de modelos con rechazos reducidos, siempre que se asuman las implicaciones éticas y legales correspondientes.
- Benchmarking de kernels generados: el paquete incluye puertas de corrección (`kernel_tests`, `golden`) que permiten validar los kernels generados frente a implementaciones de referencia y frente a llama.cpp.

## Benchmarks y rendimiento

Mediciones publicadas en la model card, comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF, el mismo runner AMD DevLab Dispatch Strix Halo a 85 W y los mismos prompts. Valores: mediana de 3 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 40,0 | +1 % |
| Decode tok/s, contexto 2k | 39,1 | +1 % |
| Decode tok/s, contexto 32k | 32,7 | +2 % |
| Prefill tok/s, documento 1k | 1644,0 | +57 % |
| Prefill tok/s, documento 2k | 1661,6 | +53 % |
| Prefill tok/s, documento 8k | 1564,3 | +43 % |
| Prefill tok/s, documento 16k | 1387,6 | +31 % |
| Prefill tok/s, documento 32k | 1056,4 | +9 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Notas de metodología relevantes: los márgenes dentro de ±3 % se consideran empate (el ruido del mismo runner), por lo que las filas de decode son esencialmente paridad. Loom se cronometra desde el cliente y llama.cpp desde su servidor. Los runners difieren entre sesiones. La roofline no se calculó. Los argumentos de llama.cpp fueron `-ngl 99 -cram 0 -c 65536 -np 1`. Medición realizada el 2026-12-20 en un runner AMD Strix Halo X2-LA05-S01-D07 con Linux.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 9B parámetros en Q4_K_M, el peso ronda los 5-6 GB, pero la model card no publica cifra de memoria; el preset usa `--pool_backing=fixed`, que reserva el pool completo por adelantado.
- GPU recomendadas: AMD Strix Halo (APU con memoria unificada), único hardware validado en las mediciones. No hay datos para GPUs NVIDIA ni para GPUs AMD discretas.
- Cabe en GPU de consumo: sí, en el sentido de que Strix Halo es hardware de consumo; no hay mediciones en RTX 4090, RTX 3090 ni similares.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) o Lemonade mediante `lemonade pull`. La versión publicada hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavía; hace falta el binario del commit indicado.
- Latencia y throughput: decode de 40,0 tok/s con prompt corto, 39,1 tok/s a 2k de contexto y 32,7 tok/s a 32k; prefill de 1.644 tok/s a 1k y 1.056 tok/s a 32k, en Strix Halo a 85 W.
- Concurrencia: 1 petición simultánea en el preset publicado.

## Comparativa con modelos similares

No hay datos suficientes para comparar el modelo subyacente con alternativas de su categoría: la model card no publica arquitectura, contexto nativo, benchmarks de calidad ni idiomas. La comparación disponible es de runtimes, no de modelos:

| Aspecto | Loom (este paquete) | llama.cpp ROCm b1412 |
|---|---|---|
| Mismo GGUF Q4_K_M | Sí | Sí |
| Decode, prompt corto | 40,0 tok/s | ~39,6 tok/s (+1 % para Loom) |
| Prefill, 1k | 1644,0 tok/s | ~1047 tok/s (+57 % para Loom) |
| Prefill, 32k | 1056,4 tok/s | ~969 tok/s (+9 % para Loom) |
| Decodificacion especulativa | No aplicable | No aplicable |
| Estado de madurez | Borrador, requiere commit concreto | Versión estable `b1412` |
| API | OpenAI-compatible | OpenAI-compatible |

## Limitaciones y advertencias

- Es un borrador de runtime: la model card advierte explícitamente de que hrx-loom 0.3.0 publicado y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port.
- Solo validado en AMD Strix Halo con ROCm. No hay evidencia de funcionamiento en NVIDIA, en GPUs AMD discretas ni en CPU.
- Concurrencia de 1 petición: no sirve para servicio multiusuario sin cambiar el preset.
- Tool calling, modo thinking y sampling figuran como "no determinado": no se debe asumir que funcionen en producción.
- La entrada de imagen del modelo original no está soportada por Loom.
- El repo ocupa 0,0 GB según los metadatos de Hugging Face, lo que sugiere que los pesos no están incluidos en el repositorio y se descargan por otra vía; conviene verificarlo antes de desplegar.
- La puerta de corrección `kernel_tests` figura como "sin evidencia" y la descripción de `golden` queda truncada en la información disponible; no hay confirmación completa de corrección numérica.
- El modelo subyacente está etiquetado como "UNCENSORED" y "heretic": cabe esperar una reducción de rechazos ante peticiones sensibles, con los riesgos de seguridad, sesgo y cumplimiento normativo que ello implica. No se documentan sesgos concretos ni evaluación de seguridad.
- Riesgo de alucinación: no evaluado en la información disponible.
- Licencia MIT en el paquete Loom; la licencia del GGUF subyacente y del modelo original no se detalla en la información proporcionada, por lo que conviene verificarla antes de uso comercial.
- Los márgenes de rendimiento en decode (+1 % a +2 %) están dentro del ruido declarado de ±3 %: no son mejoras significativas.
- Los runners de medición difieren entre sesiones, lo que limita la reproducibilidad exacta de las cifras.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/mradermacher-DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-loom
- GGUF base: https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit concreto de loom-port: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50595177058
