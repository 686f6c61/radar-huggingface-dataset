# fermentedDairy/Muse-Glimmer-1.5-30B-GGUF-Text-Only-MTP

## Resumen

Muse-Glimmer-1.5-30B-GGUF-Text-Only-MTP es una conversión a formato GGUF del modelo multimodal Muse Glimmer 1.5-30B de Meta Superintelligence Labs, publicada por el usuario fermentedDairy a través del ecosistema Unsloth. El modelo base es un transformer causal denso de aproximadamente 29,6B de parámetros con un codificador de percepción visual ViT-G/14 de unos 1,8B, orientado a programación agéntica y ejecución local de agentes de IA. Esta variante concreta se etiqueta como "Text-Only-MTP" y conserva el pipeline `image-text-to-text` del modelo original.

La relevancia de esta ficha radica en que Muse Glimmer 1.5 incorpora una ventana de contexto de más de 1M de tokens (1.048.576 según el `config.json` citado), entrada de vídeo, razonamiento controlable en cuatro niveles (`low`, `medium`, `high`, `xhigh`) y mejoras sustanciales en tareas de agente frente a la versión 1.0. La cuantización GGUF de Unsloth (Dynamic v3.1) permite ejecutar el modelo en hardware de consumo con requisitos estimados de 12-14 GB en 2 bits hasta 34 GB en 8 bits.

El repositorio tiene un tamaño de 327,5 GB, lo que refleja la inclusión de múltiples cuantizaciones. Los pesos completos en metadatos del Hub suman 27.854.794.240 parámetros. La licencia es Apache 2.0, lo que facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepción (ViT-G/14) |
| Parametros totales | ~29,6B (incluye codificador visual); 27.854.794.240 según metadatos del Hub |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens (1M+) |
| Tipos de cuantizacion | GGUF Dynamic v3.1 (2, 3, 4, 6 y 8 bits); UD-Q4_K_XL y NVFP4 citados; modelo base con INT4 y NVFP4 QAT |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso con 52 capas, dimensión oculta de 6656, FFN de tipo SwiGLU con dimensión intermedia de 19.968 y atención con patrón repetido [Local, Local, Local, Global]. La ventana deslizante es de 2048 tokens, con atención con compuertas (gated attention) y GQA con ratio 16:1 (32 cabezas Q y 2 KV, dimensión de cabeza 128). La codificación posicional es RoPE con θ = 500.000 aplicada solo en las capas locales. El vocabulario es de 202.048 tokens (200.000 BPE + 2.048 especiales).

El codificador de percepción es un ViT-G/14 de ~1,8B parámetros, 50 capas, anchura 1536 y patch size 14, con un máximo de 4.096 tokens visuales por imagen. El modelo acepta texto, imagen y vídeo como entrada y produce texto. Los datos de entrenamiento provienen de fuentes públicas y de terceros, junto con información de productos y servicios de Meta, con un corte de conocimiento del 28 de febrero de 2026. La model card no detalla el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO. La variante MTP del nombre del repositorio sugiere soporte de predicción multi-token, aunque la información proporcionada no lo confirma explícitamente.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento controlable en cuatro niveles (`low`, `medium`, `high`, `xhigh`; por defecto `xhigh`).
- Programación agéntica: trabaja sobre un repositorio, escribe correcciones y ejecuta pruebas (Terminal-Bench 4.1: 34,9 frente a 0,5 en la versión 1.0).
- Tool calling y function calling: planifica tareas, invoca herramientas en secuencia y usa sus resultados para decidir el siguiente paso.
- Razonamiento multi-paso y soporte de agentes con trazas de razonamiento más cortas y menos pasos en tareas complejas.
- Entrada multimodal: texto, imagen y vídeo (por ejemplo, una grabación de pantalla de un fallo junto con el código).
- Contexto largo de más de 1M de tokens para mantener código fuente, registros de pruebas y resultados de herramientas en la misma conversación.
- Capacidades multilingües: no detalladas en la información disponible.

## Casos de uso

- Programación agéntica en local: el modelo puede recorrer un repositorio, localizar un fallo, escribir un parche y ejecutar la suite de pruebas gracias a su contexto de 1M de tokens y a su soporte de tool calling, lo que permite integrarlo en flujos de trabajo de desarrollo sin enviar código a la nube.
- Reproducción de fallos a partir de vídeo: dado un vídeo de pantalla que muestra un error junto con el código fuente, el modelo puede generar una prueba que reproduzca el problema, aprovechando el codificador visual ViT-G/14 y los 4.096 tokens visuales por imagen.
- Asistentes de depuración con contexto largo: al cargar registros de pruebas, trazas de pila y varios archivos fuente en una única ventana de 1M de tokens, el modelo puede correlacionar causas y proponer correcciones sin perder contexto.
- Automatización de tareas de terminal: con Terminal-Bench 4.1 en 34,9, el modelo es adecuado para agentes que ejecutan comandos, interpretan la salida y ajustan su plan en entornos de línea de comandos.
- Atención al cliente técnica multi-turno: la ventana de contexto larga permite mantener conversaciones extensas con historial de incidencias y documentación adjunta, y el modo de razonamiento controlable permite reducir latencia en consultas simples (`low`) y profundizar en casos complejos (`xhigh`).
- Análisis de vídeo para control de calidad: el soporte de entrada de vídeo permite inspeccionar grabaciones de procesos o interfaces y generar informes textuales de incidencias.
- Despliegue en estaciones de trabajo con GPU de consumo: las cuantizaciones GGUF de 2 a 4 bits (12-17 GB estimados) permiten ejecutar el modelo en equipos con 16-24 GB de VRAM o memoria unificada, con velocidades citadas de 200-300 tokens/s en una RTX 5090 con UD-Q4_K_XL.

