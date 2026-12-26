# dealignai/Ling-3.3-flash-UNCENSORED-JANGHT3.0

## Resumen

Ling-3.3-flash-UNCENSORED-JANGHT3.0 es una cuantización de pesos de `inclusionAI/Ling-3.3-flash` publicada por DealignAI, pensada para ejecutar un modelo MoE de 561.100 millones de parámetros (25.000 millones activos) en Macs de memoria unificada de 256 GB y en GPUs CUDA a partir de 256 GB (B300/GB300). El modelo base es multimodal de visión-lenguaje (pipeline `image-text-to-text`) con contexto nativo de 1 millón de tokens y soporte de razonamiento y tool calling.

La particularidad de esta release es la asignación dinámica de precisión: 100 % de las proyecciones de atención, indexadores dispersos, capas densas, expertos compartidos, embeddings y `lm_head` en MLX affine de 8 bits; routers y las proyecciones `kv_b_proj` CSA en BF16 sin pérdida; y los expertos enrutados repartidos entre `JANGH` de 4 bits y `JANGT` (trellis de Viterbi con Hessiano completo) a 2,0/2,5/3,0 bpw. El resultado son 3,016 bits por peso y 198,11 GiB residentes en 41 shards safetensors alineados a páginas APFS de 16 KiB, más un sidecar DSpark de 2,17 GiB.

