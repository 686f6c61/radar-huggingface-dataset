# mradermacher/Qwen3.8-27B-i1-GGUF

## Resumen

`mradermacher/Qwen3.8-27B-i1-GGUF` es un repositorio de cuantizaciones GGUF con calibración imatrix del modelo base `Qwen/Qwen3.8-27B`, publicado por el usuario mradermacher. No se trata de un modelo entrenado desde cero, sino de una redistribución optimizada para inferencia local: el autor aplica cuantización con matriz de importancia (imatrix) sobre los pesos originales en formato Hugging Face para producir ficheros GGUF de distintos niveles de precisión, desde 8,3 GB hasta 22,5 GB.

El modelo base cuenta con 27.320.697.856 parámetros (aproximadamente 27,3 mil millones) y, según la model card, es un modelo con capacidad de visión. La relevancia de este repositorio radica en que permite ejecutar un modelo de 27B en hardware de consumo mediante cuantizaciones agresivas, manteniendo una calidad razonable gracias al uso de imatrix, que pondera la importancia de cada tensor según su impacto en la perplejidad.

La licencia es Apache 2.0, lo que facilita el uso comercial. El repositorio tiene 1746 descargas y 6 likes, con un tamaño total de 311,6 GB repartido entre todas las variantes de cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.8-27B; tipo transformer no confirmado en la información disponible) |
| Parametros totales | 27.320.697.856 (aproximadamente 27,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_XS, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | en (inglés, según metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (imatrix) y fichero imatrix auxiliar de 0,1 GB |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base `Qwen/Qwen3.8-27B` en la documentación proporcionada. La model card del repositorio cuantizado no describe el tipo de transformer, el número de capas, la dimensión de atención ni si emplea mecanismos como atención lineal o decodificación especulativa. Tampoco se detallan los datos de entrenamiento, el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

Lo que sí se documenta es el proceso de cuantización: el autor genera cuantizaciones ponderadas con imatrix (`quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf`). La matriz de importancia se calcula sobre el modelo original y se utiliza para asignar más bits a los tensores más sensibles, lo que mejora la calidad respecto a cuantizaciones estáticas del mismo tamaño. El repositorio incluye el fichero `Qwen3.8-27B.imatrix.gguf` (0,1 GB) para que otros usuarios puedan generar sus propias cuantizaciones. También se indica que, al ser un modelo de visión, los ficheros `mmproj` (proyección multimodal) se encuentran en el repositorio estático `mradermacher/Qwen3.8-27B-GGUF`.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en el Hub).
- Capacidad de visión: la model card indica explícitamente "This is a vision model", con ficheros mmproj en el repositorio estático.
- Soporte de cuantización imatrix para inferencia local con llama.cpp y derivados.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento (thinking) en la información disponible.
- Idiomas: únicamente inglés según los metadatos del Hub.

## Casos de uso

- Inferencia local en estación de trabajo con GPU de consumo: las variantes Q4_K_M (16,9 GB) o Q4_K_S (15,9 GB) permiten ejecutar un modelo de 27B en GPUs con 24 GB de VRAM (RTX 4090, RTX 3090) usando llama.cpp u Ollama, con calidad cercana a la del modelo original.
- Despliegue en servidores con VRAM limitada: las variantes IQ3_M (12,9 GB) o IQ3_S (12,7 GB) caben en GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16GB) y ofrecen un equilibrio razonable entre tamaño y calidad gracias a la calibración imatrix.
- Análisis de imágenes en local: al ser un modelo de visión, puede utilizarse para descripción de imágenes, extracción de información de capturas o documentos escaneados, siempre que se descarguen los ficheros mmproj del repositorio estático y se use un runtime compatible con visión (llama.cpp con soporte multimodal).
- Prototipado de asistentes conversacionales en inglés: la etiqueta `conversational` y la ventana de contexto (no disponible) lo hacen adecuado para chatbots de uso interno en inglés, desplegados con Ollama o llama.cpp sin depender de APIs externas.
- Evaluación comparativa de cuantizaciones: el repositorio incluye 23 variantes de cuantización, lo que permite a investigadores medir el impacto de la precisión en la perplejidad y en tareas concretas, usando el fichero imatrix como referencia.
- Generación de cuantizaciones propias: el fichero `Qwen3.8-27B.imatrix.gguf` permite a desarrolladores crear cuantizaciones personalizadas con herramientas de llama.cpp para ajustar el equilibrio tamaño/calidad a su hardware.
- Uso comercial en productos internos: la licencia Apache 2.0 permite integrar el modelo en aplicaciones comerciales sin restricciones de copyleft, siempre que se cumplan las condiciones de atribución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño del fichero GGUF, con overhead adicional de contexto y KV cache):
  - i1-IQ1_S (8,3 GB): aproximadamente 9-10 GB de VRAM.
  - i1-IQ2_M (11,0 GB): aproximadamente 12-13 GB de VRAM.
  - i1-IQ3_M (12,9 GB): aproximadamente 14-15 GB de VRAM.
  - i1-Q4_K_M (16,9 GB): aproximadamente 18-20 GB de VRAM.
  - i1-Q5_K_M (19,6 GB): aproximadamente 21-23 GB de VRAM.
  - i1-Q6_K (22,5 GB): aproximadamente 24-26 GB de VRAM.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; RTX 3090 (24 GB) para las mismas; RTX 4080 (16 GB) para IQ3_M o Q4_K_S con contexto reducido; A100 40GB/H100 80GB para las variantes de mayor precisión y contextos largos.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantizaciones Q4_K_M o inferiores; en GPUs de 16 GB con IQ3_M o Q3_K_M; en GPUs de 12 GB con IQ2_M o IQ2_S (calidad reducida).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. Para visión, se requiere llama.cpp con soporte multimodal y los ficheros mmproj del repositorio estático.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| mradermacher/Qwen3.8-27B-i1-GGUF | 27,3B | no disponible | Apache 2.0 | GGUF (imatrix) | Hugging Face |
