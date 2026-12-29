# 1bit-MONSTER/qwen2.5-vl-3b-instruct-loom

## Resumen

`1bit-MONSTER/qwen2.5-vl-3b-instruct-loom` es un paquete de inferencia (programas `.loom` y una tarjeta `model.json`) generado para el motor Loom de AMD, que carga el checkpoint GGUF `Qwen2.5-VL-3B-Instruct-Q8_0.gguf`. Es decir, no es un modelo nuevo: es un empaquetado optimizado para servir el modelo multimodal Qwen2.5-VL-3B-Instruct de Alibaba en GPU AMD, en concreto en el APU Ryzen AI Max+ 395 "Strix Halo". Los pesos GGUF han sido convertidos por 1bit-MONSTER a partir de los safetensors originales (torre de lenguaje en BF16 cuantizada a Q8_0, torre de visión en F16).

El interés de este paquete es de despliegue, no de arquitectura: ofrece un flujo `loom-fetch` + `loom-serve` con mediciones propias de divergencia KL frente a BF16 para elegir la cuantización mínima que supera el umbral del 95 % de coincidencia en top-1 (Q8_0 lo supera con 97,21 ± 0,26 %; Q6_K se queda en 92,11 %). Incluye también una comparativa de rendimiento frente a llama.cpp ROCm sobre Strix Halo, con mejoras de entre el 12 % y el 62 % en decodificación y prefill.

