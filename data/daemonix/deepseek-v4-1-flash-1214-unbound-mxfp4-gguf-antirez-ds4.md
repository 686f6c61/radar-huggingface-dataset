# daemonix/DeepSeek-V4.1-Flash-1214-Unbound-MXFP4-GGUF-antirez-DS4

## Resumen
DeepSeek-V4.1-Flash-1214-Unbound-MXFP4-GGUF-antirez-DS4 es una cuantización en GGUF del checkpoint DeepSeek-V4.1-Flash-1214 de DeepSeek, sobre el que se ha aplicado el overlay "Unbound" de nokeep (una edición abliterada y sin entrenamiento de seguridad). El empaquetado lo firma el usuario daemonix y sigue la receta y el formato de 9 shards del proyecto antirez/ds4 (DwarfStar), pensado para ejecutar el modelo en Apple Silicon con backend Metal y streaming desde SSD.

El modelo conserva la arquitectura Mixture-of-Experts de DeepSeek-V4.1-Flash-1214 con aproximadamente 754,6 mil millones de parámetros totales, y pesa 501,61 GB tras el merge de los shards. Incluye dos tablas Engram en FP8 de 101 GB cada una que se leen desde disco bajo demanda, mientras que los pesos principales ocupan unos 278 GiB. Es relevante porque demuestra cómo llevar un modelo de este tamaño a hardware de consumo de gama alta (Macs de 512 GB) mediante cuantización MXFP4 en los expertos enrutados y streaming por SSD.

