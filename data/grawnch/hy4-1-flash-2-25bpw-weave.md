# Grawnch/Hy4.1-Flash-2.25bpw-Weave

## Resumen

Hy4.1-Flash-2.25bpw-Weave es un checkpoint cuantizado a 2,25 bits por peso (bpw) del modelo multimodal tencent/Hy4.1-flash, publicado por el usuario Grawnch bajo el runtime propio weave-runtime. Se trata de una cuantización agresiva de tipo QTIP-V3 (WV-v8.1) diseñada para reducir la huella de memoria de un modelo de 220,26B parámetros totales hasta unos 45,71 GiB de pesos en GPU, manteniendo la fidelidad frente al modelo BF16 original mediante una columna vertebral en SWZ8_G32.

El paquete incluye además la memoria N-gram Engram en host (33,19 GiB en formato Q4_G32, sin consumo de VRAM), el codificador visual SigLIP2-SO400M para entradas imagen-texto y un draftador especulativo paralelo DFly2.1 de 5 capas. La huella total empaquetada del repositorio es de 81,03 GiB repartidos en 49 shards safetensors.

Es relevante para desarrolladores que necesitan servir un modelo multimodal de gran tamaño (MoE latente de 256 expertos, top-8) en hardware limitado, ya sea en configuraciones multi-GPU o con offload dinámico a CPU/RAM, y con decodificación especulativa integrada sin configuración adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con backbone MoE latente (42 capas, 4 streams iHC, atención híbrida Gated-MLA/DSA/SWA-512, 1536 latentes, 256 expertos) + encoder visión SigLIP2-SO400M de 27 capas + tablas de memoria N-gram Engram + draftador especulativo DFly2.1 |
| Parametros totales | 220,26B (156,90B backbone GPU + 63,36B tablas Engram) |
| Parametros activos | No disponible (top-8 de 256 expertos enrutados; no se indica el total activo) |
| Longitud de contexto | 32.768 tokens por defecto; hasta 67.584–131.072 tokens con `--kv-offload ram` (sin crecimiento de KV en VRAM) |
| Tipos de cuantizacion | QTIP-V3 2,25 bpw (trellis con rotación Hadamard, cb_mode=2, L=16) en expertos enrutados; SWZ8_G32 (8 bits, Cholesky-GPTQ) en columna vertebral; Q4_G32 4,50 bpw en Engram; BF16 en embeddings de tokens |
| Idiomas soportados | No disponible (la evaluación incluye inglés, chino, japonés, alemán, español y francés, pero no hay lista oficial de idiomas) |
| Licencia | other (heredada de tencent/Hy4.1-flash; condiciones no detalladas en la información disponible) |
| Formato de pesos | safetensors (49 shards); runtime weave-runtime / wv-serve |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4.1-flash combina un backbone de 42 capas con 4 streams iHC, atención híbrida que mezcla Gated-MLA, DSA y ventana deslizante SWA-512, y un MoE latente con 1536 latentes y 256 expertos (top-8). A esto se añaden 63,36B parámetros en tablas Engram de memoria N-gram (capas L01, L11, L21 y L31) que residen en RAM del host y se acceden por mmap/UVA sin ocupar VRAM, y un encoder visual SigLIP2-SO400M de 27 capas con 3D MRoPE.

La cuantización de Grawnch aplica QTIP-V3 a los expertos enrutados (38,96 GiB) y mantiene en precisión SWZ8_G32 (6,75 GiB) la columna vertebral crítica: atención Gated-MLA, FFN densa de L00, routed_expert_down/up, shared_experts, lm_head, el ViT SigLIP2 y el draftador. El proceso de optimización pasó por una etapa PTQ inicial y una etapa Stage 2A con Basin-Scaled R1 STE que redujo la KLD un 31,4% antes de llegar al checkpoint final `polish_best`. No se detalla la composición del dataset de entrenamiento del modelo base ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multimodal (pipeline image-text-to-text, VQA verificado).
- Procesamiento de código en Python, Rust, C++/CUDA, TypeScript, Go y SQL.
- Razonamiento matemático y simbólico.
- Soporte de JSON tool-calling y flujos agénticos (evaluado en `json_toolcall`).
- Capacidad multilingüe (inglés, chino, japonés, alemán, español, francés evaluados).
- Decodificación especulativa nativa con draftador DFly2.1 (7 tokens draft por ronda, fusión `fuse012`, corrección de logits y cabeza de confianza).
- Memoria N-gram Engram fuera de GPU para extender contexto sin coste de VRAM.
- Atención con ventana deslizante a 512 tokens y seguimiento de índices para contexto largo.

## Casos de uso

- Atención al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imágenes adjuntas y contexto de hasta 32K tokens, aprovechando el ViT con carga perezosa (0 MiB de VRAM en peticiones solo texto).
- Generación de código en producción: soporta tool calling vía JSON (`json_toolcall` con Top-1 del 70,33% frente al BF16) y puede integrarse en pipelines de CI/CD para revisión de Python, Rust, C++ y SQL.
- Asistente de sistemas y depuración CUDA: la fidelidad en código C++/CUDA (KLD 0,197) y Rust (KLD 0,127) lo hace adecuado para herramientas de asistencia técnica en entornos de bajo presupuesto de memoria.
- Razonamiento matemático asistido: con PPL 8,44 en el dominio `math_reasoning`, sirve para tutores o validadores simbólicos en contextos de 32K.
- Despliegue en hardware consumer con offload: con 16–28 GB de VRAM en una o dos GPUs, el runtime streams expertos a CPU/RAM, habilitando prototipos multimodales en estaciones de trabajo sin A100/H100.
- Servicio con contexto ultra-largo (67K–131K tokens): usando `--kv-offload ram`, el modelo mantiene KV en RAM para aplicaciones de lectura de documentos extensos o análisis de repositorios.
- Fine-tuning o evaluación comparativa de cuantizaciones: el checkpoint sirve como referencia de cuantización 2,25 bpw para estudios de KLD frente al modelo BF16.

