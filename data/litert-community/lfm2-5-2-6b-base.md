# litert-community/LFM2.5-2.6B-Base

## Resumen

LFM2.5-2.6B-Base es un modelo de lenguaje base de 2,70 mil millones de parámetros desarrollado originalmente por LiquidAI y empaquetado por la comunidad litert-community para su ejecución en dispositivos de borde mediante LiteRT-LM. El paquete que nos ocupa no es el modelo original en formato PyTorch, sino una conversión a formato `.litertlm` optimizada para ejecución portátil en CPU (XNNPACK) y para descarga total en NPU de Qualcomm Snapdragon SM8850 (Hexagon HTP v81) y Google Tensor G6 TPU. Resuelve el problema de desplegar un modelo de casi 3B parámetros en hardware móvil sin depender de la nube, con paridad numérica verificada frente a la referencia en PyTorch.

La arquitectura es híbrida: 30 capas que combinan 22 convoluciones cortas con compuerta (gated short convolutions, ancho 3) y 8 capas de atención global con grouped-query attention. El tamaño oculto es de 2.048, el intermedio de 10.752 y el vocabulario de 128.000 tokens. La ventana de contexto es de 2.048 tokens, deliberadamente corta para reducir el coste de caché KV en dispositivos. Es un checkpoint base (no ajustado a instrucciones) preentrenado en 16 idiomas.

