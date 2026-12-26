# aktor-lab/Hy4.1-Flash-EXL3-4.0bpw

## Resumen

Hy4.1-Flash-EXL3-4.0bpw es una cuantización en formato ExLlamaV3 (EXL3, `mul1`, version 1.7.5) del modelo multimodal `tencent/Hy4.1-flash` (`HYV4FlashForConditionalGeneration`, arquitectura `hy_v4_flash`), publicada por aktor-lab el 25 de diciembre de 2026. El checkpoint aplica una precisión efectiva de 4.1821 bits por peso ("Candidate B") sobre el backbone, conserva en BF16 la torre de visión SigLIP2, los embeddings, los routers y las capas de normalización, e incluye un drafter especulativo DFly2.1 cuantizado a 6.0 bpw.

El problema que resuelve es el despliegue de un modelo de gran tamaño con decodificación especulativa integrada en GPUs de 96 GiB y en sistemas DGX Spark de 121 GiB, manteniendo las cuatro tablas Engram en BF16 íntegras sobre disco (0 B de VRAM) y con acceso indexado directamente por `model.safetensors.index.json`. Frente a su versión base sin calibrar de 4.0 bpw, la variante Candidate B reduce la divergencia KL un 13.67 % según el autor.

Es relevante ahora porque combina tres piezas poco habituales en un mismo repositorio: cuantización EXL3 de 4 bits con backbone consolidado en 11 shards, drafter especulativo DFly2.1 en EXL3 que eleva el decode en un solo stream de 103.07 a 128.02 tok/s en RTX PRO 6000 y de 11.43 a 15.39 tok/s en DGX Spark GB10, y un esquema híbrido de memoria (VRAM + NVMe) para las tablas Engram de 126.721 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (`HYV4FlashForConditionalGeneration`, `hy_v4_flash`) con torre de visión SigLIP2, tablas Engram y drafter especulativo DFly2.1 |
| Parámetros totales | No disponible (el autor no publica el recuento de parámetros; el repo suma 255.098 tensores y 211.705 GB en disco) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | EXL3 (`mul1`, v1.7.5) a 4.1821 bpw efectivos en el backbone; drafter DFly2.1 a 6.0 bpw EXL3; torchón de visión, embeddings, routers y norms en BF16; tablas Engram en BF16 sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | `other` (Tencent Hy License 1.0, según la model card) |
| Formato de pesos | safetensors (ExLlamaV3 / EXL3): 11 shards EXL3+DFly2.1 en este repositorio + 4 shards BF16 Engram de `tencent/Hy4.1-flash` |

## Arquitectura y entrenamiento

El modelo base es `tencent/Hy4.1-flash`, revisión fijada `e08355106a4203e212bc512c809912a28d2509ff`, y esta publicación es una cuantización de la misma: no aporta entrenamiento nuevo, salvo el drafter especulativo que el autor indica que no incluye pesos de destilación experimentales ("no experimental distillation weights included"). El backbone se distribuye en 11 shards consolidados EXL3 con 45 capas lineales cuantizadas y 46 tensores en BF16 para el drafter, mientras que las tablas Engram permanecen en BF16 y residen íntegramente en NVMe (126.721 GB / 118.018 GiB), referenciadas por el índice sin necesidad de alias ni symlinks.

La innovación técnica principal es la convivencia de EXL3 de 4 bits con decodificación especulativa DFly2.1 en el mismo paquete de pesos y con un plan de memoria híbrido: el autor estima un stack residente en GPU de 78.97 GiB (backbone Candidate B + drafter + torre de visión BF16) más 0 B de VRAM para las tablas Engram. La calibración de Candidate B rebaja la divergencia KL un 13.67 % respecto a la base de 4.0 bpw sin calibrar. No se publican datos sobre volumen de tokens, composición del dataset ni fases de RLHF o DPO del modelo original.

## Capacidades

