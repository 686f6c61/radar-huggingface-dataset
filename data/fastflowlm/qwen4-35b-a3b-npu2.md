# FastFlowLM/Qwen4-35B-A3B-NPU2

## Resumen

Qwen4-35B-A3B-NPU2 es una cuantización del modelo Qwen4-35B-A3B del equipo Qwen (Alibaba Cloud), preparada por FastFlowLM para ejecutarse en la NPU AMD XDNA 2 mediante el runtime `flm` (FastFlowLM). El modelo base es un transformer híbrido de tipo Mixture-of-Experts con 35.000 millones de parámetros totales y unos 3.000 millones activos por token, complementado con una tabla de embeddings n-gram de 10 millones de filas. La arquitectura combina 40 capas organizadas en 10 grupos de 3 capas Gated DeltaNet y 1 capa de atención dispersa, con 4 flujos de hiperconexión y 256 expertos enrutados (8 activos más uno compartido).

El paquete está diseñado específicamente para inferencia local en hardware AMD con NPU XDNA 2 (por ejemplo, Ryzen AI MAX+ 395 "Strix Halo"). Los pesos se distribuyen en formato propietario `q4nx`, no cargable por otros runtimes, y el paquete completo ocupa 45 GB, de los cuales 22,2 GB (`model.q4nx`) se cargan en memoria; la tabla de embeddings n-gram (21,8 GB) se lee de disco por token. Soporta entrada de texto e imagen con salida de texto, tool calling y niveles de esfuerzo de razonamiento configurables (`off`, `low`, `high`, `xhigh`).

