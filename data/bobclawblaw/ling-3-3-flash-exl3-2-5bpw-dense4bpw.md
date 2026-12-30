# BobClawblaw/Ling-3.3-flash-EXL3-2.5bpw-dense4bpw

## Resumen

Ling-3.3-flash EXL3 2.5 bpw dense 4 bpw (`mul1`) es un checkpoint cuantizado del modelo multimodal `inclusionAI/Ling-3.3-flash`, publicado por el usuario BobClawblaw. El modelo base es un MoE híbrido de 550B parámetros totales con torre de visión Qwen3-MoE-ViT, arquitectura KDA + MLA + BailingCSAIndexer y 512 expertos por capa, bajo licencia MIT.

La aportación de este repositorio es una cuantización EXL3 mixta: los expertos enrutados (104.448 proyecciones, capas 4 a 71) se cuantizan a 2,5 bits por peso y el backbone denso (621 proyecciones lineales, capas 0 a 71: FFN denso, expertos compartidos, KDA y MLA) a 4,0 bits por peso con el codebook `mul1`. El resultado es un único checkpoint de 171,26 GiB (142 shards safetensors) que se reduce en 6,86 GiB respecto a la variante con backbone en FP8. Router gates, embeddings, `lm_head`, BailingCSAIndexer y la torre de visión se mantienen en BF16 sin pérdida.

Es relevante porque permite ejecutar un modelo de clase 550B con contexto de 1M tokens en hardware de memoria unificada (una Apple M5 Ultra de 512 GB) o en dos DGX Spark de 128 GB con TP=2 sobre RoCE, combinado con el drafter oficial DSpark para decodificación especulativa. Los datos de rendimiento publicados son de un harness interno del autor y no de benchmarks académicos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida KDA + MLA + BailingCSAIndexer, 512 expertos por capa, torre de visión Qwen3-MoE-ViT (`bailing_moe_v3_vl`) |
| Parámetros totales | 550B (modelo base); parámetros activos: no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M, Apple M5 Ultra); 262.144 tokens (256K, 2x DGX Spark) |
| Tipos de cuantización | EXL3 `mul1`: 2,5 bpw en expertos enrutados, 4,0 bpw en backbone denso; tensores críticos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (142 shards, 159 archivos de pesos y configuración, 171,26 GiB en disco) |

## Arquitectura y entrenamiento

El modelo base combina atención MLA, capas KDA y un indexador BailingCSAIndexer dentro de una arquitectura MoE con 512 expertos por capa en las capas 4 a 71. El codificador visual es una torre Qwen3-MoE-ViT (`1,77 GiB` en el despliegue medido) y el pipeline es `image-text-to-text`. La cuantización EXL3 se aplica de forma diferenciada: 104.448 proyecciones de expertos enrutados a 2,5 bpw y 621 proyecciones densas (FFN de las capas 0 a 3, expertos compartidos de 4 a 71, proyecciones KDA `q/k/v/f/g/o` y MLA `q_a/q_b/dense`) a 4,0 bpw. El resto de tensores se conserva en BF16 sin pérdida.

No se dispone de datos del entrenamiento original en la información proporcionada: número de tokens, composición del dataset y métodos de alineación (RLHF, DPO) no están documentados. El árbol nativo de decodificación es el drafter BF16 DSpark (`inclusionAI/Ling-3.3-flash-dspark`), con motor propio TensorFold y ramas específicas para Metal y CUDA. Los pesos están fijados a la revisión SHA `d312456a8629be566fd4ba0fae84ca1387d8c9fe` y el checkpoint se deriva del FP8 sin pérdida de `inclusionAI/Ling-3.3-flash` (commit `dc830a57e4d0`).

## Capacidades

- Generación de texto conversacional y razonamiento de múltiples pasos con ventanas de hasta 1M tokens.
- Entrada multimodal de imagen y texto (`image-text-to-text`) mediante torre Qwen3-MoE-ViT.
- Decodificación especulativa con el drafter oficial DSpark, con mejora medida de 2,30x en tokens por segundo.
- Cuantización mixta que preserva en BF16 los tensores sensibles (router, embeddings, `lm_head`, indexador).
- Despliegue unificado en Apple Silicon (Metal 4 NAX) y CUDA SM12.1 con paralelismo tensorial TP=2 sobre RDMA RoCE.
- Soporte de tool calling, function calling, capacidades de agente y multilingüismo: no disponibles en la documentación del repositorio.