## Benchmarks y rendimiento

Evaluación de fidelidad frente a tencent/Hy4.1-flash BF16 sobre 40.920 posiciones blind held-out (10 dominios × 4.092):

| Etapa | ALL-10 KLD (Δ vs PTQ) | CORE-4 KLD | OOD-6 KLD | json_toolcall KLD (Δ) | ALL-10 PPL | Top-1 | Top-5 | VQA |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Raw WV-v8.1 PTQ | 0,469568 (—) | 0,476666 | 0,464836 | 1,502752 (—) | 9,9076 | 82,71% | 95,89% | PASS |
| Stage 2A Basin-Scaled R1 STE | 0,322088 (−31,41%) | 0,321916 | 0,322202 | 1,015125 (−32,45%) | 7,4932 | 83,31% | 96,48% | PASS |
| Final (polish_best) | 0,321252 (−31,59%) | 0,315991 | 0,324758 | 0,962996 (−35,92%) | 7,6456 | 83,27% | 96,53% | PASS |

Desglose por dominio (polish_best):

| Dominio | Split | KLD media | KLD mediana | Top-1 | Top-5 | PPL |
|---|---:|---:|---:|---:|---:|---:|
| wt2_test | CORE-4 | 0,363067 | 0,088653 | 79,03% | 96,55% | 19,5922 |
| c4_val | CORE-4 | 0,298060 | 0,106975 | 77,69% | 96,99% | 25,5470 |
| math_reasoning | CORE-4 | 0,417545 | 0,035747 | 82,11% | 95,89% | 8,4360 |
| code_python | CORE-4 | 0,185292 | 0,004855 | 86,83% | 95,94% | 3,7010 |
| zh_prose | OOD-6 | 0,443784 | 0,117842 | 77,54% | 96,70% | 20,3786 |
| multilang_prose | OOD-6 | 0,163646 | 0,020980 | 86,71% | 98,80% | 6,2941 |
| rust_code | OOD-6 | 0,127223 | 0,006797 | 89,47% | 99,12% | 3,0128 |
| cpp_code | OOD-6 | 0,196967 | 0,007429 | 88,00% | 98,05% | 3,4594 |
| ts_sql_code | OOD-6 | 0,053935 | 0,000288 | 94,94% | 99,49% | 1,8018 |
| json_toolcall | OOD-6 | 0,962996 | 0,169683 | 70,33% | 87,78% | 18,1322 |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: 45,71 GiB de pesos en GPU (38,96 GiB expertos + 6,75 GiB espina dorsal + 0,63 GiB ViT bajo demanda), más KV cache; los embeddings de tokens (0,69 GiB BF16) residen en RAM del host y Engram consume 33,19 GiB de RAM adicional sin VRAM.
- GPU recomendadas: configuraciones multi-GPU para carga completa (p. ej., 2×A100/H100 80 GB); en una sola GPU de 48–80 GB el modelo entra en VRAM con `--max-seq` reducido.
- Consumer GPU: con `--peer-devices auto` se habilita streaming de expertos desde CPU/RAM en configuraciones de 16–28 GB en una o dos GPUs; no cabe entero en ninguna consumer GPU.
- Opciones de despliegue: `wv-serve` (runtime weave-runtime) con autodescubrimiento de DFly2.1 y Engram Q4_G32; no se anuncia soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles; la decodificación especulativa DFly2.1 (W=7 tokens draft por ronda) está integrada para acelerar la generación, pero no se publican cifras medidas.

## Comparativa con modelos similares

No disponible: no se han encontrado modelos comparables de 220B multimodales cuantizados a 2,25 bpw en la información proporcionada. Como referencia interna, el checkpoint es comparable a tencent/Hy4.1-flash BF16 (su modelo base) en calidad: ALL-10 KLD de 0,3213 y Top-1 de 83,27% frente a la referencia BF16, con una reducción de memoria sustancial, pero no hay cifras de otros modelos en la documentación.

## Limitaciones y advertencias

- El parámetro activo del MoE (top-8 de 256 expertos sobre 1536 latentes) no está especificado, lo que dificulta estimar coste de inferencia sin medir.
- Idiomas soportados no documentados oficialmente; las evaluaciones cubren seis idiomas, pero no hay garantía para otros.
- Licencia `other` heredada del modelo base: hay que revisar los términos de tencent/Hy4.1-flash antes de uso comercial y redistribución.
- Riesgo de alucinación típico de modelos generativos; la cuantización introduce deriva adicional (KLD media 0,32), especialmente en dominios fuera de distribución como `json_toolcall` (KLD 0,963), menos fiable que código o prosa.
- Requiere el runtime weave-runtime (`wv-serve`) y binarios `Grawnch/wv-runtime-binaries`; no es compatible con ecosistemas estándar como vLLM, llama.cpp u Ollama.
- El checkpoint depende de offload a RAM para Engram (33,19 GiB) y embeddings (0,69 GiB); los hosts con poca RAM o sin UVA/mmap podrían no alcanzar los modos de contexto largo anunciados.
- Los tags `sm120` y `weave` sugieren requisitos específicos de GPU/runtime; la compatibilidad con arquitecturas anteriores no está documentada.

## Enlaces

- Hugging Face: https://huggingface.co/Grawnch/Hy4.1-Flash-2.25bpw-Weave
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Binarios del runtime: https://huggingface.co/Grawnch/wv-runtime-binaries
