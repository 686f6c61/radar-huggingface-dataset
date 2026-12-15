# freakyskittle/DeepSeek-V4.1-Flash-1214-DERISKED-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-DERISKED-GGUF es una cuantización en formato GGUF para llama.cpp del modelo Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8, una variante "derisked" del DeepSeek-V4.1-Flash-1214. El modelo emplea una arquitectura MoE (mixture of experts) con aproximadamente 748.500 millones de parámetros totales según los metadatos del Hub, y está optimizado para inferencia de solo texto (sin proyector de visión ni cabecera MTP).

La relevancia de esta publicación radica en que ofrece una build GGUF operativa de un modelo de escala muy grande (408,5 GB en el repositorio, repartido en 9 ficheros) con expertos enrutados en MXFP4 copiados bit a bit del modelo fuente, lo que permite ejecutarlo en llama.cpp con soporte `deepseek41`. Es una opción para quienes necesitan desplegar este modelo en entornos con llama.cpp en lugar de frameworks de servidor de alto nivel, aunque el tamaño prácticamente exige infraestructura de servidor o inferencia híbrida CPU/GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) basada en transformer, con soporte `deepseek41` en llama.cpp |
| Parámetros totales | 748.494.643.824 (~748,5 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de ejecución usa `-c 8192`) |
| Tipos de cuantización | MXFP4 (expertos enrutados), Q8_0 (atención, experto compartido y pesos densos), Q4_K (tabla Engram), F32 (normas, router y tensores de hiperconexión) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (9 ficheros, 409 GB en MXFP4) |

## Arquitectura y entrenamiento

El modelo es una variante "DERISKED" del DeepSeek-V4.1-Flash-1214, una arquitectura MoE con expertos enrutados y un experto compartido. La build GGUF conserva los expertos enrutados en MXFP4 copiados bit a bit del repositorio fuente (sin recuantización ni imatrix), dequantiza a Q8_0 los pesos densos (atención, experto compartido y otros) procedentes de FP8, y mantiene en F32 las normas, el router y los tensores de hiperconexión. Los 26 tensores `attn_output_b` de las capas 14 a 39 provienen del modelo Blackfrost, de modo que se preserva la edición DWM. La tabla Engram (`per_layer_token_embd.weight`, fichero 8) está en Q4_K y es byte-idéntica a la de la build de AtomicChat, verificada por sha256.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se han publicado detalles sobre innovaciones técnicas específicas de esta variante más allá de la edición DWM mencionada. El modelo es de solo texto: no incluye proyector de visión ni cabecera MTP.

## Capacidades

- Generación de texto conversacional en inglés.
- Inferencia mediante llama.cpp con soporte `deepseek41` y `--jinja` para plantillas de chat.
- Ejecución híbrida CPU/GPU: los expertos pueden mantenerse en CPU con `-ot "exps=CPU"` mientras el resto de capas se ejecuta en GPU.
- Soporte de cuantización mixta por tipo de tensor (MXFP4, Q8_0, Q4_K, F32).
- No se documentan capacidades de visión, audio, tool calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Inferencia local en servidor con llama.cpp: el modelo se ejecuta con `llama-server` apuntando al primer fichero GGUF y `-c 8192 -np 1 -fa on --jinja`, adecuado para entornos que ya utilizan llama.cpp como backend y no quieren desplegar vLLM o TGI.
- Despliegue híbrido CPU/GPU en máquinas con poca VRAM: manteniendo los expertos en CPU con `-ot "exps=CPU"` y el resto en GPU, es posible ejecutar el modelo en estaciones de trabajo con GPU de gama media y abundante RAM.
- Pruebas de integración en pipelines de CI con llama.cpp: la build MXFP4 permite validar la carga y generación básica del modelo en entornos de test, aunque el tamaño (409 GB) limita su uso a máquinas con almacenamiento y RAM suficientes.
- Evaluación de cuantizaciones mixtas: sirve como referencia para comparar el impacto de MXFP4 en expertos frente a Q8_0 en pesos densos en tareas de generación de texto en inglés.
- Investigación sobre modelos MoE de gran escala: permite estudiar el comportamiento de un MoE de ~748 mil millones de parámetros en llama.cpp sin necesidad de infraestructura de servidor propietaria.
- Generación de texto en inglés en entornos con requisitos de licencia permisiva: al estar bajo MIT, puede integrarse en productos internos o comerciales sin restricciones de licencia, siempre que se cumplan los requisitos de hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única prueba documentada es una prueba de humo en CPU (Ryzen 7 6850H, 23 GB de RAM, modelo mapeado desde disco con `--no-repack`, decodificación greedy) que produjo la salida "The capital of France is Paris. [end of text]". No se han probado generaciones más largas ni ejecuciones en GPU.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; la build MXFP4 ocupa 409 GB en disco y, según las notas del autor, llama.cpp puede intentar repackear los expertos MXFP4 en un segundo búfer de 289 GB de RAM si no se pasa `--no-repack`.
- GPU recomendadas: no disponibles; el autor solo documenta una prueba en CPU (Ryzen 7 6850H con 23 GB de RAM) y menciona una GPU AMD 680M con Vulkan como caso problemático (requiere `-lm mmap -lzm on` y `GGML_VK_DISABLE_ASYNC=1`).
- Cabe en GPU de consumo: no, dado el tamaño del modelo (409 GB en MXFP4); solo es viable en configuraciones híbridas con expertos en CPU y RAM abundante.
- Opciones de despliegue: llama.cpp (con soporte `deepseek41`), `llama-server` con `--jinja`; el autor indica que se necesitan versiones recientes de llama.cpp.
- Latencia y throughput: no disponibles; solo se documenta una prueba de humo en CPU con una generación muy corta.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-DERISKED-GGUF (este) | ~748,5 mil millones | no disponible | MIT | GGUF (MXFP4/Q8_0/Q4_K/F32) | Build GGUF para llama.cpp, solo texto |
| Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8 | no disponible | no disponible | no disponible | FP8 | Modelo base del que deriva esta cuantización |
| AtomicChat/DeepSeek-V4.1-Flash-1214-GGUF | no disponible | no disponible | no disponible | GGUF | Build GGUF alternativa; la tabla Engram es byte-idéntica |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Solo texto: no incluye proyector de visión ni cabecera MTP, por lo que no admite entradas multimodales.
- Idioma limitado al inglés según los metadatos del Hub; no se documenta soporte multilingüe.
- Tamaño muy elevado (409 GB en MXFP4, 9 ficheros): requiere almacenamiento y RAM considerables; en CPU es necesario `--no-repack` para evitar un segundo búfer de 289 GB.
- En GPUs pequeñas hay que mantener los expertos en CPU con `-ot "exps=CPU"`; en algunas GPU AMD (680M Vulkan) se requieren ajustes adicionales (`-lm mmap -lzm on`, `GGML_VK_DISABLE_ASYNC=1`).
- Las pruebas publicadas se limitan a una prueba de humo en CPU con generación corta; no hay validación de generaciones largas ni de ejecución en GPU.
- Una build IQ2_S anterior no se publicó porque producía tokens basura repetidos; las cuantizaciones más pequeñas están pendientes.
- Licencia MIT, permisiva para uso comercial, pero se recomienda revisar el fichero `LICENSE` del repositorio.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones al respecto en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/freakyskittle/DeepSeek-V4.1-Flash-1214-DERISKED-GGUF
- Modelo base: https://huggingface.co/Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8
- Build GGUF alternativa: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GGUF