- Generación de texto conversacional multi-turno en tarea `image-text-to-text`.
- Comprensión de imágenes mediante torre de visión SigLIP2 conservada en BF16.
- Decodificación especulativa integrada con drafter DFly2.1 en EXL3 (45 lineales cuantizadas + 46 tensores BF16).
- Rutado y normalización en BF16, lo que reduce la degradación por cuantización en las capas sensibles.
- Soporte de tablas Engram almacenadas en disco con indexación directa desde el índice de safetensors.
- Compatibilidad con la librería `exllamav3` como único runtime declarado.
- Tool calling, function calling, agentes, matemáticas y multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Despliegue multimodal local en estación de trabajo: un solo RTX PRO 6000 Blackwell de 96 GiB alberga el stack residente de 78.97 GiB y sirve consultas imagen-texto sin salir a la nube, con las tablas Engram leyéndose desde NVMe.
- Inferencia en DGX Spark GB10: el plan de memoria (78.97 GiB de VRAM más tablas en SSD) encaja en los 121 GiB del dispositivo y ofrece 15.39 tok/s en decodificación de un solo stream, medidos por el autor con el drafter DFly2.1 activo.
- Evaluación de cuantización: investigadores que comparan Candidate B (4.1821 bpw, KL -13.67 % frente a la base de 4.0 bpw) pueden reproducir el experimento descargando los 11 shards EXL3 y los 4 shards Engram de origen con los ficheros `SHA256SUMS.txt` y `UPSTREAM_ENGRAM_SHA256SUMS.txt`.
- Servicio de atención con imágenes adjuntas: al ser un modelo `image-text-to-text` con embeddings y torre de visión en BF16, puede recibir capturas o fotografías del usuario y mantener conversación multi-turno, aunque la longitud de contexto no está documentada.
- Integración en pipelines de exllamav3: al estar validado para EXL3 v1.7.5 `mul1`, se puede cargar directamente con el runtime de ExLlamaV3 sin reconvertir pesos.
- Control de integridad en producción: los manifiestos SHA-256 permiten verificar los 11 shards EXL3+DFly2.1 y los 4 BF16 Engram antes de arrancar el servicio, algo útil en despliegues reproducibles sobre NVMe.
- Ahorro de VRAM en hardware Blackwell: las cuatro tablas Engram (118.018 GiB) quedan fuera de la GPU, liberando memoria para el backbone, el drafter y la torre de visión.

## Benchmarks y rendimiento

El autor no publica resultados de MMLU, HumanEval, GSM8K ni benchmarks académicos. Solo se reportan métricas de decodificación y de fidelidad de la cuantización:

| Métrica | Valor | Contexto |
|---|---|---|
| Precisión efectiva | 4.1821 bpw | Candidate B calibrado |
| Divergencia KL frente a la base sin calibrar (4.0 bpw) | -13.67 % | Según el autor |
| Decode TP1 en RTX PRO 6000 (sin DFly2.1) | 103.07 tok/s | Medición del autor |
| Decode TP1 en RTX PRO 6000 (con DFly2.1) | 128.02 tok/s (1.242x) | Medición del autor |
| Decode TP1 en DGX Spark GB10 (sin DFly2.1) | 11.43 tok/s | Medición del autor |
| Decode TP1 en DGX Spark GB10 (con DFly2.1) | 15.39 tok/s (1.346x) | Medición del autor |
| Stack residente en VRAM | 78.97 GiB | Backbone + drafter + torre de visión BF16 |
| VRAM ocupada por Engram | 0 B | 118.018 GiB en NVMe |

No se han publicado resultados de benchmarks académicos en la información disponible.

## Requisitos de hardware

