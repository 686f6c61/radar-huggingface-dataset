# keras/qwen2_5_vl_32b_instruct

## Resumen

`keras/qwen2_5_vl_32b_instruct` es una implementación en KerasHub del modelo Qwen2.5-VL en su variante de 32 mil millones de parámetros, publicada por el equipo de Keras. No se trata de un modelo entrenado desde cero por Keras, sino de una conversión de los pesos de Qwen2.5-VL-32B-Instruct de Alibaba al formato de KerasHub, lo que permite ejecutar el modelo indistintamente sobre los backends de JAX, TensorFlow y PyTorch con una única API de alto nivel.

El modelo es multimodal: combina un transformer causal de 64 capas con un codificador visual ViT de 32 capas y 1.280 dimensiones de embedding, fusionando ambos mediante un mecanismo de merge espacial. Está pensado para tareas de generación de texto condicionada por imagen, además de generación de texto puro, con una ventana de atención deslizante de 32.768 tokens configurada pero desactivada por defecto.

Su relevancia radica en la portabilidad: el mismo checkpoint puede desplegarse en infraestructuras JAX/TPU o PyTorch/GPU sin reescribir código, lo que simplifica la experimentación y el benchmarking cruzado de backends. El repositorio ocupa 68,3 GB en bfloat16, coherente con un modelo denso de 32B más el codificador visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (decoder-only) con codificador visual ViT |
| Parametros totales | 32B (aproximado por nombre del modelo; no confirmado en la model card) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (sliding_window_size; atención deslizante desactivada por defecto) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; el repo no documenta variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible en la model card |
| Formato de pesos | KerasHub (no safetensors ni GGUF; requiere `keras-hub`) |

Parámetros adicionales de configuración: `vocabulary_size` 152.064, `num_layers` 64, `num_query_heads` 40, `num_key_value_heads` 8 (GQA con ratio 5:1), `hidden_dim` 5.120, `intermediate_dim` 27.648, `rope_max_wavelength` 1.000.000, `mrope_section` [16, 24, 24], `tie_word_embeddings` False. Codificador visual: `patch_size` 14, `temporal_patch_size` 2, `embed_dim` 1.280, `depth` 32, `num_heads` 16, `spatial_merge_size` 2, `window_size` 112, bloques de atención completa en índices [7, 15, 23, 31].

## Arquitectura y entrenamiento

La arquitectura sigue el diseño de Qwen2.5-VL: un decoder transformer causal con atención multi-cabeza con query grouping (40 cabezas de query, 8 de key/value) y RMSNorm con epsilon 1e-6. El positional encoding es RoPE multimodal (mRoPE) con secciones [16, 24, 24] para las tres dimensiones (temporal, altura, anchura), con longitud de onda máxima de 1.000.000. No se usa sliding window attention por defecto pese a estar configurada con tamaño 32.768.

El codificador visual es un ViT con parches de 14×14, tamaño temporal 2, ventana de atención local de 112 y atención completa en los bloques 7, 15, 23 y 31. La salida del codificador (dimensión 1.280) se proyecta a 5.120 para alinearse con el espacio del decoder, con un merge espacial de factor 2 que reduce el número de tokens visuales. Los embeddings de palabra no están atados a la capa de salida (`tie_word_embeddings: False`).

No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición, ni si hubo RLHF/DPO en la información proporcionada. La model card es autogenerada por KerasHub y no incluye detalles de entrenamiento; estos deben consultarse en la documentación original de Qwen2.5-VL.

## Capacidades

- Generación de texto autoregresiva con vocabulario de 152.064 tokens.
- Comprensión de imágenes: el codificador ViT procesa imágenes con parches de 14×14 y merge espacial, permitiendo entrada de imagen y texto conjunta.
- Procesamiento de vídeo: el `temporal_patch_size` de 2 y el mRoPE con sección temporal sugieren soporte de secuencias de vídeo, aunque no se detalla en la card.
- Razonamiento multimodal: al ser la variante Instruct de Qwen2.5-VL, está alineada para seguir instrucciones y responder sobre contenido visual.
- Soporte multilingüe: no confirmado en la información disponible (el vocabulario de 152K es típico de modelos multilingües, pero no se documenta).
- Tool calling / function calling: no documentado en la model card.
- Modo thinking explícito: no documentado en la model card.
- Ejecución multi-backend: JAX, TensorFlow y PyTorch mediante KerasHub.