Su relevancia radica en que ofrece una alternativa de inferencia local de un modelo MoE de 35B con contexto de 128K tokens sobre NPU, con una degradación medida frente al modelo BF16 de solo +0,39% de perplejidad y 92,8% de coincidencia en el token top, lo que lo hace viable para despliegues en estaciones de trabajo sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con capas Gated DeltaNet y atención dispersa (40 capas en 10 grupos de 3 Gated DeltaNet + 1 sparse-attention), 4 flujos de hiperconexión |
| Parametros totales | 35B (aproximadamente) |
| Parametros activos | Aproximadamente 3B por token (8 de 256 expertos enrutados + 1 experto compartido) |
| Longitud de contexto | 128K tokens (por defecto) |
| Tipos de cuantizacion | Q4_K (expertos enrutados, 4,5 bits/peso), Q8_0 (atención, proyecciones Gated DeltaNet, mezcladores de hiperconexión, experto compartido, lm_head), Q5_K (embedding de tokens), Q8_0 (embedding n-gram, leído de disco), BF16 (indexador, mezclador n-gram, normas, vision tower) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `q4nx` (formato propietario de FLM); tabla n-gram en GGUF (`Qwen4-35B-A3B-engram-Q8_0.gguf_file`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que alterna capas Gated DeltaNet (un mecanismo de atención lineal recurrente) con capas de atención dispersa, agrupadas en 10 bloques de 3 capas DeltaNet más 1 capa de atención dispersa. Incorpora 4 flujos de hiperconexión y una capa MoE con 256 expertos enrutados (8 activos por token) más un experto compartido. Adicionalmente, el modelo base incluye una tabla de embeddings n-gram de 10 millones de filas y una cabeza de predicción multi-token (MTP), aunque esta última no forma parte de este paquete cuantizado. La tabla n-gram proviene sin cambios de `unsloth/Qwen4-35B-A3B-GGUF`.

La cuantización de FastFlowLM prioriza Q8_0 para todas las matrices excepto los expertos enrutados (Q4_K), decisión justificada por mediciones de divergencia KL frente al modelo BF16: por GB, Q8_0 en esos grupos reduce más la KL que cualquier otra opción evaluada. Las escalas y mínimos de Q4_K se calcularon con una importance matrix que fusiona la de unsloth con una propia calculada sobre 67 × 4.096 tokens de texto público de calibración (`calibration_data_v5_rc`) y WikiText-2. En el paquete, el prefill y todo el trabajo matricial del paso de decodificación (expertos, proyecciones densas y lm_head) se ejecutan en la NPU; el vision tower (27 capas, 1.152 de ancho, patch merger 2×2, BF16, 1,0 GB) ejecuta sus multiplicaciones y atención en la NPU en bfp16 y el resto en CPU.

## Capacidades

- Generación de texto conversacional y razonamiento con niveles de esfuerzo configurables por petición: `off`, `low`, `high` (por defecto) y `xhigh`.
- Entrada de imagen y texto con salida de texto (pipeline `image-text-to-text`); cada celda de 32 × 32 píxeles equivale a un token de imagen.
- Tool calling / function calling, según las etiquetas del paquete.
- Soporte de agentes y razonamiento multi-paso mediante tool calling y niveles de esfuerzo de razonamiento.
- Contexto largo de 128K tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.
- La cabeza de predicción multi-token del modelo base no está incluida en este paquete.

## Casos de uso

- Asistente conversacional local en estación de trabajo AMD con NPU XDNA 2: el modelo gestiona conversaciones multi-turno con hasta 128K tokens de contexto, ejecutando prefill y decodificación en la NPU a 13,5-14,5 tokens/s en contextos de 1K a 32K, sin requerir GPU dedicada.
- Automatización con tool calling: el modelo puede invocar funciones y APIs externas en flujos de agentes, integrándose en pipelines de automatización de tareas donde el razonamiento multi-paso con esfuerzo `high` o `xhigh` mejora la fiabilidad de las llamadas.
- Análisis de documentos e imágenes en local: con entrada de imagen (hasta 2160p, con tiempos de primer token de 2,9 s a 720p y 45,2 s a 2160p) y 128K de contexto, es adecuado para extraer información de capturas, diagramas o documentos escaneados junto a texto largo.
- Generación y asistencia de código en entornos con requisitos de privacidad: al ejecutarse íntegramente en local sobre NPU, permite asistencia de programación sin enviar código a servicios externos.
- Procesamiento por lotes de texto en servidor local: el modo `flm serve` expone el modelo como servicio, con throughput de prefill de 540-789 tokens/s según contexto, adecuado para tareas de resumen, clasificación o extracción sobre corpus moderados.
- Prototipado de agentes de razonamiento con presupuesto de cómputo ajustable: los niveles `off`/`low`/`high`/`xhigh` permiten equilibrar latencia y profundidad de razonamiento por petición en un mismo despliegue.
- Evaluación de modelos MoE de 35B en hardware de consumo profesional: con 22,2 GB cargados en memoria, el paquete permite experimentar con un MoE de 35B en equipos con 128 GB de memoria unificada (Ryzen AI MAX+ 395).

## Benchmarks y rendimiento

Calidad de cuantización frente al modelo BF16 (21 × 2.048 tokens retenidos de WikiText-2 y UltraChat, teacher-forced, divergencia KL media de la distribución del siguiente token, menor es mejor; llama.cpp en CPU con los mismos pesos y tabla n-gram Q8_0 en todas las filas):

| Pesos | Tamano (sin tabla n-gram) | KLD media | Mismo token top | Perplejidad vs BF16 |
|---|---:|---:|---:|---:|
| unsloth UD-Q4_K_M GGUF (expertos Q5_K / Q6_K) | 23,7 GB | 0,026 | 93,8% | +0,08% |
| Este paquete (expertos Q4_K, Q8_0 en el resto, imatrix fusionada) | 21,6 GB | 0,033 | 92,8% | +0,39% |
| Todo Q4_K con imatrix fusionada | 20,4 GB | 0,078 | 88,3% | +1,68% |

En NPU (cómputo bf16), sobre 1.120 posiciones generadas de prompts de chat, matemáticas e imagen: KLD media de 0,043 y mismo token top en el 97,4% de las posiciones frente a una ejecución en CPU con los mismos pesos.

Velocidad en AMD Ryzen AI MAX+ 395 (Strix Halo), Windows, FLM v1.0.17, modo de energía NPU por defecto (Performance), `flm bench`, media de 3 ejecuciones:

| Contexto | 1K | 2K | 4K | 8K | 16K | 32K |
|---|---:|---:|---:|---:|---:|---:|
| Prefill (tokens/s) | 674 | 789 | 660 | 601 | 571 | 540 |
| Decode (tokens/s) | 14,5 | 14,4 | 14,1 | 14,0 | 13,8 | 13,5 |

Entrada de imagen ("Describe this image.", imagen a tamaño original): tiempo hasta el primer token de 2,9 s a 720p, 6,6 s a 1080p, 14,1 s a 1440p y 45,2 s a 2160p. La versión v1.0.17 acelera el prefill aproximadamente 1,5x frente a v1.0.16 (benchmark de CI en Linux, prompt de 2K tokens: de 3,8 s a 2,5 s).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Paquete completo: 45 GB en disco; 22,2 GB (`model.q4nx`) cargados en memoria; la tabla n-gram (21,8 GB) se lee de disco por token, por lo que se recomienda almacenamiento rápido (SSD/NVMe).
- Hardware objetivo: NPU AMD XDNA 2, probado en AMD Ryzen AI MAX+ 395 (Strix Halo). El sistema de desarrollo de referencia tiene 128 GB de memoria unificada.
- No es compatible con GPU NVIDIA/AMD convencionales ni con otros runtimes: el formato `q4nx` solo lo carga FLM.
- Runtime: FLM >= v1.0.15 (primera versión con soporte para este modelo); probado con v1.0.17.
- Despliegue: `flm run qwen4:35b-a3b` (interactivo) o `flm serve qwen4:35b-a3b` (servidor).
- Rendimiento medido: decodificación de 13,5-14,5 tokens/s y prefill de 540-789 tokens/s según contexto en Ryzen AI MAX+ 395.
- Visión: el vision tower (1,0 GB, BF16) ejecuta sus multiplicaciones y atención en la NPU en bfp16 y el resto en CPU; tiempos de primer token de 2,9 s (720p) a 45,2 s (2160p).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NPU2 (este) | 35B totales, ~3B activos | 128K | `q4nx`, NPU AMD XDNA 2 (FLM) | Apache 2.0 | Hugging Face (FastFlowLM) |
| Qwen4-35B-A3B (base, BF16) | 35B totales, ~3B activos | 128K | BF16, GPU/CPU genéricos | Apache 2.0 | Hugging Face (Qwen) |
| unsloth UD-Q4_K_M GGUF de Qwen4-35B-A3B | 35B totales, ~3B activos | 128K (según runtime) | GGUF (expertos Q5_K/Q6_K), llama.cpp en CPU/GPU | Apache 2.0 | Hugging Face (unsloth) |

Frente al GGUF de unsloth, este paquete ocupa 21,6 GB frente a 23,7 GB (sin tabla n-gram) con KLD media de 0,033 frente a 0,026 y +0,39% de perplejidad frente a +0,08%. La ventaja diferencial es la ejecución en NPU con FLM; la contrapartida es la dependencia exclusiva del runtime `flm` y del hardware AMD XDNA 2.

## Limitaciones y advertencias

- Formato propietario: los archivos `q4nx` no son cargables por otros runtimes (llama.cpp, vLLM, Ollama, TGI); el uso queda restringido a FLM >= v1.0.15 y a hardware con NPU AMD XDNA 2.
- La cabeza de predicción multi-token del modelo base no está incluida en el paquete.
- La tabla de embeddings n-gram (21,8 GB) se lee de disco en cada token: el rendimiento depende de la velocidad del almacenamiento.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de fidelidad factual en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles en la información proporcionada; no se puede confirmar el rendimiento multilingüe.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución y aviso de licencia; el modelo base es de Alibaba Cloud y la tabla n-gram y la imatrix de unsloth.
- El rendimiento medido corresponde a un entorno concreto (Ryzen AI MAX+ 395, Windows, FLM v1.0.17, modo Performance); el propio autor advierte de que las comparativas entre versiones deben hacerse en la misma máquina.
- Los tiempos de primer token con imágenes de alta resolución (2160p: 45,2 s) pueden ser prohibitivos para aplicaciones interactivas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FastFlowLM/Qwen4-35B-A3B-NPU2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Runtime FastFlowLM (GitHub): https://github.com/FastFlowLM/FastFlowLM
- GGUF e imatrix de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
