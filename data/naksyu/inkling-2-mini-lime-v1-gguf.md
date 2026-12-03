# naksyu/Inkling-2-Mini-LIME-v1-GGUF

## Resumen

Inkling-2-Mini-LIME-v1-GGUF es un repositorio de cuantizaciones GGUF del modelo base thinkingmachines/Inkling-2-Mini, publicado por el usuario naksyu. No se trata de un modelo original, sino de una conversión a formato GGUF orientada a ejecución local con llama.cpp, e incluye además una versión cuantizada del adaptador LoRA (en bf16), el proyector de visión en F16 y un modelo draft DSpark para decodificación especulativa. El repositorio acumula 1056 descargas y un tamaño total de 20,1 GB.

El modelo base declarado tiene 405.110.784 parámetros (aproximadamente 405 millones), lo que lo sitúa en la categoría de modelos pequeños con capacidad multimodal (por la presencia del proyector de visión). La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales más allá de las obligaciones de atribución de dicha licencia.

La relevancia de este repositorio es práctica: permite ejecutar el modelo en hardware de consumo mediante cuantización Q4_K_M, e incorpora infraestructura para acelerar la inferencia (draft model para decodificación especulativa) y para tareas de visión. La model card está redactada en coreano y se limita a indicar que es un archivo de respaldo para pruebas personales y ejecución local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer multimodal, inferido por la presencia de proyector de visión) |
| Parametros totales | 405.110.784 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (modelo principal), Q8_0 (draft DSpark), bf16 (adaptador LoRA), F16 (proyector de visión) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (y safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base thinkingmachines/Inkling-2-Mini en la información proporcionada. Los parámetros totales (405 millones) y la existencia de un proyector de visión (mmproj) indican un modelo multimodal de tamaño compacto. El repositorio incluye un adaptador LoRA en formato GGUF, lo que sugiere que el modelo base admite ajuste fino mediante LoRA; no se especifica el dataset ni el propósito de dicho adaptador.

El repositorio incorpora un modelo draft DSpark cuantizado en Q8_0, pensado para decodificación especulativa, técnica que acelera la generación al proponer varios tokens con un modelo pequeño y verificarlos con el modelo principal. No se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento general, según las capacidades del modelo base (no detalladas en la información disponible).
- Procesamiento de imágenes: el repositorio incluye proyector de visión (mmproj-F16.gguf y BF16-mmproj.gguf), lo que habilita entrada multimodal.
- Ajuste mediante LoRA: se distribuye un adaptador GGUF en bf16.
- Aceleración por decodificación especulativa mediante el modelo draft DSpark.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible (el nombre del modelo base incluye "thinking", pero no se confirma en la información).

## Casos de uso

- Ejecución local en hardware de consumo: la cuantización Q4_K_M permite desplegar el modelo en equipos con GPU modesta o incluso en CPU mediante llama.cpp, útil para prototipado sin dependencia de la nube.
- Pruebas de inferencia multimodal: el proyector de visión incluido permite experimentar con tareas de imagen-texto (descripción de imágenes, respuesta a preguntas visuales) en local.
- Evaluación de decodificación especulativa: el draft model DSpark permite medir la ganancia de throughput frente a la generación estándar en un entorno controlado.
- Ajuste fino ligero: el adaptador LoRA en GGUF facilita experimentar con personalización del modelo sin reentrenar los pesos completos.
- Integración en pipelines de llama.cpp: el formato GGUF es compatible con llama.cpp y con servidores compatibles (por ejemplo, llama-server), lo que permite montar una API local para pruebas.
- Reproducción de experimentos: al ser un repositorio de respaldo, sirve para replicar configuraciones de muestreo concretas (temp 1.0, top-p 1.0, top-k 0, min-p 0.0) documentadas en la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 405 millones de parámetros, la cuantización Q4_K_M ocupa aproximadamente 0,3-0,4 GB de pesos; el modelo completo en memoria requiere alrededor de 1 GB o menos, según el contexto.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060, RTX 4060, RTX 4090 o incluso en iGPU con memoria unificada.
- Opciones de despliegue: llama.cpp (requiere una build reciente con soporte `inkling2_loop`, según la model card); también Ollama si se importa el GGUF manualmente.
- Latencia y throughput: no disponibles; la decodificación especulativa con el draft DSpark puede mejorar el throughput, pero no se aportan cifras.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (multimodal de ~400M parámetros) con datos verificables.

## Limitaciones y advertencias

- Repositorio no oficial: es una cuantización de terceros (naksyu), no publicada por el autor original del modelo; la calidad de la conversión GGUF no está verificada por thinkingmachines.
- Model card mínima: redactada en coreano, sin datos de arquitectura, contexto, idiomas ni benchmarks; no debe tomarse como documentación técnica completa.
- Requiere una build específica de llama.cpp con soporte `inkling2_loop`; versiones estándar pueden no cargar el modelo.
- Parámetros de muestreo documentados (temp 1.0, top-p 1.0, top-k 0, min-p 0.0) deben respetarse para reproducir el comportamiento esperado.
- Riesgo de alucinación: no cuantificado en la información disponible; en modelos pequeños suele ser más acusado.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia del modelo base original antes de desplegar en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/naksyu/Inkling-2-Mini-LIME-v1-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