| mradermacher/Qwen3.8-27B-GGUF (estático) | 27,3B | no disponible | Apache 2.0 | GGUF (estático) | Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27,3B | no disponible | Apache 2.0 | safetensors (transformers) | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada. La comparativa se limita a las tres variantes del mismo modelo base: la versión original en safetensors, la versión GGUF estática y la versión GGUF con imatrix objeto de esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al estar entrenado principalmente en inglés, el rendimiento en otros idiomas puede degradarse.
- Riesgo de alucinación: no se documenta, pero es inherente a los modelos generativos; las cuantizaciones de baja precisión (IQ1, IQ2, Q2_K) aumentan la probabilidad de errores y degradación de calidad.
- Limitaciones de contexto o idioma: el modelo solo declara inglés en los metadatos; la longitud de contexto no está disponible en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no hay restricciones de copyleft.
- Caveats para producción:
  - Las cuantizaciones IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S y Q2_K_S tienen calidad muy reducida según las notas del propio autor ("for the desperate", "mostly desperate", "very low quality"); no se recomiendan para producción.
  - El autor recomienda IQ4_XS, Q4_K_S o Q4_K_M como equilibrio óptimo entre tamaño, velocidad y calidad.
  - Para usar la capacidad de visión es necesario descargar los ficheros mmproj del repositorio estático, no incluidos en este repositorio.
  - El tamaño total del repositorio (311,6 GB) implica que no es necesario descargar todas las variantes; solo el fichero GGUF correspondiente al nivel de cuantización elegido.
  - No se dispone de información sobre el contexto máximo soportado, lo que impide planificar despliegues con ventanas largas sin verificación previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3.8-27B-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de cuantizaciones estáticas: https://huggingface.co/mradermacher/Qwen3.8-27B-GGUF
- Página de descarga del autor: https://hf.tst.eu/model#Qwen3.8-27B-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
