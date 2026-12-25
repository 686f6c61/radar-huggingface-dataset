# 1bit-MONSTER/Nemotron-Labs-Cascade-3-30B-A3B-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-GGUF es una cuantización en formato GGUF del modelo nvidia/Nemotron-Labs-Cascade-3-30B-A3B, publicada por el usuario 1bit-MONSTER. El modelo original es un transformer híbrido Mamba2/atención con arquitectura Mixture-of-Experts (MoE) de 30B parámetros totales y 3B activos, desarrollado por NVIDIA Labs y orientado a razonamiento, coding agéntico y uso de herramientas.

El paquete distribuido no es una cuantización Q8_0 estándar, sino una receta mixta denominada Q8_0-mix que combina Q8_0 para las matrices de expertos MoE, F32 para las proyecciones Mamba2 y de atención, y BF16 para el experto compartido, embeddings y cabeza de salida. El autor justifica esta receta porque la cuantización a 8 bits pura no alcanza el umbral de precisión de 95 % de acuerdo top-1 que se ha fijado, y documenta el detalle tensor por tensor.

Es relevante ahora porque permite ejecutar un MoE de 30B con contexto nativo de 1.048.576 tokens en runtimes compatibles con llama.cpp, con una pérdida de precisión medida y acotada frente a la referencia BF16, y con soporte de chat template para tool calling y bloque de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Mamba2/atención con Mixture-of-Experts (Nemotron-H), 52 capas, hidden 2688 |
| Parametros totales | 31.577.940.288 (aproximadamente 30B) |
| Parametros activos | 3B (MoE con 128 expertos enrutados, top-6, más experto compartido) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | Q8_0-mix (receta mixta: Q8_0 en expertos MoE, F32 en proyecciones Mamba2 y atención, BF16 en experto compartido, embeddings y output); media de 9,55 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (license: other, license_name: openmdw-1.1) |
| Formato de pesos | GGUF (fichero único de 37.703.909.280 bytes / 35,11 GiB) |
| Vocabulario | 131.072 tokens |
| Modelo base | nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16 y nvidia/Nemotron-Labs-Cascade-3-30B-A3B |
| Runtime | llama.cpp (arquitectura `nemotron_h_moe`) |
| Modalidad | Solo texto (sin proyector de visión) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Nemotron-H, un diseño híbrido que combina capas Mamba2 (state space model) con capas de atención clásica, sobre un backbone Mixture-of-Experts con 128 expertos enrutados y selección top-6 más un experto compartido. Tiene 52 capas, dimensión oculta de 2688 y un vocabulario de 131.072 tokens. La ventana de contexto nativa es de 1.048.576 tokens, lo que lo sitúa en la categoría de modelos de contexto largo.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. El modelo base declarado es NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16, sobre el que se ha realizado un post-entrenamiento que da lugar a Nemotron-Labs-Cascade-3-30B-A3B. La model card del GGUF indica que el chat template incluido soporta tool calling y un bloque de razonamiento (etiquetas think). No se incluye cabeza MTP ni drafter DFlash2 para decodificación especulativa, según la propia model card.

La cuantización Q8_0-mix se construye a partir del checkpoint BF16 en safetensors. El autor documenta que las proyecciones Mamba2 (`ssm_in`, `ssm_out`) y las matrices de embedding/output concentran la mayor parte de la pérdida a 8 bits, mientras que las matrices de expertos MoE cuantizan prácticamente sin pérdida en Q8_0, de ahí la receta mixta.

## Capacidades

- Generación de texto en modo conversacional, con chat template embebido en el GGUF.
- Razonamiento con bloque de pensamiento opcional (etiquetas think), activable o desactivable mediante `enable_thinking`.
- Tool calling y function calling, según el chat template incluido.
- Coding agéntico y flujos multi-paso, según las etiquetas del repositorio (`agentic-coding`, `reasoning`, `tool-use`).
- Contexto largo nativo de 1.048.576 tokens para tareas que requieren ventanas extensas.
- Arquitectura MoE con 3B parámetros activos, pensada para reducir coste de inferencia frente a un denso de 30B.
- Solo texto: no hay soporte multimodal ni proyector de visión.
- Capacidades multilingües: no disponible (los idiomas no están declarados en los metadatos).

