# loom-draft/lmstudio-community-Qwen4-35B-A3B-loom

## Resumen

`loom-draft/lmstudio-community-Qwen4-35B-A3B-loom` no es un modelo de lenguaje nuevo, sino un paquete de despliegue en formato Loom (`.loom` más una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `lmstudio-community/Qwen4-35B-A3B-GGUF` en su cuantización `Q4_K_M`. Lo publica el usuario `loom-draft` dentro del ecosistema Loom, una pila de ejecución asociada a ROCm/hrx-system orientada a GPUs AMD, y se genera con la herramienta `loom-port` (generador automático, sin LLM en el bucle).

El interés del paquete es de rendimiento en hardware AMD: según la model card, en runners Strix Halo a 85 W ofrece una decodificación de 60,0 tok/s en prompt corto y 58,3 tok/s con 32k de contexto, lo que supone un +11 % y un +18 % frente al mejor llama.cpp ROCm/Vulkan. En cambio, el prefill es mucho más lento (−83 % a −85 %). El estado del arte del paquete es claramente de borrador: requiere compilar `loom-serve` desde un commit concreto de `loom-port` y las compuertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) figuran sin evidencia.

El modelo subyacente es un Qwen4-35B-A3B (35B totales, 3B activos, arquitectura MoE) con licencia MIT, 40.960 tokens de contexto por petición y 4.096 tokens máximos de salida en el preset. La información disponible no detalla arquitectura interna, datos de entrenamiento ni benchmarks del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (según el identificador A3B: 35B totales, 3B activos); detalles internos no disponibles |
| Parámetros totales | 35B (según nombre del modelo) |
| Parámetros activos | 3B (según nombre del modelo) |
| Longitud de contexto | 40.960 tokens por petición (preset Loom); llama.cpp usado con `-c 65536` en el benchmark |
| Tipos de cuantización | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programa Loom (`.loom` + `model.json`) |
| Concurrencia | 1 petición concurrente |
| Salida máxima | 4.096 tokens (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` |
| Entrada de imagen | no soportada por Loom (el modelo upstream sí la tiene) |
| Audio | no aplicable |

## Arquitectura y entrenamiento

La información disponible solo indica que el modelo subyacente es un Qwen4-35B-A3B, es decir, un transformer con mezcla de expertos (MoE) de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. No se publican en la información proporcionada el número de capas, dimensión oculta, número de expertos, presupuesto de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO. Tampoco hay datos sobre innovaciones técnicas del modelo base.

El paquete Loom añade una capa de ejecución específica para AMD: los programas `.loom` contienen kernels generados por `loom-port` contra ROCm/hrx-system (revisión `cffb8e5e85`), con backports de runtime. El paquete deja explícito que no hay decodificación especulativa porque el GGUF no incluye cabeza MTP ni existe un drafter publicado para este modelo exacto. El despliegue usa `--pool_backing=fixed` (reserva fija del pool de memoria) y `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo).

## Capacidades

- Generación de texto en formato chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Capacidad de razonamiento y modo "thinking": no determinada en la información disponible.
- Tool calling / function calling: no determinado.
- Agentes y razonamiento multi-paso: no determinado.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- Visión: el modelo upstream tiene entrada de imagen, pero Loom no la soporta.
- Audio: no aplicable.
- Decodificación especulativa: no aplicable (sin cabeza MTP ni drafter).
- Muestreo: no determinado.

## Casos de uso

- Inferencia local en GPUs AMD Strix Halo: el paquete es adecuado para ejecutar Qwen4-35B-A3B en un APU Strix Halo con ROCm, donde Loom rinde un +11 % a +18 % en decodificación respecto a llama.cpp. El caso de uso es un asistente local de un solo usuario con 40.960 tokens de contexto.
- Asistente de chat de larga conversación: con 40.960 tokens por petición, el modelo puede mantener diálogos extensos o procesar documentos largos en una única petición, siempre que la concurrencia de 1 petición sea aceptable.
- Servicio local de API compatible con OpenAI: `loom-serve` expone `/v1/chat/completions`, de modo que clientes que ya hablan con OpenAI pueden apuntar a `http://127.0.0.1:8080` sin cambios de código. Útil para prototipos en estación de trabajo con GPU AMD.
- Evaluación de la pila Loom frente a llama.cpp: el paquete incluye metodología y datos de rendimiento (decode y prefill en 1k, 2k, 8k, 16k y 32k) que sirven para reproducir comparativas en hardware AMD con el mismo GGUF y los mismos prompts.
- Integración con Lemonade: `lemonade pull loom-draft/lmstudio-community-Qwen4-35B-A3B-loom` permite desplegar el paquete desde el gestor Lemonade, adecuado para entornos de escritorio con GPU AMD donde no se quiere compilar a mano.
- Procesamiento de documentos largos con prefill lento pero decodificación rápida: en escenarios donde el prompt es largo y la generación también lo es (por ejemplo, resumen de un documento de 32k tokens con salida extensa), la penalización de prefill (−85 %) se compensa parcialmente con la ventaja de decode (+18 %). No es adecuado para cargas de solo prefill o de muchos prompts cortos.
- No recomendado como servicio multiusuario: la concurrencia de 1 petición y la ausencia de decodificación especulativa limitan el throughput agregado.

## Benchmarks y rendimiento

