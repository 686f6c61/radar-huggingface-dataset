# AnChill/Tintser-TransB-1.2

## Resumen

Tintser TransB 1.2 es un modelo de traducción automática neuronal vietnamita-inglés en ambas direcciones (vi↔en) desarrollado por el equipo Tintser. Se trata de un transformer encoder-decoder de tipo Seq2Seq con normalización pre-norm, implementado en PyTorch con código propio y no basado en la arquitectura Llama. Cuenta con aproximadamente 100,83 millones de parámetros en precisión fp32 y una ventana de posición máxima de 512 tokens.

El modelo se entrenó durante 80.000 pasos sobre unos 5,5 millones de pares de frases procedentes de los corpus PhoMT y MTet, lo que equivale a menos de una época completa sobre el conjunto filtrado. Utiliza un tokenizador SentencePiece/BPE propio con un vocabulario de 24.000 tokens, embeddings compartidos entre encoder y decoder y pesos de salida atados al embedding de entrada. La dirección de traducción se controla mediante los tokens especiales `<2en>` y `<2vi>`, y la inferencia se realiza con decodificación greedy.

Su relevancia es limitada pero real: se trata de un checkpoint pequeño, entrenado en una única Tesla T4, con licencia Apache 2.0 y publicado con todos los artefactos necesarios para reproducir la inferencia (pesos en safetensors, configuración, tokenizador y código de arquitectura). Es un punto de partida útil para experimentar con traducción vi-en de bajo coste, aunque sus propios resultados internos muestran una calidad todavía lejos de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Seq2Seq encoder-decoder, pre-norm, implementación PyTorch propia (no Llama) |
| Parametros totales | 100.829.184 (~100,83 M) en fp32 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (`max_pos=512`, límite posicional del modelo) |
| Tipos de cuantizacion | No disponible (solo se publican pesos fp32 en safetensors) |
| Idiomas soportados | Vietnamita (vi) e inglés (en), en ambos sentidos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), con `config_transb.json` y `tokenizer_transb.json` |

Otros hiperparámetros declarados: `d_model=512`, `ffn_dim=2048`, `num_heads=8`, `enc_layers=12`, `dec_layers=12`, `dropout=0.1`, `vocab_size=24000`.

## Arquitectura y entrenamiento

El modelo sigue un diseño encoder-decoder Transformer clásico con pre-norm: 12 capas en el encoder y 12 en el decoder, dimensión de modelo 512, dimensión de feed-forward 2048 y 8 cabezas de atención. El tokenizador es un SentencePiece/BPE propio de 24.000 tokens. Los embeddings de entrada se comparten entre encoder y decoder y la proyección de salida está atada a `embed_tokens.weight`, de modo que el state dict contiene un único tensor de embedding. La dirección de traducción se indica con los tokens `<2en>` y `<2vi>` y la generación usa decodificación greedy, sin búsqueda por haz ni muestreo.

El entrenamiento se realizó en una GPU Tesla T4 (Kaggle) durante 80.000 pasos con batch 32 y acumulación de gradiente 2, es decir, 64 pares de frases por paso. Sobre unos 5,5 millones de pares tras el proceso de fusión y filtrado, esto supone aproximadamente 0,93 épocas. Los datos provienen de PhoMT y MTet; la model card advierte explícitamente de que la licencia de esos conjuntos no está confirmada en el repositorio y debe verificarse en las fuentes originales antes de un uso comercial o de redistribución. El checkpoint publicado es `best_80k.pt` (paso 80.000), con una pérdida de validación de 3,2014. No se documenta uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Traducción automática bidireccional vietnamita ↔ inglés, seleccionando la dirección con los tokens `<2en>` y `<2vi>`.
- Generación de texto condicionada a una secuencia fuente, con decodificación greedy determinista.
- Manejo de frases cortas y de uso cotidiano con resultados aceptables en los ejemplos de la model card (por ejemplo, "The weather is nice today." → "Thời tiết đẹp hôm nay.").
- Inferencia en PyTorch mediante un script propio (`translate.py`) y una definición de arquitectura autocontenida (`tintser_transb.py`).
- No soporta tool calling ni function calling.
- No dispone de modo de razonamiento ni de etiquetas think.
- No tiene capacidades multimodales (ni visión ni audio).
- No se ha documentado comportamiento de agente ni razonamiento multi-paso.
- El soporte multilingüe se limita estrictamente a vietnamita e inglés.

## Casos de uso

