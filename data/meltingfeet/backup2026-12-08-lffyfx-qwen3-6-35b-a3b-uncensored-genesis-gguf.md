# meltingfeet/Backup2026-12-08-Lffyfx-Qwen3.6-35B-A3B-Uncensored-Genesis-GGUF

## Resumen

Backup2026-12-08-Lffyfx-Qwen3.6-35B-A3B-Uncensored-Genesis-GGUF es una publicacion de pesos en formato GGUF alojada por el usuario meltingfeet en Hugging Face. Se presenta como una variante derivada del modelo base unsloth/Qwen4-35B-A3B-GGUF, del que hereda la arquitectura Mixture of Experts (MoE) con aproximadamente 34.660 millones de parametros totales y unos 3.000 millones activos por token, segun la nomenclatura "35B-A3B". El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada de imagen y texto.

La ficha se enfrenta a una limitacion importante: la informacion disponible procede unicamente de los metadatos del Hub. No hay model card con datos de entrenamiento, benchmarks ni detalles de la arquitectura mas alla de las etiquetas. El nombre sugiere un ajuste "uncensored" (sin filtros de alineamiento) sobre una version etiquetada como "Qwen3.6" aunque el modelo base referenciado es "Qwen4", lo que introduce ambiguedad sobre la genealogia exacta. El repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face.

La relevancia practica es limitada por el momento: solo 3 descargas, 0 likes, un tamano de repositorio de 175,9 GB y una fecha de creacion de diciembre de 2026. Se trata de un backup de cuantizaciones de un modelo de terceros, no de un modelo original, y no debe tratarse como una fuente canonica de especificaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), multimodal (image-text-to-text) |
| Parametros totales | 34.660.610.688 (~34,7 B) |
| Parametros activos | ~3 B (inferido de la nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (multiples variantes; niveles concretos no disponibles) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con metadatos de imatrix) |

## Arquitectura y entrenamiento

La etiqueta `qwen4_moe` y la nomenclatura "35B-A3B" indican una arquitectura de mezcla de expertos con enrutamiento disperso: el modelo contiene aproximadamente 34,7 mil millones de parametros totales pero solo activa una fraccion (~3 mil millones) por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. La etiqueta `vision` y el pipeline `image-text-to-text` confirman un componente de codificacion visual, aunque no se detalla el tipo de proyector ni la resolucion de imagen soportada.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.). El sufijo "Uncensored" sugiere un ajuste fino orientado a eliminar rechazos de contenido, pero no se documenta el procedimiento. La referencia `arxiv:2605.29843` aparece en los tags, aunque no se ha verificado su contenido. Tampoco se especifica si el modelo base Qwen4-35B-A3B emplea atencion con ventana deslizante, GQA u otras optimizaciones habituales en la familia Qwen.

## Capacidades

- Generacion de texto conversacional multi-turno (tag `conversational`).
- Procesamiento multimodal de imagen y texto (`image-text-to-text`, `vision`, `multimodal`).
- Razonamiento y generacion de codigo: presumible por la familia Qwen, pero no confirmado en la informacion disponible.
- Soporte multilingue limitado a ingles, chino y otros idiomas no especificados (`multilingual`).
- Compatibilidad con endpoints (`endpoints_compatible`), lo que sugiere despliegue via API compatible con OpenAI.
- Ajuste "uncensored": se espera menor tasa de rechazos, aunque no hay documentacion del comportamiento resultante.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Modo thinking explicito: no disponible en la informacion.

## Casos de uso

