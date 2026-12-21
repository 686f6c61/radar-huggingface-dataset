# loom-draft/Qwen-Qwen2.5-0.5B-Instruct-loom

## Resumen

Qwen-Qwen2.5-0.5B-Instruct-loom es un paquete de despliegue para el runtime AMD Loom (ecosistema ROCm/hrx-system) que empaqueta el checkpoint GGUF sin modificar `qwen2.5-0.5b-instruct-q4_k_m.gguf` de Qwen/Qwen2.5-0.5B-Instruct-GGUF. Lo publica el usuario loom-draft y se genera con la herramienta loom-port, que traduce el GGUF a programas `.loom` y una tarjeta `model.json` sin intervención de un LLM en el proceso. No es un modelo nuevo ni un fine-tuning: es una distribución ejecutable del modelo base Qwen2.5-0.5B-Instruct (transformer denso de 0,5 mil millones de parámetros) orientada a GPUs AMD Strix Halo.

Su relevancia es de infraestructura más que de modelado: permite servir el modelo con una API compatible con OpenAI (`/v1/chat/completions`) sobre `loom-serve`, con un contexto declarado de 32.768 tokens por petición y 4.096 tokens máximos de salida. La model card publica comparativas de rendimiento frente a llama.cpp ROCm en el mismo GGUF y el mismo hardware, con mejoras de prefill de entre el 19 % y el 45 % en documentos de 2k a 32k tokens, y una penalización de decodificación del 2 % al 34 % según la longitud de contexto.

Advertencia importante: se trata de un runtime en borrador. Los programas se generaron con loom-port `85a695125d` contra hrx-system `cffb8e5e85`, y ni hrx-loom 0.3.0 publicado ni Lemonade pueden servirlos todavía; hay que compilar `loom-serve` desde ese commit concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros totales | 0,5 mil millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF `qwen2.5-0.5b-instruct-q4_k_m.gguf`) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` mas `model.json` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI `/v1/chat/completions` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-0.5B-Instruct, un transformer denso de 0,5B parámetros de la familia Qwen2.5, ajustado con instrucciones. La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; esos datos corresponden a la model card del modelo base y no están incluidos aquí.

La innovación relevante de este paquete no está en el modelo sino en el runtime: loom-port compila el GGUF a programas `.loom` ejecutables sobre el stack ROCm/hrx-system para AMD Strix Halo. El paquete se sirve con `loom-serve` y admite dos ajustes de ejecución documentados: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elástico). No hay cabezal MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificación especulativa no está disponible.

## Capacidades

- Generación de texto conversacional e instrucciones en formato chat, con API de estilo OpenAI.
- Contexto largo de hasta 32.768 tokens por petición, útil para documentos extensos.
- Razonamiento y matemáticas básicas heredadas del modelo base Qwen2.5-0.5B-Instruct (no se publican benchmarks en esta ficha).
- Tool calling / function calling: estado "not determined" en la model card; no confirmado.
- Muestreo (sampling): estado "not determined" en la model card.
- Modo de razonamiento o thinking: no aplicable.
- Decodificación especulativa: no aplicable (sin drafter ni cabezal MTP).
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local en GPUs AMD Strix Halo: el modelo se sirve con `loom-serve` y expone `/v1/chat/completions`, por lo que cualquier cliente compatible con OpenAI puede conectarse sin adaptadores. Es adecuado por su tamaño reducido (0,5B en Q4_K_M) y su API estándar.
- Procesamiento de documentos de hasta 32k tokens: el contexto declarado permite resumir o extraer información de documentos largos en una sola petición, y el prefill de Loom supera a llama.cpp ROCm entre el 19 % y el 45 % en documentos de 2k a 32k tokens.
- Prototipado y evaluación de runtimes: el paquete incluye benchmarks reproducibles frente a llama.cpp ROCm en el mismo hardware, lo que lo hace útil para validar el rendimiento de Loom antes de adoptarlo en producción.
- Pruebas de integración de API compatible con OpenAI: permite sustituir un backend en pipelines existentes cambiando únicamente la URL base, con un límite de 1 petición concurrente y 4.096 tokens de salida.
- Despliegue en entornos de bajo consumo energético: los benchmarks se midieron en runners Strix Halo con límite de 85 W, un escenario típico de equipos compactos o de borde.
- Generación de texto corto y tareas de clasificación o etiquetado: el tamaño de 0,5B y la cuantización Q4_K_M permiten inferencia rápida en hardware integrado, con 289,9 tok/s de decodificación en prompt corto según la medición publicada.
- Evaluación de cuantizaciones GGUF: al ejecutar exactamente el mismo GGUF que llama.cpp, sirve para comparar fidelidad numérica entre motores (aunque las puertas de corrección están sin evidencia, ver limitaciones).

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA05-S01-D05, límite de 85 W) frente a llama.cpp ROCm `llamacpp-rocm/b1412`, mismo GGUF y mismos prompts. Valores en tokens por segundo; margen calculado como (Loom / max(ROCm, Vulkan) - 1) × 100 %.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 289,9 | -2 % |
| Decode tok/s, contexto 2k | 281,2 | -4 % |
| Decode tok/s, contexto 32k | 111,8 | -34 % |
| Prefill tok/s, documento 1k | 18.248,3 | +21 % |
| Prefill tok/s, documento 2k | 18.550,8 | +19 % |
| Prefill tok/s, documento 8k | 16.258,8 | +26 % |
| Prefill tok/s, documento 16k | 12.796,0 | +40 % |
| Prefill tok/s, documento 32k | 8.240,4 | +45 % |
| 4 streams, decode agregado | No medido | No medido |
| Decodificacion especulativa, tokens aceptados | No aplica | No aplica |

Metodología: mediana de 6 sesiones (cada sesión, mediana de sus muestras: 3 muestras para decode_32k y prefill_8k, 4 para decode_2k, 1 para el resto). llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; Loom con el preset del paquete y espera activa. Sin barrido de ajuste en ninguno de los dos motores. Un margen dentro de ±3 % se considera empate. Medición del 2026-12-20; hrx-loom `loom-serve` desde loom-port `85a695125d` (hrx-system `cffb8e5`). Roofline no calculado.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint es Q4_K_M de un modelo de 0,5B parámetros, lo que en la práctica supone menos de 1 GB de pesos, más el pool de memoria del preset de Loom.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), con el stack ROCm/hrx-system. Las mediciones se hicieron en runners DevLab Dispatch Strix Halo a 85 W.
- GPU NVIDIA o consumer dedicadas: no documentado; el paquete está orientado a `amdgpu://` y no se proporcionan datos para otras plataformas.
- Opciones de despliegue: `loom-serve` (hrx-loom) y Lemonade (`lemonade pull loom-draft/Qwen-Qwen2.5-0.5B-Instruct-loom`). Con la versión publicada hrx-loom 0.3.0 y Lemonade no se pueden servir todavía: hay que compilar `loom-serve` desde loom-port `85a695125d` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput estimados: 289,9 tok/s de decodificación en prompt corto, 111,8 tok/s en contexto de 32k, y prefill entre 8.240 y 18.551 tok/s según la longitud del documento, con espera activa habilitada y `--pool_backing=fixed`.
- Concurrencia: 1 petición simultánea; no hay medición válida de 4 streams agregados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Rendimiento publicado |
|---|---|---|---|---|---|
| Qwen-Qwen2.5-0.5B-Instruct-loom | 0,5B | 32.768 | MIT | `.loom` + `model.json` sobre loom-serve | 289,9 tok/s decode corto; prefill 18.248 tok/s (1k) |
| Qwen/Qwen2.5-0.5B-Instruct-GGUF (base) | 0,5B | No disponible en esta ficha | MIT | GGUF (llama.cpp, Ollama, etc.) | Referencia de comparación en los benchmarks de Loom |
| llama.cpp ROCm `b1412` con el mismo GGUF | 0,5B | 65.536 configurado (`-c 65536`) | MIT (del modelo) | GGUF sobre llama.cpp | Base de comparación: Loom queda entre -34 % y +45 % según métrica |

