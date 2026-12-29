# dealignai/Ling-3.3-flash-UNCENSORED-JANGHT3.0

## Resumen

Ling-3.3-flash-UNCENSORED-JANGHT3.0 es una cuantización de pesos publicada por DealignAI el 26 de diciembre de 2026 sobre el modelo multimodal inclusionAI/Ling-3.3-flash, un MoE de 561.100 millones de parámetros totales y 25.000 millones activos, con ventana de contexto nativa de 1M tokens y soporte de visión. La release elimina las restricciones de contenido a nivel de pesos y reduce el modelo completo a 3,016 bits por peso (bpw), con una huella residente de 198,11 GiB distribuida en 41 shards safetensors alineados a páginas de 16 KiB de APFS.

El paquete está pensado para Macs Apple Silicon con 256 GB de memoria unificada y para GPUs CUDA de 256+ GB (B300 y GB300), e incluye un sidecar DSpark de 2,17 GiB empaquetado en el directorio `dspark/`. La precisión se asigna dinámicamente: atención, indexadores, capas densas, expertos compartidos, embeddings y cabeza LM en 8 bits; el codificador de visión en 6 bits; proyecciones `kv_b_proj` y routers MoE en BF16 sin pérdida; y los expertos enrutados en una combinación de 4 bits GPTQ (`H32`) y trellis Viterbi de Hessian completa (`H128`) entre 2,0 y 3,0 bpw.

Su relevancia inmediata es doble: representa una de las pocas cuantizaciones de un MoE de más de medio billón de parámetros que cabe en hardware de un solo nodo sin servidor multi-GPU, y documenta una validación de fidelidad frente a la referencia FP8 sobre 69.342 tokens disjuntos. La librería de inferencia es MLX y el runtime `TREX` ya está verificado; los runtimes `janght-cuda` y `vMLX` con soporte completo de la arquitectura `bailing_moe_v3_vl` estaban anunciados para las 24 horas siguientes a la publicación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BailingMoeV3VLForConditionalGeneration: 72 capas (63 KDA de atención lineal + 9 CSA MLA completa), 4 capas densas (L0-L3), 68 capas MoE |
| Parametros totales | 561.100 millones (561,1B) en el modelo base |
| Parametros activos | 25.000 millones (25B); 512 expertos enrutados, top-8 + 1 experto compartido por capa |
| Longitud de contexto | 1M tokens (contexto nativo) |
| Tipos de cuantizacion | JANGHT3.0 a 3,016 bpw global; 8-bit MLX affine (gs=64, MSE-Clip+LS, INT8-NAX) en atención, indexadores, densas, expertos compartidos, embeddings y lm_head; 6-bit affine en codificador de visión; BF16 sin pérdida en `kv_b_proj` CSA, 68 routers MoE, normas y parámetros de decaimiento/conv de KDA; expertos enrutados `switch_mlp` con JANGH 4-bit (H32 GPTQ) en 30 bloques CSA y down-projections de frontera, más JANGT (H128, trellis Viterbi, 2,0/2,5/3,0 bpw) |
| Idiomas soportados | en, zh |
| Licencia | DealignAI Community Model License v0.3 + licencia upstream MIT preservada (`LICENSE.upstream`) |
| Formato de pesos | safetensors (41 shards alineados a 16 KiB APFS), librería mlx, código de modelo `custom_code` |

## Arquitectura y entrenamiento

El modelo subyacente emplea una arquitectura híbrida de atención: 63 de las 72 capas usan KDA (Kimi Delta Attention, atención lineal) y 9 usan CSA (MLA completa), lo que permite sostener una ventana de 1M tokens con un coste de caché KV acotado. Las cuatro primeras capas son MLPs densas y las 68 restantes son capas Mixture-of-Experts con 512 expertos enrutados (top-8 dispara 8 por token) más un experto compartido, lo que explica la relación de 561,1B parámetros totales frente a 25B activos. El codificador de visión justifica el pipeline `image-text-to-text` y el manejo declarado de texto, imagen y vídeo.

No se dispone de datos de entrenamiento del modelo base en la información proporcionada: no consta el número de tokens, la composición del dataset ni si hubo RLHF o DPO. La información disponible se refiere íntegramente al proceso de cuantización de DealignAI, que calibró con estadísticas de Hessian completa por experto (`H_gu`, `H_dn`) sobre un corpus multimodal de 2,71 millones de tokens y 80 imágenes que abarca ingeniería de software políglota, ingeniería inversa, ciberseguridad, flujos agénticos de terminal, documentos de contexto largo, matemáticas y razonamiento en modo think activado y desactivado, y entradas de visión-lenguaje. La cuantización aplica escalado por columna en `down_proj` y tratamiento de columnas atípicas en el trellis JANGT; los `kv_b_proj` CSA y los routers se mantienen en BF16 para no degradar la selección de expertos ni la proyección de valores.