- Despliegue local de un modelo multimodal con requisitos de VRAM moderados: gracias a la arquitectura MoE con ~3 B parametros activos, las cuantizaciones GGUF permiten ejecutar el modelo en GPUs de consumo alto (24 GB) con cuantizaciones agresivas, manteniendo acceso a un banco de parametros de ~35 B.
- Procesamiento de documentos con imagenes: el pipeline image-text-to-text permite extraer y razonar sobre capturas, diagramas o formularios escaneados en un flujo unico, util para automatizacion de back-office.
- Generacion de codigo asistida en local: la familia Qwen suele rendir bien en tareas de programacion; un GGUF permite integrarlo en editores sin enviar codigo a la nube, siempre que se valide el comportamiento real del ajuste.
- Conversacion sin filtros para investigacion sobre alineamiento: el caracter "uncensored" lo hace adecuado para estudiar tasas de rechazo y sesgos, no para produccion orientada al usuario final.
- Prototipado de agentes multimodales: la compatibilidad con endpoints permite conectarlo a frameworks de agentes mediante API compatible, aunque la ausencia de documentacion sobre tool calling obliga a validar manualmente.
- Experimentacion con cuantizaciones imatrix: el tag `imatrix` indica que algunas variantes GGUF usan matrices de importancia para mejorar la calidad por bit, util para comparar calidad frente a tamano en pipelines de evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: para ~34,7 B parametros en GGUF, una cuantizacion Q4_K_M ronda los 20-22 GB; Q5_K_M ~24-26 GB; Q8_0 ~37 GB; FP16 ~70 GB. Cifras orientativas, no confirmadas para este repositorio concreto.
- GPU recomendadas: A100 40/80 GB o H100 para precisiones altas; RTX 4090 (24 GB) para Q4/Q5 con offload parcial; RTX 3090/4080 (16-24 GB) para cuantizaciones bajas con CPU offload.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizaciones Q4 o inferiores; en GPUs de 12-16 GB requerira offload a RAM y perdera throughput.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python; vLLM y TGI solo si soportan el formato GGUF y la arquitectura MoE concreta (no confirmado). El tag `endpoints_compatible` sugiere servidores tipo llama.cpp server o TGI.
- Latencia y throughput: no disponibles. La activacion de ~3 B parametros por token deberia dar velocidades superiores a un modelo denso de 35 B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Este modelo (backup GGUF) | ~34,7 B | ~3 B | no disponible | apache-2.0 | GGUF | Ajuste uncensored, gated, 3 descargas |
| unsloth/Qwen4-35B-A3B-GGUF (base) | ~34,7 B | ~3 B | no disponible | apache-2.0 | GGUF | Fuente canonica de las cuantizaciones |
| Qwen3-30B-A3B (familia previa) | ~30 B | ~3 B | 128 K (segun familia) | apache-2.0 | safetensors/GGUF | Referencia de la generacion anterior; datos no verificados en esta busqueda |
| Mixtral 8x7B | ~46,7 B | ~12,9 B | 32 K | apache-2.0 | safetensors/GGUF | MoE denso en activacion, mas costoso por token |

La comparativa es orientativa: no hay datos de rendimiento del modelo evaluado y las cifras de los alternativos no se han verificado contra sus model cards en esta sesion.

## Limitaciones y advertencias

- Ausencia total de model card: no hay informacion sobre dataset, alineamiento, evaluaciones ni limitaciones declaradas por el autor.
- El ajuste "uncensored" implica riesgo elevado de generar contenido inapropiado, ofensivo o inseguro; no es apto para aplicaciones orientadas al publico sin capas de moderacion externas.
- Riesgo de alucinacion no cuantificado; sin benchmarks no puede estimarse su fiabilidad en tareas factuales.
- Genealogia ambigua: el nombre menciona "Qwen3.6" mientras el modelo base es "Qwen4"; no se aclara la relacion entre ambos.
- Repositorio gated: requiere aceptar condiciones, lo que anade friccion y puede limitar la reproducibilidad.
- Licencia apache-2.0 declarada, pero al ser un derivado conviene verificar que el modelo base permite redistribucion en estos terminos y que el ajuste uncensored no incumple clausulas de uso.
- Tamano de repositorio de 175,9 GB: descarga costosa y almacenamiento considerable.
- Solo 3 descargas y 0 likes: sin validacion comunitaria; no hay evidencia de que las cuantizaciones funcionen correctamente.
- Soporte de tool calling, contexto real y calidad multilingue no documentados; no asumir capacidades por la etiqueta de familia.
- El identificador incluye una fecha futura (2026-12-08) y el modelo base tambien (Qwen4), lo que sugiere un artefacto de backup o sintetico; verificar integridad antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/meltingfeet/Backup2026-12-08-Lffyfx-Qwen3.6-35B-A3B-Uncensored-Genesis-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Referencia arXiv citada en tags: arxiv:2605.29843 (no verificada)
