# ALDRISE/Qwen4-35B-A3B-ALDRISE-SM121

## Resumen

ALDRISE/Qwen4-35B-A3B-ALDRISE-SM121 es un paquete de inferencia optimizado por ALDRISE sobre el modelo Qwen4-35B-A3B de Qwen, publicado bajo licencia Apache-2.0. No se trata de un modelo entrenado desde cero, sino de un checkpoint derivado de Qwen/Qwen4-35B-A3B (y de su variante cuantizada NVFP4 de RadixArk) acompañado de un pack de sidecars propietarios (OSAQ-295, OSAQ-10, MIP-1, proyecciones densas K7, embeddings 4-bit por capa y un proyector PCA-32 para la LM-head) y de un plan de ejecución específico para NVIDIA GB10 (DGX Spark, arquitectura Blackwell, `sm_121a`).

El objetivo del paquete es exprimir la arquitectura MoE de Qwen4-35B-A3B en un único DGX Spark con tensor parallelism 1, incorporando decodificación especulativa multi-drafter (cuatro especialistas DSpark-24 junto a Spancast y Slot-SAM) y un motor CUDA propio denominado ALDRISE Engine V8.1. Según la model card, el sistema alcanza 15.663 tok/s en prefill en frío a 32K, 276,1 tok/s en decodificación de código y soporta contextos de hasta 1.048.576 tokens en una sola secuencia.

Su relevancia radica en que demuestra una vía de despliegue de un MoE de ~35B parámetros en hardware de escritorio de gama alta (GB10, 128 GiB) con cuantización agresiva y decodificación especulativa, algo poco habitual en modelos de este tamaño y contexto. El repo ocupa 81,6 GB y el checkpoint principal requiere unos 43,70 GiB adicionales al pack de sidecars (55,52 GiB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B); inferencia con motor CUDA propietario ALDRISE Engine V8.1 |
| Parametros totales | 35B (según nombre del modelo base; no se detalla desglose en la información proporcionada) |
| Parametros activos | ~3B (según nombre A3B del modelo base; no se detalla desglose) |
| Longitud de contexto | 1.048.576 tokens (1M) en una sola secuencia; QuickGate a 1.015.527 tokens superado |
| Tipos de cuantizacion | OSAQ-295, OSAQ-10, MIP-1 (pares de pesos de expertos enrutados), embeddings 4-bit por capa, proyector PCA-32 para LM-head, checkpoint NVFP4 de RadixArk; KV cache en FP8 o BF16 |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint) + sidecars propietarios del pack ALDRISE |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con arquitectura Mixture-of-Experts de aproximadamente 35B parámetros totales y ~3B activos por token. ALDRISE no documenta entrenamiento adicional desde cero: el paquete se describe como derivado de Qwen/Qwen4-35B-A3B y de la variante NVFP4 de RadixArk, y su aportación se centra en la cuantización, el plan de ejecución y el motor de inferencia.

Las innovaciones técnicas destacadas del pack son: (1) cuantización OSAQ en varias variantes (OSAQ-295, OSAQ-10) y MIP-1 para los pares de pesos de expertos enrutados; (2) proyecciones densas K7 y embeddings 4-bit por capa; (3) un proyector PCA-32 para la LM-head; (4) decodificación especulativa multi-drafter con cuatro especialistas DSpark-24, Spancast y Slot-SAM; (5) enrutamiento Top-12 con ponderación Eq. 4 durante la fase de razonamiento (etiquetas think) y Top-8 para la respuesta, con Top-8 en prefill; y (6) selección dinámica de precisión de KV cache (FP8 por defecto, BF16 opcional con mirror E4M3 de hasta 3,125 GiB para prefill con atención dispersa). El motor es un único ejecutable CUDA que cubre prefill y decodificación.

