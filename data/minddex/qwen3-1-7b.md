# MindDex/Qwen3-1.7B

## Resumen

MindDex/Qwen3-1.7B es una conversión del modelo Qwen/Qwen3-1.7B de Alibaba Qwen al formato LiteRT-LM, orientada a generación de texto en dispositivo (on-device). El repositorio empaqueta el modelo base en artefactos `.litertlm` cuantizados (INT8 dinámico e INT4 dinámico por bloques) con optimizaciones de grafo para GPU (operadores compuestos para RoPE, QKV fusionado, proyecciones Gate/Up fusionadas) y asignación estática de memoria de prefill.

El modelo base Qwen3-1.7B es un transformer denso de 1.700 millones de parámetros con ventana de contexto nativa de 32.768 tokens (configurada a 4.096 en los metadatos de estos artefactos), modo de razonamiento opcional mediante etiquetas think y soporte de tool calling gestionado por el runtime. La relevancia actual reside en que permite ejecutar un modelo de 1,7B con capacidades de razonamiento y llamadas a herramientas en móviles y dispositivos con recursos limitados, sin depender de la nube.

La licencia Apache 2.0 y el tamaño reducido de los artefactos (932 MB en INT4, 1.674 MiB en INT8) lo hacen adecuado para aplicaciones Android, prototipado en escritorio y despliegues edge con presupuestos de memoria estrictos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), exportado a LiteRT-LM con operadores compuestos para GPU |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens por defecto en metadatos; el export se realizó con caché de 32.768 tokens (`--cache_length=32768`) |
| Tipos de cuantizacion | INT8 dinámico (canal a canal, activaciones FP32) y INT4 dinámico por bloques de 32 (activaciones FP32) |
| Idiomas soportados | Inglés (etiqueta `en` en el repositorio); el modelo base Qwen3 soporta más idiomas, pero no se declara en esta ficha |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); el repositorio ocupa 2,7 GB en total |

## Arquitectura y entrenamiento

El modelo base Qwen3-1.7B es un transformer denso con atención de tipo Qwen3, normalización RMSNorm, QK-norm y activación SwiGLU. Los artefactos de este repositorio se obtuvieron mediante la ruta `litert-torch` (`export_hf` en el commit `0a81bf6f3`) y se cuantizaron con AI Edge Quantizer. El export aplica optimizaciones específicas para la ruta GPU de LiteRT-LM: operadores compuestos para RMSNorm, QK-norm y RoPE, atención, SwiGLU y actualización de KV-cache, además de fusión de las proyecciones QKV y Gate/Up. Se exportó con longitudes de prefill de 128 y 1.024 tokens y una caché de 32.768 tokens.

No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) en la información proporcionada. El repositorio declara que los artefactos llevan la configuración oficial `qwen3` de LiteRT-LM, por lo que el modo de razonamiento (etiquetas think) está activado por defecto salvo que se pase `enable_thinking=false`, la salida de razonamiento llega por el canal de pensamiento y el runtime parsea las llamadas a herramientas.

## Capacidades

- Generación de texto en inglés con modo de razonamiento opcional (etiquetas think) controlable mediante `enable_thinking`.
- Razonamiento multi-paso y cadenas de pensamiento, con salida de razonamiento separada en el canal de pensamiento del runtime.
- Soporte de tool calling / function calling parseado por el runtime LiteRT-LM.
- Capacidades multilingües: el repositorio declara únicamente inglés; el modelo base Qwen3 tiene cobertura multilingüe más amplia, pero no se documenta en esta ficha.
- Ejecución en dispositivo (móvil y escritorio) con rutas de CPU y GPU (OpenCL/WebGPU según plataforma).
- No se declaran capacidades de visión, audio ni generación de imágenes en la información disponible.

## Casos de uso

- Asistente de texto en móvil Android: integrado mediante la app Edge Gallery o mediante `litert-lm` en una app propia, el modelo puede responder consultas en inglés con razonamiento opcional y un contexto de 4.096 tokens, suficiente para conversaciones multi-turno moderadas sin conexión.
- Automatización de tareas con tool calling en edge: el runtime parsea las llamadas a herramientas, por lo que el modelo puede invocar funciones locales (calendario, notas, consultas a APIs locales) en un dispositivo sin enviar datos a la nube.
- Prototipado rápido de agentes en escritorio: con `litert-lm run --from-huggingface-repo=...` se puede probar un agente con razonamiento y herramientas en minutos, útil para validar flujos antes de pasar a modelos mayores.
- Clasificación y extracción de información en local: para pipelines que procesan documentos cortos en inglés (resúmenes, extracción de campos, respuestas a preguntas sobre un texto de hasta ~4.000 tokens) con requisitos de privacidad estrictos.
- Generación de código asistida en entornos sin red: el modelo base Qwen3-1.7B tiene capacidades de código; en este formato se puede usar para autocompletado o explicación de fragmentos cortos en dispositivos con GPU integrada.
- Evaluación comparativa de cuantizaciones: los dos artefactos (INT8 e INT4) permiten medir el compromiso entre calidad, memoria y velocidad en un dispositivo concreto antes de fijar la configuración de producción.
- Educación y demos offline: aplicación de demostración de IA generativa en aula o feria sin conectividad, con el modelo cargado localmente y tiempos de decodificación de decenas de tokens por segundo en móvil de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son mediciones de velocidad en dispositivo:

