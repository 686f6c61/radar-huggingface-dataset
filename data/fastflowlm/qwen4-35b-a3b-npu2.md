# FastFlowLM/Qwen4-35B-A3B-NPU2

## Resumen

Qwen4-35B-A3B-NPU2 es una cuantización del modelo Qwen/Qwen4-35B-A3B (Qwen team, Alibaba Cloud) preparada por FastFlowLM para ejecutarse en la NPU AMD XDNA 2 mediante el runtime `flm`. El modelo base es un transformer MoE de 35.000 millones de parámetros con unos 3.000 millones activos por token, 40 capas organizadas en 10 grupos de 3 capas Gated DeltaNet y 1 capa de atención dispersa, 4 flujos de hiperconexión y 256 expertos enrutados (8 activos más uno compartido), además de una tabla de embeddings n-grama de 10 millones de filas.

La relevancia de esta ficha radica en que el paquete no es un GGUF genérico: los pesos están en formato `q4nx` propietario de FLM y solo son cargables por ese runtime, lo que condiciona por completo el despliegue. El paquete ocupa 45 GB, de los que 22,2 GB (`model.q4nx`) se cargan en memoria y 21,8 GB corresponden a la tabla de embeddings n-grama en Q8_0 que se lee de disco token a token. Soporta entrada de texto e imagen con salida de texto, tool calling y niveles de esfuerzo de razonamiento configurables por petición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 40 capas en 10 grupos de 3 Gated DeltaNet + 1 atención dispersa, 4 flujos de hiperconexión, 256 expertos enrutados (8 activos + 1 compartido) |
| Parametros totales | 35B (aprox.), más embedding n-grama de 10M filas |
| Parametros activos | ~3B por token |
| Longitud de contexto | 128K tokens (por defecto) |
| Tipos de cuantizacion | Q4_K (expertos enrutados, 4,5 bits/peso), Q8_0 (atención, proyecciones Gated DeltaNet, mezcladores de hiperconexión, experto compartido, lm_head), Q5_K (token embedding), Q8_0 (embedding n-grama, leído de disco), BF16 (indexer, mezclador n-grama, normas, vision tower) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `q4nx` (formato propietario de FLM); tabla n-grama en GGUF Q8_0 |
| Tamano del paquete | 45,0 GB en total; 22,2 GB cargados en memoria |
| Requisito de runtime | FLM >= v1.0.15 |
| Hardware objetivo | NPU AMD XDNA 2 (Ryzen AI) |

## Arquitectura y entrenamiento

El modelo base combina capas Gated DeltaNet (una forma de atención lineal con estado recurrente) con capas de atención dispersa en una proporción de 3 a 1, organizadas en 10 grupos de 4 capas. Sobre esa columna vertebral se aplica un MoE con 256 expertos enrutados, de los que se activan 8 por token más un experto compartido, lo que mantiene el coste de inferencia en torno a 3B parámetros activos pese a los 35B totales. Se añaden 4 flujos de hiperconexión entre capas y una tabla de embeddings n-grama de 10 millones de filas que actúa como memoria léxica de largo alcance.

