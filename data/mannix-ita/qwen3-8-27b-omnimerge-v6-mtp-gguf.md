# ManniX-ITA/Qwen3.8-27B-Omnimerge-v6-MTP-GGUF

## Resumen

Qwen3.8-27B-Omnimerge-v6-MTP-GGUF es una colección de cuantizaciones GGUF del modelo ManniX-ITA/Qwen3.8-27B-Omnimerge-v6, un merge por aritmética de tareas de tres fine-tunes de Qwen3.6 sobre la base Qwen3.8-27B. Lo publica el usuario independiente ManniX-ITA y su interés principal reside en que conserva la cabeza MTP (multi-token prediction) del modelo original, lo que habilita decodificación especulativa nativa, y en que incluye el proyector de visión en F16 junto al resto de pesos, por lo que el pipeline es image-text-to-text y no solo texto.

El modelo base tiene 27.320.697.856 parámetros según safetensors (27,78B según la model card), arquitectura Qwen3.5 con atención completa y atención lineal, y una licencia Apache 2.0. El repositorio ocupa 1.626,2 GB porque alberga 23 niveles de cuantización distintos, desde F16 hasta IQ2_XXS, todos ellos redondeados con K-FAC (redondeo de las proyecciones MLP y de atención consciente del Hessiano) y con la matriz de importancia `imatrix.dat` archivada para que los niveles sean reproducibles y auditables.

La relevancia actual del modelo es doble: por un lado, ofrece un abanico de cuantizaciones con métricas de divergencia KL explícitas frente al modelo BF16, algo poco habitual en repositorios GGUF de la comunidad; por otro, el nivel IQ2_XS (9,75 GB) permite ejecutar un modelo de 27B con capacidades de visión y razonamiento en GPUs de 12 GB de VRAM, y Q4_K_M (17,01 GB) lo hace en tarjetas de 24 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer híbrido con atención completa y atención lineal, cabeza MTP) |
| Parámetros totales | 27.320.697.856 (safetensors); 27,78B según model card |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | F16, Q8_0, Q6_K, Q6_K_L, Q5_K_L, Q5_K_M, Q5_K_S, Q4_K_L, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_XL, Q3_K_M, Q3_K_S, IQ3_M, IQ3_XS, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (incluye proyector de visión en F16) |

## Arquitectura y entrenamiento

El modelo base es un merge por aritmética de tareas de tres fine-tunes de Qwen3.6 sobre la base Qwen3.8-27B, con arquitectura etiquetada como Qwen3.5 en la model card. Esta arquitectura combina capas de atención completa con capas de atención lineal y tensores propios de estado recurrente (`ssm_alpha`, `ssm_beta`, `ssm_out`), además de una cabeza MTP que se conserva en los GGUF publicados (`blk.64.*`, 866 tensores). La presencia de la cabeza MTP permite decodificación especulativa nativa, es decir, el modelo predice varios tokens por paso y un verificador los valida, lo que reduce la latencia de generación sin necesidad de un modelo borrador externo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La innovación técnica documentada está en el proceso de cuantización: los 23 niveles se han redondeado con K-FAC, un método de redondeo consciente del Hessiano aplicado tanto a las proyecciones MLP como a todas las proyecciones de atención (completa y lineal), con factores recogidos sobre la misma caché, ventanas, semilla y corte que el conjunto MLP. La model card reporta la mejora en KL frente a una cuantización plana con `llama-quantize` + imatrix para cada nivel; por ejemplo, Q4_K_M baja de 0,00412 a 0,00311 (−24,4 %) y Q3_K_S de 0,03003 a 0,01409 (−53,1 %). Además, varios niveles incorporan una plantilla de atención que mantiene más anchos los tensores sensibles al error (qkv/gate de atención lineal en IQ3_XXS, ssm_out y q/k/v de atención completa en Q4_K, ssm_alpha/beta en Q8_0).

## Capacidades

- Generación de texto conversacional y razonamiento, con modo de razonamiento declarado entre las características del modelo.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias al proyector de visión en F16 incluido en el repositorio.
- Decodificación especulativa nativa mediante la cabeza MTP conservada.
- Capacidades de fusión de modelos (merge) heredadas del proceso de construcción, orientadas a combinar habilidades de tres fine-tunes.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo `language` de la model card.
- Capacidad especial destacada: cuantizaciones auditables y reproducibles gracias a la matriz de importancia archivada.

## Casos de uso

