# litert-community/LFM2.5-350M-Base

## Resumen

LFM2.5-350M-Base es un modelo de lenguaje de tipo decoder-only desarrollado por LiquidAI, empaquetado por la comunidad litert-community para su despliegue en dispositivos edge mediante LiteRT-LM. Se trata de un modelo base preentrenado (no ajustado para instrucciones) de 354 millones de parámetros con una arquitectura híbrida LFM2.5 que combina capas de convolución corta con capas de atención completa. Su ventana de contexto es de 2.048 tokens.

El modelo resuelve el problema del despliegue de LLMs en hardware de consumo y dispositivos móviles, ofreciendo bundles precompilados en formato `.litertlm` para CPU portátil (XNNPACK), NPU Qualcomm Snapdragon SM8850 (Hexagon HTP v81) y Google Tensor G6. Incluye compilación AOT (ahead-of-time) con offload de operadores del 100% en una sola partición para los targets NPU, lo que permite inferencia acelerada por hardware en dispositivos como el Galaxy S26 Ultra.

Es relevante ahora porque demuestra la viabilidad de ejecutar modelos de lenguaje en NPUs móviles con cuantización int8 y sin dependencia de GPUs dedicadas, abriendo la puerta a aplicaciones de generación de texto completamente locales y con baja latencia. El modelo soporta nueve idiomas y se distribuye bajo la licencia LFM Open License v1.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LFM2.5 híbrida: 16 capas (10 short-conv, 6 full GQA), decoder-only |
| Parámetros totales | 354 millones (0,354B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantización | int8 (dynamic_wi8_afp32) para CPU; AOT-compiled para NPU |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es, pt |
| Licencia | LFM Open License v1.0 |
| Formato de pesos | `.litertlm` (bundle LiteRT-LM con TFLite interno) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only híbrido de 16 capas que alterna 10 capas de convolución corta (short-conv) con 6 capas de atención completa con GQA (grouped query attention). La dimensión oculta es de 1.024 y el vocabulario de 65.536 tokens. Esta combinación busca reducir el coste computacional de la atención en contextos cortos manteniendo capacidad expresiva, lo que resulta adecuado para inferencia en dispositivos con recursos limitados.

El modelo es un checkpoint base preentrenado, sin ajuste por instrucciones ni RLHF/DPO. No se dispone de información sobre el número de tokens de entrenamiento ni la composición del dataset en la documentación proporcionada. La innovación técnica destacable es el empaquetado para LiteRT-LM con compilación AOT para NPUs específicas (Qualcomm SM8850 y Google Tensor G6), logrando un offload del 100% de operadores en una única partición y eliminando operaciones de dequantización en el embedder para los targets NPU.

## Capacidades

- Generación de texto autoregresiva en modo continuación de texto (modelo base, no instrucciones).
- Capacidades multilingües en nueve idiomas: inglés, árabe, chino, francés, alemán, japonés, coreano, español y portugués.
- Inferencia en CPU portátil (Android arm64, Linux, macOS) mediante XNNPACK con soporte multihilo.
- Inferencia acelerada por NPU en Qualcomm Snapdragon SM8850 y Google Tensor G6.
- Soporte de sesión de texto plano (`create_session`) para prompts sin envoltura de chat template.
- No dispone de tool calling, function calling ni capacidades de agente por ser un modelo base.
- No dispone de modo thinking, visión ni audio.
- No dispone de razonamiento multi-paso ni capacidades de instrucción.

## Casos de uso

- Autocompletado de texto en aplicaciones móviles: el modelo puede ejecutarse localmente en Android arm64 mediante XNNPACK para sugerir continuaciones de texto en editores, con una ventana de 2.048 tokens suficiente para párrafos y contextos cortos.
- Procesamiento de texto en el dispositivo sin conexión: aplicaciones de notas o mensajería pueden generar resúmenes o continuaciones sin enviar datos a la nube, aprovechando el bundle int8 de 383,6 MB que cabe en almacenamiento móvil.
- Prototipado de pipelines de generación de texto en edge: investigadores pueden validar flujos de inferencia en Linux o macOS con el bundle CPU antes de desplegar en NPU, usando la API Python de litert-lm.
- Aplicaciones multilingües embebidas: el soporte de nueve idiomas permite construir correctores ortográficos o generadores de texto en dispositivos para mercados con idiomas como árabe, japonés o coreano, sin depender de servicios externos.
- Inferencia acelerada en smartphones de gama alta: el bundle AOT para Qualcomm SM8850 permite ejecutar el modelo en la NPU Hexagon del Galaxy S26 Ultra con offload completo de operadores, adecuado para aplicaciones que requieren baja latencia y eficiencia energética.
- Investigación en despliegue en Tensor G6: el bundle AOT para Google Tensor G6 permite a desarrolladores evaluar el rendimiento de modelos híbridos en la NPU de dispositivos Pixel futuros, con verificación de paridad incluida en el directorio `recipe/`.
- Generación de texto en sistemas embebidos Linux: el bundle CPU portátil permite integrar el modelo en dispositivos Linux arm64 sin GPU, como Raspberry Pi o placas industriales, para tareas de continuación de texto y generación condicionada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el bundle CPU int8 ocupa 383,6 MB; el bundle Qualcomm SM8850 ocupa 445,6 MB; el bundle Google Tensor G6 ocupa 711,5 MB.
- GPU recomendadas: no aplica; el modelo está diseñado para CPU y NPU, no para GPU dedicada.
- Cabe en consumer GPU: no aplica directamente, pero el tamaño de 354M parámetros permitiría inferencia en GPU de consumo si se convirtiera a otros formatos, aunque no se proporcionan bundles para ello.
- Opciones de despliegue: LiteRT-LM (CLI `litert_lm_advanced_main`, API Python `litert-lm`, integración Android Kotlin/C++), backend CPU XNNPACK, backend NPU Qualcomm Hexagon HTP v81 y Google Tensor G6.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Se menciona offload del 100% de operadores en NPU con partición única, pero sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato edge | NPU soportada |
|---|---|---|---|---|---|
| LFM2.5-350M-Base (este) | 354M | 2.048 | LFM Open License v1.0 | `.litertlm` | Qualcomm SM8850, Google Tensor G6 |
| Modelos comparables de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos alternativos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Es un modelo base preentrenado, no un asistente ajustado por instrucciones; no sigue instrucciones ni mantiene conversaciones de forma fiable.
- Requiere modo sesión (`create_session` o `--use_session=true`) para prompts de texto plano; el modo conversación aplica chat template no adecuado para un modelo base.
- Ventana de contexto limitada a 2.048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Riesgo de alucinación y generación de texto incoherente propio de modelos base sin alineación.
- Sesgos conocidos: no se documentan sesgos específicos, pero al ser un modelo preentrenado puede reflejar sesgos presentes en sus datos de entrenamiento.
- Licencia LFM Open License v1.0: es necesario revisar los términos para uso comercial, ya que se trata de una licencia "other" con nombre específico.
- Los bundles NPU están compilados para SoCs concretos (SM8850 y Tensor G6); no son portables a otros hardware sin recompilación.
- No soporta tool calling, agentes, visión ni audio.
- El rendimiento en NPU depende del soporte del dispositivo y del runtime LiteRT-LM; no se garantiza en todos los dispositivos con esos SoCs.

## Enlaces

- [Hugging Face: litert-community/LFM2.5-350M-Base](https://huggingface.co/litert-community/LFM2.5-350M-Base)
- [Modelo base: LiquidAI/LFM2.5-350M-Base](https://huggingface.co/LiquidAI/LFM2.5-350M-Base)
- [Repositorio LiteRT-LM](https://github.com/google-ai-edge/LiteRT-LM)
- [Licencia LFM Open License v1.0](https://huggingface.co/litert-community/LFM2.5-350M-Base/blob/main/LICENSE)