## Benchmarks y rendimiento

| Benchmark | Muse Glimmer 1.5 | Muse Glimmer 1.0 |
|---|---|---|
| Terminal-Bench 4.1 | 34,9 | 0,5 |

No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.). El dato de velocidad de 200-300 tokens/s en RTX 5090 con UD-Q4_K_XL procede de la model card y corresponde a Unsloth Desktop.

## Requisitos de hardware

- VRAM/RAM estimada (Unsloth Dynamic GGUF, conversaciones cortas): 2 bits 12-14 GB; 3 bits 14-15 GB; 4 bits 17 GB; 6 bits 20-22 GB; 8 bits 34 GB. Son estimaciones basadas en Muse Glimmer 1.0 y deben sumarse RAM y VRAM, o usar memoria unificada en Mac.
- GPU recomendadas: RTX 5090 (citada con 200-300 tokens/s en UD-Q4_K_XL); el modelo cabe en GPU de consumo con 16-24 GB en cuantizaciones de 2 a 4 bits.
- Dejar margen adicional para la caché KV y el proyector visual al usar imagen o vídeo.
- Opciones de despliegue: llama.cpp, Unsloth Desktop y el ecosistema Unsloth; la model card menciona ejecución local con Unsloth o llama.cpp. No se detallan vLLM ni TGI para esta variante GGUF.
- Si los pesos exceden la memoria disponible, el offloading a disco ralentiza la generación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Muse Glimmer 1.5-30B (este) | ~29,6B denso | 1M+ | Apache 2.0 | Vídeo, razonamiento controlable, Terminal-Bench 4.1: 34,9 |
| Muse Glimmer 1.0-30B | ~30B denso | No disponible | Apache 2.0 | Mismo tamaño; Terminal-Bench 4.1: 0,5; sin vídeo ni 1M de contexto |
| Otros modelos de 30B | No disponible | No disponible | No disponible | No se dispone de datos comparables en la información proporcionada |

La única comparación documentada es con la versión anterior del mismo modelo. No se dispone de datos de benchmarks ni especificaciones de alternativas de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la información disponible; el entrenamiento incluye datos de productos y servicios de Meta, lo que puede introducir sesgos de dominio.
- Riesgo de alucinación: no cuantificado en la información disponible; como en todo modelo generativo, conviene validar salidas en producción.
- Idiomas soportados: no disponibles; no se puede garantizar el rendimiento en castellano u otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base de Meta.
- Esta variante es una cuantización GGUF de terceros (fermentedDairy/Unsloth), no los pesos oficiales; la precisión puede diferir de la versión original, especialmente en 2 y 3 bits.
- El repositorio ocupa 327,5 GB; verificar el tamaño del archivo GGUF concreto antes de descargar.
- El offloading a disco degrada la latencia; el uso de imagen o vídeo requiere memoria adicional para la caché KV y el proyector visual.
- El nombre "Text-Only-MTP" sugiere una variante orientada a texto, pero el pipeline declarado sigue siendo `image-text-to-text`; la información disponible no aclara si las capacidades visuales están recortadas en esta conversión.
- El corte de conocimiento es el 28 de febrero de 2026; la información posterior no está cubierta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fermentedDairy/Muse-Glimmer-1.5-30B-GGUF-Text-Only-MTP
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Guía de ejecución de Unsloth: https://unsloth.ai/docs/models/muse-glimmer
- GGUF de Unsloth: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF/tree/main
- Repositorio Unsloth: https://github.com/unslothai/unsloth/
- Documentación de GGUFs dinámicos v3.1: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Unsloth Desktop: https://unsloth.ai/docs/desktop
- Análisis INT4 QAT: https://unsloth.ai/docs/models/muse-glimmer#int4-qat-analysis
- Requisitos de hardware: https://unsloth.ai/docs/models/muse-glimmer#hardware-requirements
- Paper del codificador de percepción: https://arxiv.org/abs/2504.13181
- Configuración del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/config.json
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Discord de Unsloth: https://discord.gg/unsloth
