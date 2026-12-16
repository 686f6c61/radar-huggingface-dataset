# GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q6_K

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF-Q6_K es una cuantización en formato GGUF con precisión Q6_K de un modelo de tipo mixture-of-experts (MoE) denominado Qwen4-35B-A3B-Uncensored, publicado por el usuario GCSA-AiLab. El repositorio contiene únicamente los pesos cuantizados (21 particiones GGUF más un proyector de visión en Q8_0) y está pensado para su carga en runtimes compatibles con el formato GGUF, como llama.cpp u oMLX. Según los metadatos del Hub, el modelo completo tiene 55.518.065.792 parámetros, aunque la nomenclatura "35B-A3B" sugiere aproximadamente 35 miles de millones de parámetros totales y unos 3 miles de millones activos por token; esta discrepancia no está aclarada en la información disponible.

La etiqueta "Uncensored" indica que se ha modificado el comportamiento de rechazo del modelo base, lo que según la propia model card puede debilitar las salvaguardas de seguridad. El modelo declara soporte para inglés y chino, licencia Apache-2.0 y capacidad de entrada de imágenes mediante el proyector `mmproj`. El repositorio tiene un tamaño de 42,0 GB y la descarga indicada por el autor es de aproximadamente 39,089 GiB.

Su relevancia radica en ofrecer una versión cuantizada de un MoE grande con capacidad multimodal y contexto conversacional, orientada a despliegues locales o en entornos con recursos limitados, aunque con las advertencias propias de un modelo sin censura y de un runtime que debe soportar extensiones específicas (`qwen4exp`, tokenizador nativo, PLE IQ4_NL y HC).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer; detalles internos no disponibles |
| Parametros totales | 55.518.065.792 (según metadatos del Hub); la nomenclatura indica ~35B |
| Parametros activos | ~3B (según el sufijo "A3B"; no confirmado en la información) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q6_K (este repositorio); proyector de visión en Q8_0; el autor menciona PLE IQ4_NL y HC en otros repositorios |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (21 particiones Q6_K) + mmproj Q8_0 |

## Arquitectura y entrenamiento

El modelo base es un mixture-of-experts (MoE) de tipo transformer, según las etiquetas del repositorio (`mixture-of-experts`). La nomenclatura "35B-A3B" indica aproximadamente 35 mil millones de parámetros totales con unos 3 mil millones activos por token, patrón habitual en modelos MoE que buscan reducir el coste computacional por token manteniendo una capacidad paramétrica alta. No obstante, los metadatos del Hub reportan 55.518.065.792 parámetros totales, cifra que no concuerda con la nomenclatura y que no se explica en la información disponible.

El autor indica que el runtime debe soportar `qwen4exp`, el tokenizador nativo, PLE IQ4_NL y HC, lo que sugiere extensiones específicas de arquitectura o cuantización propias de la familia Qwen4. También se mencionan archivos MTP (multi-token prediction) opcionales, lo que apunta a decodificación especulativa o predicción multi-token como innovación técnica. No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo deriva de una versión "Uncensored", lo que implica una modificación del comportamiento de rechazo respecto al modelo original.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento y respuesta a instrucciones de propósito general (pipeline `text-generation`).
- Entrada de imágenes mediante el proyector de visión `mmproj-Qwen4-35B-A3B-Uncensored-Q8_0.gguf` (capacidad multimodal).
- Soporte de predicción multi-token (MTP) si el runtime carga los archivos MTP opcionales.
- Comportamiento de rechazo reducido ("Uncensored"), lo que amplía el rango de respuestas generadas.
- Soporte de tool calling / function calling: no disponible en la información.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la información.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información.

## Casos de uso