Su relevancia actual radica en que demuestra que un modelo de 2,7B puede ejecutarse íntegramente en NPU de teléfonos de gama alta con cuantización int8 por canal, manteniendo paridad numérica con la referencia. Es una pieza clave para aplicaciones de IA en el dispositivo que requieren privacidad, baja latencia y funcionamiento sin conectividad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: 30 capas (22 convoluciones cortas con compuerta de ancho 3 + 8 capas de atención global con grouped-query attention), `model_type="lfm2"` |
| Parámetros totales | 2,70 mil millones (2.70B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantización | int8 por canal (`dynamic_wi8_afp32`, `weight_only_wi8_afp32`); pesos int8 con activaciones fp32; truncamiento `half` en la variante Tensor G6 |
| Idiomas soportados | 16: árabe, chino, inglés, francés, alemán, hindi, indonesio, italiano, japonés, coreano, polaco, portugués, ruso, español, tailandés, vietnamita |
| Licencia | lfm1.0 (licencia "other" con nombre lfm1.0) |
| Formato de pesos | `.litertlm` (LiteRT-LM), con pesos TFLite externalizados y mapeados en memoria (`mmap`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura híbrida poco convencional: de las 30 capas, 22 son convoluciones cortas con compuerta (gated short convolutions) de ancho 3, y solo 8 son capas de atención global con grouped-query attention. Esta proporción reduce drásticamente el coste computacional y de memoria asociado a la atención, lo que resulta idóneo para hardware de borde. El tamaño oculto es de 2.048 y el intermedio de 10.752, con un vocabulario de 128.000 tokens. Los tokens especiales incluyen EOS entero `124900` y BOS `124894`.

El paquete LiteRT-LM aplica una cuantización int8 por canal con rescales de rango fp16 exactas en potencias de dos (`lm_head * 8`, MLP `w1`/`w3 * 4`), normalización `PlainRMSNorm` y convoluciones de decodificación con taps apilados mediante `tfl.sum(..., keepdim=True)`. La exportación a NPU usa `weight_only_wi8_afp32` con guardas de tokens válidos derivadas de máscara para el prefill de convoluciones cortas. Se verificó la paridad numérica frente a las salidas de referencia en PyTorch y CPU. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada; se trata de un checkpoint base preentrenado, no ajustado a instrucciones.

## Capacidades

- Generación de texto y continuación de texto sin formato de chat (modelo base, no asistente).
- Razonamiento y conocimiento general en 16 idiomas.
- Capacidades multilingües nativas (árabe, chino, inglés, francés, alemán, hindi, indonesio, italiano, japonés, coreano, polaco, portugués, ruso, español, tailandés, vietnamita).
- Ejecución en CPU portátil (Android arm64, Linux, macOS) mediante XNNPACK.
- Ejecución 100% descargada en NPU de Qualcomm Snapdragon SM8850 (Hexagon HTP v81) y Google Tensor G6 TPU.
- Soporte de decodificación con caché KV y de convolución de 2.048 tokens.
- No dispone de tool calling, function calling ni modo de razonamiento explícito (es un modelo base).
- No soporta visión ni audio.

## Casos de uso

- Autocompletado y continuación de texto en aplicaciones móviles: al ser un modelo base, se usa para continuar prompts sin envoltorio de chat, con `--use_session=true --async=false`, aprovechando su contexto de 2.048 tokens para sugerencias de escritura en el dispositivo.
- Procesamiento de texto privado sin conexión: al ejecutarse íntegramente en NPU o CPU local, permite tareas de resumen, reescritura o clasificación sin enviar datos a la nube, adecuado para aplicaciones de salud o finanzas personales.
- Generación de texto multilingüe en el dispositivo: con 16 idiomas soportados, sirve para traducción básica o generación de contenido local en aplicaciones de viaje o comunicación.
- Prototipado de pipelines de IA en el borde: los desarrolladores pueden integrar el bundle CPU en Linux o macOS para validar flujos antes de desplegar en Android con NPU.
- Aplicaciones Android con aceleración NPU: mediante el SDK Kotlin/C++ de LiteRT-LM y el runtime NPU de Google Tensor, se puede desplegar en dispositivos compatibles con Play for On-Device AI.
- Investigación en eficiencia de modelos: la arquitectura híbrida convolución-atención y la cuantización int8 por canal son un caso de estudio para quienes investigan despliegue en hardware restringido.
- Filtrado y moderación de contenido local: el modelo puede generar o clasificar texto en el dispositivo para preprocesar contenido antes de enviarlo a servicios externos, reduciendo latencia y coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el bundle CPU ocupa 2,80 GB; el bundle NPU de Qualcomm SM8850 ocupa 3,05 GB; el bundle NPU de Google Tensor G6 ocupa 5,38 GB. Se requiere memoria suficiente para el bundle más la caché KV y de convolución de 2.048 tokens.
- GPU recomendadas: no aplica; el modelo está empaquetado para CPU (XNNPACK) y NPU (Hexagon HTP v81, Tensor G6 TPU), no para GPU.
- ¿Cabe en GPU de consumo? No está diseñado para GPU; el bundle CPU puede ejecutarse en Linux y macOS con CPU, y en Android arm64.
- Opciones de despliegue: LiteRT-LM (CLI `litert_lm_advanced_main`, SDK Python `litert-lm`, SDK Kotlin/C++ para Android), con backend CPU (XNNPACK) o NPU (`Backend.NPU`).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-2.6B-Base (LiteRT-LM) | 2,70B | 2.048 | `.litertlm` | lfm1.0 | Hugging Face (litert-community) |
| LiquidAI/LFM2.5-2.6B-Base (original) | 2,70B | 2.048 | PyTorch (safetensors, presumiblemente) | lfm1.0 | Hugging Face (LiquidAI) |
| Alternativas de ~2-3B para borde | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Es un checkpoint base, no un asistente ajustado a instrucciones; no debe usarse directamente como chatbot sin ajuste o envoltorio adecuado.
- Ventana de contexto limitada a 2.048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad.
- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo preentrenado multilingüe, es probable que herede sesgos de sus datos de entrenamiento.
- Licencia lfm1.0: es necesario revisar los términos para uso comercial; la licencia se describe como "other" con nombre lfm1.0 y enlace a `LICENSE`.
- Restricciones de hardware: las variantes NPU solo funcionan en Qualcomm Snapdragon SM8850 y Google Tensor G6; no son portables a otros SoC.
- La variante CPU requiere compilar `litert_lm_advanced_main` con Bazel para Android arm64.
- No soporta tool calling, agentes ni razonamiento multi-paso de forma nativa.
- El truncamiento `half` en la variante Tensor G6 puede introducir diferencias numéricas frente a la referencia.

## Enlaces

- [Hugging Face: litert-community/LFM2.5-2.6B-Base](https://huggingface.co/litert-community/LFM2.5-2.6B-Base)
- [Modelo base original: LiquidAI/LFM2.5-2.6B-Base](https://huggingface.co/LiquidAI/LFM2.5-2.6B-Base)
- [Repositorio LiteRT-LM (Google AI Edge)](https://github.com/google-ai-edge/LiteRT-LM)
- [Guía de aceleración NPU de LiteRT](https://developers.google.com/edge/litert/next/npu)
- [Play for On-Device AI](https://developers.google.com/edge/litert/next/npu)