- Despliegue de un modelo de 27B con visión en GPUs de consumo: el nivel IQ2_XS (9,75 GB) cabe en tarjetas de 12 GB y permite procesar imágenes y texto en local, útil para prototipos de asistentes multimodales sin infraestructura de centro de datos.
- Inferencia de baja latencia en tarjetas de 24 GB: Q4_K_M (17,01 GB) es el nivel marcado como `:latest` en Ollama y está pensado para GPUs de 24 GB; la cabeza MTP permite decodificación especulativa y reduce el tiempo por token en cargas interactivas.
- Servicio de chat con contexto conversacional: el pipeline `conversational` y el formato GGUF permiten servirlo con llama.cpp u Ollama en entornos de atención al cliente, siempre que el tráfico sea en inglés.
- Evaluación de cuantizaciones en investigación: la tabla de KL por nivel, junto con `imatrix.dat` archivado, permite reproducir y auditar el impacto del redondeo K-FAC en cada nivel, un caso de uso metodológico para quienes estudian cuantización.
- Procesamiento de documentos con componente visual: al conservar el proyector de visión, el modelo puede emplearse en tareas de descripción de imágenes o extracción de información de capturas y figuras en pipelines locales.
- Experimentación con decodificación especulativa: la cabeza MTP incluida permite probar técnicas de aceleración de inferencia sin depender de un modelo borrador separado, útil en entornos de investigación sobre eficiencia.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 facilita la integración en productos comerciales, sujeto a las obligaciones de atribución correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de divergencia KL frente al modelo BF16 para cada nivel de cuantización, que se recogen en la tabla siguiente (columna K-FAC, la publicada en el repositorio):

| Nivel | Tamaño | KL (K-FAC) | Notas |
|---|---|---|---|
| Q8_0 | 29,05 GB | 0,00041 | casi sin pérdida |
| Q6_K | 22,43 GB | 0,00067 | nivel de referencia de las evaluaciones |
| Q5_K_M | 19,64 GB | 0,00115 | |
| Q4_K_M | 17,01 GB | 0,00311 | `:latest` en Ollama, GPUs de 24 GB |
| IQ4_XS | 15,64 GB | 0,00366 | 4 bits más pequeño |
| Q3_K_M | 14,07 GB | 0,00834 | |
| IQ2_XS | 9,75 GB | 0,05049 | el más pequeño recomendado, GPUs de 12 GB |
| IQ2_XXS | 9,22 GB | 0,06870 | requiere muestreo anti-repetición |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del archivo más el overhead de contexto y caché KV; el nivel IQ2_XS (9,75 GB) está indicado para GPUs de 12 GB y Q4_K_M (17,01 GB) para GPUs de 24 GB.
- GPUs recomendadas: RTX 4090 / RTX 3090 (24 GB) para Q4_K_M; tarjetas de 12 GB para IQ2_XS; A100 y H100 para los niveles superiores (Q6_K, Q8_0, F16) o para servir varias réplicas.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB con IQ2_XS y en tarjetas de 24 GB con Q4_K_M.
- Opciones de despliegue: llama.cpp (los archivos se construyen con la build b12386), Ollama (etiquetas `:latest`, `:IQ2_XXS`, `:vision-IQ2_XXS`), y cualquier runtime compatible con GGUF; vLLM y TGI no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponibles. La cabeza MTP está pensada para reducir la latencia mediante decodificación especulativa, pero no se publican cifras.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada, por lo que la comparativa se limita a los datos del propio repositorio frente a sus alternativas internas de cuantización.

| Alternativa | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B-Omnimerge-v6 (BF16) | 27,32B | no disponible | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-Omnimerge-v6-MTP-GGUF (Q4_K_M) | 27,32B | no disponible | Apache 2.0 | Hugging Face, Ollama |
| Qwen3.8-27B-Omnimerge-v6-MTP-GGUF (IQ2_XS) | 27,32B | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El único idioma declarado es el inglés; el rendimiento en castellano u otros idiomas no está documentado y puede degradarse.
- El nivel IQ2_XXS tiende a entrar en bucles sin penalización de repetición; la model card recomienda `repeat_last_n 128` y `repeat_penalty 1.043`. El nivel más pequeño que no exige muestreo adicional es IQ2_XS.
- Los archivos se construyeron con llama.cpp b12386 y usan nombres de tensor (`attn_qkv_gate`, `ssm_beta_alpha`) que los cargadores antiguos no reconocen y rechazan con error de carga; es necesario actualizar el runtime.
- Los niveles por debajo de 4 bits presentan divergencias KL notables (Q2_K 0,03107, IQ2_M 0,03301) que pueden afectar a tareas sensibles a la precisión, como matemáticas o código.
- No hay información sobre sesgos, riesgo de alucinación ni evaluaciones de seguridad del modelo base ni del merge.
- La licencia Apache 2.0 permite uso comercial, pero el modelo es un merge comunitario de terceros sobre una base Qwen; conviene verificar las condiciones de los modelos originales antes de un despliegue en producción.
- No se especifica la longitud de contexto soportada, lo que impide planificar cargas con ventanas largas.
- El repositorio ocupa 1.626,2 GB; descargar el conjunto completo no es necesario, pero conviene seleccionar el nivel concreto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ManniX-ITA/Qwen3.8-27B-Omnimerge-v6-MTP-GGUF
- Modelo base: https://huggingface.co/ManniX-ITA/Qwen3.8-27B-Omnimerge-v6
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- Papers, blogs y demos adicionales: no disponibles en la información proporcionada.