## Casos de uso

- Descripción y etiquetado automático de imágenes: el codificador visual con merge espacial permite generar descripciones detalladas o etiquetas estructuradas para catálogos de producto, moderación de contenido o accesibilidad.
- Extracción de información de documentos escaneados: al combinar visión y generación de texto, puede transcribir y estructurar datos de facturas, formularios o tickets en un único paso.
- Asistencia en investigación con soporte multi-backend: equipos que alternan entre TPU (JAX) y GPU (PyTorch) pueden usar el mismo checkpoint para reproducir experimentos sin conversión de pesos.
- Prototipado rápido de aplicaciones VLM: la API de KerasHub permite cargar el modelo con pocas líneas y probar prompts multimodales antes de invertir en un despliegue optimizado.
- Análisis de capturas de pantalla y UI: para generar descripciones de interfaces, detectar elementos o asistir en pruebas de accesibilidad visual.
- Educación y demostraciones: al ser un checkpoint de 32B con contexto de 32K, sirve para talleres donde se compara el rendimiento de JAX, TensorFlow y PyTorch sobre el mismo modelo.
- Generación de texto largo condicionada por imagen: con 32.768 tokens de ventana, adecuado para informes que requieren integrar varias imágenes y texto extenso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: en bfloat16, los 68,3 GB del repositorio implican al menos ~68 GB de VRAM solo para pesos, más overhead de activaciones y caché KV. En la práctica, se necesita un nodo multi-GPU o GPU de 80 GB con margen.
- GPU recomendadas: H100 80 GB (una o varias), A100 80 GB, o configuraciones multi-GPU con A100 40 GB. No cabe en RTX 4090 (24 GB) ni en consumer GPU de gama alta en bfloat16.
- Cuantización: no se documentan variantes cuantizadas en el repo; para caber en consumer GPU habría que cuantizar externamente, lo que no está soportado de forma nativa por este checkpoint de KerasHub.
- Opciones de despliegue: KerasHub con backend JAX, TensorFlow o PyTorch. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este formato de pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| keras/qwen2_5_vl_32b_instruct | ~32B | 32.768 | Si (ViT) | no disponible | KerasHub |
| Qwen2.5-VL-32B-Instruct (original) | 32B | 32.768 (ampliable) | Si (ViT) | no disponible en esta ficha | safetensors |
| Qwen2.5-VL-7B-Instruct | 7B | 32.768 | Si (ViT) | no disponible en esta ficha | safetensors |
| Llama 3.2 90B Vision | 90B | 128K | Si | Llama license | safetensors |

La comparativa se limita a datos de arquitectura; no se dispone de resultados de benchmarks para este checkpoint concreto que permitan comparar rendimiento real frente a las alternativas.

## Limitaciones y advertencias

- La model card es autogenerada por KerasHub y no documenta licencia, idiomas, dataset de entrenamiento ni evaluación; no debe asumirse ningún uso comercial permitido sin verificar la licencia del Qwen2.5-VL original.
- El formato de pesos es específico de KerasHub; no es directamente compatible con ecosistemas como vLLM, llama.cpp u Ollama, lo que limita las opciones de despliegue en producción.
- El tamaño de 32B en bfloat16 exige hardware de gama alta (80 GB o multi-GPU); no es viable en consumer GPU sin cuantización externa no documentada.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en descripciones de imágenes con texto pequeño o detalles ambiguos.
- La atención deslizante está desactivada por defecto (`use_sliding_window_attention: False`), por lo que el contexto efectivo puede estar limitado por la memoria disponible antes que por la ventana configurada.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información proporcionada.
- Al ser una conversión de pesos, cualquier limitación del Qwen2.5-VL-32B-Instruct original se hereda, pero no se detalla en esta ficha.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validación comunitaria de esta conversión concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keras/qwen2_5_vl_32b_instruct
- Documentación de Qwen2.5-VL en KerasHub: https://keras.io/api/keras_hub/models/qwen2_5_vl
- Documentación de Keras: https://keras.io/
- Keras 3 (multi-backend): https://keras.io/keras_3/
- Documentación de model cards de Hugging Face: https://huggingface.co/docs/hub/model-cards
