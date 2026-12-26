# fermentedDairy/gemma-4-31B-it-GGUF-text-only-mtp

## Resumen
Repositorio de cuantizaciones GGUF de Gemma 4 31B instruction-tuned (ID `gemma-4-31B-it`), publicado por el usuario fermentedDairy. La variante destacada es un Q4_K_M solo texto derivado de la cuantización de Unsloth (`unsloth/gemma-4-31B-it-GGUF`), con soporte de decodificación especulativa mediante múltiples cabezas de predicción (MTP, multi-token prediction). El objetivo es ofrecer una versión reducida y eficiente para inferencia local en CUDA/CPU usando llama.cpp, vLLM u Ollama, sin las capas de visión del modelo base.

El modelo base pertenece a la familia Gemma 4 de Google, con 30.697.345.596 parámetros totales según los metadatos del Hub (etiquetado comercialmente como 31B). La cuantización Q4_K_M reduce el repositorio a 20,8 GB. Es relevante porque permite ejecutar un modelo de razonamiento y conversación de 31B en GPUs de consumo con 24 GB de VRAM o en configuraciones multi-GPU pequeñas, manteniendo las capacidades de tool calling y agente del modelo original.

La ficha describe esta variante concreta y señala explícitamente qué datos no están disponibles en la información proporcionada (idiomas, benchmarks, longitud de contexto exacta).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 4); decodificación especulativa MTP con múltiples cabezas de predicción |
| Parametros totales | 30.697.345.596 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M (variante solo texto); repo base con cuantizaciones adicionales no detalladas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license) |
| Formato de pesos | GGUF |
| Pipeline | image-text-to-text (en metadatos), pese a ser variante solo texto |
| Tamano del repositorio | 20,8 GB |
| Metodo de calibracion | imatrix (etiqueta del repo) |

## Arquitectura y entrenamiento
La arquitectura subyacente es la de Gemma 4 en su variante 31B instruction-tuned, un transformer denso de 30,7 mil millones de parámetros. La cuantización concreta añade soporte de MTP (multi-token prediction), que permite usar decodificación especulativa con múltiples cabezas para reducir el coste por token generado en inferencia autoregresiva. La cuantización se ha realizado con calibración imatrix, habitual en el ecosistema GGUF para preservar calidad en niveles bajos de bits.

Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO o refuerzo verificado) no están disponibles en la información proporcionada. La variante publicado es una modificación puramente de cuantización y eliminación de capacidades de visión respecto al modelo original; no se ha reentrenado.

## Capacidades
- Generación de texto en modo conversacional (etiqueta `conversational`).
- Instrucciones (instruction-tuned, sufijo `-it`), con formato de chat propio de Gemma.
- Tool calling y function calling: el modelo base lo soporta y la cuantización conserva la interfaz; no se detallan resultados específicos.
- Capacidades de agente y razonamiento multi-paso heredadas del modelo base.
- Decodificación especulativa integrada mediante MTP, útil para acelerar la generación.
- Capacidades multilingües: el modelo base de Gemma suele serlo, pero la información proporcionada no lista idiomas concretos.
- No incluye capacidades de visión ni audio, aunque el pipeline del repositorio aparezca como `image-text-to-text`.
- Compatible con endpoints (etiqueta `endpoints_compatible`), es decir, puede servirse en infraestructura estándar tipo vLLM o llama.cpp/server.

## Casos de uso
- Asistente de chat local en estación de trabajo: ejecutando la cuantización Q4_K_M con llama.cpp u Ollama sobre una GPU de 24 GB, permite conversaciones multi-turno con memoria gestionada por el servidor de chat.
- Generación de código en editor y revisión de parches: el modelo soporta tool calling y puede integrarse en extensiones tipo Continue o Cline que envían contexto de fichero y reciben ediciones.
- Automatización de tareas de agente multi-paso: con tool calling habilitado se puede usar para orquestar búsquedas, ejecutar consultas o encadenar llamadas a APIs.
- Servidor de inferencia privado con vLLM o llama.cpp/server: el repo declara compatibilidad con endpoints, lo que permite desplegarlo como servicio interno sin depender de la nube.
- Procesamiento por lotes en entornos con GPU modesta: la cuantización Q4_K_M permite atender resúmenes, clasificación y extracción estructurada a coste reducido.
- Experimentación con decodificación especulativa: al incluir las múltiples cabezas MTP, es un repositorio adecuado para medir mejoras de throughput frente a decodificación estándar.
- Evaluación de calidad de cuantizaciones en pipelines de investigación: comparar Q4_K_M vs otros niveles con imatrix sobre tareas propias.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card es mínima y solo remite a la cuantización base de Unsloth sin cifras de MMLU, HumanEval, GSM8K u otras.