La cuantización de FastFlowLM solo aplica 4 bits a los expertos enrutados (unos 0,55 GB leídos por token); el resto de matrices se mantiene en Q8_0 porque, según sus mediciones, esa asignación reduce más la divergencia KL respecto al modelo BF16 por GB que cualquier otra combinación probada. Las escalas y mínimos de Q4_K se calcularon con una importance matrix que fusiona la publicada por unsloth con otra propia calculada sobre 67 × 4.096 tokens de `calibration_data_v5_rc` y WikiText-2. La cabeza de predicción multi-token del modelo base no está incluida en el paquete.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 128K tokens.
- Razonamiento con niveles de esfuerzo configurables por petición: `off`, `low`, `high` (por defecto) y `xhigh`.
- Tool calling / function calling, etiquetado explícitamente en el modelo.
- Entrada multimodal de imagen y texto con salida de texto; cada celda de 32 × 32 píxeles equivale a un token de imagen.
- Capacidades de código y matemáticas implícitas en el modelo base (no se publican benchmarks en la información disponible).
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente local en portátiles con Ryzen AI: el modelo se ejecuta íntegramente en la NPU XDNA 2 mediante `flm run qwen4:35b-a3b`, sin GPU dedicada y con 22,2 GB residentes en memoria, lo que permite un asistente conversacional privado en equipos Strix Halo de 128 GB.
- Análisis de documentos extensos: la ventana de 128K tokens permite procesar contratos, informes o codebases completos en una sola pasada; con 32K tokens de prefill el primer token llega en unos 36 s en Linux, aceptable para tareas por lotes.
- Descripción y análisis de imágenes en local: el vision tower en BF16 procesa imágenes con tiempos de primer token de 2,1 s a 720p y 4,6 s a 1080p en el runner de CI con Windows, adecuado para clasificación o extracción de información de capturas y documentos escaneados.
- Agentes con tool calling: el soporte nativo de function calling y los niveles de esfuerzo de razonamiento permiten orquestar llamadas a APIs locales o remotas en flujos de varios pasos, ajustando el coste computacional con `reasoning effort` bajo o alto según la tarea.
- Generación de código asistida en IDE: con ~3B parámetros activos y decodificación de 14-15 tokens/s en la NPU, el modelo es viable para autocompletado y refactorización local sin enviar código a la nube.
- Procesamiento por lotes en el borde: el formato `q4nx` y el runtime FLM permiten desplegar el modelo en equipos con NPU AMD sin infraestructura de servidor, útil para resúmenes, extracción estructurada y clasificación de texto en entornos con requisitos de privacidad.
- Chat multimodal con contexto largo: combinación de imagen y 128K de contexto para preguntas sobre series de capturas o documentación gráfica extensa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Sí se publican métricas de fidelidad de cuantización y de velocidad:

| Pesos | Tamano (sin tabla n-grama) | KLD medio | Mismo token top | Perplejidad vs BF16 |
|---|---:|---:|---:|---:|
| unsloth UD-Q4_K_M GGUF (expertos Q5_K / Q6_K) | 23,7 GB | 0,026 | 93,8% | +0,08% |
| Este paquete (expertos Q4_K, Q8_0 resto, imatrix fusionada) | 21,6 GB | 0,033 | 92,8% | +0,39% |
| Todo Q4_K, imatrix fusionada | 20,4 GB | 0,078 | 88,3% | +1,68% |

Medido sobre 21 × 2.048 tokens retenidos de WikiText-2 y UltraChat, teacher-forced, con llama.cpp en CPU. En la NPU con cómputo bf16, sobre 1.120 posiciones generadas de chat, matemáticas e imagen, la KLD media es 0,043 con el mismo token top en el 97,4% de las posiciones.

Rendimiento en NPU (FLM v1.0.17, modo Performance, media de 3 ejecuciones):

| Contexto | 1K | 2K | 4K | 8K | 16K | 32K |
|---|---:|---:|---:|---:|---:|---:|
| Prefill Linux (tok/s) | 903 | 1180 | 1043 | 952 | 902 | 854 |
| Prefill Windows (tok/s) | 674 | 789 | 660 | 601 | 571 | 540 |
| Decode Linux (tok/s) | 14,9 | 14,8 | 14,5 | 14,4 | 14,1 | 13,9 |
| Decode Windows (tok/s) | 14,5 | 14,4 | 14,1 | 14,0 | 13,8 | 13,5 |

Tiempo hasta primer token de imagen (runner Windows, "Describe this image.", tamaño original): 2,1 s a 720p, 4,6 s a 1080p, 9,0 s a 1440p y 23,5 s a 2160p.

## Requisitos de hardware

