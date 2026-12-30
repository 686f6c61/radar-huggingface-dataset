# 4osme/NemoChonk-Nano-95B-A7B-EXL3-RCO-INT8

## Resumen

NemoChonk-Nano-95B-A7B-EXL3-RCO-INT8 es una conversión a GGUF en un único fichero del modelo abliterated OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, que a su vez deriva de mistralai/NemoChonk-Nano-95B-A7B-Preview. Lo publica el usuario 4osme y combina cuantización EXL3-INT8 con asignación de bits por capa (RCO) para los expertos enrutados de un MoE de 98.637.181.071 parámetros totales en metadatos del Hub (95,2B según la model card) con 6,7B activos y 512 expertos con top-10 de routing más un experto compartido.

El modelo acepta texto e imagen, gestiona una ventana de contexto de 1M tokens, soporta 12 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh, ar, hi) e incorpora un drafter MTP (nextn_predict_layers = 1) para decodificación especulativa. Su relevancia práctica radica en que comprime el conjunto a 33,51 GB en un solo GGUF (más un proyector visual BF16 de 3,34 GB), lo que permite mantener los 14.336 expertos residentes en 44 GiB de VRAM sin spill a RAM o SSD, algo inusual en un MoE de este tamaño.

Se trata de un artefacto con requisitos de ejecución muy específicos: los tipos de tensor personalizados EXL3_K3–EXL3_K6 (0x133–0x136) no están implementados en llama.cpp upstream y requieren un runtime compatible, en concreto Project Maya (maya-nemochonk) con kernels SYCL XMX/ESIMD para Intel Xe2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (GGUF `general.architecture = nemochonk`), 40 bloques de tronco + 1 bloque MTP; 512 expertos con routing top-10 + 1 experto compartido; expert latent size 768 |
| Parametros totales | 98.637.181.071 (metadatos del Hub); 95,2B según la model card |
| Parametros activos | 6,7B (según la model card) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | Expertos enrutados: EXL3-INT8 con tasas `k2 ∈ {3, 4, 5, 6}` (1,5 / 2,0 / 2,5 / 3,0 bpw), promedio de tronco 2,2768 bpw (56 matrices) y 2,3017 bpw incluyendo el bloque MTP (58 matrices); tensores densos y no enrutados, LM head y bloque MTP en Q8_0/BF16/F32; proyector visual en BF16; MTP draft head en INT4 en el runtime |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, hi |
| Licencia | `other`, nombre: mistral-5-ecosystem-open-weight-license (heredada del modelo base) |
| Formato de pesos | GGUF en un solo fichero (33,51 GB / 31,21 GiB) + `mmproj` BF16 separado (3,34 GB); tokenizador Tekken (262.144 entradas) y chat template embebidos |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de 41 bloques (40 de tronco y 1 MTP) con 512 expertos por bloque, routing top-10 y un experto compartido, más un tamaño latente de experto de 768. El vocabulario es el Tekken de Mistral con 262.144 entradas y la ventana de contexto alcanza 1M tokens. Hay 1.191 tensores en el GGUF y `nextn_predict_layers = 1`, lo que habilita un drafter MTP integrado para decodificación especulativa.

El linaje concreto es el siguiente: OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored es un finetune abliterated de mistralai/NemoChonk-Nano-95B-A7B-Preview en el que se editaron 72 tensores densos de residual-writer en los bloques 8–35, mientras que los 14.336 expertos MXFP4 enrutados, el codificador de visión, el drafter MTP y el router permanecieron idénticos byte a byte a la publicación de Mistral. Este repositorio cuantiza los pesos directamente desde la versión Uncensored, por lo que las ediciones de abliteración se conservan en los pesos densos Q8_0 y los expertos del base abliterado se recuantizan de MXFP4 a EXL3-INT8.

La asignación de bits por capa (RCO) replica el perfil de sensibilidad por capa de ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF (perfil IQ2_XXS) trasladado a tasas EXL3-INT8: 3 matrices en EXL3_K3 (1,5 bpw), 27 en EXL3_K4 (2,0 bpw), 18 en EXL3_K5 (2,5 bpw) y 8 en EXL3_K6 (3,0 bpw), más 2 matrices del bloque MTP 40 en EXL3_K6. El método de cuantización combina `mul24 = 0x00DCD12D` con Hessian Block-LDLQ y refit por columna `svh`. No se aportan datos sobre número de tokens de entrenamiento, composición del dataset, ni sobre etapas de RLHF o DPO: no disponible.

