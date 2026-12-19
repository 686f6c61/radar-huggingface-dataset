# fermentedDairy/Muse-Glimmer-1.5-30B-GGUF-Text-Only

## Resumen

Muse-Glimmer-1.5-30B-GGUF-Text-Only es una conversión a formato GGUF del modelo multimodal Muse Glimmer 1.5-30B, desarrollado por Meta Superintelligence Labs y publicado en diciembre de 2026 bajo licencia Apache 2.0. La conversión la firma el usuario fermentedDairy y se apoya en el trabajo de cuantización de Unsloth (GGUF dinámicos v3.1). El modelo base es un transformer causal denso de aproximadamente 29,6B parámetros (27,85B según los metadatos del Hub) con un codificador de percepción ViT-G/14 de unos 1,8B parámetros, pensado para programación agéntica y ejecución local de agentes de IA.

La relevancia de esta versión radica en su ventana de contexto de 1.048.576 tokens y en su capacidad para encadenar llamadas a herramientas y razonamiento multi-paso, lo que permite mantener en una misma conversación numerosos ficheros fuente, registros de test y resultados de herramientas. El modelo original acepta texto, imagen y vídeo; esta variante concreta se distribuye como "Text-Only", es decir, orientada al uso textual aunque el pipeline declarado en el Hub siga siendo image-text-to-text.

Al tratarse de una cuantización GGUF, el objetivo es facilitar el despliegue en hardware de consumo mediante llama.cpp u otras herramientas compatibles, reduciendo los requisitos de memoria frente a los pesos originales en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepción (ViT-G/14) |
| Parametros totales | ~29,6B (incluyendo codificador visual); 27.854.794.240 según metadatos del Hub |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.048.576 tokens (1M+) |
| Tipos de cuantizacion | GGUF dinámicos Unsloth v3.1: 2-bit, 3-bit, 4-bit (UD-Q4_K_XL), 6-bit, 8-bit, NVFP4 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 327,5 GB con múltiples cuantizaciones) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso con 52 capas, dimensión oculta de 6656, FFN de tipo SwiGLU con dimensión intermedia de 19.968 y un patrón de atención repetido [Local, Local, Local, Global] con ventana deslizante de 2048 tokens. Usa atención con compuerta (gated attention), 32 cabezas de consulta y 2 de clave/valor (ratio GQA 16:1), dimensión de cabeza 128 y codificación posicional RoPE con θ = 500.000 aplicada solo en las capas locales. El vocabulario es de 202.048 tokens (200.000 BPE más 2.048 especiales). El codificador de percepción es un ViT-G/14 de ~1,8B parámetros, 50 capas, anchura 1536 y patch de 14, con un máximo de 4096 tokens visuales por imagen.

Los datos de entrenamiento provienen de fuentes públicas y de terceros multimodales, junto con información de productos y servicios de Meta, curados y enriquecidos por Meta y sus proveedores. El corte de conocimiento es el 28 de febrero de 2026. La model card menciona que los GGUF UD-Q4_K_XL y NVFP4 son conversiones casi sin pérdida de los modelos QAT INT4 y NVFP4 de Meta, y que el modelo admite decodificación especulativa para acelerar la generación. No se detalla en la información disponible el volumen de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables: low, medium, high y xhigh (por defecto xhigh).
- Programación agéntica: trabaja sobre una base de código, escribe correcciones y ejecuta tests (Terminal-Bench 4.1 reportado en 34,9 frente a 0,5 de la versión 1.0).
- Llamada a herramientas (tool calling) y planificación secuencial: planifica una tarea, invoca herramientas en orden y usa sus resultados para decidir el siguiente paso.
- Razonamiento multi-paso con trazas más cortas y menos pasos en tareas complejas según Meta.
- Contexto largo de 1M+ tokens para mantener ficheros, logs y resultados de herramientas en la misma conversación.
- Entrada multimodal en el modelo base: texto, imagen y vídeo (hasta 4096 tokens visuales por imagen); esta variante GGUF se distribuye como Text-Only.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Programación agéntica sobre repositorios: el modelo puede recorrer una base de código completa gracias al contexto de 1M tokens, localizar el origen de un fallo, proponer un parche y ejecutar la suite de tests mediante tool calling.
- Atención al cliente automatizada: gestiona conversaciones multi-turno con contexto muy largo, manteniendo el historial completo de la interacción y consultando sistemas internos mediante llamadas a herramientas.
- Automatización de pipelines CI/CD: integrado como agente que interpreta logs de compilación, identifica la causa de un fallo y sugiere o aplica correcciones antes de volver a lanzar el pipeline.
- Análisis de documentación técnica extensa: con 1M tokens de contexto puede procesar manuales, especificaciones y registros de cambios completos en una sola pasada para responder preguntas concretas.
- Asistentes de desarrollo local: al distribuirse en GGUF con cuantizaciones de 2 a 8 bits, puede ejecutarse en estaciones de trabajo con 12-34 GB de memoria, permitiendo un asistente de código sin dependencia de la nube.
- Depuración con capturas o grabaciones de pantalla (en el modelo base): a partir de una grabación de un bug y del código asociado, generar un test que reproduzca el problema; requiere el proyector multimodal mmproj correspondiente.
- Agentes de automatización de tareas administrativas: planificación de tareas con múltiples herramientas (calendario, correo, bases de datos) usando el modo de razonamiento configurable según la complejidad.