No se dispone de datos de otros modelos comparables de 0,5B en la información proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con loom-port `85a695125d` y hrx-system `cffb8e5e85`; ni hrx-loom 0.3.0 publicado ni Lemonade pueden servirlos aún. Es necesario compilar `loom-serve` desde ese commit.
- Puertas de corrección sin evidencia: `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card. No hay verificación publicada de que las salidas coincidan token a token con la referencia de llama.cpp ni de la fidelidad de las probabilidades.
- Tool calling y muestreo sin determinar: el estado es "not determined", por lo que no se debe asumir soporte de function calling en producción.
- Concurrencia limitada a 1 petición; no apto para cargas con múltiples usuarios simultáneos sin escalado horizontal.
- Decodificación más lenta que llama.cpp en contextos largos: -34 % en decode a 32k tokens, lo que penaliza cargas de generación extensa sobre documentos largos.
- Modelo base de 0,5B: capacidad de razonamiento, matemáticas y código limitada en comparación con modelos de mayor tamaño; riesgo de alucinación inherente a modelos pequeños.
- Idiomas soportados no documentados en esta ficha; no asumir cobertura multilingüe sin verificar el modelo base.
- Licencia MIT del paquete y del modelo base: permite uso comercial, pero el estado de borrador del runtime y la ausencia de pruebas de corrección desaconsejan su uso en producción sin validación propia.
- Los benchmarks se midieron en runners DevLab Dispatch concretos y los runners varían entre sesiones; los márgenes dentro de ±3 % se consideran empate por ruido de medición.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen2.5-0.5B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmarks (DevLab Dispatch run 50629349901): https://github.com/loom-fun/loom-port/actions/runs/50629349901