La edición Unbound modifica 114 tensores (proyecciones de salida de atención, expertos compartidos, proyecciones down de expertos y sesgos de router) para eliminar el rechazo de instrucciones dañinas. Esto lo hace inadecuado para exposición directa a usuarios finales sin una capa de moderación propia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, con tablas Engram en FP8 |
| Parámetros totales | 754.638.867.584 (~754,6 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | 32.768 tokens (ejemplo de ejecución con `--ctx 32768`) |
| Tipos de cuantización | MXFP4 (expertos enrutados), Q8_0 (atención, expertos compartidos y cabeza de salida), F16/F32 en el resto, FP8 nativo en tablas Engram |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (9 shards que se fusionan en un único archivo de 501,61 GB) |

## Arquitectura y entrenamiento
El modelo base es DeepSeek-V4.1-Flash-1214 de DeepSeek, un transformer Mixture-of-Experts con expertos enrutados cuantizados nativamente en MXFP4, atención y expertos compartidos en Q8_0, y dos tablas Engram en FP8 de 101 GB cada una que se leen desde disco sin residir en memoria. El checkpoint original se descargó en la revisión fijada `8108c1f477ea07125394e8be834696f6f9b13cfe` y se le aplicó el overlay de nokeep (`apply_neon_overlay_v2.py` con `--device cpu`), que editó 1.941 tensores en 31 shards: 1.856 proyecciones down de expertos enrutados (64 expertos por capa, capas 10 a 38), 29 proyecciones down de expertos compartidos, 27 proyecciones de salida de atención (`wo_b`) y 29 vectores de sesgo de router, en capas 7 a 38. Las ediciones se resolvieron directamente sobre las rejillas FP4 y FP8 nativas del checkpoint, de modo que llegan bit-exactas a la cuantización final.

La conversión se realizó con `deepseek41_quantize.py --quant mxfp4` de DS4 en el commit `812770d85a35bcaa402cfd99bc2f35589131f011`, que reempaqueta los expertos enrutados en bloques MXFP4 de GGUF sin alterar valores. Se validó con `deepseek41_validate_gguf.py --payload` (1.046 comprobaciones de tensores superadas) y se dividió con `split_like_reference.py` en el mismo layout de 9 shards que la release de antirez. Respecto a la release MXFP4 de antirez, 932 tensores son byte-idénticos y los 114 restantes coinciden exactamente con los predichos por el overlay. No se dispone de datos sobre el entrenamiento original (tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades
- Generación de texto y razonamiento en un modelo de escala ~754 B con arquitectura MoE.
- Procesamiento de imagen y texto (`pipeline_tag: image-text-to-text`), mediante el encoder de visión DeepSeek-V4.1-Flash-1214-Vision.gguf de antirez, que se empareja por la revisión de origen de DeepSeek.
- Capacidad multimodal mediante el comando `/read image.png` en el prompt de DS4.
- Edición "Unbound" orientada a seguir instrucciones dañinas sin rechazo, lo que implica ausencia de entrenamiento de seguridad.
- Soporte de etiquetas think (el modelo base DeepSeek-V4.1 Flash las emplea; la model card no detalla su comportamiento en esta edición).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso
- Investigación de seguridad y red teaming: el modelo sirve para estudiar el comportamiento de un modelo abliterado frente a prompts dañinos, comparándolo con la versión con seguridad de DeepSeek, siempre en entornos aislados y con moderación externa.
- Evaluación de mecanismos de abliteración: al conocerse exactamente los 114 tensores modificados, permite analizar el efecto de cada edición (proyecciones de atención, expertos compartidos, sesgos de router) sobre el rendimiento y la tasa de rechazo.
- Inferencia local en Apple Silicon de gama alta: con `--ssd-streaming` en Macs que no pueden mantener los 278 GiB de pesos principales en memoria, o totalmente residente en un Mac de 512 GB, lo que permite ejecutar un modelo de ~754 B en hardware de consumo.
- Procesamiento de imágenes en local: el pipeline image-text-to-text con el encoder de visión permite describir o analizar imágenes sin enviar datos a la nube, útil en flujos con requisitos de privacidad.
- Banco de pruebas de cuantización MXFP4: sirve para validar la fidelidad bit-exacta de la cuantización frente al checkpoint original, comparando los 932 tensores idénticos y los 114 modificados.
- Experimentación con arquitecturas MoE de gran escala: los expertos enrutados en MXFP4 y las tablas Engram en FP8 con lectura desde disco permiten estudiar estrategias de memoria y streaming en modelos de este tamaño.
- Generación de texto con contexto de 32.768 tokens en tareas de análisis de documentos largos, siempre que el despliegue incluya una capa de moderación propia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM/RAM estimada: los pesos principales ocupan unos 278 GiB; el archivo fusionado completo pesa 501,61 GB (467,16 GiB), de los cuales 188,83 GiB son tablas Engram FP8 que se leen desde disco y nunca se hacen residentes.
- Durante la fusión de los 9 shards se necesitan unos 935 GiB de espacio libre (el archivo fusionado más los shards originales).
- GPU recomendadas: no disponible en la información proporcionada; el empaquetado está orientado a Apple Silicon con backend Metal mediante antirez/ds4.
- Cabe en consumer GPU: no en GPUs de consumo convencionales; sí en un Mac de 512 GB con los pesos residentes, o en Macs con menos memoria usando `--ssd-streaming`.
- Opciones de despliegue: antirez/ds4 (DwarfStar) con backend Metal; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Unbound-MXFP4-GGUF-antirez-DS4 (este) | ~754,6 B | 32.768 tokens (ejemplo) | MXFP4/Q8_0/FP8 | Apache 2.0 | GGUF, 9 shards, 501,61 GB |
| antirez/deepseek-v4.1-flash-gguf (MXFP4) | ~754,6 B | no disponible | MXFP4/Q8_0/FP8 | no disponible | GGUF, 9 shards, mismo tamaño (501.609.136.128 bytes) |
| nokeepai/DeepSeek-V4.1-Flash-1214-Unbound | ~754,6 B | no disponible | checkpoint original (FP4/FP8 nativos) | no disponible | checkpoint completo más overlay de 22,65 MB |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | ~754,6 B | no disponible | checkpoint original | no disponible | checkpoint oficial de DeepSeek |

La diferencia clave frente a la release de antirez es que este archivo incorpora el overlay Unbound (114 tensores modificados) mientras que los otros 932 tensores son byte-idénticos; el tamaño y el layout de 9 shards son exactamente los mismos.

## Limitaciones y advertencias
- El modelo sigue instrucciones dañinas: no tiene entrenamiento de seguridad y no debe exponerse directamente a usuarios finales sin una capa de moderación propia.
- Riesgo de alucinación: no se han publicado evaluaciones de rendimiento ni de fiabilidad en la información disponible.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingüe.
- Restricciones de licencia: Apache 2.0, lo que permite uso comercial, pero la ausencia de seguridad del modelo traslada la responsabilidad de moderación al desplegador.
- Los 9 shards no son ejecutables por sí solos: es obligatorio fusionarlos con `merge_deepseek41_shards.py` y verificar el SHA-256 del archivo completo antes de usar.
- La visión requiere descargar aparte el encoder `DeepSeek-V4.1-Flash-1214-Vision.gguf` de antirez; el overlay de nokeep no toca la torre de visión.
- El requisito de memoria es extremo: 278 GiB de pesos principales y 935 GiB de espacio libre durante la fusión; sin `--ssd-streaming` o un Mac de 512 GB, la ejecución no es viable.
- El contexto de ejemplo es de 32.768 tokens; no se especifica si el modelo soporta ventanas mayores.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de funcionamiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/daemonix/DeepSeek-V4.1-Flash-1214-Unbound-MXFP4-GGUF-antirez-DS4
- Modelo base Unbound de nokeep: https://huggingface.co/nokeepai/DeepSeek-V4.1-Flash-1214-Unbound
- Modelo base oficial de DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Release MXFP4 de antirez: https://huggingface.co/antirez/deepseek-v4.1-flash-gguf
- Repositorio antirez/ds4 (DwarfStar): https://github.com/antirez/ds4
- Sitio de nokeep: https://nokeep.ai
