# aktor-lab/Hy4.1-Flash-EXL3-4.0bpw

## Resumen

Hy4.1-Flash-EXL3-4.0bpw es una cuantización verificada en ExLlamaV3 del modelo multimodal `tencent/Hy4.1-flash` (arquitectura `HYV4FlashForConditionalGeneration`, `hy_v4_flash`), publicada por aktor-lab el 25 de diciembre de 2026. El checkpoint emplea precisión efectiva de 4.1821 bits por peso ("Candidate B") e incluye un drafter DFly2.1 consolidado en EXL3 a 6.0 bpw para decodificación especulativa, junto con cuatro shards BF16 de tablas Engram que permanecen en disco y consumen 0 bytes de VRAM.

El objetivo del checkpoint es habilitar la inferencia del modelo base en GPU Blackwell de 96 GiB (RTX PRO 6000 Blackwell Workstation Edition) y en DGX Spark GB10 de 121 GiB. El stack residente estimado en GPU es de 78.97 GiB e incluye el backbone cuantizado, el drafter DFly2.1 y el vision tower SigLIP2 en BF16. Los pesos se distribuyen en 15 shards (11 EXL3+DFly2.1 del repositorio y 4 BF16 Engram del upstream) que suman 211.705 GB en disco.

Es relevante ahora porque combina cuantización de 4 bits con decodificación especulativa integrada y offloading de tablas Engram a SSD, lo que reduce el requisito de VRAM sin descartar el tower de visión. La model card reporta una reducción del 13.67 % en divergencia KL frente a su base no calibrada de 4.0 bpw.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `HYV4FlashForConditionalGeneration` (`hy_v4_flash`), transformer multimodal con tablas Engram y drafter DFly2.1 |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | EXL3 4.1821 bpw efectivos (Candidate B); drafter DFly2.1 en EXL3 6.0 bpw; vision tower, embeddings, routers y norms en BF16; tablas Engram en BF16 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | other (Tencent Hy License 1.0 según la model card) |
| Formato de pesos | safetensors para ExLlamaV3 (`EXL3`, v1.7.5, `mul1`), 15 shards, 255.098 tensores |

## Arquitectura y entrenamiento

El modelo base es `tencent/Hy4.1-flash`, fijado en la revisión `e08355106a4203e212bc512c809912a28d2509ff`. La cuantización cubre el backbone con EXL3 a 4.1821 bpw efectivos y mantiene en BF16 el vision tower SigLIP2, los embeddings, los routers y las capas de normalización. Se incluye un drafter DFly2.1 consolidado en EXL3 a 6.0 bpw con 45 lineales cuantizadas y 46 tensores BF16, sin pesos de destilación experimentales. Las tablas Engram (capas L1, L11, L21 y L31) se conservan como cuatro shards BF16 indexados directamente en `model.safetensors.index.json`, sin alias ni sidecars.

La model card no documenta datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF o DPO). La innovación destacada del checkpoint es la combinación de cuantización EXL3 de 4 bits con decodificación especulativa DFly2.1 adaptativa y almacenamiento de las tablas Engram en SSD, de forma que solo el backbone, el drafter y el vision tower ocupan VRAM.

## Capacidades

- Generación de texto e inferencia multimodal de imagen y texto (`pipeline_tag: image-text-to-text`).
- Conversación multiturno (etiqueta `conversational`).
- Decodificación especulativa mediante el drafter DFly2.1 incluido en el repositorio.
- Procesamiento visual con vision tower SigLIP2 mantenido en BF16.
- Acceso a tablas Engram en disco (SSD) con 0 B de VRAM.
- Tool calling, agentes, razonamiento matemático y otros idiomas: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia multimodal en estación de trabajo Blackwell: el modelo cabe en una RTX PRO 6000 de 96 GiB con 78.97 GiB de stack residente, permitiendo ejecutar un modelo visión-lenguaje de gran tamaño en hardware local.
- Despliegue en DGX Spark GB10: la model card reporta 33.48 tok/s con DFly2.1 adaptativo y 23.245 tok/s sin él, lo que lo hace viable para prototipos y servicios de baja concurrencia en 121 GiB.
- Decodificación de baja latencia con speculative decoding: el drafter DFly2.1 a 6.0 bpw acelera la generación (140.52 tok/s en RTX PRO 6000 con límite de 256 tokens) para aplicaciones interactivas.
- Procesamiento de documentos con imágenes: el tower SigLIP2 en BF16 permite tareas de image-text-to-text sin pérdida de precisión en la parte visual.
- Evaluación de cuantizaciones: el checkpoint sirve como referencia calibrada (Candidate B) para comparar calidad frente a cuantizaciones de 4.0 bpw no calibradas.
- Investigación en offloading de memoria: las tablas Engram en SSD con indexación directa permiten estudiar arquitecturas con memoria externa en entornos con VRAM limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card solo reporta métricas de calidad de cuantización y velocidad:

