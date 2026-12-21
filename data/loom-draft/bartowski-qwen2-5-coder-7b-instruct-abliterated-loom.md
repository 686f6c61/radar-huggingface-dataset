# loom-draft/bartowski-Qwen2.5-Coder-7B-Instruct-abliterated-loom

## Resumen

`loom-draft/bartowski-Qwen2.5-Coder-7B-Instruct-abliterated-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF `Qwen2.5-Coder-7B-Instruct-abliterated-Q4_K_M.gguf` de bartowski, un modelo derivado de Qwen2.5-Coder-7B-Instruct con la censura eliminada mediante la técnica de "abliteration". El paquete ha sido generado automáticamente con la herramienta `loom-port` (sin intervención de un LLM en el bucle) y está orientado a la ejecución sobre GPUs AMD, en concreto los aceleradores Strix Halo, mediante el runtime `hrx-loom`.

El interés de este artefacto no reside en una mejora del modelo en sí, sino en la infraestructura: permite servir el GGUF con un backend nativo de ROCm/Loom que, según las mediciones del autor, supera a llama.cpp ROCm en un 3-30 % en decodificación y un 18-25 % en prefill sobre Strix Halo a 85 W. Es, por tanto, un ejemplo de cómo el ecosistema de inferencia sobre hardware AMD está empezando a ofrecer alternativas empaquetadas y reproducibles frente a las soluciones basadas en llama.cpp.

El modelo subyacente es un transformer denso de 7.000 millones de parámetros con una ventana de contexto configurada en 32.768 tokens por petición, licencia MIT y cuantización Q4_K_M. El paquete se publica como borrador ("draft runtime") y requiere compilar `loom-serve` desde un commit concreto de `loom-port`, ya que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5-Coder, derivado de Qwen2.5) |
| Parametros totales | 7.000 millones (7B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens por peticion (segun la tarjeta del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el paquete Loom empaqueta esta cuantizacion concreta |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` y `model.json` (runtime Loom / hrx-loom) |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-Coder-7B-Instruct, un transformer denso de 7B parámetros desarrollado por Alibaba Qwen y entrenado específicamente para tareas de código, con capacidad general de chat e instrucciones. Sobre ese checkpoint, el autor `huihui-ai` aplicó una técnica de "abliteration" que elimina direcciones de activación asociadas a rechazos, dando lugar a la variante `Qwen2.5-Coder-7B-Instruct-abliterated`. Posteriormente, bartowski cuantizó el resultado a GGUF en varios niveles, entre ellos Q4_K_M, que es el que empaqueta este repositorio.

El paquete Loom en sí no modifica los pesos: es un contenedor de despliegue generado por `loom-port` (commit `85a695125d`) contra ROCm/hrx-system (commit `cffb8e5e85`). Incluye kernels generados para el runtime Loom y una configuración de preset con `max_tokens` de 4.096, concurrencia de 1 petición y 32.768 tokens de contexto. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original, más allá de lo que corresponde al Qwen2.5-Coder-7B-Instruct estándar.

## Capacidades

- Generación de texto y chat conversacional en formato instrucción.
- Generación y edición de código en múltiples lenguajes (capacidad heredada de Qwen2.5-Coder-7B-Instruct).
- Razonamiento y matemáticas de nivel medio, propio de un modelo de 7B.
- API compatible con OpenAI en el endpoint `/v1/chat/completions` servida por `loom-serve`.
- Contexto de hasta 32.768 tokens por petición, útil para documentos largos y conversaciones multi-turno extensas.
- Concurrencia de 1 petición simultánea según el preset del paquete.
- Tool calling: no determinado en la información proporcionada.
- Modo de razonamiento / thinking: no aplicable según la tarjeta.
- Decodificación especulativa: no aplicable (el GGUF no incluye cabeza MTP ni hay drafter publicado para este modelo exacto).
- Entrada de imagen y audio: no determinado.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- **Asistente de código en local sobre GPU AMD Strix Halo**: el paquete está optimizado para servir el modelo en equipos con esa APU mediante `loom-serve`, ofreciendo 47,9 tok/s en decodificación de contexto corto y 28,2 tok/s con 32k de contexto, suficiente para autocompletado y chat de código interactivo sin depender de la nube.
- **Procesamiento de documentos largos en local**: con 32.768 tokens de contexto y un prefill de 1.142,8 tok/s a 32k, el modelo puede resumir o analizar repositorios, ficheros de configuración extensos o documentación técnica en una sola pasada.
- **Chat de atención al cliente o soporte técnico interno**: la API compatible con OpenAI permite integrarlo en herramientas existentes sin adaptadores; el contexto largo mantiene el hilo de conversaciones multi-turno.
- **Generación de código en pipelines internos**: al ser un modelo de 7B cuantizado a Q4_K_M, cabe en memoria unificada de Strix Halo y puede ejecutarse como servicio local para tareas de generación de tests, refactorización o revisión de parches.
- **Evaluación de modelos "abliterated" en investigación**: útil para estudiar el efecto de la eliminación de rechazos en la calidad del código y en la tasa de respuestas problemáticas, comparándolo con el Qwen2.5-Coder-7B-Instruct original.
- **Benchmarking de runtimes de inferencia en AMD**: el paquete incluye mediciones frente a llama.cpp ROCm (b1412) con la misma cuantización y los mismos prompts, por lo que sirve como caso reproducible para comparar backends en hardware AMD.
- **Despliegue en entornos con requisitos de soberanía de datos**: al ejecutarse íntegramente en local con licencia MIT, encaja en escenarios donde el código o los documentos no pueden salir de la infraestructura propia.

## Benchmarks y rendimiento