## Benchmarks y rendimiento

| Benchmark | Muse Glimmer 1.5 | Muse Glimmer 1.0 |
|---|---|---|
| Terminal-Bench 4.1 | 34,9 | 0,5 |

No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) para este modelo.

## Requisitos de hardware

- VRAM/RAM estimada (GGUF dinámico Unsloth, conversaciones cortas): 2-bit 12-14 GB; 3-bit 14-15 GB; 4-bit 17 GB; 6-bit 20-22 GB; 8-bit 34 GB.
- La estimación suma RAM y VRAM disponibles, o usa memoria unificada en Mac.
- GPU recomendadas: no disponibles de forma explícita; por los requisitos de memoria, cabe en GPU de consumo de gama alta (por ejemplo, 24 GB o más para cuantizaciones de 4-6 bits) y en GPUs de datacenter como A100 u H100 para cuantizaciones mayores o contexto completo.
- El contexto completo de 1M tokens requiere más memoria adicional para la caché KV; se recomienda empezar con 8192 tokens e ir ampliando.
- Opciones de despliegue: llama.cpp (se requiere una build compatible con el modelo y el fichero mmproj de la versión 1.5 para imagen y vídeo), Unsloth Desktop, y formatos GGUF compatibles con el ecosistema llama.cpp; vLLM, Ollama y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles; la model card menciona decodificación especulativa como mecanismo de aceleración, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Muse Glimmer 1.5-30B (este, GGUF Text-Only) | ~29,6B denso | 1M+ | Apache 2.0 | Conversión GGUF de terceros; orientada a texto |
| Muse Glimmer 1.0-30B | ~30B denso | No disponible en la información | Apache 2.0 (según el modelo base) | Sin vídeo ni contexto de 1M; Terminal-Bench 4.1 de 0,5 |
| Muse Glimmer 1.5-30B original (meta-models) | ~29,6B denso | 1M+ | Apache 2.0 | Pesos originales con entrada de texto, imagen y vídeo |

No se dispone en la información proporcionada de datos sobre otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; el entrenamiento incluye datos de productos y servicios de Meta, lo que puede introducir sesgos de dominio.
- Riesgo de alucinación: no se documenta una evaluación específica; como modelo de propósito general con tool calling, conviene validar sus salidas en tareas críticas.
- Limitaciones de contexto o idioma: el contexto máximo de 1M tokens exige memoria adicional para la caché KV; los idiomas soportados no están documentados.
- Esta variante GGUF está etiquetada como Text-Only: para imagen o vídeo debe usarse el modelo base o el fichero mmproj correspondiente de la versión 1.5 con una build compatible de llama.cpp.
- Restricciones de licencia: Apache 2.0 permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- La conversión GGUF es de terceros (fermentedDairy) y no está publicada por Meta; la fidelidad de la cuantización depende de Unsloth Dynamic v3.1 y de la cuantización elegida (las de 2-3 bits pueden degradar la precisión).
- Si los pesos superan la memoria disponible, el offloading a disco ralentiza la generación; hay que reservar espacio extra para la caché KV y el proyector visual.
- El repositorio ocupa 327,5 GB por incluir múltiples cuantizaciones; conviene descargar solo el fichero necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fermentedDairy/Muse-Glimmer-1.5-30B-GGUF-Text-Only
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Guía de ejecución de Unsloth: https://unsloth.ai/docs/models/muse-glimmer
- GGUF dinámicos Unsloth v3.1: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio Unsloth en GitHub: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
- GGUF de Unsloth para Muse Glimmer 1.5-30B: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF/tree/main
- Pull request de llama.cpp para soporte del modelo: https://github.com/ggml-org/llama.cpp/pull/35153
- Paper del codificador de percepción: https://arxiv.org/abs/2504.13181
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Configuración del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/config.json
