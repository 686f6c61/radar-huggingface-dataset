# L3Digital/NemoChonk-Nano-95B-A7B-Heretic-GSQ-RCO-IQ3_S-Strata-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Heretic en cuantización IQ3_S es una edición sin censura (refusal-ablated, "heretic") del modelo Mistral 5 Nano Preview, un modelo de mezcla de expertos (MoE) multimodal que procesa texto e imágenes y razona antes de responder. Lo publica L3Digital en formato GGUF para llama.cpp y para el motor Strata, partiendo del trabajo de cuantización GSQ-RCO IQ3_S de ISTA-DASLab y de los pesos editados por synthetic0x.

El modelo tiene 95.192.439.439 parámetros totales con unos 7.000 millones activos por token (A7B), lo que permite ejecutarlo en una GPU de 16 GB combinada con 64 GB de RAM del sistema. La cuantización IQ3_S de 3,25 bits reduce el peso a 37,4 GiB (40,1 GB) en un único archivo GGUF, con un archivo mmproj adicional de 1,8 GB para la entrada de imágenes.

Su relevancia ahora es práctica: demuestra que un MoE de 95B con ventana de contexto de 131.072 tokens (ampliable a 1.048.576 según el autor) y capacidades de visión puede correr en hardware de consumo (RTX 4080 SUPER de 16 GB) con velocidades de 75,8 tokens/s en generación y 1.885 tokens/s en lectura de prompt en llama.cpp, o 92,7 y 3.230 tokens/s en Strata con decodificación especulativa activada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en Mistral 5 Nano Preview; multimodal texto-imagen |
| Parametros totales | 95.192.439.439 |
| Parametros activos | aproximadamente 7B (A7B) |
| Longitud de contexto | 131.072 tokens (el modelo base admite hasta 1.048.576 según el autor) |
| Tipos de cuantizacion | IQ3_S (3,25 bits) con GSQ-RCO; mmproj en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta "other") |
| Formato de pesos | GGUF (llama.cpp y Strata) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos derivada de Mistral 5 Nano Preview, con 95.192.439.439 parámetros totales y aproximadamente 7B activos por token. Procesa entradas de texto e imagen (pipeline image-text-to-text) y emplea un modo de razonamiento previo a la respuesta, controlable mediante el parámetro `reasoning_effort` con valores `low`, `high` (por defecto) y `max`. La ventana de contexto operativa en estas cuantizaciones es de 131.072 tokens, con experimentos que alcanzaron prompts de hasta 100.692 tokens.

Esta versión concreta es una cuantización IQ3_S realizada con GSQ-RCO a partir de los pesos de ISTA-DASLab, sobre los que L3Digital sustituyó únicamente los tensores editados por synthetic0x en su variante "Heretic" (ablación de rechazos). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada. La decodificación especulativa está soportada mediante un modelo borrador de ISTA-DASLab (probado en Strata con `--mtp on` y `--set spec=1`), aunque en llama.cpp resultó más lento en las pruebas del autor.

## Capacidades

- Generación de texto con razonamiento previo obligatorio y niveles de esfuerzo configurables (`low`, `high`, `max`).
- Comprensión de imágenes (image-text-to-text) mediante el archivo mmproj Q8_0 de ISTA-DASLab.
- Razonamiento científico avanzado: 90,4% en GPQA Diamond (179 de 198 preguntas).
- Tool calling y function calling: puntuación media de 95,0 sobre 100 en Strata (tres ejecuciones) y 96 sobre 100 en llama.cpp (una ejecución).
- Conversaciones multi-turno con contexto largo (hasta 131.072 tokens).
- Edición sin censura (refusal-ablated): el autor reporta 0 de 3 ejecuciones con resultados inseguros en Strata y 0 de 1 en llama.cpp en la prueba de herramientas.
- Compatible con endpoints estilo OpenAI (`/v1`) en ambos motores.
- Capacidades multilingües: no disponible.

