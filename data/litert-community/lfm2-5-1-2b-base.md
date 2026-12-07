# litert-community/LFM2.5-1.2B-Base

## Resumen

LFM2.5-1.2B-Base es un modelo de lenguaje de 1,17 mil millones de parámetros desarrollado originalmente por LiquidAI y empaquetado por la comunidad litert-community en formato LiteRT-LM (`.litertlm`) para ejecución en dispositivo. Está pensado para inferencia local en móviles y plataformas edge, con variantes específicas para CPU (XNNPACK), NPU Qualcomm Snapdragon SM8850 (Hexagon HTP v81) y TPU Google Tensor G6. El checkpoint es un modelo base preentrenado, no un asistente conversacional afinado por instrucciones.

La arquitectura es híbrida: combina 10 capas de convolución corta con compuerta (width-3) y 6 capas de atención global con grouped-query attention, sobre 16 capas totales, tamaño oculto 2.048 y tamaño intermedio 12.288. El vocabulario es de 65.536 tokens y la ventana de contexto es de 2.048 tokens, una cifra deliberadamente reducida para minimizar huella de memoria en dispositivos.

Su relevancia actual reside en la distribución en tres bundles precompilados con paridad numérica verificada contra referencia CPU en macOS, Android arm64, Pixel 11 Pro (Tensor G6 TPU) y Galaxy S26 Ultra (SM8850 NPU). Incluye una receta reproducible (`recipe/`) con extensiones de `litert-torch`, tests unitarios y scripts de construcción y verificación, lo que facilita auditar el proceso de conversión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `lfm2` híbrida: 16 capas (10 convoluciones cortas con compuerta width-3 + 6 capas de atención global GQA) |
| Parámetros totales | 1,17 B (1.17B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantización | int8 por canal con activaciones fp32 (`weight_only_wi8_afp32` / `dynamic_wi8_afp32`); variante Tensor G6 con truncamiento `half` |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es |
| Licencia | lfm1.0 (licencia `other` en Hugging Face) |
| Formato de pesos | `.litertlm` (LiteRT-LM); tres variantes: CPU int8, Qualcomm SM8850 NPU, Google Tensor G6 TPU |
| Tamaño oculto | 2.048 |
| Tamaño intermedio | 12.288 |
| Vocabulario | 65.536 tokens |
| Tokens especiales | BOS `1`, EOS `7` (entero) |
| Tamaño del repo | 4,9 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura híbrida `lfm2` que intercala convoluciones cortas con compuerta (short convolutions, kernel width 3) y capas de atención global con grouped-query attention. Esta combinación reduce el coste computacional y la memoria del KV cache frente a un transformer puro de atención completa, lo que permite mantener una ventana de 2.048 tokens con un consumo contenido en hardware móvil. Las 16 capas se reparten en 10 convolucionales y 6 de atención.

Los detalles de entrenamiento del checkpoint base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. El paquete de litert-community es una conversión cuantizada del checkpoint `LiquidAI/LFM2.5-1.2B-Base` (revisión `7453bca9`), no un nuevo entrenamiento. La innovación técnica destacable está en el proceso de exportación: pesos int8 por canal con reescalados exactos de rango en potencias de dos en fp16 (`lm_head * 8`, MLP `w1`/`w3 * 4`), `PlainRMSNorm`, guardas de tokens válidos en prefill derivadas de máscara para las convoluciones cortas, y convoluciones de decodificación con taps apilados mediante `tfl.sum(..., keepdim=True)`. Los bundles NPU usan caché dividida (`prefill_128` + `decode`) con offload del 100% en una sola partición HTP o TPU.

## Capacidades

- Generación de texto y continuación de texto sin formato de chat (modelo base).
- Razonamiento y conocimiento general heredado del preentrenamiento, sin afinado instructivo.
- Capacidades multilingües en ocho idiomas: inglés, árabe, chino, francés, alemán, japonés, coreano y español.
- Ejecución en dispositivo con backend CPU (XNNPACK) en Android arm64, Linux y macOS.
- Ejecución acelerada en NPU Qualcomm Snapdragon SM8850 (Hexagon HTP v81) con offload completo.
- Ejecución acelerada en TPU Google Tensor G6 (familia Pixel 11) con offload completo.
- Muestreo greedy en hardware, enmascaramiento por hardware y actualizaciones de caché por hardware en las variantes NPU/TPU.
- No dispone de soporte documentado de tool calling, function calling ni modo agente.
- No dispone de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Autocompletado de texto en aplicaciones móviles: el modelo base puede continuar prompts de forma local en Android arm64 con el bundle CPU int8 de 1,21 GB, sin conexión a red ni coste de servidor, adecuado para sugerencias de redacción en teclados o editores.
- Procesamiento de texto en el dispositivo con privacidad: al ejecutarse íntegramente en CPU, NPU o TPU local, los datos del usuario no salen del terminal, lo que encaja en aplicaciones de salud, finanzas o mensajería con requisitos de confidencialidad.
- Prototipado de pipelines de generación en edge: el paquete incluye `recipe/` con scripts `build_lfm2_5.py` y `verify_lfm2_5.py` y prompts de prueba deterministas, útil para validar conversiones y comparar paridad numérica entre CPU y aceleradores.
- Investigación sobre arquitecturas híbridas convolución-atención: con 16 capas y 2.048 tokens de contexto, es un banco de pruebas manejable para estudiar el comportamiento de las convoluciones cortas con compuerta frente a atención completa en tareas de continuación.
- Extracción y transformación de texto en dispositivos de gama alta: la variante SM8850 con offload total en Hexagon HTP permite ejecutar tareas de resumen o reescritura en el Galaxy S26 Ultra con latencia reducida frente a CPU.
- Evaluación de despliegue en Tensor G6: la variante para Pixel 11 usa la TPU del dispositivo con `ExecutorMetadata` embebido, útil para medir viabilidad de modelos de 1,2 B en teléfonos de próxima generación.
- Generación multilingüe local: con soporte de ocho idiomas, puede emplearse para traducción o generación de borradores en aplicaciones que operen en mercados con árabe, chino, japonés o coreano sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para CPU: el bundle int8 ocupa 1,21 GB en disco; en ejecución requiere memoria adicional para caché KV y convolucional de 2.048 tokens y para el runtime XNNPACK.
- VRAM/RAM estimada para Qualcomm SM8850: bundle de 1,35 GB, con offload del 100% en Hexagon HTP v81 y `vtcm_size=4`.
- VRAM/RAM estimada para Google Tensor G6: bundle de 2,32 GB, con truncamiento `half` y offload del 100% en TPU.
- GPU recomendadas: no disponible; el paquete no documenta backend GPU.
- Cabe en consumer GPU: no aplica directamente, ya que el formato `.litertlm` está orientado a CPU móvil, NPU Qualcomm y TPU Google Tensor; no se documenta soporte CUDA.
- Opciones de despliegue: LiteRT-LM (`litert-lm` en Python, `litert_lm_advanced_main` compilado con Bazel para Android arm64), backend CPU XNNPACK, backend NPU Qualcomm y backend TPU Google Tensor.
- Latencia y throughput: no disponibles en la información proporcionada; la model card solo indica verificación de paridad numérica en dispositivo, no cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Base (este) | 1,17 B | 2.048 | `.litertlm` para CPU, NPU SM8850, TPU Tensor G6 | lfm1.0 | Modelo base, híbrido conv+atención, sin benchmarks publicados |
| LiquidAI/LFM2.5-1.2B-Base | 1,17 B | 2.048 | safetensors (checkpoint original) | lfm1.0 | Checkpoint fuente del que deriva este paquete |
| Alternativas de ~1-2 B para edge | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

## Limitaciones y advertencias

- Es un modelo base preentrenado, no un asistente afinado por instrucciones; no debe esperarse que siga instrucciones ni mantenga formato conversacional sin un post-entrenamiento adicional.
- La ventana de contexto de 2.048 tokens es reducida y limita tareas que requieran documentos largos o conversaciones multi-turno extensas.
- Riesgo de alucinación inherente a un modelo de 1,17 B parámetros; la precisión factual en dominios especializados será limitada.
- Sesgos conocidos: no se documentan en la información proporcionada; cabe esperar los sesgos presentes en los datos de preentrenamiento del modelo original.
- La licencia `lfm1.0` impone condiciones específicas para uso comercial; debe revisarse el archivo `LICENSE` antes de desplegar en producción.
- El formato `.litertlm` está atado al runtime LiteRT-LM; no es directamente compatible con vLLM, llama.cpp, Ollama ni TGI.
- Las variantes NPU y TPU están compiladas para hardware concreto (SM8850 y Tensor G6); no son portables a otros aceleradores.
- La variante Tensor G6 usa truncamiento `half`, lo que puede introducir diferencias numéricas respecto a la referencia CPU, aunque la model card indica paridad verificada.
- El modelo no documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines de automatización que dependan de function calling.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/LFM2.5-1.2B-Base
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Base
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Paquete Python `litert-lm`: disponible vía `pip install litert-lm`
- Licencia: archivo `LICENSE` incluido en el repositorio (lfm1.0)
- Receta de conversión: carpeta `recipe/` del repositorio (incluye `build_lfm2_5.py` y `verify_lfm2_5.py`)
