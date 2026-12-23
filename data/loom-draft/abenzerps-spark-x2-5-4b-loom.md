# loom-draft/abenzerps-Spark-X2.5-4B-loom

## Resumen

Spark-X2.5-4B-loom es un paquete de despliegue en formato Loom (`.loom` y una tarjeta `model.json`) generado por el usuario loom-draft a partir del checkpoint GGUF `abenzerps/Spark-X2.5-4B-GGUF`, en su variante Q4_K_M. No es un modelo nuevo: es un port del GGUF original a los programas de ejecución de Loom, la pila de ROCm/hrx-system orientada a GPUs AMD, con foco declarado en Strix Halo. La generación se realizó con la herramienta `loom-port` (commit `85a695125d`), sin intervención de un LLM en el proceso.

El interés del paquete es de infraestructura más que de modelado: permite servir el GGUF sin modificar sobre `loom-serve` con una API compatible con OpenAI (`/v1/chat/completions`) y compara su rendimiento frente a llama.cpp ROCm en el mismo hardware. El autor reporta mejoras de entre el 17 % y el 19 % en decodificación y de entre el 62 % y el 77 % en prefill respecto al mejor backend de llama.cpp medido.

Se trata de un borrador de runtime: los programas se generaron contra una revisión de hrx-system (`cffb8e5e85`) que no está incluida en la versión publicada de hrx-loom 0.3.0, por lo que Lemonade y el `loom-serve` de PyPI no pueden servirlos todavía y es necesario compilar `loom-serve` desde el mismo commit de loom-port. El modelo base declara 4B de parámetros en su nombre, pero la información disponible no detalla arquitectura, contexto original ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (el nombre del checkpoint indica 4B) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición (límite del preset Loom); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); otros tipos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` y `model.json` |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base Spark-X2.5-4B: la model card del paquete Loom no describe tipo de transformer, número de capas, cabezas de atención, vocabulario ni si emplea técnicas como atención lineal o mezcla de expertos. Tampoco hay datos sobre el corpus de entrenamiento, número de tokens, composición del dataset ni si se aplicaron fases de RLHF, DPO u otras técnicas de alineamiento.

Lo que sí documenta la ficha es la capa de ejecución: los programas `.loom` se generan con `loom-port` a partir del GGUF sin modificar y se ejecutan sobre `loom-serve` con backend `amdgpu://`. El preset fija un pool de memoria con `--pool_backing=fixed` (reserva por adelantado en lugar de crecimiento elástico) y admite `completion_spin_ns=4294967295` para espera activa de finalizaciones de GPU, ajuste con el que se midieron los benchmarks. No hay cabezal MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificación especulativa queda marcada como no aplicable.

## Capacidades

- Generación de texto en formato conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por petición según el preset del paquete.
- Límite de salida de 4.096 tokens (`max_tokens` del preset).
- Concurrencia de 1 petición simultánea.
- Tool calling: no determinado en la ficha del autor.
- Razonamiento / modo thinking: no determinado en la ficha del autor.
- Esfuerzo de razonamiento: no aplicable.
- Decodificación especulativa: no aplicable (sin cabezal MTP ni drafter).
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Muestreo: no determinado.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Servicio local de chat sobre GPU AMD Strix Halo: el paquete está pensado para ejecutarse con `loom-serve` en `amdgpu://` y expone un endpoint compatible con OpenAI, de modo que se puede conectar un cliente existente sin adaptar el código de aplicación.
- Procesamiento de documentos largos en local: el preset admite hasta 40.960 tokens de contexto y el autor mide prefill de 2.228 a 3.065 tokens/s entre 1k y 32k, lo que hace viable resumir o extraer información de documentos extensos en una máquina de escritorio con GPU integrada.
- Evaluación de la pila Loom frente a llama.cpp: el paquete incluye metodología y resultados comparativos, por lo que sirve como banco de pruebas reproducible para medir el rendimiento de hrx-loom en Strix Halo con el mismo GGUF y los mismos prompts.
- Integración en Lemonade: una vez publicada una versión de hrx-loom que incluya la revisión necesaria, el paquete se instala con `lemonade pull loom-draft/abenzerps-Spark-X2.5-4B-loom`, lo que permite distribuirlo como modelo gestionado dentro de esa plataforma.
- Prototipado de asistentes conversacionales con límite de concurrencia: al soportar una sola petición simultánea y 4.096 tokens de salida, encaja en escenarios de un único usuario o de cola secuencial, como un asistente personal o una herramienta interna de baja carga.
- Experimentación con formatos de empaquetado de modelos: el paquete ilustra el flujo `loom-port` → `.loom` → `loom-fetch` → `loom-serve`, útil para equipos que quieran portar otros GGUF a Loom y comparar su comportamiento.

## Benchmarks y rendimiento