No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en contexto largo: soporta hasta 1.048.576 tokens en una sola secuencia, validado con QuickGate a 1.015.527 tokens.
- Razonamiento con modo think: el enrutamiento cambia entre la fase de razonamiento (Top-12, Eq. 4) y la respuesta (Top-8).
- Generación de código: la model card reporta 276,1 tok/s en decodificación de código en frío y 308,5 tok/s en una sesión multi-turno en caliente.
- Decodificación especulativa multi-drafter: cuatro especialistas DSpark-24 más Spancast y Slot-SAM para acelerar la generación.
- Prefill de alta velocidad: 15.663 tok/s a 32K, 15.654 tok/s a 64K, 15.454 tok/s a 128K y 11.154 tok/s en un prompt en frío de 1.015.527 tokens.
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el modo think y el contexto de 1M son compatibles con flujos agénticos, pero no se documenta soporte formal.
- Visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Análisis de repositorios completos: con 1M de tokens de contexto, el modelo puede ingerir un repositorio de código mediano en una sola pasada y responder preguntas sobre arquitectura, dependencias o bugs sin trocear el contexto.
- Asistente de código en IDE con sesiones multi-turno: la model card reporta 308,5 tok/s y 40 ms hasta el primer token en una sesión de coding en caliente, lo que permite autocompletado y refactorización interactivos en local sobre un DGX Spark.
- Procesamiento de documentos legales o contractuales extensos: la ventana de 1M tokens permite cargar contratos completos o expedientes y hacer extracción de cláusulas, resúmenes y comparativas sin recuperación externa.
- Generación de código en pipelines de CI/CD: el motor expone un servicio compatible con la imagen `vllm/vllm-openai:qwen4`, lo que facilita integrarlo como endpoint OpenAI-compatible en tareas de revisión automática de PRs o generación de tests.
- Razonamiento matemático y analítico de cadena larga: el modo think con enrutamiento Top-12 y Eq. 4 está pensado para problemas que requieren pasos intermedios extensos antes de la respuesta final.
- Despliegue en infraestructura de borde o laboratorio: al caber en un único DGX Spark (GB10, 128 GiB) con TP 1, es adecuado para entornos donde no hay clúster multi-GPU pero se necesita un MoE de 35B con contexto de 1M.
- Evaluación comparativa local: el pack incluye SparkModelBench 2.1 (92,8 SparkIndex) y gates de calidad (15/15 decode, 10/12 quality, 24/24 needles, 20,0/20,0 fidelity) para validar el despliegue antes de ponerlo en producción.

## Benchmarks y rendimiento

Resultados publicados en la model card para una NVIDIA DGX Spark (GB10, `sm_121a`, TP 1) con configuración OSAQ-295 y KV FP8:

| Carga de trabajo | Resultado |
|---|---|
| Prefill en frío a 32K | 15.663 tok/s |
| Prefill en frío a 64K | 15.654 tok/s |
| Prefill en frío a 128K | 15.454 tok/s |
| Decodificación de código en frío | 276,1 tok/s |
| Sesión de coding multi-turno en caliente | 308,5 tok/s, 40 ms hasta primer token |
| QuickGate 1M (prompt en frío de 1.015.527 tokens) | 11.154 tok/s, 8/8 checks superados |
| SparkModelBench 2.1 (preview local) | 92,8 SparkIndex |
| Gates: decode · quality · needles | 15/15 · 10/12 · 24/24 |
| Fidelity | 20,0/20,0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint principal ocupa 43,70 GiB y el pack de sidecars 55,52 GiB; el repo completo pesa 81,6 GB. El despliegue de referencia usa un DGX Spark con 128 GiB.
- GPU recomendadas: NVIDIA DGX Spark (GB10, arquitectura Blackwell, `sm_121a`) con TP 1. El pack está específicamente compilado para `sm_121a`; no se documenta compatibilidad con A100, H100 ni RTX 4090.
- GPU de consumo: no se documenta soporte para GPUs consumer (RTX 4090, etc.); el motor es un ejecutable CUDA específico para GB10.
- Opciones de despliegue: ALDRISE Engine V8.1 (ejecutable CUDA propio, clonado desde `github.com/Aldrise/aldrise-qwen4-spark` en la rama `v8.1.0`), con imagen Docker `vllm/vllm-openai:qwen4` como runtime base. Requiere CUDA 13, compilador C++17, GNU Make, Docker y NVIDIA Container Toolkit. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: 40 ms hasta primer token en sesión en caliente; 276,1 tok/s en decodificación de código en frío; 308,5 tok/s en caliente; 15.663 tok/s de prefill a 32K.
- KV cache: FP8 por defecto; BF16 opcional con mirror E4M3 de hasta 3,125 GiB para prefill con atención dispersa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ALDRISE/Qwen4-35B-A3B-ALDRISE-SM121 | 35B totales / ~3B activos | 1.048.576 tokens | Apache-2.0 | Hugging Face, requiere DGX Spark GB10 |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | No disponible en la información proporcionada | Apache-2.0 (según modelo base) | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales / ~3B activos | No disponible en la información proporcionada | No disponible en la información proporcionada | Hugging Face |

