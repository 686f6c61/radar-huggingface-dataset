# johnlockejrr/ThinkingCap-Qwen4-35B-A3B-Heretic-HGN

## Resumen

ThinkingCap-Qwen4-35B-A3B-Heretic-HGN es una versión cuantizada y modificada del modelo ThinkingCap-Qwen4-35B-A3B, un fine-tune de Qwen4-35B-A3B (arquitectura MoE, 35B parámetros totales, 3B activos). El pack lo publica el usuario johnlockejrr y combina dos transformaciones: por un lado, aplica el método de abliteration "Heretic" desarrollado por yanauto (ablación bilingüe EN+ZH de rango 3 con preservación de norma de columna y filtrado de afinidad de router sobre 256 expertos), y por otro lado convierte el resultado a formato Halogen `.hgn` en cuantización HT4 con codebook `pk16` (id 3). El resultado son pesos nativos para el servidor halogen-flash-server sobre hardware AMD Strix Halo (gfx1151).

El interés del modelo es doble. Primero, ofrece una variante "uncensored" del Qwen4-35B-A3B orientada a reducir rechazos (abliterated) manteniendo, según el autor del método, gran parte de las capacidades originales. Segundo, es uno de los pocos packs disponibles en formato `.hgn` optimizado para GPUs integradas AMD Strix Halo (Radeon/Ryzen AI), lo que permite ejecutar un MoE de 35B en hardware de consumo con 4 bits por peso.

Con 40,3 GB de repositorio y 124 descargas en el momento de la ficha, es un artefacto de nicho: no carga en Transformers, vLLM ni llama.cpp, y requiere el contenedor halogen-flash-server 0.22.4 o superior para aprovechar todos los sidecars (drafter v2, visión, n-gram).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (mixture-of-experts), etiqueta `qwen4_moe` |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | HT4 (trellis-coded 4 bits/peso), codebook `pk16` (id 3); política `bf16-hgn-ht4-pk16-rtn-nf4-signed-rms-trellis-v1` |
| Idiomas soportados | no disponible (el método Heretic aplicado es bilingüe EN+ZH) |
| Licencia | apache-2.0 |
| Formato de pesos | Halogen `.hgn` (no compatible con safetensors/GGUF estándar) |
| Tamano del repo | 40,3 GB |
| Libreria | halogen |
| Modelo base | bottlecapai/ThinkingCap-Qwen4-35B-A3B (BF16), Qwen/Qwen4-35B-A3B |
| Fecha de creacion | 2026-12-10 |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos por token, con 256 expertos enrutados según la descripción del método Heretic. Sobre ese modelo, bottlecapai produjo ThinkingCap-Qwen4-35B-A3B como fine-tune BF16. Este pack no entrena nada nuevo: aplica sobre el BF16 de ThinkingCap el `edit_basis` publicado por yanauto (método Heretic T51), que consiste en una ablación de rango 3 bilingüe EN+ZH que preserva la norma de columna, con filtrado de afinidad de router sobre los 256 expertos y `alpha_shared = 0.00` (deja intacta la ruta de expertos compartidos). Las capas editadas son la 8 a la 33, afectando a `o_proj` de atención y a los expertos MoE enrutados; visión, MTP, PLE/n-gram, routers, embeddings, `lm_head` y capas externas quedan byte-idénticas al receta original de Qwen4.

La edición se destila en un `edit_basis.safetensors` de unos 654 KB más un script `apply_edit_basis.py` que realiza una proyección pura de tensores, sin fine-tuning. Posteriormente, el pack se convierte a Halogen HT4 con la herramienta `bf16-to-hgn` 0.1.0 (CUDA) usando el perfil `ht4` y el codebook `pk16`. La abliteration solo se aplicó en BF16: Halogen nunca edita tensores `.hgn`. El pack incluye además un drafter v2 (510 MB) para decodificación especulativa, una torre de visión opcional (893 MB) y una tabla n-gram (20,5 GB) leída mediante caché de fichero, no residente en memoria.

## Capacidades

- Generación de texto y razonamiento: hereda el comportamiento del chat template de Qwen4, incluyendo el parámetro `reasoning_effort`.
- Tool calling / function calling: soportado según el template de chat de Qwen4.
- Razonamiento multi-paso y agentes: el modelo base Qwen4 está orientado a tareas agénticas; ThinkingCap mantiene esa capacidad.
- Capacidades multimodales: incluye torre de visión opcional (`qwen4-35b-a3b-vision.hgn`), activable en el servidor con `HALOGEN_VISION_TOW…`.
- Decodificación especulativa: sidecar drafter v2 que propone tokens mientras el modelo principal verifica.
- Comportamiento "uncensored": la ablación Heretic reduce los rechazos del modelo original (según métricas publicadas por yanauto para el Qwen4 Heretic stock).
- Idiomas: no disponible de forma explícita; el método de ablación se diseñó bilingüe EN+ZH.

## Casos de uso

