# mradermacher/Qwen4-35B-A3B-Unbound-i1-GGUF

## Resumen

Qwen4-35B-A3B-Unbound-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo base nokeepai/Qwen4-35B-A3B-Unbound, una variante MoE (Mixture of Experts) de la familia Qwen4 con 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura A3B. El nombre "Unbound" y las etiquetas "uncensored" y "nokeep-labs" indican que se trata de un ajuste sin las restricciones de alineamiento habituales, orientado a generacion creativa, roleplay y programacion.

La relevancia de esta publicacion radica en que ofrece cuantizaciones con imatrix (calibracion por importancia de pesos) en un rango muy amplio de precisiones, desde IQ1_S de 20,8 GB hasta Q6_K de 52,0 GB, lo que permite ejecutar un modelo de 35B en GPU de consumo con calidad aceptable. El repositorio ocupa 697,8 GB y acumula 8457 descargas en el momento de la consulta. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), familia Qwen4; detalles de capas y atencion no disponibles |
| Parametros totales | 56.376.690.560 (metadatos del Hub); 35B segun nomenclatura del nombre |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_M, Q3_K_S, IQ3_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (todas con imatrix, prefijo i1) |
| Idiomas soportados | ingles, chino y multilingue (etiquetas de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones), mas archivo imatrix de 0,5 GB para generar cuantizaciones propias |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura MoE de la familia Qwen4, con 35.000 millones de parametros totales y 3.000 millones activos por token segun la nomenclatura A3B. Los metadatos del Hub reportan 56.376.690.560 parametros de pesos completos, probablemente incluyendo embeddings y cabezales; la discrepancia con los 35B del nombre no se explica en la documentacion disponible. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

Las cuantizaciones de este repositorio se han generado con el metodo imatrix de llama.cpp, que calibra la importancia de cada tensor mediante estadisticas de activacion, lo que permite comprimir de forma mas agresiva los pesos menos relevantes. El autor indica que el modelo es multimodal (vision) y que los archivos mmproj, si existen, se encuentran en el repositorio estatico de cuantizaciones, no en este. Las etiquetas de la model card mencionan soporte de modo thinking (etiquetas think), tool calling, coding, creative writing y roleplay.

## Capacidades

- Generacion de texto conversacional y multi-turno.
- Razonamiento con modo thinking mediante etiquetas think.
- Generacion de codigo y asistencia de programacion.
- Tool calling y function calling.
- Escritura creativa y roleplay, con un ajuste sin censura ("uncensored").
- Capacidades multilingues segun etiquetas: ingles, chino y multilingue.
- Capacidad de vision inferida de la nota del autor sobre archivos mmproj, aunque no se detallan las tareas soportadas.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).

## Casos de uso

- Asistente de programacion en local: con cuantizaciones Q4_K_M (37,0 GB) o IQ4_XS (32,0 GB) el modelo puede ejecutarse en una sola GPU de 48 GB o en dos de 24 GB, ofreciendo autocompletado y generacion de codigo con tool calling para integrarse en editores y pipelines de CI/CD.
- Atencion al cliente automatizada: la arquitectura MoE con 3B activos reduce el coste por token, permitiendo servir conversaciones multi-turno en produccion con latencia baja; la ventana de contexto exacta no esta documentada y debe verificarse antes de desplegar.
- Escritura creativa y roleplay: el ajuste "Unbound" elimina las negativas de contenido, lo que lo hace adecuado para narrativa interactiva, generacion de dialogos y juegos de rol, siempre que se asuma la ausencia de filtros de seguridad.
- Generacion aumentada por recuperacion (RAG) local: las cuantizaciones IQ4_XS y Q4_K_S (32-35 GB) caben en GPUs de consumo de gama alta con 24-32 GB de VRAM si se usa offload parcial, sirviendo para resumir y responder sobre documentacion privada sin salida a la nube.
- Agentes autonomos con tool calling: las etiquetas indican soporte de llamadas a funciones, lo que permite construir agentes que consulten APIs, ejecuten codigo o gestionen tareas multi-paso con el modelo como planificador.
- Traduccion y asistencia multilingue ingles-chino: el soporte declarado de en y zh lo hace util para equipos que trabajan con documentacion en ambos idiomas, aunque la calidad en otros idiomas no esta verificada.
- Analisis de imagenes en local: si se descargan los archivos mmproj del repositorio estatico, puede emplearse para descripcion de imagenes y extraccion de informacion visual en entornos sin conexion, con las reservas propias de un modelo sin evaluacion publicada de vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 21 GB (i1-IQ1_M) y 52 GB (i1-Q6_K) solo para pesos; hay que anadir el espacio de la cache KV, que depende de la longitud de contexto (no disponible).
- Cuantizaciones recomendadas por el autor: i1-Q4_K_M (37,0 GB, "fast, recommended") e i1-Q4_K_S (35,3 GB, "optimal size/speed/quality").
- GPU recomendadas: A100 80 GB o H100 para Q6_K y Q5_K_M; A100 40 GB o L40S 48 GB para Q4_K_M; dos RTX 4090 de 24 GB en paralelo para Q4_K_M o Q4_K_S; una RTX 4090 o RTX 3090 de 24 GB solo permite cuantizaciones IQ2/IQ3 con offload parcial a RAM.
- Cabe en GPU de consumo: si, en configuraciones de 24 GB con cuantizaciones IQ2/IQ3 (22,8-28,6 GB) y offload parcial, o en GPUs de 32-48 GB para Q4.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el repositorio esta marcado como endpoints_compatible. vLLM y TGI no soportan GGUF de forma nativa sin conversion.
- Latencia y throughput estimados: no disponibles. Con 3B parametros activos se espera un throughput alto respecto a modelos densos de 35B, pero no hay mediciones publicadas en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-i1-GGUF (este) | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF en HF, 8457 descargas | Ajuste sin censura, cuantizaciones imatrix |
| nokeepai/Qwen4-35B-A3B-Unbound | 35B totales / 3B activos | no disponible | Apache 2.0 | Pesos originales en HF | Modelo base del que derivan estas cuantizaciones |
| mradermacher/Qwen4-35B-A3B-Unbound-GGUF | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF estatico en HF | Cuantizaciones sin imatrix; incluye mmproj de vision |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste "uncensored" elimina o reduce los filtros de seguridad del modelo base; no es adecuado para aplicaciones expuestas a usuarios sin moderacion adicional.
- Riesgo de alucinacion no cuantificado: no hay evaluaciones publicadas de fidelidad ni de tasas de error.
- La longitud de contexto no esta documentada, lo que impide planificar cargas de trabajo con ventanas largas sin pruebas previas.
- La discrepancia entre los 35B del nombre y los 56,4B de los metadatos del Hub debe verificarse antes de dimensionar hardware.
- Las cuantizaciones IQ1 e IQ2 (20,8-25,0 GB) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- El soporte de vision depende de archivos mmproj alojados en otro repositorio; no se garantiza su disponibilidad ni su calidad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el ajuste pueden arrastrar obligaciones adicionales no detalladas en la model card.
- El repositorio ocupa 697,8 GB; descargar todas las cuantizaciones es impractical y conviene seleccionar solo la variante necesaria.
- No hay informacion sobre sesgos conocidos ni sobre el proceso de entrenamiento o alineamiento del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Unbound-i1-GGUF
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Unbound-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Qwen4-35B-A3B-Unbound-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