## Requisitos de hardware
- VRAM estimada para inferencia: ~21-23 GB para el archivo Q4_K_M de 20,8 GB en GPU (10-20 % adicional para contexto y overhead de runtime).
- Tarjeta mínima viable en consumer: RTX 3090 / RTX 4090 (24 GB) con contexto moderado; RTX 3060 12 GB no es suficiente para esta cuantización.
- Entorno profesional: A100 40/80 GB, H100 o L40S con margen holgado; también válida la carga en dos GPUs de 16 GB.
- CPU e híbrido: posible con llama.cpp en offload pero con throughput mucho menor; se recomienda al menos 64 GB de RAM para carga completa en CPU.
- Opciones de despliegue: llama.cpp (incluido llama-server), Ollama, vLLM (si soporta el formato MTP), TGI no confirmado en la información disponible.
- Latencia y throughput: no disponibles; la ventaja MTP se observará en tokens/s pero sin cifras publicadas en el repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| fermentedDairy/gemma-4-31B-it-GGUF-text-only-mtp | 30,7 B | No disponible | GGUF Q4_K_M | Apache 2.0 | Solo texto, con cabezas MTP |
| unsloth/gemma-4-31B-it-GGUF | ~30,7 B | No disponible | GGUF (varios niveles) | Apache 2.0 | Cuantización de referencia, incluye multimodalidad |
| google/gemma-4-31B-it | ~30,7 B | No disponible | Safetensors | Gemma 4 license | Modelo original, pesos completos |
| unsloth/gemma-4-26B-A4B-it-GGUF | 26 B (MoE, 4 B activos) | No disponible | GGUF | Apache 2.0 | Alternativa más ligera y MoE citada como base secundaria |

## Limitaciones y advertencias
- El repositorio publica la licencia como apache-2.0, pero enlaza a la licencia propia de Gemma 4; hay que verificar los términos reales de uso comercial en ese enlace antes de desplegar en producción.
- Al ser una conversión solo texto de una cuantización existente, no recibe validación oficial de Google ni de Unsloth.
- Q4_K_M introduce pérdida de calidad frente al modelo original en precisión (FP16/BF16) o en cuantizaciones superiores (Q6_K, Q8_0); en tareas numéricas y de razonamiento largo la degradación puede ser apreciable.
- El pipeline `image-text-to-text` y otros metadatos del Hub son inconsistentes con el carácter solo texto; las herramientas de descubrimiento podrían enrutarlo mal.
- Riesgo de alucinación propio de un modelo de lenguaje denso de 31B pregunta/respuesta; no hay evaluación publicada en este repo.
- La longitud de contexto real y los idiomas soportados no están documentados aquí; conviene consultar la model card de `google/gemma-4-31B-it`.
- El soporte MTP depende del runtime; no todos los backends (Ollama, vLLM, llama.cpp) explotan las cabezas de predicción de manera equivalente. Si el runtime no las usa, el rendimiento corresponderá a un GGUF convencional.
- No hay likes ni discusión pública en el repo; el mantenimiento y la trazabilidad de la cuantización no están verificados.

## Enlaces
- Hugging Face (este repo): https://huggingface.co/fermentedDairy/gemma-4-31B-it-GGUF-text-only-mtp
- Cuantización de referencia: https://huggingface.co/unsloth/gemma-4-31B-it-GGUF
- Modelo base original: https://huggingface.co/google/gemma-4-31B-it
- Cuantización MoE relacionada: https://huggingface.co/unsloth/gemma-4-26B-A4B-it-GGUF
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