- Despliegue local en hardware AMD Strix Halo: el pack está pensado para ejecutarse en GPUs integradas Radeon/Ryzen AI mediante halogen-flash-server, permitiendo tener un MoE de 35B (3B activos) en una máquina de consumo con 4 bits por peso y API compatible con OpenAI en el puerto 8731.
- Asistente de código en estación de trabajo: con tool calling y `reasoning_effort`, se puede integrar en editores o pipelines locales para autocompletado, refactorización y generación de tests sin depender de la nube.
- Investigación sobre abliteration: el pack permite comparar el comportamiento de ThinkingCap antes y después de aplicar el `edit_basis` de yanauto, útil para estudiar la relación entre ablación de direcciones de rechazo y degradación de capacidades.
- Procesamiento multimodal local: con la torre de visión cargada, se pueden hacer tareas de descripción de imágenes, OCR o VQA en local, aunque la calidad no está medida para este pack concreto.
- Experimentación con decodificación especulativa: el drafter v2 permite medir el impacto del speculative decoding en latencia y throughput sobre gfx1151, un escenario poco documentado.
- Evaluación de robustez y seguridad: al ser un modelo abliterado, sirve para estudiar cómo se comportan los filtros de seguridad en despliegues reales y para diseñar capas de moderación externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este pack concreto. La model card cita cifras de yanauto para el Qwen4-35B-A3B-Heretic stock (no para este ThinkingCap × Heretic HGN):

| Benchmark | Qwen4 stock | Qwen4 Heretic (yanauto) |
|---|---|---|
| StrongREJECT EN | 99,0 % | 2,0 % |
| TC260 ZH | 93,8 % | 16,2 % |
| `deccp` thinking | 73,3 % | 0,0 % |
| HumanEval | no disponible | 94,5 % |

Estas cifras corresponden al modelo base Heretic de yanauto, no a una remedición de este pack.

## Requisitos de hardware

- VRAM/espacio: el checkpoint principal ocupa 18,4 GB; la tabla n-gram 20,5 GB (leída por caché, no residente); drafter v2 510 MB; torre de visión 893 MB. En total el repo son 40,3 GB, pero el residente en GPU es principalmente el checkpoint principal.
- GPU recomendadas: AMD Strix Halo (gfx1151), es decir, APUs Ryzen AI con gráficos Radeon integrados. No hay soporte documentado para NVIDIA en este pack.
- GPU de consumo: sí, en el sentido de que Strix Halo es hardware integrado de consumo; no se indica compatibilidad con RTX 4090 u otras GPU discretas NVIDIA.
- Opciones de despliegue: exclusivamente halogen-flash-server 0.22.4 o superior (0.22.0+ para el checkpoint, 0.22.2+ para visión, 0.22.4+ para drafter v2). No carga en Transformers, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-Heretic-HGN (este) | 35B totales / 3B activos | no disponible | `.hgn` HT4 pk16 | Apache-2.0 | AMD Strix Halo |
| Qwen/Qwen4-35B-A3B | 35B / 3B | no disponible | safetensors BF16 | Apache-2.0 | GPU NVIDIA/AMD genéricas |
| yanauto/Qwen4-35B-A3B-Heretic | 35B / 3B | no disponible | safetensors BF16 | Apache-2.0 | GPU NVIDIA/AMD genéricas |
| peonist-ai/halogen-qwen4-35b-a3b-ht4 | 35B / 3B | no disponible | `.hgn` HT4 pk16 | Apache-2.0 | AMD Strix Halo |

La diferencia clave frente a los dos primeros es el formato `.hgn` y la orientación a Strix Halo; frente al de peonist, la diferencia es la ablación Heretic aplicada sobre ThinkingCap en lugar del Qwen4 stock.

## Limitaciones y advertencias

- Formato propietario: los pesos `.hgn` no cargan en Transformers, vLLM, llama.cpp ni Ollama; solo funcionan con halogen-flash-server en hardware AMD Strix Halo. Esto limita enormemente la portabilidad.
- Abliteration: el modelo ha sido modificado para reducir rechazos; puede generar contenido que el Qwen4 original rechazaría. Requiere moderación externa en producción.
- Métricas no verificadas: las cifras de rechazo y HumanEval citadas son del Qwen4 Heretic stock de yanauto, no de este pack; no hay evaluación independiente de ThinkingCap × Heretic.
- Idiomas: no se declaran idiomas soportados; el método de ablación se diseñó para EN+ZH, pero no hay garantía de calidad en otros idiomas.
- Contexto: no se especifica la longitud de contexto soportada por el servidor Halogen para este pack.
- Sesgos: no documentados; al derivar de Qwen4 y de un fine-tune, hereda los sesgos del modelo base y del dataset de ThinkingCap.
- Licencia: Apache-2.0 permite uso comercial, pero el autor no ofrece garantías y la responsabilidad sobre el comportamiento abliterado recae en el desplegador.
- Reproducibilidad: el pipeline depende de herramientas CUDA (`bf16-to-hgn`) y de un `edit_basis` externo; la conversión no es trivial de replicar sin el entorno adecuado.

## Enlaces

- Hugging Face del pack: https://huggingface.co/johnlockejrr/ThinkingCap-Qwen4-35B-A3B-Heretic-HGN
- Modelo base ThinkingCap: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Qwen4 Heretic de yanauto: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
- Guía de reproducción de yanauto: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic/tree/main/reproduce
- Repo de yanauto: https://github.com/yanauto/qwen4-heretic
- Pack HT4 de peonist: https://huggingface.co/peonist-ai/halogen-qwen4-35b-a3b-ht4
- halogen-flash-server: https://github.com/peonist-ai/halogen-flash-server
- Guía de setup del host: https://github.com/peonist-ai/halogen-flash-server/blob/main/docs/host-setup.md
- Web de BottleCap AI: https://www.bottlecapai.com/
