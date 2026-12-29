# dealignai/Ling-3.3-flash-UNCENSORED-JANGT1.5

## Resumen

Ling-3.3-flash-UNCENSORED-JANGT1.5 es una cuantización de pesos completa del modelo multimodal Ling-3.3-flash de inclusionAI, publicada por dealignai el 26 de diciembre de 2026. El modelo base es un MoE de 561.100 millones de parámetros totales con 25.000 millones activos, orientado a generación texto-imagen y a flujos agénticos con contexto nativo de 1 millón de tokens. La variante de dealignai aplica una cuantización selectiva denominada JANGT1.5 que comprime el modelo a 1,497 bits por peso y reduce la huella a 98,27 GiB, lo que permite ejecutarlo en Macs con memoria unificada de 128 GB y en GPUs CUDA individuales de 128-141 GB.

La propuesta es relevante para desarrolladores que quieren inferir un MoE de escala medio-billón en hardware de escritorio o en una sola GPU, manteniendo las proyecciones de atención, índices dispersos, embeddings y cabeza de salida en 8 bits, y las proyecciones `kv_b_proj` de los bloques CSA en BF16 sin pérdida. El paquete incluye además un sidecar DSpark de 1,46 GiB y usa la librería MLX con formato safetensors en 21 shards alineados a 16 KiB en APFS. La licencia comunitaria propietaria de dealignai y la naturaleza "uncensored" de los pesos son los principales puntos a evaluar antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `BailingMoeV3VLForConditionalGeneration` (MoE multimodal con atención lineal KDA y MLA completa CSA) |
| Parametros totales | 561.100 millones (modelo base); el alcance de parámetros del repo cuantizado está sin verificar |
| Parametros activos | 25.000 millones (modelo base) |
| Longitud de contexto | 1.000.000 de tokens (contexto nativo de 1M) |
| Tipos de cuantizacion | JANGT1.5: 1,497 bpw efectivos; expertos enrutados en trellis Viterbi H128 de 1,0 / 1,5 / 2,0 / 2,5 bpw; 8 bits MLX affine (gs=64) en atención, índices, densos, expertos compartidos, embeddings y `lm_head`; 6 bits affine en codificador visual y alineador; BF16 sin pérdida en `kv_b_proj` CSA, routers frontera, normas y parámetros KDA |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | DealignAI Community Model License v0.3 (licencia "other"), con licencia MIT del upstream preservada |
| Formato de pesos | safetensors en librería MLX; 21 shards alineados a 16 KiB; sidecar DSpark JANGT-1.0 en `dspark/` |

Datos adicionales del paquete: tamaño del repositorio 108,7 GB, descargas 247, likes 2, pipeline `image-text-to-text`.

## Arquitectura y entrenamiento

El modelo base Ling-3.3-flash emplea la arquitectura `BailingMoeV3VLForConditionalGeneration`, con 72 capas compuestas por 63 capas de atención lineal KDA y 9 capas de atención MLA completa CSA. Las cuatro primeras capas (L0-L3) son densas y las 68 restantes son capas MoE con 512 expertos enrutados, top-8 más un experto compartido. El modelo está diseñado para multimodalidad texto-imagen y añade razonamiento y llamada a herramientas nativos.

La cuantización JANGT1.5 de dealignai se calibró con estadísticas de Hessiano completas por experto (`H_gu`, `H_dn`) sobre un corpus de 2,71 millones de tokens y 80 imágenes en dominios de ingeniería de software políglota, ingeniería inversa, ciberseguridad, flujos agénticos de terminal, documentos de contexto largo, matemáticas y visión-lenguaje. La asignación de precisión es dinámica y selectiva: los expertos enrutados (`switch_mlp`) usan un trellis Viterbi H128 con tasas de 1,0 a 2,5 bpw priorizando capas CSA y frontera, con columnas atípicas y escalado por columna en `down_proj`. La evaluación se realizó sobre 69.342 tokens held-out disjuntos frente a la referencia FP8, con una divergencia KL global de 0,6804, una concordancia top-1 del 73,97 % y una ratio de perplejidad de 1,1171. No se dispone de detalles sobre datos de entrenamiento, RLHF o DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto, razonamiento con etiquetas think y modo de razonamiento activable y desactivable.
- Comprensión multimodal nativa: texto, imagen y vídeo cargados en el modelo (`text=loaded, vision=loaded, video=loaded`).
- Llamada a herramientas y función nativa (`tool-calling`) orientada a agentes.
- Flujos agénticos multi-paso con contexto de hasta 1 millón de tokens.
- Generación de código, ciberseguridad, ingeniería inversa y resolución de problemas de terminal.
- Capacidad multilingüe limitada a inglés y chino.
- Modo de razonamiento (`thinking=ON` / `OFF`) evaluado en el proceso de calibración.
- Pesos "uncensored" a nivel de pesos, sin las restricciones de rechazo del modelo base.

