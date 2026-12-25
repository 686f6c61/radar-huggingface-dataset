# mradermacher/Wicked-Irrlicht-Untied-26B-A4B-GGUF

## Resumen

Wicked-Irrlicht-Untied-26B-A4B-GGUF es un repositorio de cuantizaciones GGUF estáticas generadas por mradermacher a partir del modelo base Wicked-Irrlicht-Untied-26B-A4B, publicado por el usuario armstrong64 en Hugging Face. Se trata, por tanto, de un artefacto de conversión y empaquetado para inferencia local con llama.cpp y ecosistemas compatibles, no de un modelo entrenado desde cero por el autor del repositorio.

El nombre del modelo indica una arquitectura de tipo mezcla de expertos (MoE) con 26 000 millones de parámetros totales y aproximadamente 4 000 millones de parámetros activos por token, una configuración habitual en modelos diseñados para equilibrar capacidad y coste de inferencia. El repositorio ofrece múltiples niveles de cuantización, desde Q2_K hasta Q8_0 y F16, lo que permite desplegar el modelo en hardware muy distinto según la memoria disponible.

Su relevancia es práctica: facilita ejecutar un modelo de 26B en GPU de consumo o en CPU mediante formatos comprimidos. La información pública disponible es, sin embargo, muy escasa: la model card solo declara los parámetros de conversión y la lista de cuantizaciones, sin detalles sobre arquitectura interna, datos de entrenamiento, licencia, idiomas ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE segun nomenclatura del nombre (26B totales, A4B activos); detalles no disponibles |
| Parametros totales | 26 mil millones (segun nombre del modelo) |
| Parametros activos | aproximadamente 4 mil millones (segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en formato HF |
| Version de cuantizacion | quantize_version 2 |
| Tensor de salida cuantizado | si (output_tensor_quantised: 1) |
| Tipo de conversion | hf |
| Tensor mmproj incluido | no (skip_mmproj: 1) |

## Arquitectura y entrenamiento

La única información arquitectónica disponible procede del nombre del modelo: 26B de parámetros totales con 4B activos, lo que implica una arquitectura de mezcla de expertos con enrutamiento por token. No se especifica el número de expertos, el ratio de activación, la atención utilizada (completa, lineal o híbrida), ni la longitud de contexto soportada.

Respecto al entrenamiento, la model card no incluye datos sobre volumen de tokens, composición del dataset, técnicas de alineación (RLHF, DPO, RLVR) ni innovaciones técnicas. El repositorio únicamente documenta el proceso de cuantización GGUF: conversión desde formato HF, cuantización estática en versión 2, cuantización del tensor de salida y exclusión del tensor mmproj, lo que indica que la conversión no incluye componente de visión.

## Capacidades

- Generación de texto autoregresiva en formato GGUF, ejecutable con llama.cpp y derivados.
- Razonamiento y generación de código: no disponibles de forma verificada; no hay documentación específica.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades multimodales: no disponibles; el tensor mmproj se ha omitido explícitamente en la conversión.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Inferencia local en estación de trabajo con GPU de consumo: las cuantizaciones Q4_K_M o IQ4_XS permiten cargar un modelo de 26B con 4B activos en GPUs con 16-24 GB de VRAM, ejecutando el modelo mediante llama.cpp o servidores compatibles.
- Despliegue en CPU de bajo coste: las variantes Q2_K y Q3_K reducen el peso en memoria lo suficiente para ejecutar el modelo en servidores sin GPU, con latencia mayor pero sin dependencia de aceleradores.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece doce niveles de cuantización del mismo modelo, lo que permite medir la degradación de calidad frente a la reducción de memoria en un caso concreto.
- Prototipado de aplicaciones de chat: integración en interfaces tipo Ollama o LM Studio para pruebas exploratorias, aunque sin garantías documentadas de calidad ni de licencia.
- Investigación sobre eficiencia de MoE: al ser un MoE con ratio 26B/4B, sirve para estudiar el compromiso entre parámetros totales y activos en inferencia con distintos niveles de compresión.
- Pipelines de generación de texto por lotes en entornos con memoria limitada: el formato GGUF y la cuantización permiten procesar lotes en hardware modesto cuando no se requiere la máxima fidelidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño de 26B y el formato GGUF, las cuantizaciones Q4 rondarían el rango de 14-16 GB y las Q8_0 el de 26-28 GB, estimaciones orientativas no confirmadas por el autor.
- GPU recomendadas: no disponibles en la documentación del repositorio.
- Cabe en GPU de consumo: previsiblemente sí con cuantizaciones Q4 o inferiores en GPUs de 16-24 GB, sin confirmación oficial.
- Opciones de despliegue: llama.cpp y herramientas compatibles con GGUF (como servidores basados en llama.cpp); no se documenta soporte específico para vLLM, TGI u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Wicked-Irrlicht-Untied-26B-A4B-GGUF | 26B totales, 4B activos | no disponible | no disponible | GGUF | Hugging Face, 0 descargas |
| Wicked-Irrlicht-Untied-26B-A4B (base) | 26B totales, 4B activos | no disponible | no disponible | formato HF | Hugging Face, repo de armstrong64 |
| Otras alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar rendimiento, y la escasa documentación del repositorio impide identificar alternativas equivalentes con rigor.

## Limitaciones y advertencias

- La licencia no está indicada: no se recomienda su uso comercial sin verificar previamente la licencia del modelo base en el repositorio de armstrong64.
- El repositorio tiene 0 descargas y 0 likes y fue creado el mismo día de su publicación; no hay evidencia de validación por la comunidad.
- El autor únicamente documenta parámetros de cuantización; no hay información sobre calidad, idiomas, sesgos ni alucinaciones.
- Es un artefacto derivado: cualquier limitación del modelo base se hereda, y el autor del GGUF no realiza entrenamiento ni ajuste.
- El tensor mmproj se ha excluido (skip_mmproj: 1), por lo que no se debe esperar funcionalidad multimodal.
- Las cuantizaciones de menor precisión (Q2_K, Q3_K) pueden degradar notablemente la calidad; no hay mediciones públicas que cuantifiquen esta pérdida.
- No se especifica la longitud de contexto real; el uso con contextos largos no está garantizado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Wicked-Irrlicht-Untied-26B-A4B-GGUF
- Modelo base: https://huggingface.co/armstrong64/Wicked-Irrlicht-Untied-26B-A4B