## Capacidades

- Generación de texto, razonamiento y conversación multi-turno con plantilla de chat oficial embebida (chat_template.jinja).
- Entrada multimodal imagen-texto (`pipeline_tag = image-text-to-text`) mediante el proyector visual BF16 separado.
- Ventana de contexto de hasta 1M tokens, con soporte de KV streaming en el runtime (a 1M de contexto: 2,53 GiB de KV en VRAM + 4,78 GiB en RAM fijada).
- Decodificación especulativa con drafter MTP integrado en el propio GGUF.
- Capacidades multilingües declaradas en 12 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh, ar, hi).
- Modelo abliterated: las direcciones de supresión de rechazo están editadas en los tensores densos, de modo que el comportamiento de negativa es más permisivo que el del modelo de Mistral.
- Soporte de tool calling y de agentes multietapa: no disponible (no se menciona en la model card).
- No se documentan capacidades de audio ni modo de razonamiento explícito con etiquetas think: no disponible.

## Casos de uso

- Atención al cliente con contexto largo: el modelo puede sostener conversaciones multi-turno con ventana de 1M tokens y, con KV streaming, mantener el historial extenso en RAM fijada sin desalojar los expertos de VRAM, lo que permite atender sesiones muy largas sin degradar el throughput.
- Análisis de documentos extensos e imágenes: el proyector visual BF16 permite alimentar capturas, planos o gráficos junto a textos largos (contratos, informes técnicos) en una misma petición, extrayendo y sintetizando información con el contexto de 1M tokens.
- Procesamiento multilingüe en 12 idiomas: adecuado para pipelines de traducción o resumen en inglés, francés, alemán, español, portugués, italiano, japonés, coreano, ruso, chino, árabe e hindi sin desplegar un modelo distinto por idioma.
- Generación y aceleración de inferencia en hardware Intel: es una de las pocas distribuciones pensadas para Project Maya con kernels SYCL XMX/ESIMD sobre Intel Xe2 y sharding EXL3 no uniforme con TP=2 (Arc Pro B70 32 GB + B580 12 GB), útil en entornos que buscan evitar GPUs NVIDIA.
- Despliegue de un MoE de ~95B en un solo nodo de 44 GiB de VRAM: el formato de 33,51 GB con todos los expertos residentes habilita servir un modelo de esta escala en hardware que no podría alojar la versión MXFP4 completa, reduciendo coste de memoria por instancia.
- Investigación sobre cuantización extrema de MoE: el repositorio incluye `tensor-allocation/` con el mapeo RCO exacto, la lista completa de tipos GGUF por tensor y la referencia upstream, lo que lo convierte en material reproducible para estudiar perfiles de sensibilidad por capa a 1,5–3,0 bpw.
- Evaluación de modelos abliterated en escenarios de contenido sensible: para investigadores que comparan el comportamiento de versiones con edición de rechazo, el repo aporta `abliteration_edit.safetensors` (1,0 MB) con las direcciones de edición para trazabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos numéricos de rendimiento son de tamaño y residencia en memoria: 33,51 GB (31,21 GiB) para el GGUF principal, 3,34 GB (3,11 GiB) para el proyector visual, ajuste completo en 44 GiB de VRAM y, a 1M de contexto con `--kv auto`, 2,53 GiB de KV en VRAM más 4,78 GiB en RAM fijada. No hay cifras de latencia, tokens por segundo ni throughput publicado: no disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 33,51 GB (31,21 GiB) para los pesos del GGUF principal más 3,34 GB (3,11 GiB) si se usa la entrada de imagen, más la caché KV. El autor confirma que cabe al 100 % en 44 GiB de VRAM (Intel Arc Pro B70 32 GB + B580 12 GB) con todos los 14.336 expertos residentes y cero spill de expertos a RAM/SSD.
- Caché KV: a 1M de contexto, `--kv auto` activa KV streaming con 2,53 GiB en VRAM y 4,78 GiB en RAM fijada, manteniendo todos los expertos en VRAM.
- GPU recomendadas: Intel Arc Pro B70 (32 GB) combinada con Arc B580 (12 GB) es la configuración de referencia del autor. No se documentan configuraciones validadas en NVIDIA (A100, H100, RTX 4090) ni AMD.
- Cabe en GPU consumer: sí, en el sentido de que 44 GiB se cubren con dos tarjetas Intel Arc; no cabe en una única GPU consumer de 24 GB como la RTX 4090 en su configuración completa, y no hay datos sobre particiones mixtas GPU+CPU.
- Opciones de despliegue: Project Maya (`maya-nemochonk`, https://github.com/mw00/project-maya) con kernels SYCL XMX/ESIMD nativos para Intel Xe2, sharding EXL3 no uniforme con TP=2 y all-reduce host-staged, más MTP draft head INT4 y núcleo GPU FP32. llama.cpp upstream no soporta los tipos EXL3_K3–EXL3_K6 (0x133–0x136), por lo que no es una opción válida sin parchear el runtime. No se ha validado vLLM, TGI ni Ollama: no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Runtime |
|---|---|---|---|---|---|
| 4osme/NemoChonk-Nano-95B-A7B-EXL3-RCO-INT8 | 98,6B totales / 6,7B activos | 1M | EXL3-INT8 1,5–3,0 bpw en expertos, Q8_0/BF16 densos; GGUF 33,51 GB + mmproj 3,34 GB | mistral-5-ecosystem-open-weight-license | Project Maya (SYCL); requiere soporte EXL3-INT8 |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95,2B / 6,7B activos | 1M | Pesos originales (MXFP4 en expertos), sin cuantizar a EXL3 | mistral-5-ecosystem-open-weight-license (heredada) | Modelo base de esta conversión |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B / 6,7B activos | 1M | Pesos oficiales de Mistral (MXFP4 en expertos) | licencia oficial de Mistral | Ecosistema Mistral |
| ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF | mismos del base | 1M | GGUF con perfil RCO en IQ2_XXS (referencia del mapeo de bits) | derivada del base | llama.cpp y compatibles IQ |
| Modelos comparables de otros fabricantes | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantización EXL3-INT8 a 1,5–3,0 bpw en los expertos enrutados introduce pérdida de precisión no medida: no hay benchmarks publicados que cuantifiquen la degradación frente al base MXFP4 ni frente al modelo oficial de Mistral.
- Los tipos de tensor EXL3_K3–EXL3_K6 (0x133–0x136) no están implementados en llama.cpp upstream; usar este GGUF con herramientas estándar fallará o requerirá un runtime específico (Project Maya).
- Es un modelo abliterated: se han editado 72 tensores densos en los bloques 8–35 para suprimir el comportamiento de rechazo. Esto implica una reducción deliberada de las salvaguardas del modelo original y un mayor riesgo de generar contenido sensible, sesgado o inapropiado en producción.
- Riesgo de alucinación no medido: no se han publicado evaluaciones de fidelidad, calibración ni tasas de alucinación para esta conversión.
- Licencia `mistral-5-ecosystem-open-weight-license` con campo `license: other`: las condiciones de uso comercial y las obligaciones de atribución deben revisarse en LICENSE.md antes de desplegar; no son las de una licencia permisiva estándar.
- Requisitos hardware muy restrictivos y poco comunes: la configuración validada es la de dos GPU Intel Arc (44 GiB en total) con SYCL; no hay datos de funcionamiento en NVIDIA, AMD, Apple Silicon ni en configuraciones parcialmente en CPU.
- Repositorio recién creado (29 de diciembre de 2026) con 0 descargas y 0 likes: sin validación comunitaria ni pruebas independientes.
- A 1M de contexto, parte de la caché KV vive en RAM fijada (4,78 GiB), lo que exige memoria del sistema reservada y reduce la portabilidad del despliegue.
- La ventana de 1M tokens no garantiza atención efectiva equivalente en todo el rango: no hay datos de rendimiento en función de la longitud de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/4osme/NemoChonk-Nano-95B-A7B-EXL3-RCO-INT8
- Modelo base: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Upstream de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Referencia RCO (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-IQ2_XXS-GGUF
- Runtime Project Maya: https://github.com/mw00/project-maya