## Casos de uso

- Atención al cliente multilingüe en inglés y chino: el contexto de 1 millón de tokens permite mantener historiales extensos y documentación de producto en la misma ventana sin truncar, algo útil en soporte técnico multi-turno.
- Asistentes de programación en local: el modelo puede generar y revisar código en varios lenguajes y gestionar tool calling para ejecutar comandos, parchear archivos o consultar documentación dentro de un IDE o agente de desarrollo.
- Automatización de terminal y agentes operativos: su buena fidelidad en el dominio terminal/agéntico (KL 0,3713 y concordancia top-1 del 83,65 % frente a FP8) lo hace adecuado para agentes que planifican y ejecutan comandos secuenciales.
- Análisis técnico de documentos largos: informes, especificaciones o bases de código de cientos de miles de tokens pueden procesarse en una sola pasada gracias a la ventana de 1M.
- Análisis de imagen en flujos de trabajo locales: al cargar el codificador visual con cuantización de 6 bits, permite describir capturas, diagramas o interfaces en una Mac de 128 GB sin servicios en la nube.
- Investigación en ciberseguridad y auditoría: el dominio de seguridad muestra una divergencia KL baja (0,2999) y permite asistir en análisis de vulnerabilidades, revisión de configuraciones y explicación de trazas, siempre con validación humana.
- Evaluación comparativa de cuantizaciones: los datos de fidelidad frente a FP8 publicados por el autor sirven para decidir si la pérdida de precisión es aceptable en un pipeline de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor publica únicamente métricas de fidelidad de la cuantización frente a la referencia FP8 sobre 69.342 tokens held-out:

| Dominio | Tokens held-out | Divergencia KL | Concordancia top-1 | Concordancia top-5 | Ratio de perplejidad |
|---|---:|---:|---:|---:|---:|
| Coding (SWE políglota) | 7.145 | 0,2105 | 87,57 % | 97,47 % | 1,0337 |
| Terminal / agéntico | 10.608 | 0,3713 | 83,65 % | 96,15 % | 1,0793 |
| Ciberseguridad | 2.271 | 0,2999 | 83,31 % | 97,09 % | 1,0538 |
| Ingeniería inversa | 2.515 | 0,3731 | 80,40 % | 95,79 % | 1,0707 |
| Razonamiento (etiquetas think) | 9.507 | 0,4339 | 76,98 % | 95,45 % | 1,1694 |
| Conocimiento general | 4.665 | 0,5547 | 78,37 % | 93,68 % | 1,5434 |
| Bilingüe EN / ZH | 3.278 | 0,4688 / 0,6759 | 75,39 % / 64,50 % | 95,30 % / 88,40 % | 1,1414 / 1,2410 |
| Thinking ON / OFF | 35.575 / 33.767 | 0,6319 / 0,7315 | 75,46 % / 72,39 % | 92,22 % / 90,42 % | 1,1696 / 1,0643 |
| Global | 69.342 | 0,6804 | 73,97 % | 91,34 % | 1,1171 |

## Requisitos de hardware

