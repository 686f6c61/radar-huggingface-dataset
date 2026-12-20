# 1bit-MONSTER/Zamba2-VL-2.7B-GGUF

## Resumen

Zamba2-VL-2.7B-GGUF es la conversión a formato GGUF del modelo multimodal Zamba2-VL-2.7B de Zyphra, publicada por el usuario 1bit-MONSTER dentro de su familia de cuantizaciones para el motor 1bit y para llama.cpp. El modelo combina el lenguaje Zamba2 (arquitectura híbrida Mamba2 + atención) con una torre de visión Qwen2.5-VL, lo que le permite procesar texto e imágenes en conversaciones multi-turno.

La relevancia de esta ficha radica en que el repositorio incluye no solo los pesos cuantizados (Q8_0 en el lenguaje y F16 en la torre de visión), sino también mediciones reproducibles de calidad (divergencia KL frente a BF16) y de velocidad en CPU con `llama-bench`, algo poco habitual en cuantizaciones comunitarias. El autor documenta además limitaciones concretas de su propio motor (fallos en la ruta GPU HRX para esta arquitectura y para peticiones con imagen), lo que facilita evaluar si el modelo encaja en un despliegue real.

Con 2992 descargas y licencia Apache 2.0 heredada del modelo base, es una opción práctica para probar capacidades visión-lenguaje en hardware modesto mediante llama.cpp o el motor 1bit, siempre que se asuma la ruta CPU para las imágenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Zamba2 (bloques Mamba2 + atención) con torre de visión Qwen2.5-VL |
| Parametros totales | 3.828.645.280 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (lenguaje), F16 (torre de visión, `mmproj`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Zamba2-VL-2.7B-Q8_0.gguf` + `mmproj-Zamba2-VL-2.7B-F16.gguf`) |

## Arquitectura y entrenamiento

El modelo base Zyphra/Zamba2-VL-2.7B emplea el bloque híbrido Zamba2, que alterna capas Mamba2 (modelos de espacio de estados) con capas de atención, y le añade una torre de visión basada en Qwen2.5-VL para el procesamiento de imágenes. La conversión GGUF de 1bit-MONSTER separa explícitamente ambos componentes: el lenguaje cuantizado a Q8_0 y la torre de visión en F16 como archivo `mmproj`, siguiendo el esquema estándar de llama.cpp para modelos multimodales.

El conversor es propio del proyecto 1bit (PRs #16 y #17 de su fork de llama.cpp) e incluye una plantilla de chat (`--jinja`) que coloca las imágenes del mismo modo que la implementación original de Zyphra. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; estos datos corresponden al modelo base y no están documentados en la ficha proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno (etiqueta `conversational` en el Hub).
- Comprensión de imágenes: descripción de contenido visual, incluyendo layout y texto en la escena (validado con una imagen sintética con formas geométricas y texto "HELLO 42").
- Integración multimodal texto + imagen mediante la torre Qwen2.5-VL en F16.
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- Soporte de plantilla de chat embebida para llama.cpp con `--jinja`.
- Capacidades de razonamiento, código, matemáticas, tool calling o agentes: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Descripción y etiquetado de imágenes en pipelines de datos: el modelo puede generar descripciones textuales de imágenes para enriquecer datasets o índices de búsqueda, ejecutándose en CPU con el `mmproj` F16 y el lenguaje Q8_0.
- Extracción de información de capturas y documentos simples: la validación del autor con texto "HELLO 42" y formas geométricas indica capacidad para leer texto y distinguir elementos visuales, útil para OCR asistido en entornos sin GPU.
- Asistentes conversacionales con entrada visual en hardware modesto: con 3.8B parámetros totales y cuantización Q8_0, el modelo cabe en equipos de consumo y puede servir de backend para un chatbot que reciba imágenes de usuario vía llama.cpp.
- Pruebas de integración de modelos híbridos Mamba2 en producción: útil para equipos que quieran evaluar el comportamiento de una arquitectura de espacio de estados frente a transformers puros antes de comprometerse con modelos mayores.
- Evaluación comparativa de cuantizaciones: las métricas de KLD (0.001116 de media, 97.623 % de mismo top-1) y de velocidad en CPU (53.8 tok/s en prefill, 12.8 tok/s en decode) permiten usar el repositorio como referencia para decidir si Q8_0 es suficiente en una tarea dada.
- Prototipado de aplicaciones visión-lenguaje con el motor 1bit: el comando `1bit serve` con `--mmproj` y `--device cpu` ofrece una vía directa para desplegar el modelo localmente sin infraestructura GPU.

## Benchmarks y rendimiento

El autor publica métricas de calidad de la cuantización (Q8_0 frente a referencia BF16, en CPU, con `llama-perplexity --kl-divergence` sobre 16 ventanas de 512 tokens de wikitext-2) y de velocidad con `llama-bench`:

| Metrica | Valor |
|---|---|
| Mean KLD (Q8_0 vs BF16) | 0.001116 ± 0.000034 |
| Same top-1 | 97.623 ± 0.239 % (SE agrupada 0.210 % sobre 16 chunks) |
| Max KLD | 0.075063 |
| Prefill pp512 (CPU, Q8_0) | 53.8 ± 13.6 tok/s |
| Decode tg128 (CPU, Q8_0) | 12.8 ± 0.7 tok/s |
| Similitud de embeddings de visión vs transformers | coseno por token 0.99989 (CPU) y 0.99944 (Vulkan) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 5.4 GB en total (lenguaje Q8_0 + torre de visión F16); la inferencia con ambos componentes requiere del orden de 5-6 GB de memoria, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no disponible. El autor solo documenta ejecución en CPU (`--device none -ngl 0 -t 4`) y en Vulkan para la validación de embeddings de visión.
- Cabe en GPU de consumo: no confirmado en la información disponible; por tamaño (≈3.8B parámetros en Q8_0) es plausible en GPUs con 8 GB o más, pero el autor no lo valida.
- Opciones de despliegue: motor 1bit (`1bit serve -m ... --mmproj ...`), llama.cpp (fork del autor, con `--jinja`), y la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints tipo servidor.
- Latencia y throughput: en CPU con Q8_0, 53.8 tok/s en prefill y 12.8 tok/s en decode (3 repeticiones, 4 hilos). No hay datos de GPU.
- Advertencia de hardware: en 1bit OS v2026.49-rc1 la GPU HRX no puede servir esta arquitectura (error "Compute error" por un nodo de copia de estado no soportado, engine#3491); las peticiones con imagen abortan en la torre de visión en HRX (engine#3549) y funcionan en CPU (`--device cpu`).

## Comparativa con modelos similares

No se dispone de datos comparativos oficiales en la información proporcionada. Como referencia estructural, el modelo base es Zyphra/Zamba2-VL-2.7B (Apache 2.0), del que esta ficha es una conversión GGUF; no se han documentado comparaciones con otros modelos visión-lenguaje de tamaño similar (por ejemplo, variantes de Qwen2.5-VL o Gemma) en el material disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Zamba2-VL-2.7B-GGUF (esta ficha) | 3.83B | no disponible | Apache 2.0 | GGUF (Q8_0 + mmproj F16) | Conversión comunitaria con métricas de KLD y velocidad CPU |
| Zyphra/Zamba2-VL-2.7B | no disponible | no disponible | Apache 2.0 | safetensors (base) | Modelo original; referencia BF16 usada por el autor |
| Otros modelos visión-lenguaje de ~3B | no disponible | no disponible | no disponible | no disponible | Sin datos en la información proporcionada |

## Limitaciones y advertencias

- La ruta GPU HRX del motor 1bit no sirve esta arquitectura en la versión v2026.49-rc1 (engine#3491); el autor indica que hay un fix posterior a rc1 pero no está re-probado para Zamba2.
- Las peticiones con imagen fallan en la GPU HRX (engine#3549); deben ejecutarse en CPU (`--device cpu`). El texto no se ve afectado.
- Solo se publica un nivel de cuantización (Q8_0) y no se registra la receta de conversión (comando del cuantizador y sha256 de origen) en la tarjeta, según la auditoría de publicación (engine#3723); no hay escalera de cuantizaciones vecinas para comparar.
- No existe ruta Loom para el bloque híbrido Zamba2 en el pin actual del proyecto (engine#3741).
- Riesgo de alucinación y sesgos: no documentados en la información disponible; como modelo de 3.8B parámetros, es razonable esperar limitaciones propias de su escala, pero no hay evidencia publicada en la ficha.
- Longitud de contexto e idiomas soportados no disponibles, lo que impide garantizar su idoneidad para tareas de contexto largo o multilingües.
- Licencia Apache 2.0: permite uso comercial, pero se hereda del modelo base y conviene verificar las condiciones del repositorio original de Zyphra.
- La validación visual del autor se limita a una imagen sintética simple; no hay evaluación exhaustiva de la torre de visión en escenarios reales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Zamba2-VL-2.7B-GGUF
- Modelo base: https://huggingface.co/Zyphra/Zamba2-VL-2.7B
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Fork de llama.cpp del autor: https://github.com/1bit-MONSTER/llama.cpp
- PR del conversor (llama.cpp #16): https://github.com/1bit-MONSTER/llama.cpp/pull/16
- PR del conversor (llama.cpp #17): https://github.com/1bit-MONSTER/llama.cpp/pull/17
- Issue de fallo en GPU HRX (engine#3491): https://github.com/1bit-MONSTER/engine/issues/3491
- Issue de fallo de visión en HRX (engine#3549): https://github.com/1bit-MONSTER/engine/issues/3549
- Auditoría de publicación (engine#3723): https://github.com/1bit-MONSTER/engine/issues/3723
- Seguimiento de ruta Loom (engine#3741): https://github.com/1bit-MONSTER/engine/issues/3741
- Fix de nodo de copia de estado (llama.cpp#510): https://github.com/1bit-MONSTER/llama.cpp/pull/510