## Casos de uso

- Asistente de código agéntico en IDE o CLI: el modelo puede gestionar bucles de tool calling con el chat template incluido y un contexto de 1.048.576 tokens, lo que permite cargar repositorios completos o historiales largos de edición sin truncar.
- Atención al cliente automatizada multi-turno: la ventana de contexto nativa permite mantener conversaciones extensas con historial y documentación adjunta sin resumir, y el bloque de razonamiento opcional ayuda a trazar decisiones.
- Análisis de documentos largos: informes, contratos o bases de código que superan los 100.000 tokens pueden procesarse en una sola pasada gracias al contexto nativo de 1M, con la salvedad del consumo de memoria asociado.
- Pipelines de CI/CD con generación de parches: el soporte de tool calling permite integrar el modelo en flujos que invocan herramientas (tests, linters, git) y encadenan varios pasos de razonamiento antes de proponer un cambio.
- Servidores de inferencia autoalojados en llama.cpp: al ser un GGUF de 35,11 GiB con arquitectura `nemotron_h_moe`, puede servirse con `llama-server` o con `1bit serve` en máquinas con suficiente VRAM o incluso en CPU con la penalización de latencia correspondiente.
- Evaluación de precisión de cuantizaciones: el repositorio documenta métricas de acuerdo top-1 y KLD frente a la referencia BF16, lo que lo convierte en un caso de estudio útil para equipos que calibran recetas de cuantización en arquitecturas híbridas Mamba2/MoE.
- Razonamiento de varios pasos con modo thinking: tareas de planificación o resolución de problemas donde interesa separar el bloque de pensamiento de la respuesta final mediante `enable_thinking`.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Lo que sí publica es una evaluación de fidelidad de la cuantización frente a la referencia BF16 con activaciones F32, medida con `llama-perplexity` sobre wikitext-2 test-raw (contexto 512, CPU):

| Modelo | Tokens evaluados | Same-top-1 (± 1 SE) | Mean KLD | Estado |
|---|---:|---:|---:|---|
| Q8_0-mix (este fichero) | 10.200 | 96,118 ± 0,191 % | 0,008967 ± 0,000231 | Publicado (umbral 95 % cumplido; IC 95 %: 95,74–96,49 %) |
| BF16 pesos, BF16 activaciones (control) | 2.040 | 96,667 ± 0,398 % | 0,007735 ± 0,000488 | Control |
| Q8_0 plano | 2.040 | 91,422 ± 0,620 % | 0,035640 ± 0,002096 | No publicado |
| Q6_K plano | 2.040 | 88,627 ± 0,703 % | 0,075314 ± 0,003291 | No publicado |
| Q5_K_M plano | 2.040 | 86,127 ± 0,765 % | 0,114866 ± 0,004985 | No publicado |
| Q4_K_M plano | 2.040 | 82,500 ± 0,841 % | 0,158081 ± 0,005620 | No publicado |

Referencia: pesos BF16 con activaciones F32 (Método B), 40 chunks = 10.200 tokens puntuados, PPL 8,7877 ± 0,23701. La ratio de PPL de la receta publicada frente a la referencia es 0,9978 ± 0,0015 y su KLD mediana es 0,003405. El autor indica explícitamente que estas cifras son una medida de acuerdo a nivel de token y no una puntuación de suite de benchmarks.

## Requisitos de hardware