- NPU AMD XDNA 2 obligatoria (Ryzen AI); el runtime FLM no soporta otras plataformas para este paquete.
- Memoria: 22,2 GB de `model.q4nx` cargados en memoria más 21,8 GB de la tabla n-grama en disco (leída por token, no residente). El paquete completo ocupa 45 GB de almacenamiento.
- Sistemas de referencia: AMD Ryzen AI MAX+ PRO 395 (Strix Halo, 128 GB) en Linux y Ryzen AI MAX+ 395 en Windows.
- No es ejecutable en GPU consumer (RTX 4090, etc.) ni en CPU: el formato `q4nx` no es cargable por otros runtimes.
- Despliegue: exclusivamente mediante FLM >= v1.0.15, con `flm run qwen4:35b-a3b` o `flm serve qwen4:35b-a3b`.
- Throughput: decodificación de 13,5-14,9 tokens/s según contexto y sistema operativo; prefill de 540-1.180 tokens/s. El prefill en Windows es aproximadamente un tercio más lento que en Linux.
- El vision tower (1,0 GB, 27 capas, 1.152 de ancho, patch merger 2 × 2) ejecuta sus multiplicaciones y atención en la NPU en bfp16 y el resto en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NPU2 (este) | 35B totales / ~3B activos | 128K | `q4nx` / FLM en NPU AMD | Apache 2.0 | Hugging Face (FastFlowLM) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | 128K | safetensors / BF16, requiere GPU o CPU | Apache 2.0 | Hugging Face (Qwen) |
| unsloth/Qwen4-35B-A3B-GGUF (UD-Q4_K_M) | 35B totales / ~3B activos | 128K | GGUF / llama.cpp y derivados | Apache 2.0 | Hugging Face (unsloth), 23,7 GB |

La diferencia clave frente a las alternativas es el hardware objetivo: el paquete de FastFlowLM es el único de los tres que aprovecha la NPU XDNA 2, a cambio de quedar atado a FLM y a un formato no portable. Frente al GGUF de unsloth, este paquete ocupa 21,6 GB sin la tabla n-grama frente a 23,7 GB, con una KLD ligeramente mayor (0,033 frente a 0,026).

## Limitaciones y advertencias

- El formato `q4nx` solo es cargable por FLM; no se puede usar con llama.cpp, vLLM, Ollama ni TGI.
- Requiere hardware AMD Ryzen AI con NPU XDNA 2 y FLM >= v1.0.15; no hay alternativa en GPU o CPU para este paquete concreto.
- La cabeza de predicción multi-token del modelo base no está incluida, por lo que no se dispone de decodificación especulativa con esa cabeza.
- La tabla de embeddings n-grama (21,8 GB) se lee de disco en cada token; conviene almacenarla en un dispositivo de lectura rápida para evitar cuellos de botella.
- El rendimiento en Windows es sensiblemente inferior en prefill (hasta un tercio más lento) y los tiempos de imagen varían entre máquinas; las comparativas de versiones deben hacerse en el mismo equipo.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; son los heredados del modelo base Qwen4-35B-A3B.
- Idiomas soportados no documentados en la ficha; no asumir cobertura multilingüe sin verificar contra el modelo base.
- Licencia Apache 2.0 permite uso comercial, pero la licencia del paquete remite a la del modelo base; revisar el enlace de licencia de Qwen/Qwen4-35B-A3B antes de producción.
- El paquete tiene 45 GB en disco aunque solo 22,2 GB se carguen en memoria; planificar el almacenamiento en consecuencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FastFlowLM/Qwen4-35B-A3B-NPU2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- GGUF de unsloth (tabla n-grama e imatrix): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Runtime FastFlowLM (GitHub): https://github.com/FastFlowLM/FastFlowLM
- Repositorio ROCm/FastFlowLM: https://github.com/ROCm/FastFlowLM
- Releases de FLM: https://github.com/ROCm/FastFlowLM/releases
- Web oficial de FastFlowLM: https://fastflowlm.com/
- Documentación de FastFlowLM: https://fastflowlm.com/docs/
- Artículo de terceros sobre FastFlowLM en NPU AMD: https://lecompute.fr/edge-ai/fastflowlm-amd-npu-ryzen-ai/