## Capacidades

- Generación de texto y razonamiento con modo think conmutable (thinking ON / OFF), documentado en la calibración.
- Codificación políglota y tareas de ingeniería de software, seguridad y análisis de terminal.
- Capacidad de visión-lenguaje nativa: procesamiento de imagen y vídeo junto con texto.
- Tool calling y function calling nativos, con integración declarada de flujos agénticos y terminal.
- Razonamiento multi-paso y uso como agente en cadenas de herramientas.
- Contexto largo de 1M tokens para documentos extensos y sesiones de agente con historial amplio.
- Bilingüe inglés-chino (en, zh).
- Respuesta sin restricciones de contenido, al haber eliminado DealignAI las capas de rechazo a nivel de pesos.
- Empaquetado de un sidecar DSpark (`JANGT-2.0`, 2,17 GiB) para decodificación auxiliar.

## Casos de uso

- Atención al cliente multi-turno sobre documentación extensa: la ventana de 1M tokens permite cargar manuales completos, histórico de tickets e imágenes de capturas de pantalla sin fragmentar el prompt, y el modo think permite activar razonamiento solo en consultas complejas.
- Asistente de codificación en CI/CD: con tool calling nativo, el modelo puede invocar linters, ejecutores de tests y APIs de control de versiones, e integrarse como paso de revisión automática en un pipeline.
- Análisis de documentos técnicos con imagen intercalada: informes con diagramas, capturas de terminal o gráficas, gracias al codificador de visión y al contexto largo.
- Revisión de seguridad y triaje de vulnerabilidades: la cuantización se calibró específicamente con corpus de ciberseguridad y pruebas de ingeniería inversa, lo que favorece tareas de análisis de binarios, scripts sospechosos y tráfico de red.
- Agente de terminal autónomo: la combinación de tool calling, razonamiento multi-paso y contexto de 1M tokens permite mantener sesiones largas con estado de archivos y comandos previos en contexto.
- Investigación sobre alineación y modelos sin censura: útil para estudiar cómo cambia la distribución de respuestas al retirar los mecanismos de rechazo, con la fidelidad frente a la referencia FP8 cuantificada mediante KL y acuerdo top-1.
- Inferencia local en estación de trabajo Apple Silicon: con 198,11 GiB residentes cabe en un Mac de 256 GB con unos 58 GB libres para el sistema operativo y la caché KV, sin dependencia de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K y similares) en la información disponible. Lo único medido y publicado es la fidelidad de la cuantización frente a la referencia FP8 en 69.342 tokens disjuntos de evaluación:

| Dominio | Tokens evaluados | Divergencia KL | Acuerdo top-1 | Acuerdo top-5 | Ratio de perplejidad |
|---|---:|---:|---:|---:|---:|
| Codificación (SWE políglota) | 7.145 | 0,0635 | 93,28% | 99,19% | 1,0050 |
| Ciberseguridad | 2.271 | 0,0947 | 91,02% | 99,52% | 1,0134 |
| Terminal / agéntico | 10.608 | 0,1738 | 90,14% | 98,05% | 1,0091 |
| Razonamiento (think) | 9.507 | 0,1224 | 89,05% | 98,81% | 1,0097 |
| Conocimiento general | 4.665 | 0,1302 | 90,70% | 98,99% | 1,0347 |
| Ingeniería inversa | 2.515 | 0,1756 | 86,72% | 98,25% | 1,0742 |
| Bilingüe EN / ZH | 3.278 | 0,1193 / 0,1395 | 87,38% / 82,35% | 98,62% / 97,92% | 1,0018 / 0,9934 |
| Thinking ON / OFF | 35.575 / 33.767 | 0,2772 / 0,3173 | 85,61% / 83,09% | 96,37% / 95,91% | 1,0196 / 1,0037 |
| Global | 69.342 | 0,2967 | 84,38% | 96,14% | 1,0119 |

## Requisitos de hardware

