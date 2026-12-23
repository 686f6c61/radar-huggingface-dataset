# loom-draft/LiquidAI-LFM2.5-1.2B-Instruct-loom

## Resumen

Loom-draft/LiquidAI-LFM2.5-1.2B-Instruct-loom es un paquete de ejecución (formato `.loom` más una tarjeta `model.json`) que empaqueta el checkpoint GGUF original de LiquidAI/LFM2.5-1.2B-Instruct (concretamente la cuantización Q4_K_M) para el runtime AMD Loom, orientado a GPUs AMD Strix Halo. No es un modelo nuevo ni un fine-tuning: es una conversión generada automáticamente con la herramienta loom-port (sin LLM en el bucle) a partir de los pesos sin modificar del modelo base de LiquidAI, publicado bajo licencia MIT.

El interés de esta ficha es doble. Por un lado, permite evaluar el modelo base LFM2.5-1.2B-Instruct de LiquidAI, un modelo de 1.200 millones de parámetros pensado para despliegue en dispositivo y con ventana de contexto de 40.960 tokens por petición. Por otro, documenta el estado de madurez del ecosistema Loom: el paquete se publica como "draft runtime", requiere una revisión concreta de loom-port (85a695125d) y de ROCm/hrx-system (cffb8e5e85) que todavía no está incluida en la versión publicada de hrx-loom 0.3.0 ni en Lemonade, y las pruebas de corrección (kernel_tests, golden, compare, kl) figuran como "sin evidencia".

La relevancia actual radica en que incluye mediciones de rendimiento frente a llama.cpp ROCm en hardware AMD Strix Halo a 85 W, con velocidades de decodificación de 228,6 tok/s en prompt corto y prefill de hasta 10.353,8 tok/s en documentos de 8k, lo que sitúa a Loom como una alternativa competitiva en prefill y ligeramente por debajo en decodificación con contextos largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM2.5-1.2B-Instruct) |
| Parametros totales | 1,2B (según nombre del modelo base) |
| Parametros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | 40.960 tokens por petición (configuración del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) y programas `.loom` + `model.json` (paquete Loom) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base LFM2.5-1.2B-Instruct en la documentación proporcionada (no se especifica si es transformer, híbrido o SSM, ni el número de tokens de entrenamiento, composición del dataset o si hubo RLHF/DPO). El paquete Loom no modifica los pesos: los programas `.loom` se generan a partir del GGUF Q4_K_M original mediante loom-port, una herramienta de generación de kernels y programas de ejecución para el runtime AMD Loom, sin intervención de un LLM en el proceso.

La innovación técnica destacable de este paquete no está en el modelo sino en el runtime: Loom compila y sirve el GGUF sobre GPUs AMD (Strix Halo) con un backend propio, expone una API compatible con OpenAI (`/v1/chat/completions`) y ofrece opciones de configuración como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). El paquete se marca explícitamente como "draft runtime" y depende de revisiones concretas de loom-port y hrx-system no incluidas aún en la release pública hrx-loom 0.3.0.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por petición, adecuada para documentos largos.
- Límite de salida de 4.096 tokens por petición (preset `max_tokens`).
- Concurrencia de 1 petición simultánea en la configuración del preset.
- Tool calling / function calling: no determinado ("not determined" en la tabla de features).
- Razonamiento / modo thinking: no aplicable según la model card.
- Decodificación especulativa: no aplicable (sin cabeza MTP en el GGUF ni drafter publicado para este modelo exacto).
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Muestreo (sampling): no determinado.

## Casos de uso

- Asistente conversacional local en GPU AMD Strix Halo: el paquete sirve un endpoint OpenAI-compatible con 40.960 tokens de contexto, lo que permite desplegar un chatbot de uso personal o de equipo sin depender de la nube, siempre que se compile `loom-serve` desde la revisión indicada de loom-port.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un prefill medido de 10.353,8 tok/s en documentos de 8k y 7.577,8 tok/s en 16k, el modelo es adecuado para resumir, extraer información o responder preguntas sobre contratos, informes o documentación técnica de decenas de miles de tokens en una sola pasada.
- Evaluación comparativa de runtimes en AMD: el paquete incluye un benchmark reproducible frente a llama.cpp ROCm (b1412) con la misma GPU, el mismo GGUF y los mismos prompts, útil para equipos que deciden entre Loom y llama.cpp para servir modelos pequeños en Strix Halo.
- Prototipado de aplicaciones con API OpenAI: al exponer `/v1/chat/completions`, se puede integrar con clientes y SDKs existentes de OpenAI cambiando la URL base a `http://127.0.0.1:8080`, lo que facilita migrar prototipos sin reescribir el código de cliente.
- Inferencia de baja latencia en dispositivo con presupuesto energético ajustado: las mediciones a 85 W en runners Strix Halo muestran 228,6 tok/s de decodificación en prompt corto, un régimen adecuado para asistentes interactivos en hardware de consumo con GPU integrada AMD.
- Canalización de generación de texto por lotes en un único flujo: con concurrencia de 1 petición y salida máxima de 4.096 tokens, encaja en tareas secuenciales como clasificación, resumen o reescritura de documentos donde no se requiere paralelismo.
- Banco de pruebas de kernels y portabilidad: para desarrolladores del ecosistema Loom, el paquete sirve como caso de prueba de `loom-port` sobre un GGUF Q4_K_M de 1,2B, aunque las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) figuran sin evidencia.