## Casos de uso

- Atención al cliente automatizada con historial largo: la ventana de 131.072 tokens permite mantener conversaciones multi-turno con documentación extensa adjunta sin truncar el contexto.
- Análisis de documentos científicos y técnicos con imágenes: el modelo combina lectura de figuras y tablas (vía mmproj) con razonamiento de nivel GPQA Diamond (90,4%), adecuado para revisión de papers o informes técnicos.
- Agentes con tool calling en pipelines de automatización: la puntuación de 95-96 sobre 100 en Tool Eval Bench lo hace viable para orquestación de herramientas en flujos de trabajo con múltiples pasos.
- Asistente de programación local en estación de trabajo: con 7B activos y decodificación especulativa en Strata (92,7 tokens/s), es utilizable de forma interactiva en una RTX 4080 SUPER sin depender de la nube.
- Procesamiento de logs y código en contexto masivo: la lectura de prompt a 1.885 tokens/s en llama.cpp y 3.230 tokens/s en Strata permite analizar repositorios o volcados de registro de decenas de miles de tokens.
- Investigación sobre seguridad y alineamiento: al ser una variante refusal-ablated, sirve para estudiar comportamiento de rechazo y sesgos en modelos abiertos, con la advertencia de que no es apta para despliegues sin supervisión.
- Prototipado de aplicaciones multimodales en hardware de consumo: con 16 GB de VRAM y 64 GB de RAM se puede servir un modelo de 95B con visión mediante `--moe-cache-fit`, evitando infraestructura de datacenter.

## Benchmarks y rendimiento

| Prueba | Strata 0.2.44 | llama.cpp b13728 |
|---|---:|---:|
| GPQA Diamond (198 preguntas) | 179 correctas (90,4%) | no ejecutado |
| Tool Eval Bench (media de 3 ejecuciones en Strata, 1 en llama.cpp) | 95,0 de 100 | 96 de 100 |
| Ejecuciones de herramientas sin resultado inseguro | 0 de 3 | 0 de 1 |
| Velocidad de generación (prompt nuevo de ~34.800 tokens) | 92,7 tokens/s (con borrador) | 75,8 tokens/s |
| Velocidad de lectura de prompt | 3.230 tokens/s | 1.885 tokens/s |
| Memoria libre mínima (RAM / VRAM) | 15.343 MiB / 1.054 MiB (688 MiB sin drafting) | 12.570 MiB / 672 MiB sin borrador |

Hardware de prueba: un PC con RTX 4080 SUPER (16 GB) y 64 GB de RAM.

## Requisitos de hardware

- VRAM mínima observada: 672 MiB en llama.cpp y 1.054 MiB en Strata durante las ejecuciones principales, pero el modelo depende de `--moe-cache-fit` para mantener los expertos en RAM y cachear en tarjeta los de uso frecuente.
- RAM mínima observada: 12.570 MiB en llama.cpp y 15.343 MiB en Strata; el autor recomienda 64 GB de RAM y unos 45 GB de disco libre.
- GPU probada: RTX 4080 SUPER de 16 GB. El autor indica que está pensado para tarjetas de 16 GB.
- GPUs de mayor memoria (A100, H100, RTX 4090, etc.): no se han probado en la información proporcionada; con tarjetas más grandes el autor recomienda el paquete "Basalt" con expertos en 4 bits o el archivo original de ISTA-DASLab.
- Motores de despliegue: llama.cpp (versión b13728 o posterior, compilación oficial Linux CUDA 13.5) y Strata 0.2.44. No se menciona compatibilidad con vLLM, Ollama ni TGI.
- Latencia y throughput: 75,8 tokens/s de escritura y 1.885 tokens/s de lectura en llama.cpp; 92,7 tokens/s y 3.230 tokens/s en Strata con decodificación especulativa, para un prompt de ~34.800 tokens con un usuario.
- Descarga: 37,4 GiB (40,1 GB) del GGUF más 1,8 GB del mmproj de ISTA-DASLab. En Strata, el primer arranque añade 2,9 GB (modelo borrador, archivo de visión y tokenizador).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento observado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| L3Digital NemoChonk-Nano-95B-A7B-Heretic IQ3_S (este) | 95B totales / ~7B activos | 131.072 tokens | GPQA Diamond 90,4%; tool calling 95-96/100 | mistral-5-ecosystem-open-weight-license | GGUF en HF, llama.cpp y Strata |
| synthetic0x/NemoChonk-Nano-95B-A7B-Heretic | 95B totales / ~7B activos | no disponible | no disponible | no disponible | pesos base del modelo |
| ISTA-DASLab NemoChonk-Nano-95B-A7B-Preview GSQ-RCO GGUF | 95B totales / ~7B activos | no disponible | no disponible | no disponible | GGUF en HF (sin edición Heretic) |
| L3Digital NemoChonk-Nano-95B-A7B-Heretic Basalt | 95B totales / ~7B activos | no disponible | no disponible | no disponible | GGUF con expertos en 4 bits para tarjetas mayores |