## Casos de uso

- Residencia de modelos de clase 550B en infraestructura compacta: el tamaño de 171,26 GiB permite cargar el checkpoint en una única Apple M5 Ultra de 512 GB o en dos DGX Spark de 128 GB con 97,68 GiB por rango, evitando clusters GPU tradicionales.
- Análisis de documentos de gran volumen: el contexto de 1M tokens en M5 Ultra y de 256K en DGX Spark habilita procesar libros técnicos, expedientes o bases de código completas en una sola pasada sin troceado.
- Asistentes multimodales: al conservar la torre de visión Qwen3-MoE-ViT, admite preguntas sobre capturas, diagramas y documentos escaneados en flujos de atención al usuario.
- Generación y revisión de código: la puntuación de decodificación especulativa medida es de 56,8 tok/s en código, útil para autocompletado y refactorización interactiva en entornos de desarrollo.
- Evaluación de cuantizaciones en investigación: el repositorio compara esta cuantización EXL3 mixta con el baseline FP8 sin pérdida y con la variante FITQ 2.0, lo que sirve para analizar el compromiso memoria-calidad antes de fijar una elección en producción.
- Despliegue especulativo de baja latencia: con DSpark se alcanzan 53,2 tok/s globales (67,1 en salida estructurada, 47,4 en listas y 41,5 en prosa) frente a 23,1 tok/s sin drafter, adecuado para agentes que hacen muchas llamadas cortas.
- Prototipado web y 3D en local: el autor publica demos WebGL2, juegos 3D y vóxeles que consumen el modelo en el equipo, aprovechables para pruebas de concepto sin servicio externo.

## Benchmarks y rendimiento

| Métrica | 1x M5 Ultra 512 GB (Metal 4, 1M) | 2x DGX Spark 128 GB (CUDA TP=2, 256K) | FP8 sin pérdida + DSpark (2x M5 Ultra RDMA, 1M) |
|---|---|---|---|
| Memoria | 171,26 GiB en disco, 1,77 GiB ViT | 97,68 GiB/rango, 2,8 GiB libres | 2x 512 GB TB5 RDMA |
| Contexto | 1.048.576 | 262.144 | 1.048.576 |
| Carga | no disponible | 272,5 s | no disponible |
| Decodificación especulativa (DSpark) | 53,2 tok/s (2,30x frente a 23,1 tok/s sin drafter) | no disponible | no disponible |
| Por tipo de salida | 67,1 estructurada, 56,8 código, 47,4 listas, 41,5 prosa | no disponible | no disponible |
| Exactitud de especulación | 4/4 EXACT, 3,30 (valor truncado en el README) | no disponible | no disponible |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K u otros) en la información disponible; la tabla recoge únicamente las mediciones de cualificación del harness del autor.

## Requisitos de hardware

- VRAM o memoria unificada: 171,26 GiB de disco; residencia de 97,68 GiB por rango en dos DGX Spark con TP=2 tras reservar 12,2 GiB y 2,8 GiB de margen.
- GPU soportadas: Apple M5 Ultra de 512 GB con Metal 4 NAX (contexto 1M) y 2x NVIDIA DGX Spark de 128 GB con CUDA SM12.1 y RoCE 200 GbE (contexto 256K).
- GPU de consumo: no cabe en ninguna GPU de consumo (el checkpoint supera los 171 GiB); el README está dirigido a memoria unificada de Apple Silicon y a DGX Spark.
- Despliegue: motor TensorFold con ramas `feat/ling33-dense4-metal` y `feat/ling33-dense4-cuda`; vLLM, llama.cpp, Ollama o TGI no aparecen como soportados en la documentación.
- Latencia y rendimiento: 53,2 tok/s con DSpark en M5 Ultra (2,30x sobre inferencia plana); tiempo de carga de 272,5 s en DGX Spark; throughput adicional no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.3-flash EXL3 2,5 bpw + 4 bpw denso (este) | 550B base, activos no disponibles | 1M / 256K | EXL3 `mul1` mixta, 171,26 GiB | MIT | Hugging Face, TensorFold |
| Ling-3.3-flash FP8 sin pérdida + DSpark | 550B base, activos no disponibles | 1M | FP8 sin pérdida | MIT | Hub oficial inclusionAI, reportes públicos |
| Ling-3.3-flash EXL3 2,5 bpw + backbone FP8 (`mul1`) | 550B base, activos no disponibles | no disponible | EXL3 2,5 bpw, 178,12 GiB | MIT | Hugging Face, mismo autor |
| Ling-3.3-flash FITQ 2,0 2,5 bpw + 4 bpw denso | 550B base, activos no disponibles | no disponible | FITQ 2,0 mixta | MIT | Hugging Face, mismo autor |