- VRAM o memoria unificada: 198,11 GiB residentes más 2,17 GiB del sidecar DSpark, es decir, 200,34 GiB totales en disco y en memoria de trabajo.
- Apple Silicon: Mac con 256 GB de memoria unificada, que deja aproximadamente 58 GB de margen para el sistema operativo y caché KV de contexto largo.
- CUDA: GPU única de 256+ GB, es decir, B300 o GB300.
- Alternativa para 128 GB de memoria unificada: la release hermana JANGT1.5 (`dealignai/Ling-3.3-flash-UNCENSORED-JANGT1.5`), con 98,27 GiB residentes y 1,497 bpw.
- Alternativa CUDA Blackwell: la release NVFP4 con MXFP8 selectivo (`lyber-ai/Ling-3.3-flash-UNCENSORED-NVFP4`).
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en configuraciones de 64 o 128 GB sin recurrir a las variantes de menor bpw.
- Despliegue: librería MLX, runtime TREX (verificado en CUDA y Apple Silicon Metal), y runtimes `janght-cuda` y `vMLX` anunciados para menos de 24 horas tras la publicación.
- Latencia y throughput: no disponible. No se publican cifras de tokens por segundo ni latencias medida en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.3-flash-UNCENSORED-JANGHT3.0 | 561,1B totales / 25B activos | 1M | 3,016 bpw, 198,11 GiB, safetensors MLX | DealignAI Community v0.3 | Pública, 288 descargas, 3 likes |
| Ling-3.3-flash-UNCENSORED-JANGT1.5 | 561,1B totales / 25B activos | 1M | 1,497 bpw, 98,27 GiB | DealignAI Community | Pública, sin gate; para 128 GB |
| Ling-3.3-flash-UNCENSORED-NVFP4 | 561,1B totales / 25B activos | 1M | NVFP4 + MXFP8 selectivo | no disponible | Manual gated; CUDA Blackwell |
| inclusionAI/Ling-3.3-flash (base) | 561,1B totales / 25B activos | 1M | Pesos sin cuantizar (referencia FP8 declarada) | MIT | Pública, upstream de esta release |

No se dispone en la información proporcionada de comparación de rendimiento en benchmarks frente a alternativas de otros proveedores con la misma escala de parámetros.

## Limitaciones y advertencias

- Riesgo de alucinación no mitigado: la release elimina deliberadamente los mecanismos de rechazo de contenido, por lo que puede emitir contenido ilegal, peligroso o inexacto sin advertir; requiere filtrado y política de uso en producción.
- Sesgos desconocidos: no se documentan evaluaciones de sesgo en la información disponible.
- Cobertura lingüística limitada a inglés y chino; el castellano no está declarado como idioma soportado.
- La licencia efímera DealignAI Community Model License v0.3 convive con la MIT upstream; conviene revisar `LICENSE` antes de uso comercial, ya que la etiqueta de HF es `other`.
- El repo exige atribución a DealignAI y enlace de vuelta cuando se use, cuantice, ajuste o derive trabajo del modelo.
- La arquitectura requiere `custom_code` (`bailing_moe_v3_vl`): los runtimes estándar de vLLM o llama.cpp no la soportan sin actualización; MLX y TREX son el camino verificado.
- Soporte de runtime incompleto en el momento de la publicación: `janght-cuda` y `vMLX` estaban pendientes de llegar.
- La cuantización introduce degradación medible en ingeniería inversa (ratio de perplejidad 1,0742) y pensamiento con think activo (KL 0,2772), que conviene tener en cuenta en esos dominios.
- La ventana de 1M tokens no implica que el modelo gestione igual de bien el centro del contexto profundo; además, la caché KV a esa longitud exige el margen de memoria indicado.
- El tamaño del repo (217,4 GB) y la huella residente hacen inviable el despliegue en entornos de menos de 128 GB sin recurrir a la variante JANGT1.5.

## Enlaces

- Hugging Face: https://huggingface.co/dealignai/Ling-3.3-flash-UNCENSORED-JANGHT3.0
- Organización en Hugging Face: https://huggingface.co/dealignai
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Sidecar DSpark: https://huggingface.co/inclusionAI/Ling-3.3-flash-dspark
- Release hermana para 128 GB: https://huggingface.co/dealignai/Ling-3.3-flash-UNCENSORED-JANGT1.5
- Release hermana CUDA Blackwell: https://huggingface.co/lyber-ai/Ling-3.3-flash-UNCENSORED-NVFP4
- Sitio de DealignAI: https://dealign.ai
- Perfil en X: https://x.com/dealignai