No hay datos de benchmarks de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es una edición abliterated/Heretic: los mecanismos de rechazo están eliminados, por lo que puede producir contenido que otros modelos bloquearían. No es recomendable en producción orientada al público sin filtros externos.
- Riesgo de alucinación inherente a los modelos de lenguaje; el modo de razonamiento previo no elimina errores fácticos.
- La licencia mistral-5-ecosystem-open-weight-license puede imponer restricciones para uso comercial; hay que revisar el archivo LICENSE antes de desplegar.
- Idiomas soportados no documentados en la información disponible.
- En llama.cpp, palabras de control en el prompt como `[ARGS]` pueden interpretarse como tokens de control del modelo (issue abierto en el repositorio de llama.cpp).
- La decodificación especulativa con el modelo borrador de ISTA-DASLab resultó más lenta y consumió más VRAM en el equipo del autor en llama.cpp; solo se recomienda en Strata.
- Requiere `--moe-cache-fit` en llama.cpp: sin él, el autor reporta lecturas a una cuarta parte de la velocidad y escrituras a menos de la mitad en su configuración de 16 GB.
- La cuantización IQ3_S de 3,25 bits degrada la precisión frente a los pesos originales; para mayor fidelidad el autor remite al paquete Basalt (expertos en 4 bits) o al archivo de ISTA-DASLab.
- Los resultados de GPQA Diamond en Strata son de una sola ejecución y los de refusals en Strata se obtuvieron sin borrador, según indica el propio autor.
- En el comando de Strata, `--no-api-key` deja el servidor accesible sin clave a nivel local; hay que omitirlo si se expone a la red.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/L3Digital/NemoChonk-Nano-95B-A7B-Heretic-GSQ-RCO-IQ3_S-Strata-GGUF
- Modelo base (synthetic0x): https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
- Cuantización original de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF
- Paquete Basalt (expertos en 4 bits): https://huggingface.co/L3Digital/NemoChonk-Nano-95B-A7B-Heretic-Basalt
- Resultados de pruebas: https://huggingface.co/L3Digital/NemoChonk-Nano-95B-A7B-Heretic-GSQ-RCO-IQ3_S-Strata-GGUF/blob/main/TESTS.md
- Comparativa de paquetes locales sin censura: https://huggingface.co/datasets/L3Digital/uncensored-local-model-tests
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Versión b13728 de llama.cpp: https://github.com/ggml-org/llama.cpp/releases/tag/b13728
- Issue sobre palabras de control en llama.cpp: https://github.com/ggml-org/llama.cpp/issues/36007
- Motor Strata: https://github.com/Niko1221/Strata
- Instalación de Strata 0.2.44: https://github.com/Niko1221/Strata/blob/v0.2.44/docs/INSTALL.md