Rendimiento medido por el autor en runners AMD DevLab Dispatch Strix Halo a 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y los mismos prompts (`-ngl 99 -cram 0 -c 65536 -np 1`):

| Métrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 60,0 | +11 % |
| Decode, contexto 2k | 59,1 | +11 % |
| Decode, contexto 32k | 58,3 | +18 % |
| Prefill, documento 1k | 168,5 | −83 % |
| Prefill, documento 2k | 167,5 | −85 % |
| Prefill, documento 8k | 166,4 | −85 % |
| Prefill, documento 16k | 165,3 | −85 % |
| Prefill, documento 32k | 164,6 | −85 % |
| 4 flujos, decode agregado | no medido | no medido |
| Decodificación especulativa | no aplicable | no aplicable |

Metodología: mediana de 3 sesiones (mediana de muestras por sesión: 4 muestras para decode_2k, 1 para el resto); Loom cronometrado por el cliente y llama.cpp por su servidor; sin barrido de ajuste en ninguno de los dos motores; sin drafting en ninguna fila; medido el 2026-12-20 en un runner X2-LA03-S04-D06 con Linux y `loom-serve` de `loom-port 85a695125d` (hrx-system `cffb8e5`). El margen se calcula como (Loom / max(ROCm, Vulkan) − 1) × 100 %. El ruido de misma ejecución se estima en ±3 %. Roofline no calculado.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las compuertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia".

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Un GGUF Q4_K_M de 35B ocupa aproximadamente 20-22 GB de pesos; el pool fijo de Loom reserva memoria por adelantado, aunque el tamaño exacto no se indica.
- GPU recomendadas: AMD Strix Halo (APU con memoria unificada) es el objetivo declarado. No hay datos para A100, H100 ni RTX 4090.
- GPU de consumo: el paquete está orientado a Strix Halo con ROCm; no se indica compatibilidad con GPUs NVIDIA ni con GPUs AMD de consumo con VRAM discreta.
- Opciones de despliegue: `loom-serve` (hrx-loom) y Lemonade. Se requiere la compilación de `loom-serve` desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`, porque hrx-loom 0.3.0 publicado y Lemonade todavía no sirven estos programas.
- Latencia y throughput: decode 58,3-60,0 tok/s y prefill 164,6-168,5 tok/s en Strix Halo a 85 W según la tabla anterior. La latencia por token no se reporta.
- Nota de consumo de CPU: `completion_spin_ns=4294967295` activa espera activa y consume CPU mientras hay trabajo de GPU en vuelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / despliegue | Rendimiento |
|---|---|---|---|---|---|
| Qwen4-35B-A3B + Loom (este paquete) | 35B totales, 3B activos | 40.960 tokens (preset) | MIT | `.loom` + GGUF Q4_K_M, `loom-serve`/Lemonade | Decode 58,3-60,0 tok/s; prefill 164,6-168,5 tok/s en Strix Halo |
| Qwen4-35B-A3B + llama.cpp ROCm b1412 | 35B totales, 3B activos | 65.536 tokens (`-c 65536`) | MIT | GGUF Q4_K_M, llama.cpp | Referencia del benchmark; decode ~11-18 % inferior, prefill ~83-85 % superior |
| Qwen4-35B-A3B + llama.cpp Vulkan | 35B totales, 3B activos | no disponible | MIT | GGUF Q4_K_M, llama.cpp | Usado como segundo backend en el cálculo de margen; valores no publicados |
| Otros modelos de ~35B MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de calidad (benchmarks) para comparar el modelo base con alternativas; la comparativa disponible es exclusivamente de rendimiento de inferencia en el mismo GGUF.

## Limitaciones y advertencias

- Estado de borrador: los programas se generan desde `loom-port 85a695125d` y requieren compilar `loom-serve` desde ese commit. hrx-loom 0.3.0 publicado y Lemonade no pueden servirlos todavía.
- Sin evidencia de corrección: las compuertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia". No hay verificación publicada de que la salida coincida con la referencia de llama.cpp.
- Prefill muy lento: entre un 83 % y un 85 % por debajo de llama.cpp, lo que penaliza cargas con prompts largos y salidas cortas.
- Concurrencia de 1 petición: no apto para servir a varios usuarios simultáneamente.
- Sin decodificación especulativa: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo.
- Visión no soportada por Loom, aunque el modelo upstream la tenga.
- Tool calling, razonamiento y muestreo no determinados: no hay garantía de que funcionen en esta pila.
- Idiomas no especificados: no se puede asumir calidad multilingüe sin verificación.
- Licencia MIT: permite uso comercial, pero el paquete depende de componentes (ROCm/hrx-system, loom-port) cuyas condiciones propias no se detallan en la información disponible.
- Sesgos y riesgo de alucinación: no se documentan en la información proporcionada; al ser un modelo de lenguaje sin datos de evaluación publicados, deben asumirse los riesgos habituales.
- Ruido de medición: los márgenes dentro de ±3 % se consideran empate según la metodología del autor; los runners varían entre sesiones.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/lmstudio-community-Qwen4-35B-A3B-loom
- Modelo base (GGUF): https://huggingface.co/lmstudio-community/Qwen4-35B-A3B-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalación): https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark (DevLab Dispatch run): https://github.com/loom-fun/loom-port/actions/runs/50585571143
- `info.json` del paquete (throughput y fuentes de medición): incluido en el repositorio de Hugging Face