Los datos publicados corresponden al rendimiento del runtime Loom sirviendo este GGUF frente a llama.cpp ROCm `llamacpp-rocm/b1412`, medidos el 2026-12-19 en runners AMD DevLab Dispatch Strix Halo (X2-LA05-S01-D02) con límite de potencia de 85 W. No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible.

| Metrica | Loom | Margen vs mejor llama.cpp | % de roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 66,9 | +19 % | no calculado |
| Decode tok/s, contexto 2k | 64,1 | +18 % | no calculado |
| Decode tok/s, contexto 32k | 48,0 | +17 % | no calculado |
| Prefill tok/s, documento 1k | 2.862,3 | +76 % | no calculado |
| Prefill tok/s, documento 2k | 3.021,5 | +73 % | no calculado |
| Prefill tok/s, documento 8k | 3.065,7 | +77 % | no calculado |
| Prefill tok/s, documento 16k | 2.674,3 | +66 % | no calculado |
| Prefill tok/s, documento 32k | 2.228,4 | +62 % | no calculado |
| 4 streams, decode agregado | no medido | no medido | no calculado |
| Decodificación especulativa, tokens aceptados | no aplicable | no aplicable | no calculado |

Metodología declarada: valores medianos de 3 sesiones (mediana de 4 muestras para decode_2k y una muestra para el resto); Loom cronometrado por el cliente y llama.cpp por su servidor; sin barrido de ajustes en ninguno de los dos motores; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; márgenes dentro de ±3 % considerados empate; roofline no calculado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con cuantización Q4_K_M y un modelo de 4B, la estimación habitual ronda los 2,5-3 GB de pesos, más la caché KV para el contexto configurado; el preset Loom reserva un pool fijo de memoria al arrancar.
- GPU recomendadas: el paquete está orientado a AMD Strix Halo (APU con memoria unificada) mediante backend `amdgpu://`; no se documenta soporte para otras GPU AMD ni para NVIDIA.
- GPU de consumo: el objetivo declarado es Strix Halo, que es hardware de consumo y portátil; no hay datos de compatibilidad con RTX 4090 u otras tarjetas.
- Opciones de despliegue: `loom-serve` con `--device=amdgpu://` y `--pool_backing=fixed`; instalación del cliente con `pipx install "hrx-loom[hf]==0.3.0"` y descarga con `loom-fetch`; Lemonade (bloqueado hasta que se publique una versión de hrx-loom con la revisión necesaria). Requiere compilar `loom-serve` desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: 66,9 tok/s de decodificación con prompt corto, 64,1 tok/s con 2k de contexto y 48,0 tok/s con 32k; prefill entre 2.228 y 3.066 tok/s según la longitud del documento, en Strix Halo a 85 W.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La única referencia cuantitativa es el propio motor llama.cpp ROCm ejecutando el mismo GGUF en el mismo hardware, con los márgenes recogidos en la tabla de rendimiento. No hay datos de otros modelos de 4B con los que contrastar parámetros, contexto, calidad o licencia.

| Alternativa | Parametros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llama.cpp ROCm (`llamacpp-rocm/b1412`) con el mismo GGUF | no disponible (mismo checkpoint) | 65.536 configurado (`-c 65536`) | Base de comparación: Loom +17-19 % en decode y +62-77 % en prefill | MIT (modelo) | Público |
| Otros modelos de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Borrador de runtime: los programas se generaron contra una revisión de hrx-system no incluida en hrx-loom 0.3.0; Lemonade y el `loom-serve` publicado no pueden servirlos y hay que compilar el binario desde el commit indicado.
- Correctness sin evidencia: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la ficha del autor, por lo que no hay verificación publicada de que la salida coincida con la referencia de llama.cpp.
- Concurrencia limitada a una petición simultánea, lo que descarta cargas de trabajo con múltiples usuarios concurrentes.
- Sin decodificación especulativa: el GGUF no incluye cabezal MTP y no hay drafter publicado para este modelo exacto.
- Tool calling, modo de razonamiento y parámetros de muestreo figuran como "no determinado", por lo que no se debe asumir su funcionamiento en producción.
- Sin capacidades de visión ni de audio.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingüe.
- Rendimiento medido únicamente en Strix Halo a 85 W; los runners varían entre sesiones y los márgenes dentro de ±3 % se consideran empate.
- Sesgos y riesgo de alucinación: no documentados en la información disponible; al tratarse de un modelo de 4B cabe esperar las limitaciones habituales de esa escala, pero no hay datos que lo confirmen.
- Licencia MIT declarada en el paquete y en el modelo base, lo que permite uso comercial; conviene verificar que el checkpoint base mantenga la misma licencia.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/abenzerps-Spark-X2.5-4B-loom
- Checkpoint base: https://huggingface.co/abenzerps/Spark-X2.5-4B-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmarks (DevLab Dispatch run 50519868153): https://github.com/loom-fun/loom-port/actions/runs/50519868153