## Benchmarks y rendimiento

Rendimiento medido en AMD Strix Halo (DevLab Dispatch runner X2-LA03-S04-D01, límite de 85 W, Linux, 2026-12-20), comparando Loom (hrx-loom `loom-serve` desde loom-port 85a695125d) frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 228,6 | -3 % |
| Decode tok/s, contexto 2k | 218,3 | -2 % |
| Decode tok/s, contexto 32k | 125,7 | -21 % |
| Prefill tok/s, documento 1k | 9.807,5 | +25 % |
| Prefill tok/s, documento 2k | 9.511,2 | +19 % |
| Prefill tok/s, documento 8k | 10.353,8 | +43 % |
| Prefill tok/s, documento 16k | 7.577,8 | +25 % |
| Prefill tok/s, documento 32k | 3.257,6 | -34 % |
| 4 streams, decode agregado tok/s | no medido | no medido |
| Decodificación especulativa, tokens aceptados | no aplica | no aplica |

Notas de metodología: valores medianos de 6 sesiones (cada sesión, mediana de sus muestras: 3 muestras para decode_32k y prefill_8k, 4 para decode_2k, 1 para el resto); Loom cronometrado por el cliente y llama.cpp por su servidor; sin barrido de ajuste en ninguno de los dos motores; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; margen calculado como (Loom / max(ROCm, Vulkan) - 1) × 100 %; un margen dentro de ±3 % se considera empate. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el GGUF de origen es Q4_K_M de un modelo de 1,2B, lo que en la práctica sitúa el peso en el orden de menos de 1 GB, pero la información proporcionada no da una cifra oficial.
- GPU recomendadas: AMD Strix Halo (las mediciones se realizaron en runners AMD DevLab Dispatch Strix Halo). No hay datos para A100, H100 ni RTX 4090.
- GPU de consumo: el paquete está orientado a GPUs integradas AMD Strix Halo; no se documenta compatibilidad con GPUs NVIDIA de consumo.
- Opciones de despliegue: Lemonade (`lemonade pull loom-draft/LiquidAI-LFM2.5-1.2B-Instruct-loom`) o `loom-serve` instalado con `pipx install "hrx-loom[hf]==0.3.0"`; en ambos casos, la model card advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aún no pueden servir estos programas y hay que compilar `loom-serve` desde el commit 85a695125d de loom-port con Bazel.
- Latencia y throughput estimados: 228,6 tok/s de decodificación en prompt corto; 125,7 tok/s con contexto de 32k; prefill entre 3.257,6 y 10.353,8 tok/s según el tamaño del documento (ver tabla de benchmarks).
- Configuración de servidor: `loom-serve --model=LFM2.5-1.2B-Instruct '--device=amdgpu://?completion_spin_ns=4294967295' --pool_backing=fixed`; una petición concurrente y 4.096 tokens de salida máxima por preset.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LiquidAI/LFM2.5-1.2B-Instruct-loom (este paquete) | 1,2B | 40.960 tokens (preset Loom) | Decode 228,6 tok/s y prefill 10.353,8 tok/s (8k) en Strix Halo | MIT | Hugging Face, runtime Loom (draft) |
| LiquidAI/LFM2.5-1.2B-Instruct-GGUF (modelo base) | 1,2B | no disponible | No disponible | MIT (según este paquete) | Hugging Face |
| llama.cpp ROCm b1412 sirviendo el mismo GGUF | 1,2B | 65.536 tokens (`-c 65536`) | Referencia de la comparativa: hasta un 43 % más lento en prefill 8k y hasta un 21 % más rápido en decode 32k | MIT (pesos) | Código abierto |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Paquete marcado como "draft runtime": las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit 85a695125d de loom-port.
- Las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia", por lo que no hay garantía publicada de que la salida coincida con la referencia de llama.cpp.
- Tool calling y muestreo figuran como "no determinado"; no se deben asumir en producción.
- Sin decodificación especulativa (no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto).
- Concurrencia limitada a 1 petición simultánea y salida máxima de 4.096 tokens en el preset.
- Contexto efectivo de 40.960 tokens por petición en Loom, inferior a los 65.536 configurados en llama.cpp en la comparativa.
- Rendimiento en decodificación con contexto de 32k un 21 % por debajo de llama.cpp y prefill de 32k un 34 % por debajo; el margen frente a llama.cpp varía según el backend (ROCm o Vulkan) y el runner.
- No se dispone de datos sobre sesgos, riesgo de alucinación ni idiomas soportados del modelo base.
- Licencia MIT en el paquete; conviene verificar la licencia del modelo base LiquidAI/LFM2.5-1.2B-Instruct antes de uso comercial.
- Mediciones realizadas en runners Strix Halo a 85 W que difieren entre sesiones; los valores no son extrapolables a otro hardware.

## Enlaces

- Hugging Face (este paquete): https://huggingface.co/loom-draft/LiquidAI-LFM2.5-1.2B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark (DevLab Dispatch run 50574320649): https://github.com/loom-fun/loom-port/actions/runs/50574320649