- VRAM estimada: el fichero pesa 35,11 GiB. La model card reporta 35,64 GiB necesarios en contexto 4096 en la ruta CPU y 40,19 GiB en la ruta GPU con colocación estricta y el límite de contexto por defecto.
- GPU recomendadas: no hay lista explícita en la información disponible. Por tamaño, encaja en GPUs con 48 GB o más (A6000, L40S, A100 80 GB, H100) para contexto corto; para contexto largo hay que añadir la memoria de la KV cache y del estado Mamba2, que crece con la ventana.
- GPU de consumo: no cabe en GPUs de 24 GB (RTX 4090, RTX 3090) con esta cuantización; haría falta una cuantización más agresiva, que este repositorio no distribuye.
- Despliegue: llama.cpp y cualquier runtime compatible con la arquitectura `nemotron_h_moe`; el autor menciona `1bit serve -m Nemotron-Labs-Cascade-3-30B-A3B-Q8_0-mix.gguf`. También es compatible con endpoints según las etiquetas del Hub (`endpoints_compatible`).
- Decodificación especulativa: no disponible; el checkpoint no incluye cabeza MTP ni soporte DFlash2 para esta arquitectura.
- Latencia y throughput: no disponibles en la información proporcionada. La model card solo confirma una prueba de carga en CPU y otra en GPU respondiendo a un prompt de respuesta conocida ("París", 2 tokens de completion con `enable_thinking: false`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato disponible | Notas |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (Q8_0-mix, este repo) | 30B totales / 3B activos (MoE) | 1.048.576 | OpenMDW-1.1 | GGUF (35,11 GiB) | Receta mixta; 96,1 % same-top-1 vs referencia BF16 |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (BF16) | 30B totales / 3B activos (MoE) | 1.048.576 | OpenMDW-1.1 | Safetensors BF16 | Modelo fuente; requiere mucha más memoria |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16 | 30B totales / 3B activos (MoE) | no disponible | no disponible | Safetensors BF16 | Modelo base previo al post-entrenamiento |
| Otras cuantizaciones GGUF del mismo modelo | 30B totales / 3B activos | 1.048.576 | OpenMDW-1.1 | GGUF | No disponibles en este repositorio; el autor descarta Q8_0, Q6_K, Q5_K_M y Q4_K_M por no superar el umbral de precisión |

No se han proporcionado datos de benchmarks comparativos frente a modelos de otras familias (por ejemplo, MoE de tamaño similar de otros fabricantes), por lo que no se incluye comparación de rendimiento con terceros.

## Limitaciones y advertencias

- Solo texto: no hay proyector multimodal ni soporte de visión.
- Sin drafter: el checkpoint no incluye cabeza MTP ni soporte DFlash2, por lo que no se puede aplicar decodificación especulativa con este fichero.
- La métrica de precisión publicada es un acuerdo a nivel de token sobre wikitext-2 frente a una referencia BF16 con activaciones F32; no equivale a una evaluación de calidad en tareas de razonamiento, código o tool calling.
- Contexto nativo de 1.048.576 tokens: el consumo de memoria crece de forma notable con la ventana, y la model card advierte explícitamente de ello.
- Restricciones de licencia: el uso se rige por OpenMDW-1.1 (https://openmdw.ai/license/1-1/), publicada por NVIDIA para el modelo fuente. Hay que revisar los términos antes de uso comercial.
- Idiomas soportados no declarados en los metadatos; no se puede asumir cobertura multilingüe sin verificación.
- Repositorio con muy poca tracción (2 descargas, 0 likes en el momento de la consulta) y autor tercero, no oficial de NVIDIA: conviene verificar el hash SHA-256 publicado (`665a6a2abf4a250c775d40ffd1e1e7b8b69ecf17e075b955813bc016020b2c20`) antes de desplegar en producción.
- El fichero se denomina Q8_0-mix y no Q8_0: no debe confundirse con una cuantización estándar de 8 bits, ya que contiene tensores en F32 y BF16.
- No se han documentado sesgos conocidos ni tasas de alucinación en la información disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/1bit-MONSTER/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Modelo fuente: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