No se dispone de datos de rendimiento de los modelos base o de la variante NVFP4 en la información proporcionada, por lo que no es posible comparar throughput ni benchmarks entre ellos. La diferencia principal del paquete ALDRISE es el motor de inferencia optimizado para GB10, la decodificación especulativa multi-drafter y el pack de cuantización OSAQ.

## Limitaciones y advertencias

- Acoplamiento fuerte al hardware: el pack está compilado para `sm_121a` (GB10, DGX Spark). No hay garantía de funcionamiento en A100, H100, RTX 4090 ni otras GPUs sin recompilación o adaptación del motor.
- Dependencia de sidecars propietarios: el checkpoint por sí solo no es suficiente; requiere el pack de sidecars (OSAQ-295, OSAQ-10, MIP-1, K7, embeddings 4-bit, PCA-32) y el plan de ejecución GB10. Los hashes SHA-256 de los sidecars están fijados en `SHA256SUMS.sidecars`.
- Riesgo de alucinación: no se documenta evaluación de fidelidad más allá del gate "Fidelity 20,0/20,0" del propio pack; no hay datos independientes de alucinación en la información disponible.
- Sesgos conocidos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible; no se puede asumir cobertura multilingüe más allá de lo que herede del modelo base.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el pack incluye componentes propietarios de ALDRISE (sidecars, motor) cuya licencia específica no se detalla en la información proporcionada; conviene revisar el LICENSE del repo antes de uso comercial.
- Caveat de producción: el proyecto está en versión V8.1 con cambios respecto a V8.0 (sidecars byte-idénticos, motor reconstruido); la reproducibilidad depende de fijar la revisión del checkpoint RadixArk (`7d83fac3c8f038eebf69d6373e332853fb5001a7`) y la revisión de sidecars (`c3ec3195aad055550da53d7508ea34936b79fd0b`).
- Estado del modelo: 0 descargas y 3 likes en el momento de la consulta; no hay evidencia de adopción en producción ni de validación independiente.
- Tool calling y soporte agéntico: no documentados; si se necesitan, deben verificarse empíricamente antes de depender de ellos.

## Enlaces

- Hugging Face: https://huggingface.co/ALDRISE/Qwen4-35B-A3B-ALDRISE-SM121
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint NVFP4 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Revisión fijada de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4/tree/7d83fac3c8f038eebf69d6373e332853fb5001a7
- Revisión fijada de sidecars: https://huggingface.co/ALDRISE/Qwen4-35B-A3B-ALDRISE-SM121/tree/c3ec3195aad055550da53d7508ea34936b79fd0b
- Manifiesto SHA-256 de sidecars: https://huggingface.co/ALDRISE/Qwen4-35B-A3B-ALDRISE-SM121/blob/main/SHA256SUMS.sidecars
- Licencia: https://huggingface.co/ALDRISE/Qwen4-35B-A3B-ALDRISE-SM121/blob/main/LICENSE
- Código del motor (rama v8.1.0): https://github.com/Aldrise/aldrise-qwen4-spark/tree/v8.1.0
- README del motor: https://github.com/Aldrise/aldrise-qwen4-spark/blob/v8.1.0/README.md#build-and-start
- Notas de versión técnicas: https://aldrise.com/releases/v8-1/
- Vídeo de release: https://aldrise.com/assets/aldrise-v81-release.mp4
- SparkModelBench 2.1 (run): https://github.com/Aldrise/sparkmodelbench/blob/f1319f8eea9dd38bf32a396d676d636c43c739c7/leaderboard/runs/qwen4-35b-a3b-aldrise-v81/CARD.md