| Dispositivo / ruta | Artefacto | Prefill (tok/s) | Decode (tok/s) | Notas |
|---|---|---:|---:|---|
| Galaxy S26, GPU OpenCL, LiteRT-LM 0.19.0 | `Qwen3-1.7B_dynamic_wi8_afp32_gpu_composites.litertlm` | 2.064 | 29,7 | Prefill de 1.024 tokens (2026-10-29) |
| Galaxy S26, GPU OpenCL, LiteRT-LM 0.19.0 | `Qwen3_1.7B.litertlm` (versión anterior) | 516 | 15,4 | Misma medición |
| Galaxy S26, GPU OpenCL, LiteRT-LM 0.19.0 | `Qwen3-1.7B_dynamic_wi4b32_afp32.litertlm` | 1.187 | 38,8 | Misma medición |

En CPU, con prompt de 1.355 tokens, 256 tokens de decodificación y caché KV de 2.048 tokens, el pico de RSS (VmHWM) de `litert_lm_advanced_main` fue de 3.254–3.267 MiB con el archivo nuevo y 2.776–3.080 MiB con el anterior en un Pixel 8a; y de 3.408–3.460 MiB frente a 2.853–3.109 MiB en un Galaxy S26.

## Requisitos de hardware

- VRAM/memoria: el artefacto INT4 ocupa 932 MB en disco y el INT8 1.674 MiB; en CPU el pico de RSS medido ronda 3,1–3,5 GB con caché KV de 2.048 tokens y prompt de 1.355 tokens.
- GPU recomendadas: no se especifican GPU de escritorio; las mediciones publicadas son en GPU móvil (Galaxy S26 con OpenCL). En escritorio se menciona una Mac con WebGPU, donde la versión `_gpu_composites` de la revisión `d6678881` falló al compilar algunos shaders en LiteRT-LM 0.18.1.
- Cabe en GPU de consumo: sí, por tamaño (menos de 2 GB de pesos), siempre que el runtime LiteRT-LM tenga soporte para la GPU en cuestión; no hay datos de rendimiento en RTX 4090, A100 o H100.
- Opciones de despliegue: LiteRT-LM (`pip install litert-lm`, CLI `litert-lm run`), app Edge Gallery en Android, integración Python con `huggingface_hub` + `litert-lm`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en este repositorio.
- Versiones mínimas: LiteRT-LM 0.18.0 o superior para ambos archivos; la ruta GPU de `Qwen3_1.7B.litertlm` requiere 0.19.0 o superior.
- Latencia y throughput: ver tabla de benchmarks; en Galaxy S26 con GPU se alcanzan 29,7–38,8 tok/s de decodificación según cuantización.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| MindDex/Qwen3-1.7B (este) | 1,7B | 4.096 por defecto (caché exportada de 32.768) | Apache 2.0 | `.litertlm`, LiteRT-LM | Cuantizado INT8/INT4 para on-device; sin benchmarks de calidad publicados |
| Qwen/Qwen3-1.7B | 1,7B | 32.768 nativo | Apache 2.0 | safetensors (Hugging Face) | Modelo base original; requiere runtime estándar (Transformers, vLLM, etc.) |
| litert-community/Qwen3-1.7B | 1,7B | 4.096 por defecto | Apache 2.0 | `.litertlm`, LiteRT-LM | Repositorio de referencia de LiteRT-LM del que proceden los artefactos citados en la model card |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser una conversión del modelo base, hereda los del modelo original.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni tasas de alucinación para esta conversión.
- Limitaciones de contexto e idioma: el contexto por defecto en metadatos es de 4.096 tokens (aunque la caché se exportó con 32.768); el repositorio declara únicamente inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; el enlace a la licencia apunta al repositorio de Qwen/Qwen3-1.7B.
- Caveats de producción: el repositorio MindDex tiene 0 descargas y 0 likes y fue creado y actualizado en la misma fecha (2026-12-22), sin historial de mantenimiento; la model card describe artefactos del repositorio `litert-community/Qwen3-1.7B`, por lo que conviene verificar que los archivos de este repositorio coinciden con los descritos.
- Compatibilidad de runtime: la ruta GPU de `Qwen3_1.7B.litertlm` exige LiteRT-LM 0.19.0 o superior; en LiteRT-LM 0.18.1 la variante `_gpu_composites` de la revisión `d6678881` falló en Mac por shaders WebGPU que no compilaban.
- Consumo de memoria en CPU: el archivo nuevo de `Qwen3_1.7B.litertlm` alcanzó picos de RSS de hasta ~460 MiB más que el anterior en Pixel 8a y Galaxy S26 con el mismo prompt y caché.
- El modo de razonamiento está activado por defecto; en producción conviene evaluar `enable_thinking=false` para reducir latencia y tokens generados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MindDex/Qwen3-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-1.7B/blob/main/LICENSE
- Repositorio de referencia LiteRT-LM (citado en la model card): https://huggingface.co/litert-community/Qwen3-1.7B
- App Edge Gallery (Google Play): https://play.google.com/store/apps/details?id=com.google.ai.edge.gallery
- Edge Gallery en GitHub: https://github.com/google-ai-edge/gallery
- Wiki de Edge Gallery: https://github.com/google-ai-edge/gallery/wiki
- Instrucciones de compilación de Edge Gallery: https://github.com/google-ai-edge/gallery/blob/main/README.md
