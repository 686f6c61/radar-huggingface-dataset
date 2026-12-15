# mlboydaisuke/DeepSeek-V4-Pro-Qwen3.5-4B-LiteRT

## Resumen

DeepSeek-V4-Pro-Qwen3.5-4B-LiteRT es una conversión a LiteRT-LM del modelo Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B, un modelo de razonamiento de 4B parámetros destilado de DeepSeek-V4-Pro en "Max Effect mode" según la model card del autor original. La conversión la firma el usuario mlboydaisuke y está orientada a inferencia on-device y en el borde (edge), con cuantización int8 y dos ficheros `.litertlm` diferenciados por versión del runtime: `_v0200` para LiteRT-LM 0.20.0 y `_v0190` para LiteRT-LM 0.19.x.

El modelo emplea una arquitectura híbrida (etiqueta `hybrid` y `gated-deltanet` en los metadatos), con una ventana de contexto de 4.096 tokens por fichero. Los ficheros contienen únicamente la parte de texto del checkpoint original, por lo que no acepta entrada de imagen. Por defecto el modelo "piensa" antes de responder, imprimiendo su cadena de razonamiento entre las etiquetas `[thought]` y `[/thought]` en la CLI de LiteRT-LM.

Su relevancia radica en que permite ejecutar un modelo de razonamiento de 4B parámetros en dispositivos móviles (Pixel 11 Pro, Galaxy S26) y en portátiles Apple Silicon (M4 Max), con un rendimiento medido de 9,16 tok/s en decodificación sobre la CPU de un Galaxy S26 con el fichero `_v0190`. El repositorio ocupa 8,7 GB y cada fichero pesa aproximadamente 4,37 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Gated DeltaNet (etiquetas `hybrid`, `gated-deltanet`, `qwen3_5`) |
| Parametros totales | 4B (según nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | int8 (cuantización "mostly int8" en ambos ficheros) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`), dos variantes: `_v0200` y `_v0190` |

## Arquitectura y entrenamiento

El modelo base, Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B, se describe como un modelo de razonamiento ligero de 4B parámetros destilado de DeepSeek-V4-Pro en "Max Effect mode". Los metadatos indican una arquitectura híbrida con capas Gated DeltaNet (una variante de atención lineal con estado recurrente) combinada con capas de atención clásica, dentro de la familia Qwen3.5. La conversión a LiteRT-LM se realizó con `litert-torch` y conserva principalmente pesos int8.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificación especulativa. La model card menciona que el modelo original, ejecutado de forma greedy, termina su cadena de razonamiento con los mismos tokens peculiares que la conversión (`Paris.cw` en la pregunta de prueba), lo que confirma que ese comportamiento proviene del modelo y no de la cuantización.

## Capacidades

- Generación de texto y razonamiento: el modelo piensa antes de responder por defecto, mostrando su cadena de razonamiento en la CLI entre `[thought]` y `[/thought]`.
- Modo de razonamiento activado por defecto, sin indicación de que pueda desactivarse desde la configuración de LiteRT-LM.
- Capacidad de responder preguntas factuales y aritméticas sencillas (se verificó una pregunta de precio unitario en Google AI Edge Gallery).
- No acepta entrada de imagen: los ficheros contienen solo la parte de texto del checkpoint.
- Soporte de tool calling: la model card advierte que las versiones de LiteRT-LM anteriores a 0.19.0 devuelven las llamadas a herramientas de Qwen3.5 como texto plano, lo que implica que las versiones 0.19.x y 0.20.0 sí soportan tool calling estructurado.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan capacidades de audio, visión ni agentes multi-paso.

## Casos de uso

- Asistentes de razonamiento on-device en móviles: el modelo cabe en un Pixel 11 Pro (16 GB) ejecutándose en GPU dentro de Google AI Edge Gallery, lo que permite respuestas razonadas sin conexión a la nube en un dispositivo de bolsillo.
- Aplicaciones de borde con privacidad: al ejecutarse íntegramente en el dispositivo, es adecuado para procesar consultas sensibles (datos médicos, financieros, personales) sin enviar información a servidores externos.
- Verificación aritmética y preguntas factuales en apps móviles: la model card confirma que respondió correctamente a una pregunta de precio unitario en un Pixel 11 Pro, lo que lo hace útil para calculadoras asistidas, comparadores de precios o asistentes de compra.
- Prototipado en portátiles Apple Silicon: se ejecutó con LiteRT-LM 0.20.0 desde PyPI en GPU y CPU sobre un Mac M4 Max, lo que permite desarrollar y probar aplicaciones de borde antes de desplegarlas en Android.
- Integración en pipelines de tool calling en dispositivos: con LiteRT-LM 0.19.x o superior, las llamadas a herramientas se devuelven de forma estructurada, lo que permite conectar el modelo a APIs locales (calendario, contactos, ficheros) en una app Android.
- Evaluación de modelos de razonamiento destilados en entornos con recursos limitados: al ser una conversión int8 de un modelo de 4B, sirve para estudiar el impacto de la cuantización y del runtime LiteRT-LM en la calidad del razonamiento en el borde.
- Despliegue en dispositivos con Android 16/17 mediante el binario `litert_lm_main`: la model card documenta ejecuciones en Galaxy S26 (CPU) y Pixel 11 Pro (GPU), lo que lo hace adecuado para aplicaciones Android nativas que requieran inferencia local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta una medición de velocidad de decodificación:

| Metrica | Valor | Dispositivo | Fichero | Fecha |
|---|---|---|---|---|
| Velocidad de decodificación | 9,16 tok/s | Galaxy S26 (SM-S942Q, Android 16), CPU | `_v0190` | 2026-11-18 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar.

## Requisitos de hardware

- VRAM/RAM estimada: cada fichero `.litertlm` pesa aproximadamente 4,37 GB (4.367.990.784 bytes el `_v0200` y 4.367.794.176 bytes el `_v0190`), por lo que se necesita al menos ese espacio de memoria más el overhead del runtime. El modelo se ejecutó en un Pixel 11 Pro con 16 GB de RAM.
- GPU recomendadas: no se especifican GPU de escritorio. La model card documenta ejecución en GPU de Apple M4 Max, GPU de Pixel 11 Pro (Android 17) y GPU de Galaxy S26 (Android 16).
- Cabe en GPU de consumo: sí, en dispositivos móviles de gama alta (Pixel 11 Pro, Galaxy S26) y en Apple Silicon (M4 Max). No se documenta su ejecución en GPU de escritorio NVIDIA o AMD.
- Opciones de despliegue: LiteRT-LM 0.20.0 (fichero `_v0200`) y LiteRT-LM 0.19.x (fichero `_v0190`), tanto vía CLI `litert-lm run` desde PyPI con `uvx`, como mediante el binario Android `litert_lm_main` o la app Google AI Edge Gallery 1.0.24. Requiere Python 3.10 o superior.
- Latencia y throughput: 9,16 tok/s en decodificación sobre CPU de Galaxy S26 con `_v0190`. No se han publicado mediciones de latencia ni throughput en GPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. La única referencia disponible es el modelo base del que deriva esta conversión:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-4B-LiteRT (este) | 4B | 4.096 tokens | Apache 2.0 | `.litertlm` (int8) | Conversión on-device, solo texto |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B (base) | 4B | no disponible | no disponible | no disponible | Modelo original con parte de texto e imagen; destilado de DeepSeek-V4-Pro |

No se identifican en la información disponible otros modelos comparables de la misma categoría (modelos de razonamiento de 4B en formato LiteRT-LM para on-device).

## Limitaciones y advertencias

- Solo texto: los ficheros contienen únicamente la parte de texto del checkpoint original, por lo que no acepta entrada de imagen aunque el modelo base pudiera soportarla.
- Contexto limitado a 4.096 tokens, insuficiente para tareas que requieran documentos largos o conversaciones multi-turno extensas.
- Incompatibilidad de versiones: el fichero `_v0190` falla en GPU con LiteRT-LM 0.20.0 y con `litert-lm-nightly` 0.20.0.dev20261112 debido a un cambio en el formato del estado de convolución corta (LiteRT #11565); el fichero `_v0200` no se ha probado en LiteRT-LM 0.19.x.
- Versiones antiguas de LiteRT-LM (anteriores a 0.19.0) devuelven las llamadas a herramientas de Qwen3.5 como texto plano y en LiteRT-LM 0.18.1 sobre GPU de Mac producen una cadena de razonamiento de 4.074 caracteres `!` sin respuesta.
- En builds Android de LiteRT-LM v0.18.0 y v0.18.1 sobre Pixel 8a, la GPU sufre SIGSEGV con ficheros Qwen3-0.6B cuyos pesos se almacenan en una sección TFLiteWeights separada (LiteRT-LM #3986), como ocurre con estos ficheros.
- El modelo tiende a terminar su cadena de razonamiento con tokens peculiares (`Paris.cw` en la pregunta de prueba), comportamiento heredado del modelo base en decodificación greedy.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B, cuya licencia no está disponible en la información proporcionada.
- No se han publicado evaluaciones de sesgos, riesgo de alucinación ni calidad multilingüe.
- El rendimiento en GPU no está benchmarkeado; solo se conoce la velocidad en CPU de un Galaxy S26.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mlboydaisuke/DeepSeek-V4-Pro-Qwen3.5-4B-LiteRT
- Fichero `_v0200`: https://huggingface.co/mlboydaisuke/DeepSeek-V4-Pro-Qwen3.5-4B-LiteRT/blob/main/DeepSeek-V4-Pro-Qwen3.5-4B_int8_gpu_composite_v0200.litertlm
- Modelo base: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B
- LiteRT-LM (repositorio): https://github.com/google-ai-edge/LiteRT-LM
- Commit de LiteRT-LM v0.19.0 para Android: https://github.com/google-ai-edge/LiteRT-LM/commit/771b06e1a2c7f70a399a718599109facf37e38fd
- Pull request LiteRT #11565: https://github.com/google-ai-edge/LiteRT/pull/11565
- Issue LiteRT-LM #3986: https://github.com/google-ai-edge/LiteRT-LM/issues/3986
- uv (gestor de paquetes Python): https://github.com/astral-sh/uv