| Métrica | Valor |
|---|---|
| Divergencia KL frente a base 4.0 bpw no calibrada | -13.67 % (Candidate B) |
| Decode TP1 en RTX PRO 6000 (cap 256 tokens) | 107.09 → 140.52 tok/s (Hyperflare v1.1) |
| Decode en DGX Spark GB10 con DFly2.1 adaptativo | 23.245 → 33.48 tok/s |

## Requisitos de hardware

- VRAM estimada: 78.97 GiB de stack residente en GPU (backbone EXL3, drafter DFly2.1 a 6.0 bpw y vision tower BF16) más 0 B de VRAM para los cuatro shards Engram en SSD.
- GPU objetivo: NVIDIA RTX PRO 6000 Blackwell Workstation Edition (96 GiB) y NVIDIA DGX Spark GB10 (121 GiB).
- No cabe en GPU de consumo convencionales (RTX 4090 de 24 GiB u similares) según los requisitos declarados.
- Almacenamiento: 84.984 GB (79.147 GiB) para los 11 shards EXL3+DFly2.1 y 126.721 GB (118.018 GiB) para los 4 shards BF16 Engram, con acceso a NVMe SSD.
- Motor de despliegue: ExLlamaV3 (`EXL3`, v1.7.5, `mul1`) y el motor Hyperflare del repositorio companion; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput: hasta 140.52 tok/s en RTX PRO 6000 y 33.48 tok/s en DGX Spark GB10 con DFly2.1 adaptativo.

## Comparativa con modelos similares

| Modelo | Formato | Precisión | VRAM residente | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aktor-lab/Hy4.1-Flash-EXL3-4.0bpw (este) | EXL3 safetensors | 4.1821 bpw + drafter 6.0 bpw | 78.97 GiB | other (Tencent Hy 1.0) | Hugging Face, 56 descargas |
| Base 4.0 bpw no calibrada de aktor-lab | EXL3 | 4.0 bpw | no disponible | other | no disponible |
| tencent/Hy4.1-flash (BF16) | safetensors | BF16 | no disponible | other (Tencent Hy 1.0) | Hugging Face |

No se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La licencia es "other" (Tencent Hy License 1.0); es necesario revisar sus términos antes de cualquier uso comercial.
- La cuantización a 4.1821 bpw introduce pérdida de calidad frente al BF16 original; la model card solo cuantifica la reducción de KL frente a otra cuantización, no frente al modelo completo.
- El despliegue exige descargar los cuatro shards BF16 Engram del repositorio `tencent/Hy4.1-flash` en el mismo directorio; sin ellos el checkpoint está incompleto.
- Requiere hardware Blackwell de 96 GiB o DGX Spark GB10; no es desplegable en GPU de consumo.
- Los shards Engram dependen de almacenamiento NVMe SSD; el rendimiento puede degradarse si el disco es lento.
- No se documentan sesgos, riesgos de alucinación, idiomas soportados ni longitud de contexto.
- El repositorio tiene 56 descargas y 0 likes, por lo que la validación comunitaria es mínima.
- El drafter DFly2.1 a 6.0 bpw consume VRAM adicional dentro de los 78.97 GiB estimados.

## Enlaces

- Hugging Face: https://huggingface.co/aktor-lab/Hy4.1-Flash-EXL3-4.0bpw
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Repositorio companion Hyperflare: https://github.com/aktor-lab/Hy4.1-Flash-Hyperflare
- Web de Aktor Lab: https://aktorlab.com
- X de Aktor Lab: https://x.com/AktorLab
- X de lasse_ai: https://x.com/lasse_ai
- X de niklaslenz_ai: https://x.com/niklaslenz_ai
- Manifiestos de integridad: `SHA256SUMS.txt` y `UPSTREAM_ENGRAM_SHA256SUMS.txt` en el repositorio de Hugging Face