- Traducción de frases cortas en aplicaciones de mensajería: el modelo puede traducir mensajes individuales de menos de 512 tokens en ambos sentidos con un coste de cómputo mínimo, adecuado para prototipos o demos educativas.
- Preprocesado de corpus vi-en en investigación: como generador de traducciones preliminares para construir conjuntos de datos o comparar enfoques de tokenización y arquitectura, dado que el código y los pesos son abiertos.
- Aplicaciones de bajo recursos en local: al ocupar unos 0,4 GB en fp32, puede ejecutarse en CPU o en GPUs de gama entrada sin infraestructura especializada.
- Evaluación comparativa de arquitecturas encoder-decoder: sirve como línea base reproducible (con hyperparámetros y datos documentados) frente a modelos de traducción más grandes.
- Traducción de titulares, etiquetas y textos muy breves en interfaces de usuario, donde la ventana de 512 tokens no supone una limitación y el determinismo de la decodificación greedy facilita las pruebas.
- Fines didácticos en cursos de traducción automática neuronal: el repositorio incluye configuración, tokenizador, arquitectura y scripts, lo que permite estudiar el flujo completo de entrenamiento e inferencia de un Seq2Seq.
- Traducción asistida con revisión humana obligatoria: en documentos internos de baja criticidad donde el coste de revisión compensa el ahorro frente a un traductor comercial, siempre que se acepte la tasa de error documentada.

## Benchmarks y rendimiento

Los datos disponibles son evaluaciones internas del autor, no benchmarks estándar.

Pérdida de validación en el conjunto de desarrollo interno, con el mismo protocolo de evaluación:

| Version | Step | Val loss |
|---|---:|---:|
| 1.0 (25K) | 25.000 | 3,5342 |
| 1.1 (50K) | 50.000 | 3,3098 |
| 1.2 (80K) | 80.000 | 3,2014 |

Benchmark propio de 100 frases (50 vi→en y 50 en→vi), puntuado a mano con rúbrica 0/0,5/1, decodificación greedy y el mismo prompt:

| Version | VI→EN (/50) | EN→VI (/50) | Total (/100) |
|---|---:|---:|---:|
| 1.0 (25K) | 21,0 | 26,5 | 47,5 |
| 1.1 (50K) | 29,5 | 36,0 | 65,5 |
| 1.2 (80K) | 31,0 | 36,0 | 67,0 |

El propio autor advierte de que se trata de un benchmark pequeño, escrito por el equipo, puntuado de forma manual y subjetiva, y que solo debe usarse para observar tendencias. No hay resultados publicados de MMLU, HumanEval, GSM8K ni de conjuntos de traducción estándar como WMT o FLORES.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,4-0,5 GB en fp32 por el tamaño del state dict; el pico durante la carga y la atención añaden un margen modesto.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; el modelo se entrenó en una Tesla T4 y se ha probado en Kaggle.
- Cabe en GPU de consumo sin problema: GTX 1660, RTX 3060, RTX 4060 y superiores lo ejecutan con holgura; también es viable en CPU para volúmenes pequeños.
- Opciones de despliegue: inferencia directa en PyTorch con `translate.py`. No es compatible con llama.cpp tal como se publica: la arquitectura encoder-decoder es custom y requeriría portar la arquitectura y escribir un conversor GGUF. Tampoco se documenta soporte para vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles. La decodificación greedy, paso a paso y sin batching documentado, implica una latencia proporcional a la longitud de la frase de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Tintser TransB 1.2 | ~100,8 M | 512 tokens | vi, en | Apache 2.0 | safetensors (PyTorch custom) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de resultados de modelos comparables de la misma categoría (traducción vi-en de ~100 M de parámetros) ni de datos de rendimiento frente a ellos, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Tamaño reducido (~100 M de parámetros) y menos de una época de entrenamiento: la calidad es limitada, como reconoce el propio autor.
- Errores frecuentes en lenguaje coloquial, expresiones idiomáticas, frases ambiguas o polisémicas y oraciones largas.
- Tendencia a la traducción literal y pérdida de matiz: los ejemplos documentados incluyen "Điện thoại tôi hết pin rồi." → "My phone's all over." (significado incorrecto) y "My phone is dead." → "điện thoại của tôi đã chết." (calco, matiz erróneo).
- La decodificación greedy puede producir repeticiones y frases poco naturales; no hay búsqueda por haz configurada.
- Asimetría entre direcciones: en el benchmark interno, vi→en rinde peor que en→vi (31,0 frente a 36,0 sobre 50).
- Límite estricto de 512 tokens de posición: no admite documentos largos sin segmentación previa.
- La licencia del modelo es Apache 2.0, pero la licencia de los datos de entrenamiento (PhoMT y MTet) no está confirmada en la model card y debe verificarse antes de distribuir el modelo o usarlo comercialmente.
- No ejecuta en llama.cpp sin un port manual de la arquitectura y un conversor GGUF.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia externa de validación por parte de la comunidad.
- El benchmark publicado es interno, de 100 frases, puntuado a mano y subjetivo; no debe tomarse como medida fiable de calidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AnChill/Tintser-TransB-1.2
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información disponible.