- Despliegue local de un MoE grande en estaciones de trabajo con GPU de consumo o servidores pequeños: la cuantización Q6_K reduce el peso a ~39 GiB, permitiendo ejecutar un modelo de decenas de miles de millones de parámetros en hardware que no soportaría los pesos en precisión completa.
- Asistente conversacional multilingüe inglés-chino: el modelo declara soporte para ambos idiomas y puede gestionar diálogos multi-turno, aunque la longitud de contexto no está documentada.
- Análisis de imágenes en local: el proyector `mmproj` en Q8_0 permite describir, clasificar o extraer información de imágenes junto con el modelo de texto.
- Investigación sobre comportamiento de modelos sin censura: útil para estudiar diferencias de rechazo y sesgo frente a versiones alineadas, siempre con supervisión humana.
- Generación de texto creativo sin restricciones de rechazo: escritura de ficción, guiones o contenido donde las salvaguardas estándar limitan la respuesta.
- Integración en pipelines de inferencia con llama.cpp u oMLX: el formato GGUF y las particiones permiten servir el modelo en entornos con requisitos de memoria acotados.
- Evaluación comparativa de cuantizaciones: el repositorio Q6_K sirve para medir la pérdida de calidad frente a otras precisiones (Q4, Q8) del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa ~42,0 GB en disco y la descarga es de ~39,089 GiB; en Q6_K se requiere aproximadamente esa cantidad de memoria más overhead de contexto y KV cache, por lo que se necesita una GPU con 48 GB o más (A6000, A100 80GB, H100) o bien descarga parcial a RAM/CPU.
- GPU recomendadas: A100 80GB, H100, RTX A6000 48GB; en GPUs de consumo (RTX 4090 24GB) no cabe completo en VRAM y requeriría offloading a RAM del sistema.
- Cabe en consumer GPU: no de forma completa; solo con offloading parcial o cuantizaciones más agresivas (no incluidas en este repositorio).
- Opciones de despliegue: llama.cpp, oMLX (mencionado por el autor), y cualquier runtime que soporte GGUF con las extensiones `qwen4exp`, tokenizador nativo, PLE IQ4_NL y HC. vLLM, TGI y Ollama no están confirmados en la información.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF-Q6_K | ~35B totales / ~3B activos (según nomenclatura); 55,5B según metadatos | No disponible | Apache-2.0 | GGUF Q6_K | Multimodal (mmproj), sin censura |
| Modelos MoE de la familia Qwen (p. ej. Qwen2.5-MoE) | ~14B-57B según variante | Hasta 32K-128K según versión | Apache-2.0 en algunas variantes | Safetensors, GGUF | No disponibles en la información proporcionada |
| Mixtral 8x7B | ~46,7B totales / ~12,9B activos | 32K | Apache-2.0 | Safetensors, GGUF | Referencia MoE open source; datos no verificados en esta búsqueda |

No se dispone de datos suficientes para una comparativa cuantitativa fiable con alternativas concretas; los valores de la tabla para modelos externos son orientativos y no provienen de la información proporcionada.

## Limitaciones y advertencias

- El modelo es una versión "Uncensored": la model card advierte explícitamente de que los cambios en el comportamiento de rechazo pueden debilitar las salvaguardas y recomienda revisar la calidad y seguridad de las salidas.
- Riesgo de alucinación: no hay datos de benchmarks que permitan estimarlo; en modelos sin alineación completa el riesgo puede ser mayor.
- Idiomas limitados a inglés y chino; no se declara soporte para español ni otros idiomas.
- Longitud de contexto no documentada, lo que dificulta planificar cargas de trabajo con ventanas largas.
- Licencia Apache-2.0: permite uso comercial, pero deben conservarse los avisos de licencia, copyright y atribución; el software de runtime tiene sus propios términos.
- El repositorio contiene solo la cuantización Q6_K; no se incluyen los pesos originales ni otras precisiones.
- El runtime debe soportar extensiones específicas (`qwen4exp`, tokenizador nativo, PLE IQ4_NL, HC); runtimes genéricos pueden no cargar el modelo correctamente.
- La discrepancia entre el número de parámetros del Hub (55,5B) y la nomenclatura (35B) no está resuelta en la información disponible.
- No se debe usar el modelo para causar daño ni infringir la ley, según la propia model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q6_K
- Modelo base: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored
- Repositorio GGUF original: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF
- Archivo MTP opcional: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF/blob/6584eacf216cd04ff6a232e527df991f7140a60b/mtp/mtp-Qwen4-35B-A3B-Uncensored-Q8_0.gguf
- Guía original: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF/blob/6584eacf216cd04ff6a232e527df991f7140a60b/README.md
- Licencia: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q6_K/blob/main/LICENSE