Es relevante como ejemplo de cuantización por capas con validación estricta: el autor publica métricas de fidelidad sobre 69.342 tokens fuera de muestra frente a una referencia FP8 (KL 0,2967 global, acuerdo top-1 del 84,38 %). El modelo es una derivación comunitaria con licencia propia, no una release oficial de inclusionAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `BailingMoeV3VLForConditionalGeneration`: MoE multimodal, 72 capas (63 de atención lineal KDA + 9 MLA completa CSA), 4 capas densas (L0-L3), 68 capas MoE |
| Parametros totales | 561.100 millones (modelo base); esta cuantización mantiene la misma topología |
| Parametros activos | 25.000 millones |
| Longitud de contexto | 1.000.000 tokens (contexto nativo de 1M)` |
| Tipos de cuantizacion | 3,016 bpw efectivos: 8-bit MLX affine (grupo 64) en atención, indexadores, MLPs densos, expertos compartidos, embeddings, `lm_head` y alineador de visión; 6-bit affine en el codificador de visión; BF16 sin pérdida en `kv_b_proj` CSA, routers MoE, normas y parámetros de decaimiento/conv KDA; expertos enrutados en `JANGH` 4-bit (H32, GPTQ) y `JANGT` trellis (H128, Viterbi con Hessiano completo) a 2,0/2,5/3,0 bpw |
| Idiomas soportados | Ingles y chino (`en`, `zh`) |
| Licencia | DealignAI Community Model License v0.3 (sin gating) con la licencia MIT original conservada en `LICENSE.upstream` |
| Formato de pesos | Safetensors (41 shards alineados a 16 KiB APFS) + sidecar DSpark; librería MLX |

## Arquitectura y entrenamiento

El modelo base `inclusionAI/Ling-3.3-flash` combina capas de atención lineal KDA (63 de las 72) con 9 capas de MLA completa basadas en CSA, y sustituye la MLP de 68 capas por MoE con 512 expertos enrutados, top-8 más 1 experto compartido. Las 4 primeras capas son densas. Al ser multimodal, incorpora un codificador de visión y un alineador proyectivo que esta cuantización mantiene en 6 bits y 8 bits respectivamente. El sidecar `Ling-3.3-flash-dspark` añade decodificación especulativa tipo DSpark empaquetada en el directorio `dspark/`.

El trabajo de cuantización se calibró con estadísticas de Hessiano completo por experto (`H_gu`, `H_dn`) sobre un corpus multi-dominio de 2,71 millones de tokens y 80 imágenes, que cubre ingeniería de software políglota, ingeniería inversa, ciberseguridad, flujos de terminal/agentes, documentos de contexto largo, matemáticas y razonamiento (con etiquetas think activadas y desactivadas) y entradas de visión-lenguaje. Las capas de mayor sensibilidad (CSA y proyecciones `down_proj` fronterizas, 30 bloques) reciben `JANGH` 4-bit; el resto de expertos enrutados usan el trellis `JANGT` con columnas atípicas sincronizadas y escalado por columna de `down_proj`. No se han publicado detalles sobre RLHF o DPO del modelo base en la información disponible.

## Capacidades

- Generación de texto y razonamiento con modo thinking activable (etiquetas think), también en modo thinking desactivado.
- Codificación políglota e ingeniería de software, según los dominios de calibración empleados.
- Tool calling y function calling nativos (prefijo de herramientas `ling3`).
- Visión-lenguaje: comprensión de imagen y texto enrutada por el pipeline `image-text-to-text`, con el módulo de visión cargado.
- Entrada de vídeo cargada en el runtime, según la model card.
- Razonamiento multi-paso y uso en flujos agénticos (terminal, agentes con herramientas).
- Contexto nativo de 1 millón de tokens para documentos largos y conversaciones extensas.
- Multilingüe limitado a inglés y chino.

## Casos de uso

- Asistentes agénticos en terminal: el modelo soporta tool calling y flujos multi-paso, y la calibración incluyó 10.608 tokens de dominio terminal/agéntico, lo que lo hace adecuado para agentes que ejecutan comandos y planifican tareas.
- Análisis de documentos largos (hasta 1M de tokens): revisión de repositorios completos, expedientes legislativos o informes extensos sin troceado agresivo.
- Revisión y generación de código en pipelines de CI: la especialización en software políglota y el buen comportamiento en coding (KL 0,0635, acuerdo top-1 del 93,28 % frente a FP8) permiten tareas de refactorización y generación de tests.
- Análisis de imágenes en bucle de trabajo: entrada de capturas, diagramas o fotografías para diagnóstico y extracción estructurada con visión y texto en un mismo prompt.
- Investigación en ciberseguridad y análisis de binarios: los dominios de ciberseguridad y reverse engineering están presentes en la calibración, orientado a lectura de salidas de herramientas y resúmenes técnicos.
- Razonamiento asistido con trazas explícitas: el modo thinking permite generar cadenas de razonamiento auditables para tareas matemáticas o de planificación.
- Experimentación local con modelos MoE de gran escala en Apple Silicon de 256 GB, sin depender de infraestructura en la nube.
- Evaluación de técnicas de cuantización terciaria (trellis) y comparativas de fidelidad KL en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de fidelidad de cuantización sobre 69.342 tokens fuera de muestra frente a la referencia FP8:

| Dominio | Tokens | Divergencia KL | Acuerdo top-1 | Acuerdo top-5 | Ratio PPL |
|---|---:|---:|---:|---:|---:|
| Codigo (SWE poliglota) | 7.145 | 0,0635 | 93,28 % | 99,19 % | 1,0050 |
| Ciberseguridad | 2.271 | 0,0947 | 91,02 % | 99,52 % | 1,0134 |
| Terminal / agentico | 10.608 | 0,1738 | 90,14 % | 98,05 % | 1,0091 |
| Razonamiento (think) | 9.507 | 0,1224 | 89,05 % | 98,81 % | 1,0097 |
| Conocimiento general | 4.665 | 0,1302 | 90,70 % | 98,99 % | 1,0347 |
| Ingenieria inversa | 2.515 | 0,1756 | 86,72 % | 98,25 % | 1,0742 |
| Bilingue EN / ZH | 3.278 | 0,1193 / 0,1395 | 87,38 % / 82,35 % | 98,62 % / 97,92 % | 1,0018 / 0,9934 |
| Thinking ON / OFF | 35.575 / 33.767 | 0,2772 / 0,3173 | 85,61 % / 83,09 % | 96,37 % / 95,91 % | 1,0196 / 1,0037 |
| Global | 69.342 | 0,2967 | 84,38 % | 96,14 % | 1,0119 |

## Requisitos de hardware

- VRAM/memoria unificada: 198,11 GiB residentes, 200,34 GiB incluyendo el sidecar DSpark de 2,17 GiB: son 41 shards safetensors.
- Mac recomendados: Apple Silicon con 256 GB de memoria unificada, con unos 58 GB de margen para el sistema operativo y la caché KV de contexto largo.
- GPU CUDA: un solo acelerador de 256 GB o más, como B300 o GB300. Las librerías `janght-cuda` y `vMlx` con soporte completo de `bailing_moe_v3_vl` estaban en preparación (24 h) en el momento de la publicación; esta variante está verificada en `TREX` tanto en CUDA como en Metal.
- No cabe en GPU de consumo (RTX 4090, 24 GB): haría falta un esquema de cuantización mucho más agresivo.
- Alternativas del mismo autor: `Ling-3.3-flash-UNCENSORED-JANGT1.5` (1,497 bpw, 98,27 GiB residentes) para Mac de 128 GB y `Ling-3.3-flash-UNCENSORED-NVFP4` (NVFP4 + MXFP8 selectivo) para Blackwell CUDA.
- Despliegue: MLX en Apple Silicon (vMLX) y TREX; llama.cpp, vLLM, Ollama y TGI no figuran como soportados en esta release.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros (total / activos) | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.3-flash-UNCENSORED-JANGHT3.0 (esta) | 561,1 B / 25 B | 1 M | MLX safetensors, 3,016 bpw, 198,11 GiB | DealignAI Community v0.3 | Hugging Face, sin gating |
| Ling-3.3-flash-UNCENSORED-JANGT1.5 | 561,1 B / 25 B | 1 M | MLX safetensors, 1,497 bpw, 98,27 GiB | DealignAI Community | Hugging Face, sin gating |
| Ling-3.3-flash-UNCENSORED-NVFP4 | 561,1 B / 25 B | 1 M | NVFP4 + MXFP8 selectivo | no disponible en la informacion | Hugging Face, gated manual |
| inclusionAI/Ling-3.3-flash (base) | 561,1 B / 25 B | 1 M | Pesos oficiales del autor original | MIT (upstream) | Hugging Face |

No hay modelos de terceros comparables en la información disponible. El rendimiento comparativo de tareas no se ha publicado, por lo que la comparativa se limita a especificaciones, huella y licencia.

## Limitaciones y advertencias

- La licencia DealignAI Community Model License v0.3 es distinta de la licencia MIT de los pesos originales; hay que revisar los términos de uso comercial antes de desplegar en producción.
- El autor pide atribución explícita a DealignAI con enlace a este repositorio cuando se use el modelo, se cuantice, se afine o se extraigan derivados.
- Es una release de un tercero con pesos modificados y sin verificación del recuento de parámetros; la fidelidad mostrada es frente a FP8 y no frente a BF16.
- Riesgo de alucinación: el comportamiento de la cuantización en dominios no cubiertos por la calibración es desconocido, y el dominio de ingeniería inversa muestra el mayor degradado (acuerdo top-1 del 86,72 %).
- Erratas de contexto: el modelo anuncia 1M de tokens, pero la gestión de caché KV en Apple Silicon con 58 GB de margen puede limitar la longitud efectiva a longitudes muy altas.
- Idiomas: solo inglés y chino; no hay soporte declarado de español.
- El modelo está marcado como "uncensored": no hay evaluación de seguridad publicada, por lo que conviene añadir filtros de salida en entornos expuestos a usuarios.
- El soporte de CUDA no estaba completado al publicarse: `janght-cuda` y `vMlx` con `bailing_moe_v3_vl` estaban anunciadas para las 24 horas siguientes, lo que añade incertidumbre para despliegues en GPU.
- Requiere 256 GB de memoria: no es viable en portátiles ni estaciones de trabajo convencionales sin recurrir a cuantizaciones más pequeñas.

## Enlaces

- Modelo: https://huggingface.co/dealignai/Ling-3.3-flash-UNCENSORED-JANGHT3.0
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Modelo base (DSpark): https://huggingface.co/inclusionAI/Ling-3.3-flash-dspark
- Release para 128 GB: https://huggingface.co/dealignai/Ling-3.3-flash-UNCENSORED-JANGT1.5
- Release NVFP4 para Blackwell: https://huggingface.co/lyber-ai/Ling-3.3-flash-UNCENSORED-NVFP4
- Web del autor: https://dealign.ai
- X del autor: https://x.com/dealignai