- VRAM estimada: 78.97 GiB de stack residente (backbone EXL3 Candidate B + drafter DFly2.1 a 6.0 bpw EXL3 + torre de visión SigLIP2 en BF16), más 0 B para las tablas Engram.
- GPU objetivo declaradas: NVIDIA RTX PRO 6000 Blackwell Workstation Edition (96 GiB) y NVIDIA DGX Spark GB10 (121 GiB).
- Almacenamiento: 84.984 GB (79.147 GiB) para los 11 shards EXL3+DFly2.1 más 126.721 GB (118.018 GiB) para los 4 shards BF16 Engram, sobre NVMe SSD; total 211.705 GB (197.166 GiB).
- GPU de consumo: no cabe en tarjetas consumer por el plan de memoria residente de ~79 GiB; no se documenta soporte para RTX 4090 o similares.
- Runtime: librería `exllamav3` (ExLlamaV3 v1.7.5, formato `mul1`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido por el autor: 128.02 tok/s en RTX PRO 6000 y 15.39 tok/s en DGX Spark GB10 con drafter activo; latencia no disponible.
- Instalación: el repositorio complementario `aktor-lab/Hy4.1-Flash-Hyperflare` automatiza la descarga de ambos orígenes, la verificación de checksums y la comprobación de requisitos de hardware (`./install.sh --check`).

## Comparativa con modelos similares

| Modelo | Formato | Precisión | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-Flash-EXL3-4.0bpw (este) | EXL3 + BF16 Engram | 4.1821 bpw efectivos, 78.97 GiB en VRAM + 118.018 GiB en SSD | No disponible | Tencent Hy License 1.0 (`other`) | Hugging Face, aktor-lab |
| `tencent/Hy4.1-flash` (base) | safetensors BF16 | 16 bits | No disponible | Tencent Hy License 1.0 (`other`) | Hugging Face, tencent |
| Variante base de aktor-lab a 4.0 bpw sin calibrar | EXL3 | 4.0 bpw, KL 13.67 % peor | No disponible | `other` | Referenciada en la model card, no enlazada |
| Otras alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al propio modelo base y a la variante sin calibrar porque la información proporcionada no identifica otros modelos comparables de similar tamaño o tarea.

## Limitaciones y advertencias

- Requiere una GPU de 96 GiB o superior (RTX PRO 6000 Blackwell) o un DGX Spark GB10; no es desplegable en hardware consumer estándar.
- Necesita unos 197 GiB de disco NVMe por el esquema de tablas Engram en SSD; el rendimiento real dependerá de la velocidad y la latencia del NVMe.
- El repositorio no es autocontenido: hay que descargar además los 4 shards BF16 Engram de `tencent/Hy4.1-flash` en el mismo directorio, en la revisión fijada `e08355106a4203e212bc512c809912a28d2509ff`; con otra revisión las sumas de verificación no coincidirán.
- La licencia es `other` (Tencent Hy License 1.0): hay que revisar sus términos antes de cualquier uso comercial, ya que las condiciones completas no se detallan en la información disponible.
- Longitud de contexto, idiomas soportados, parámetros totales y datos de entrenamiento no están documentados; no se puede dimensionar el coste de prompts largos ni el soporte multilingüe.
- Las métricas de throughput y de divergencia KL son mediciones declaradas por el autor, sin comparación frente a benchmarks independientes.
- Cuantización de 4 bits: aunque se preservan BF16 la torre de visión, embeddings, routers y norms, puede haber degradación en tareas sensibles a la precisión numérica; el autor solo cuantifica la divergencia KL frente a su base sin calibrar, no frente al modelo en BF16.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- El autor indica que no se incluyen pesos de destilación experimentales en el drafter; no se documentan salvaguardas ni filtros de contenido.
- El único runtime declarado es `exllamav3`; el uso desde otros motores de inferencia no está validado en la documentación disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aktor-lab/Hy4.1-Flash-EXL3-4.0bpw
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Repositorio complementario Hyperflare (scripts de descarga y receta): https://github.com/aktor-lab/Hy4.1-Flash-Hyperflare
- Manifiesto de integridad EXL3+DFly2.1: `SHA256SUMS.txt` (en el repositorio de Hugging Face)
- Manifiesto de integridad de los shards Engram upstream: `UPSTREAM_ENGRAM_SHA256SUMS.txt` (en el repositorio de Hugging Face)
- Sitio del autor: https://aktorlab.com
- Perfil en X del autor: https://x.com/AktorLab
- Perfiles citados: https://x.com/lasse_ai, https://x.com/niklaslenz_ai
- Paper, blog técnico o demo: no disponible