La relevancia actual es acotada: sirve para quien quiera evaluar modelos de visión-lenguaje de 3B en hardware AMD con el ecosistema Loom. El uso está restringido a investigación y evaluación por la licencia Qwen Research.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de lenguaje Qwen2.5 + torre de visión), servido mediante el motor Loom de AMD; pesos en GGUF |
| Parametros totales | 3B (según el nombre del modelo base Qwen2.5-VL-3B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32k en las mediciones del paquete (se reportan cifras de prefill a 1k, 2k, 8k, 16k y 32k); contexto máximo nominal del modelo base: no disponible en la información dada |
| Tipos de cuantizacion | Paquete principal en Q8_0 (torre de visión en F16); se midieron también Q6_K, Q5_K_M y Q4_K_M en la escalera de cuantización, aunque no se publican; referencia en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Qwen Research License Agreement (`qwen-research`, etiquetada como `other`): solo investigación y evaluación, uso comercial requiere licencia de Alibaba Cloud |
| Formato de pesos | GGUF (`Qwen2.5-VL-3B-Instruct-Q8_0.gguf`, 3,29 GB) más programas `.loom` y `model.json` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-VL-3B-Instruct, un modelo de texto-imagen-a-texto de 3B parámetros con una torre de visión y una torre de lenguaje basada en transformer. Este paquete no modifica la arquitectura: 1bit-MONSTER convirtió los safetensors originales a GGUF el 17 de diciembre de 2026, dejando la torre de lenguaje en BF16 y cuantizándola después a Q8_0, y la torre de visión en F16. Los archivos `.loom` se generan específicamente para esos pesos.

El componente diferencial es la medición de la cuantización. Con `llama-perplexity --kl-divergence` (fork propio de llama.cpp, en CPU, `-ngl 0`, 4 hilos, `-c 512 --chunks 16`, sobre wikitext-2-raw) se comparó cada cuantización contra la referencia BF16 (perplejidad 14,3992 ± 0,6546). Q8_0 obtiene una KLD media de 0,0053 y un 97,21 ± 0,26 % de coincidencia en top-1; Q6_K baja a 92,11 ± 0,42 %, Q5_K_M a 91,47 ± 0,44 % y Q4_K_M a 86,79 ± 0,53 %. La regla de selección exige superar el 95 % con al menos un error estándar de margen, de ahí la elección de Q8_0. Esta medición cubre solo texto; la torre de visión no está evaluada. No se dispone de datos sobre el entrenamiento original (tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto e imagen-a-texto (pipeline `image-text-to-text`), con la torre de visión en F16.
- Comprensión de imágenes y diálogo multimodal de un solo turno o multiturno vía API compatible con `/v1/chat/completions`.
- Procesamiento de documentos largos en prefill: el paquete reporta cifras medidas hasta 32k tokens de contexto.
- Servicio con múltiples flujos concurrentes: se miden 4 streams con decodificación agregada de 372,5 tok/s en Loom.
- Razonamiento y código: heredados del modelo base Qwen2.5-VL-3B-Instruct, aunque no se documentan evaluaciones específicas en este paquete.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la información proporcionada.
- Idiomas: no disponible.

## Casos de uso

- Evaluación de cuantizaciones en hardware AMD: el paquete incluye la escalera de KLD y coincidencia top-1, útil para decidir entre Q8_0 y cuantizaciones menores según el umbral de calidad exigido en un proyecto de investigación.
- Servidor multimodal local en Strix Halo: con `loom-fetch` y `loom-serve` se levanta un endpoint compatible con OpenAI en un APU Ryzen AI Max+ 395, adecuado para prototipos de visión por computador sin GPU discreta.
- Análisis de documentos extensos: el prefill medido a 16k y 32k tokens (2.591,6 y 1.764,4 tok/s en Loom) permite procesar informes o contratos largos con preguntas sobre su contenido.
- Comparativa de motores de inferencia: la tabla Loom frente a llama.cpp ROCm (mejoras del 12 % al 62 %) sirve como referencia para decidir el runtime en despliegues AMD.
- Procesamiento por lotes con concurrencia: los 4 streams con 372,5 tok/s agregados permiten atender varias peticiones simultáneas en un único equipo.
- Validación de pipelines de cuantización: la metodología reproducible (sha256 de cada GGUF, comandos y parámetros) es aplicable a otros modelos para auditar la pérdida de calidad al cuantizar.
- Investigación académica en visión-lenguaje: al estar bajo licencia Qwen Research, encaja en trabajos de evaluación y experimentación no comercial con modelos de 3B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de calidad son las mediciones de cuantización frente a BF16:

| Archivo | Tamano | KLD media vs BF16 | Coincidencia top-1 |
|---|---|---|---|
| BF16 (referencia) | 6,18 GB | 0,0000 | 100,00 % |
| Q8_0 (paquete) | 3,29 GB | 0,0053 | 97,21 ± 0,26 % |
| Q6_K | 2,54 GB | 0,0454 | 92,11 ± 0,42 % |
| Q5_K_M | 2,22 GB | 0,0515 | 91,47 ± 0,44 % |
| Q4_K_M | 1,93 GB | 0,0817 | 86,79 ± 0,53 % |

Rendimiento de inferencia en Strix Halo (medido sobre el paquete anterior Q4_K_M, no re-medido en Q8_0):

| Metrica | llama.cpp | Loom | Margen |
|---|---|---|---|
| Decode tok/s, prompt corto | 91,3 | 102,0 | +12 % |
| Decode tok/s, contexto 2k | 76,5 | 91,6 | +20 % |
| Prefill tok/s, documento 1k | 2.647,5 | 3.596,6 | +36 % |
| Prefill tok/s, documento 2k | 2.259,9 | 3.653,3 | +62 % |
| Prefill tok/s, documento 8k | 2.123,2 | 3.176,8 | +50 % |
| Prefill tok/s, documento 16k | 1.666,1 | 2.591,6 | +56 % |
| Prefill tok/s, documento 32k | 1.211,9 | 1.764,4 | +46 % |
| 4 streams, decode agregado tok/s | 243,3 | 372,5 | +53 % |

La decodificación especulativa figura como no aplicable. Las cifras son la mediana de una sola sesión y sin ajuste fino de parámetros en ninguno de los dos motores.

## Requisitos de hardware

- VRAM estimada: el GGUF Q8_0 ocupa 3,29 GB en disco; en ejecución hay que sumar el estado de KV cache y el pool de memoria fijado (`--pool_backing=fixed`). No se da una cifra exacta de VRAM en la información disponible.
- Hardware objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" con memoria unificada, dispositivo `amdgpu://`.
- GPU discreta (A100, H100, RTX 4090): no disponible; el paquete está generado y medido exclusivamente para AMD Loom en Strix Halo.
- Cabe en GPU de consumo: en el sentido de que el modelo de 3B en Q8_0 es pequeño (3,29 GB), pero no hay datos de ejecución en GPU de consumo en la información proporcionada; la ruta soportada es Loom sobre Strix Halo.
- Despliegue: `pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch huggingface:1bit-MONSTER/qwen2.5-vl-3b-instruct-loom:chat --materialize=copy`, `loom-serve --model=... '--device=amdgpu://?completion_spin_ns=4294967295' --pool_backing=fixed`. Expone API compatible con `/v1/chat/completions`. No se documenta soporte de vLLM, TGI, Ollama ni llama.cpp para este paquete `.loom` (llama.cpp solo se usa como referencia comparativa con el GGUF).
- Latencia y throughput: 102 tok/s de decodificación en prompt corto y entre 1.764 y 3.653 tok/s de prefill según longitud (medido en el paquete Q4_K_M); en Q8_0 no se han re-medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Qwen2.5-VL-3B-Instruct Q8_0 en Loom) | 3B | hasta 32k medido | KLD 0,0053 vs BF16; 97,21 % top-1 | Qwen Research (solo investigación) | Hugging Face, 273 descargas |
| Qwen/Qwen2.5-VL-3B-Instruct (original, safetensors) | 3B | no disponible | referencia BF16, PPL 14,3992 | Qwen Research | Hugging Face (Alibaba Cloud) |
| 1bit-MONSTER/Qwen2.5-VL-3B-Instruct-GGUF (conversión GGUF de 1bit-MONSTER) | 3B | no disponible | mismas cuantizaciones medidas | Qwen Research | Hugging Face |
| Qwen2.5-VL-3B-Instruct-Q8_0 de ggml-org | 3B | no disponible | 97,16 ± 0,26 % top-1 frente a F16 de ggml-org | Qwen Research | repositorio ggml-org |

No hay comparativas de benchmarks tarea a tarea frente a otros modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Licencia restrictiva: Qwen Research License Agreement, solo investigación y evaluación; el uso comercial exige licencia de Alibaba Cloud.
- Los pesos están modificados respecto al lanzamiento original de Qwen: ninguno de los archivos lo publica Alibaba Cloud, y la conversión a GGUF y cuantización es responsabilidad de 1bit-MONSTER.
- La medición de calidad (KLD, top-1) cubre solo texto; la torre de visión no está evaluada, por lo que la fidelidad multimodal de Q8_0 frente a BF16 es desconocida.
- Las cifras de rendimiento de la tabla Loom vs llama.cpp se midieron sobre el paquete Q4_K_M anterior, no sobre el Q8_0 actual.
- Metodología de rendimiento limitada: mediana de una sola sesión, sin barrido de ajustes, llama.cpp con build ROCm no registrada.
- Riesgo de alucinación: no cuantificado en la información disponible; el modelo base Qwen2.5-VL-3B es pequeño y propenso a errores en tareas complejas de razonamiento, aunque no hay datos que lo documenten aquí.
- Idiomas soportados no especificados; no se puede garantizar cobertura multilingüe.
- Dependencia de toolchain específico: requiere `hrx-loom==0.3.0` y hardware AMD Strix Halo (`amdgpu://`); no hay evidencia de portabilidad a otras GPU o backends.
- El modo de espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en la GPU.
- Contexto máximo nominal del modelo base no documentado en la información proporcionada.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/1bit-MONSTER/qwen2.5-vl-3b-instruct-loom
- Repositorio GGUF base: https://huggingface.co/1bit-MONSTER/Qwen2.5-VL-3B-Instruct-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
