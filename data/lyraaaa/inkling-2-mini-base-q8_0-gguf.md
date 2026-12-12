# lyraaaa/Inkling-2-Mini-Base-Q8_0-GGUF

## Resumen

Inkling 2 Mini Base Q8_0 es una cuantización en formato GGUF del modelo base multimodal Inkling 2 Mini Base, desarrollado por Thinking Machines Lab. Se trata de un modelo de arquitectura MoE (mixture of experts) de aproximadamente 26.070 millones de parámetros totales, publicado originalmente con pesos en precisión mixta NVFP4 y MXFP8, que el autor de esta conversión (usuario lyraaaa) desempaquetó a BF16 y cuantizó posteriormente a Q8_0 mediante llama.cpp.

El modelo es un checkpoint preentrenado (base), no ajustado para instrucciones ni conversación: no incluye plantilla de chat y continúa texto de forma directa. Su pipeline declarado es image-text-to-text, lo que indica capacidad de entrada de imágenes además de texto, mediante un proyector visual separado (mmproj) que se distribuye en BF16.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE multimodal de 26B en entornos de inferencia locales compatibles con llama.cpp, con licencia Apache 2.0, aunque con las limitaciones propias de un modelo base sin alineación. La información pública disponible es escasa y muchos parámetros técnicos no están documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer; soporte de vision mediante proyector multimodal |
| Parametros totales | 26.070.385.152 (aprox. 26,07 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de la model card usa -c 2048, sin confirmar máximo) |
| Tipos de cuantizacion | Q8_0 (esta version); pesos originales en NVFP4/MXFP8; proyector visual en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Inkling-2-Mini-Base-Q8_0.gguf + mmproj-Inkling-2-Mini-Base-BF16.gguf) |

## Arquitectura y entrenamiento

La información disponible confirma que Inkling 2 Mini Base emplea una arquitectura de mezcla de expertos (MoE) con aproximadamente 26.070 millones de parámetros totales, aunque no se detalla el número de parámetros activos por token ni el número de expertos. El modelo original se publicó con pesos en un esquema de precisión mixta NVFP4 y MXFP8, lo que sugiere un entrenamiento orientado a eficiencia en memoria y despliegue en hardware moderno.

