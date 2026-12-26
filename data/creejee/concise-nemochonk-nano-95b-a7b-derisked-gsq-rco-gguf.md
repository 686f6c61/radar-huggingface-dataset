# CreeJee/Concise-NemoChonk-Nano-95B-A7B-Derisked-GSQ-RCO-GGUF

## Resumen

Concise-NemoChonk-Nano-95B-A7B-Derisked-GSQ-RCO-GGUF es un paquete de cuantizaciones GGUF publicado por CreeJee para llama.cpp sobre el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo de mezcla de expertos (MoE) de 95.000 millones de parámetros totales y aproximadamente 7.000 millones activos. El repositorio combina tres recetas: la destilación de razonamiento conciso de detectivevoke/Mistral-5-Nano-Concise, la variante "derisked" (arm2 Balanced) de Blackfrost-Research y las cuantizaciones GSQ-RCO de ISTA-DASLab y Xylolabs.

La aportación técnica principal es la integración de siete niveles cuantizados GSQ-RCO (de 2,25 a 4,49 bits por peso) con el tronco denso elevado a Q8_0 y las matrices de atención DSA attn_k/attn_v preservadas en BF16 exacto, según el autor para evitar la degradación en tareas agénticas observada con las cuantizaciones originales. Se incluye además un drafter MTP en MXFP4 para decodificación especulativa y un proyector multimodal mmproj Q8_0.