Las alternativas son variantes de cuantización del mismo modelo base, por lo que la comparación relevante es tamaño frente a fidelidad numérica; los datos públicos de estas variantes son escasos y no se dispone de métricas comparativas de calidad estandarizadas.

## Limitaciones y advertencias

- No hay resultados de benchmarks estándar que cuantifiquen el impacto de la cuantización a 2,5/4,0 bpw frente a FP8 o BF16; la calidad se respalda solo con la cualificación del harness del autor (4/4 EXACT, 3,30 en el factor de especulación, valor del README truncado).
- La documentación fija la revisión de pesos a un SHA concreto; cambios de shards, configuraciones o del motor TensorFold pueden romper la reproducibilidad de los resultados publicados.
- No se declaran idiomas soportados ni características de seguridad; bajo licencia MIT la responsabilidad de alineamiento, sesgo y alucinaciones recae en quien despliega.
- El despliegue exige motores y ramas específicos del proyecto TensorFold; no hay soporte confirmado en vLLM, llama.cpp, TGI u Ollama, lo que encarece la integración en producción.
- La ventana de contexto máxima depende del hardware: 1M en M5 Ultra y 256K en DGX Spark, con 0 GiB de caché observados en el despliegue DGX; el rendimiento a máxima longitud no está medido.
- El recuento de parámetros activos y el tamaño del repositorio no permiten inferir requisitos de VRAM ni rendimiento por sí solos; hay que guiarse por los datos del README.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BobClawblaw/Ling-3.3-flash-EXL3-2.5bpw-dense4bpw
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Drafter DSpark: https://huggingface.co/inclusionAI/Ling-3.3-flash-dspark
- Variante EXL3 con backbone FP8: https://huggingface.co/BobClawblaw/Ling-3.3-flash-EXL3-2.5bpw-mul1
- Variante FITQ 2,0: https://huggingface.co/BobClawblaw/Ling-3.3-flash-FITQ2-2.5bpw-dense4bpw
- Dossier vivo M5 Ultra: https://recipes.c21r.com/target/ling-33-flash-exl3-2p5bpw-dense4bpw-dspark-m5-ultra-512/20261230-133516-logic/
- Dossier vivo 2x DGX Spark: https://recipes.c21r.com/target/ling-33-flash-exl3-2p5bpw-dense4bpw-dspark-2x-dgx-spark-roce/20261230-160927-logic/
- Baseline oficial FP8: https://recipes.c21r.com/target/ling-33-flash-fp8-2x-m5-ultra-rdma/
- Baseline oficial FP8 + DSpark: https://recipes.c21r.com/target/ling-33-flash-fp8-dspark-2x-m5-ultra-rdma/
- Receta M5 Ultra: https://github.com/cantkow/ling-33-flash-exl3-2p5bpw-m5-ultra
- Receta 2x DGX Spark: https://github.com/cantkow/ling-33-flash-exl3-2p5bpw-2x-dgx-sparks
- Motor TensorFold (rama Metal): https://github.com/cantkow/TensorFold/tree/feat/ling33-dense4-metal
- Motor TensorFold (rama CUDA): https://github.com/cantkow/TensorFold/tree/feat/ling33-dense4-cuda
- Pull request del baseline oficial: https://github.com/ashhart/TensorFold/pull/11922
- Hub del modelo en recipes.c21r.com: https://recipes.c21r.com/models/ling-3-3-flash/
- Demos WebGL2: https://recipes.c21r.com/modalities/demos/
- Demos 3D voxel: https://recipes.c21r.com/modalities/voxel/
- Juegos 3D: https://recipes.c21r.com/modalities/games/