- Huella residente: 98,27 GiB en memoria, 99,80 GiB si se incluye el sidecar DSpark de 1,46 GiB.
- Macs Apple Silicon con 128 GB de memoria unificada son el objetivo principal (unos 30 GB libres para el sistema operativo y caché KV extensa).
- GPUs CUDA individuales de 128-141+ GB: H200, B200, B300 o un par de RTX PRO 6000.
- Existe una variante complementaria JANGHT3.0 (198,11 GiB residentes, 3,016 bpw) para Macs de 256 GB y una variante NVFP4 + MXFP8 selectiva de lyber-ai orientada a CUDA Blackwell.
- No cabe en GPUs de consumo como RTX 4090 o RTX 5090 (24-32 GB) con este formato; requeriría una cuantización adicional muy agresiva cuya viabilidad y calidad no están documentadas.
- Runtimes soportados: MLX; el bundle está verificado en TREX (CUDA y Apple Silicon Metal). Se anuncia soporte en janght-cuda y vMLX en las 24 horas siguientes a la publicación, según la model card. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión / huella | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| dealignai/Ling-3.3-flash-UNCENSORED-JANGT1.5 | 561,1B totales / 25B activos (base) | 1M | 1,497 bpw, 98,27 GiB residentes | DealignAI Community v0.3 | Mac 128 GB o GPU CUDA 128-141 GB |
| dealignai/Ling-3.3-flash-UNCENSORED-JANGHT3.0 | 561,1B totales / 25B activos (base) | 1M | 3,016 bpw, 198,11 GiB residentes | DealignAI Community v0.3 | Mac 256 GB |
| lyber-ai/Ling-3.3-flash-UNCENSORED-NVFP4 | 561,1B totales / 25B activos (base) | 1M | NVFP4 + MXFP8 selectivo | no disponible | CUDA Blackwell |
| inclusionAI/Ling-3.3-flash (upstream) | 561,1B totales / 25B activos | 1M | no disponible | MIT (upstream) | hardware de servidor de gran memoria |

Los tres derivados comparten arquitectura y modelo base; la diferencia está en la cuantización y el hardware objetivo. No se dispone de datos de rendimiento de task benchmarks que permitan comparar frente a modelos de otros proveedores.

## Limitaciones y advertencias

- La cuantización introduce degradación medible frente a FP8: la concordancia top-1 global es del 73,97 % y el ratio de perplejidad de 1,1171, con peor fidelidad en conocimiento general (KL 0,5547) y en chino (KL 0,6759).
- Los pesos "uncensored" pueden generar contenido dañino o inapropiado sin filtros; responsabilidad del desplegador aplicar salvaguardas.
- La licencia DealignAI Community Model License v0.3 no es estándar ni abierta de tipo OSI; deben revisarse sus restricciones de uso comercial y de redistribución en `LICENSE`. Los términos de la MIT del upstream solo cubren el modelo base.
- El autor exige crédito y enlace de vuelta a dealignai al usar, cuantizar, ajustar, evaluarse o derivar del modelo.
- Idiomas soportados limitados a inglés y chino; el rendimiento en otros idiomas no está medido.
- Soporte de runtimes limitado: verificado en TREX, con MLX como librería; no hay integración documentada con los servidores de inferencia más extendidos (vLLM, TGI, llama.cpp), lo que complica el despliegue en producción.
- El modelo base está marcado como `custom_code`, lo que puede requerir versiones específicas de las librerías de inferencia y complicar la reproducción.
- Riesgo de alucinación no cuantificado en la información disponible; la fidelidad frente a FP8 se midió con datos de calibración, no con benchmarks de razonamiento independientes.
- El alcance de parámetros del repo está sin verificar según la propia plataforma; no deben inferirse tamaños de pesos o VRAM a partir de ese campo.
- Fecha de publicación muy reciente (26 de diciembre de 2026) con solo 247 descargas y 2 likes, por lo que hay poca validación de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/dealignai/Ling-3.3-flash-UNCENSORED-JANGT1.5
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Base DSpark: https://huggingface.co/inclusionAI/Ling-3.3-flash-dspark
- Variante JANGHT3.0: https://huggingface.co/dealignai/Ling-3.3-flash-UNCENSORED-JANGHT3.0
- Variante NVFP4: https://huggingface.co/lyber-ai/Ling-3.3-flash-UNCENSORED-NVFP4
- Perfil de dealignai en Hugging Face: https://huggingface.co/dealignai
- Sitio web: https://dealign.ai
- X: https://x.com/dealignai