Es relevante ahora porque permite ejecutar un MoE de 95B en GPUs de 24-48 GB con llama.cpp, conservando capacidades de visión (pipeline image-text-to-text), plantilla de chat Jinja embebida y valores por defecto de muestreo de Mistral. El repositorio acumula 24.415 descargas y un tamaño total de 351,1 GB repartido entre todas las variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención DSA y tronco GDP recurrente; MTP para decodificación especulativa; adaptador LoRA-r64 |
| Parametros totales | 95B (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | 7B (según el nombre del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S, Q3_K_XL, MXFP4_MOE (2,25-4,49 bpw); tronco Q8_0/BF16; embeddings BF16; mmproj Q8_0/BF16; MTP MXFP4 |
| Idiomas soportados | no disponible (etiqueta "korean" en los tags del repo) |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | GGUF (llama.cpp), con sharding en MXFP4_MOE (2 shards) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de tipo NemoChonk con 56 expertos por capa (los ficheros MXFP4 rastrean 56/56 expertos nativos MXFP4), módulos de atención DSA con matrices attn_k y attn_v en 32 tensores GDP y un tronco GDP recurrente que, en la cuantización RCO original, se comprimía a 1-3 bits en 216 matrices. Esta publicación no entrena el modelo: construye cuantizaciones y aplica una operación de "frozen-GDP" mediante cirugía de subespacios ortogonales en FP64 de una pasada, combinando al 100 % la receta Concise v2, el "arm2 Balanced Derisked" y la recuperación de GDP. El autor reporta que eleva 296 proyecciones densas del tronco a Q8_0 (con un coste de 1,2-1,7 GB) y mantiene en BF16 los embeddings de tokens y las 16 matrices DSA attn_k/v.

En cuanto a los datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF o DPO), la información disponible no los detalla; sí se documenta que fue destilado parcialmente desde detectivevoke/Mistral-5-Nano-Concise ("Concise v2") para un modo de razonamiento conciso. Se incluyen métricas de la cuantización: recuperación base del 98,7 % en IQ2_S, 99,8 % en IQ3_XXS y 99,9 % en IQ3_S; divergencia KL promedio de 0,008326 para Q3_K_XL y 0,001923 para MXFP4_MOE. Los GGUFs embeben la plantilla de chat Jinja oficial y valores por defecto de muestreo temp=1.0, top_p=1.0, min_p=0.005; los tensores GDP usan el orden [R=3, H=24, D] verificado para llama.cpp.

## Capacidades

- Generación de texto conversacional y razonamiento en modo conciso ("concise-reasoning"), orientado a reducir cadenas de pensamiento extensas.
- Entrada de imagen y texto (pipeline image-text-to-text) mediante el proyector mmproj Q8_0/BF16 separado.
- Ejecución en llama.cpp compatible con endpoints; cuantizaciones Qt para backends estándar.
- Decodificación especulativa mediante el drafter MTP en MXFP4 (3,53 GB), pensada para aumentar el throughput de generación.
- Soporte multilingüe: no disponible; los tags del repositorio mencionan coreano.
- Soporte de tool calling y agentes: no documentado de forma explícita en la información disponible; el autor cita mejoras preventivas frente a la degradación en Terminal-Bench 2.1 y DeepSWE 1.1.
- Adaptador LoRA-r64.gguf incluido en el repositorio.

## Casos de uso

- Asistencia conversacional de múltiples turnos con entrada de imagen: el modelo puede combinar un proyector mmproj con el GGUFs principal para describir capturas, diagramas o documentos escaneados en un chatbot desplegado en llama.cpp.
- Despliegue en estaciones de trabajo con una sola GPU de 48 GB: en las variantes IQ2_S a IQ3_S el pack ocupa entre 33 y 39 GiB y cabe en una RTX A6000 o RTX 6000 Ada, lo que permite servir un MoE de 95B con 7B activos sin infraestructura de clúster.
- Razonamiento conciso en pipelines de alto volumen: la receta Concise v2 reduce el número de tokens generados por consulta, lo que abarata tareas de clasificación, resumen y extracción en lotes.
- Servicio con decodificación especulativa: incorporando mtp-NemoChonk-Nano-95B-A7B-Preview-MXFP4.gguf como drafter en llama.cpp se puede acelerar la generación en escenarios de latencia interactiva.
- Ajuste ligero sobre modelo cuantizado: el LoRA-r64.gguf permite experimentar con adaptadores en llama.cpp sin reentrenar el base.
- Inferencia en entornos con poca memoria VRAM: el fallback IQ1_S de 21,13 GiB permite arrancar el modelo en GPUs de 24 GB (por ejemplo RTX 4090), a costa de mayor degradación.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece siete niveles con checksums SHA-256 verificados para estudiar el compromiso entre bits por peso, memoria y calidad en un MoE real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí documenta métricas de fidelidad de cuantización frente al modelo base:

| Cuantización | bpw | Recuperación base / KL promedio | Tamaño |
|---|---|---|---|
| GSQ-RCO-IQ2_XXS | 2,25 | no disponible | 27,89 GiB |
| GSQ-RCO-IQ2_XS | 2,50 | no disponible | 30,61 GiB |
| GSQ-RCO-IQ2_S | 2,75 | 98,7 % | 33,28 GiB |
| GSQ-RCO-IQ3_XXS | 3,00 | 99,8 % | 35,92 GiB |
| GSQ-RCO-IQ3_S | 3,25 | 99,9 % | 38,62 GiB |
| GSQ-RCO-Q3_K_XL | 4,18 | KL 0,008326 | 46,38 GiB |
| MXFP4_MOE | 4,49 | KL 0,001923 | 49,72 GiB (2 shards) |
| IQ1_S | no disponible | no disponible | 21,13 GiB |

## Requisitos de hardware

- VRAM estimada para inferencia según el tamaño del fichero GGUF: aproximadamente 28 GB en IQ2_XXS, 32 GB en IQ2_XS, 36-40 GB en IQ2_S, 40-48 GB en IQ3_XXS, 44-48 GB en IQ3_S (indicado como punto dulce), 46 GB en Q3_K_XL, 50 GB en MXFP4_MOE y 21 GB en IQ1_S.
- Fichas recomendadas: A6000 (48 GB) o RTX 6000 Ada para IQ2_S-IQ3_S; H100 80 GB o A100 80 GB para MXFP4_MOE con contexto amplio; RTX 4090 24 GB solo con el fallback IQ1_S y asumiendo pérdida de calidad.
- En GPUs de consumo, 24 GB es el mínimo para arrancar; el modelo completo no entra en 16 GB ni en 12 GB.
- Añadir memoria para el proyector mmproj Q8_0 (1,83 GB) si se usa visión, y para el drafter MTP MXFP4 (3,53 GB) si se usa decodificación especulativa.
- Opciones de despliegue: llama.cpp, servidores compatibles con endpoints, sharding con soporte de split para MXFP4_MOE; vLLM, Ollama y TGI no están documentados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Concise-NemoChonk-Nano-95B-A7B-Derisked-GSQ-RCO-GGUF | 95B totales / 7B activos | no disponible | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face |
| ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF | mismo base | no disponible | no disponible | GGUF en Hugging Face |
| Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF | mismo base | no disponible | no disponible | GGUF en Hugging Face |
| Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked | mismo base | no disponible | no disponible | pesos en Hugging Face |

La diferencia frente a las variantes de ISTA-DASLab y Xylolabs está en la combinación de sus dos recetas y en las correcciones de metadatos y layout del tronco. No se dispone de benchmarks comparativos de rendimiento entre ellas en la información proporcionada.

## Limitaciones y advertencias

- No hay resultados de benchmarks estándar; las métricas de recuperación y KL son del autor y no sustituyen evaluaciones de tarea.
- El alcance de parámetros del repositorio está marcado como no verificado; no asumir capacidades a partir de los nombres de fichero.
- Los niveles IQ2_XXS e IQ2_XS pueden degradar tareas agénticas según la propia nota del autor; las recomendaciones de producción apuntan a IQ3_S o superiores.
- La cuantización IQ1_S (21 GiB) implica una pérdida de precisión notable.
- Riesgo de alucinación y sesgos inherentes al modelo base: no documentados en la información disponible.
- Los idiomas compatibles no están confirmados más allá de la etiqueta "korean"; no hay garantía de cobertura del español.
- La licencia mistral-5-ecosystem-open-weight-license impone condiciones de uso comercial; consultar LICENSE.md antes de desplegar en producción.
- Los GGUFs sin plantilla Jinja embebida (en versiones anteriores de los derivados de Xylolabs) tenían problemas de no finalización; verificar que se usa una revisión posterior a 2026-12-25.
- Los tensores GDP deben cargarse con el orden [R=3, H=24, D] propio de esta build; otras versiones de llama.cpp podrían requerir actualización.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/CreeJee/Concise-NemoChonk-Nano-95B-A7B-Derisked-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Adaptador Concise: https://huggingface.co/detectivevoke/Mistral-5-Nano-Concise
- Variante Derisked: https://huggingface.co/Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked
- GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF
- GSQ-RCO de Xylolabs: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Paper RCO: https://arxiv.org/abs/2605.00649