El autor publica mediciones de throughput del runtime Loom frente a llama.cpp ROCm sobre AMD Strix Halo (DevLab Dispatch, límite de 85 W), con el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decodificacion tok/s, prompt corto | 47,9 | +3 % |
| Decodificacion tok/s, contexto 2k | 45,7 | +4 % |
| Decodificacion tok/s, contexto 32k | 28,2 | +30 % |
| Prefill tok/s, documento 1k | 1700,6 | +22 % |
| Prefill tok/s, documento 2k | 1707,6 | +23 % |
| Prefill tok/s, documento 8k | 1508,5 | +18 % |
| Prefill tok/s, documento 16k | 1375,4 | +21 % |
| Prefill tok/s, documento 32k | 1142,8 | +25 % |
| 4 streams, decodificacion agregada | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica |

Metodología: comparación con llama.cpp ROCm `llamacpp-rocm/b1412`, servidor con `-ngl 99 -cram 0 -c 65536 -np 1`, sin barrido de ajustes en ninguno de los dos motores. Valores como mediana de 3 sesiones. Medido el 2026-12-19 en un runner AMD Strix Halo (X2-LA03-S03-D05), Linux, con `loom-serve` de `loom-port 85a695125d`. El margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`. No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: el GGUF Q4_K_M de un modelo de 7B ocupa aproximadamente 4,5-5 GB en disco; en ejecución necesita entre 6 y 8 GB de memoria de GPU/APU según el contexto reservado (hasta 32k tokens).
- **GPU recomendadas**: el paquete está pensado para AMD Strix Halo (APUs con memoria unificada). El runtime `hrx-loom` está orientado a ROCm, por lo que GPUs AMD con soporte ROCm (Radeon RX 7000, Instinct MI200/MI300) son el objetivo natural.
- **Consumer GPU**: cabe en GPUs de consumo con 8 GB o más de VRAM (RTX 3060 Ti, RTX 4060 Ti 16 GB, RX 7600 XT), aunque el paquete Loom solo se ha validado en Strix Halo.
- **Opciones de despliegue**: `loom-serve` (compilado desde el commit `85a695125d` de `loom-port`) o Lemonade (`lemonade pull loom-draft/bartowski-Qwen2.5-Coder-7B-Instruct-abliterated-loom`, aunque la tarjeta advierte de que las versiones publicadas todavía no pueden servirlo). Para el GGUF subyacente también puede usarse llama.cpp o vLLM en otros backends, aunque no es lo que empaqueta este repositorio.
- **Latencia y throughput**: 47,9 tok/s de decodificación en contexto corto y 28,2 tok/s a 32k de contexto en Strix Halo a 85 W; prefill de 1.700 tok/s a 1k y 1.142 tok/s a 32k.
- **Ajustes de rendimiento**: `completion_spin_ns=4294967295` (espera activa) y `--pool_backing=fixed` son los usados en las mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este paquete (Qwen2.5-Coder-7B-Instruct-abliterated Q4_K_M via Loom) | 7B | 32.768 | MIT | Hugging Face (308 descargas) | Runtime Loom para AMD Strix Halo; sin benchmarks de calidad publicados |
| Qwen2.5-Coder-7B-Instruct (original) | 7B | 32.768 | Apache 2.0 / Qwen | Hugging Face, muy difundido | Sin abliteration; soporte amplio en llama.cpp, vLLM, Ollama |
| bartowski/Qwen2.5-Coder-7B-Instruct-abliterated-GGUF | 7B | 32.768 | MIT | Hugging Face | Mismo checkpoint GGUF sin empaquetar para Loom; ejecutable con llama.cpp |
| Qwen2.5-Coder-14B-Instruct | 14B | 32.768 | Apache 2.0 / Qwen | Hugging Face | Mayor calidad de codigo a costa de mas memoria |

La comparativa de rendimiento entre este paquete y llama.cpp se limita al throughput en Strix Halo descrito en la sección de benchmarks; no hay datos de calidad comparada frente al Qwen2.5-Coder-7B-Instruct original.

## Limitaciones y advertencias

- **Modelo "abliterated"**: la eliminación de direcciones de rechazo puede aumentar la probabilidad de respuestas dañinas, sesgadas o que incumplan políticas de uso; no es adecuado para despliegues orientados al público sin filtros adicionales.
- **Riesgo de alucinación**: como cualquier modelo de 7B, puede inventar APIs, funciones o referencias en código; conviene validar la salida en pipelines automáticos.
- **Runtime en estado de borrador**: la tarjeta advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir el paquete; es necesario compilar `loom-serve` desde un commit concreto de `loom-port`.
- **Correctitud no verificada**: las puertas `kernel_tests`, `golden` y `compare` aparecen como "sin evidencia" en la tarjeta, por lo que no hay garantía de que la salida coincida token a token con la de llama.cpp.
- **Concurrencia limitada**: el preset solo admite 1 petición concurrente y 4.096 tokens de salida máxima.
- **Idiomas no especificados**: no se detalla el soporte multilingüe del modelo en la información disponible.
- **Hardware validado restringido**: las mediciones solo cubren AMD Strix Halo; el comportamiento en otras GPUs AMD o en NVIDIA no está documentado.
- **Licencia MIT**: permite uso comercial, pero al derivar de Qwen2.5-Coder conviene revisar también las condiciones de la licencia original de Qwen.
- **Fecha de creación futura**: el repositorio figura creado el 2026-12-15, lo que puede indicar un artefacto de pruebas o un error de metadatos; conviene verificar su vigencia antes de usarlo en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-Qwen2.5-Coder-7B-Instruct-abliterated-loom
- Modelo base GGUF: https://huggingface.co/bartowski/Qwen2.5-Coder-7B-Instruct-abliterated-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark (DevLab Dispatch run 50536851563): https://github.com/loom-fun/loom-port/actions/runs/50536851563