Esta versión GGUF se generó desempaquetando los pesos originales a BF16 y aplicando después `llama-quantize` con Q8_0, usando llama.cpp en el commit 2ce91a9. El proyector visual (mmproj) se conserva en BF16 y proviene del mismo checkpoint base. No se dispone de información sobre volumen de tokens de entrenamiento, composición del dataset ni si hubo fases de RLHF o DPO; al tratarse de un modelo base, es esperable que no incluya alineación por preferencias, pero este extremo no está documentado en la información proporcionada. Tampoco se detallan innovaciones técnicas específicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación y continuación de texto sin plantilla de conversación (modelo base).
- Entrada multimodal de imagen y texto (pipeline image-text-to-text) mediante el proyector mmproj en BF16.
- Arquitectura MoE, orientada a eficiencia computacional por token activo (número de parámetros activos no disponible).
- Compatibilidad con llama.cpp y con LM Studio en modo de completado de texto crudo.
- Soporte declarado de `endpoints_compatible` en los tags de Hugging Face.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking ni capacidades de audio en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Continuación de texto y generación libre en investigación: al ser un modelo base sin plantilla de chat, es adecuado para experimentos de completado de texto, análisis de distribuciones de probabilidad y estudios de modelos preentrenados, usando `llama-completion` con `--no-conversation`.
- Evaluación de modelos MoE multimodales en local: permite probar un MoE de 26B con entrada de imagen en hardware de consumo o servidores pequeños mediante llama.cpp, útil para comparar comportamiento de arquitecturas MoE frente a densas.
- Prototipado de pipelines de visión-lenguaje: combinando el GGUF Q8_0 con el mmproj BF16 se pueden construir demos de descripción de imágenes o respuesta a preguntas visuales, siempre asumiendo que al ser base la calidad conversacional será limitada.
- Base para fine-tuning posterior: el checkpoint base y su licencia Apache 2.0 lo hacen apto como punto de partida para ajuste supervisado o instrucción en dominios específicos, aunque el fine-tuning sobre GGUF requeriría partir del checkpoint original.
- Investigación sobre cuantización: sirve para estudiar el impacto de Q8_0 frente a los pesos originales NVFP4/MXFP8 en calidad de generación y uso de memoria.
- Despliegue en entornos con requisitos de licencia permisiva: proyectos que necesiten un modelo multimodal con licencia Apache 2.0 y ejecución offline mediante llama.cpp o LM Studio.
- Experimentos de razonamiento multi-paso en crudo: mediante prompts de completado que fuercen cadenas de razonamiento, sin esperar formato de chat ni alineación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 28,5 GB; el GGUF Q8_0 de 26,07B parámetros ronda los 27-28 GB, por lo que se necesita al menos ~28-30 GB de VRAM o memoria unificada para cargarlo completo, más el proyector visual BF16 si se usa entrada de imagen.
- GPU recomendadas: A100 40GB/80GB, H100, L40S 48GB o RTX A6000 48GB para carga completa en VRAM; en GPUs de 24 GB (RTX 4090, RTX 3090) no cabe en VRAM y requeriría offload parcial a RAM del sistema, con penalización de latencia.
- Cabe en GPU de consumo: solo en configuraciones con memoria unificada amplia (por ejemplo, Apple Silicon con 32 GB o más) o mediante offload parcial en GPUs de 24 GB, con rendimiento degradado.
- Opciones de despliegue: llama.cpp (requiere build con soporte `inkling2_loop`), LM Studio en modo completado de texto crudo; no se documenta soporte en vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas (parámetros activos, contexto, rendimiento) que permitan una comparación rigurosa con alternativas de la misma categoría. La comparación se limita a características verificables:

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling 2 Mini Base Q8_0 (esta ficha) | 26,07B (MoE) | no disponible | Apache 2.0 | GGUF Q8_0 + mmproj BF16 | Modelo base multimodal, sin chat template |
| Modelo base original (thinkingmachines/Inkling-2-Mini-Base) | 26,07B (MoE) | no disponible | Apache 2.0 | NVFP4/MXFP8 (safetensors) | Pesos originales sin cuantizar a GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | Sin datos suficientes para comparar |

## Limitaciones y advertencias

- Es un modelo base preentrenado: no está alineado para instrucciones ni conversación, no incluye plantilla de chat y su salida puede ser incoherente o divagante en diálogos.
- Riesgo elevado de alucinación y de contenido no filtrado, al carecer de fases de alineación documentadas.
- Sesgos conocidos: no documentados en la información disponible; es esperable que herede sesgos de sus datos de entrenamiento, pero no hay datos concretos.
- Idiomas soportados no disponibles; no se puede garantizar calidad multilingüe.
- Longitud de contexto máxima no documentada; el ejemplo de la model card usa 2048 tokens, que no debe interpretarse como límite real.
- Requiere una build de llama.cpp con soporte específico `inkling2_loop`; versiones sin ese soporte no cargarán el modelo correctamente.
- El proyector visual debe descargarse por separado y mantenerse junto al GGUF para usar entrada de imagen.
- Aunque la licencia es Apache 2.0, el autor enlaza una política de uso aceptable del modelo original que conviene revisar antes de un despliegue comercial.
- Al ser una cuantización Q8_0 de pesos originalmente NVFP4/MXFP8, puede haber diferencias de calidad respecto al checkpoint original, no cuantificadas en la información disponible.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/lyraaaa/Inkling-2-Mini-Base-Q8_0-GGUF
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- Checkpoint original (revisión concreta): https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base/tree/b733a3f3232b24bf3f8015d80ca16705d972d40a
- llama.cpp (commit usado en la conversión): https://github.com/ggml-org/llama.cpp/tree/2ce91a907516f72be176f3bd9eb39a578b033060
- Política de uso aceptable del modelo: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia Apache 2.0: https://huggingface.co/lyraaaa/Inkling-2-Mini-Base-Q8_0-GGUF/blob/main/LICENSE
