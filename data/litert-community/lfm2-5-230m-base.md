# litert-community/LFM2.5-230M-Base

## Resumen

LFM2.5-230M-Base es un modelo de lenguaje de tipo decoder-only desarrollado por Liquid AI, publicado originalmente como `LiquidAI/LFM2.5-230M-Base`. La versión que nos ocupa, `litert-community/LFM2.5-230M-Base`, es un empaquetado precompilado del modelo original para el runtime LiteRT-LM de Google, orientado a inferencia en dispositivo (on-device) en CPU, NPU de Qualcomm y TPU de Google Tensor. No se trata de un modelo nuevo, sino de una distribución optimizada del mismo con artefactos `.litertlm` listos para desplegar en movil.

El modelo es un transformer híbrido de 14 capas (8 de convolución corta y 6 de atención completa con GQA), con dimensión oculta de 1.024, vocabulario de 65.536 tokens y una ventana de contexto de 2.048 tokens. Con 230 millones de parámetros, está pensado para ejecutarse en hardware de gama alta de movil sin necesidad de GPU dedicada, lo que lo hace relevante para aplicaciones de IA generativa embebida, asistentes locales y procesamiento de texto en el borde.

La relevancia actual del artefacto reside en su empaquetado: incluye bundles verificados con offload del 100% de operadores en una sola partición tanto para la NPU Hexagon HTP v81 del Snapdragon SM8850 como para la TPU del Google Tensor G6, lo que permite aceleración completa en los SoC tope de gama de 2026. Es un modelo base preentrenado, sin ajuste por instrucciones, por lo que su uso previsto es la continuación de texto y el fine-tuning, no el diálogo conversacional directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido decoder-only (8 capas short-conv + 6 capas full GQA) |
| Parametros totales | 0,230 B (230 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | int8 (dynamic_wi8_afp32 en CPU); bundles NPU/TPU con dequantize-free embedder |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es, pt |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | `.litertlm` (LiteRT-LM bundles); pesos internos TFLite con mmap externo |

## Arquitectura y entrenamiento

El modelo base es un decoder transformer híbrido de 14 capas que combina 8 capas de convolución corta (short-conv) con 6 capas de atención completa con Grouped Query Attention (GQA). La dimensión oculta es de 1.024 y el vocabulario de 65.536 tokens. Esta mezcla de convolución y atención busca reducir el coste computacional y de memoria frente a un transformer puramente atencional, algo crítico para inferencia en dispositivo con presupuesto de cómputo y energía limitado.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Se trata de un modelo `-Base` preentrenado, no ajustado por instrucciones, por lo que no se espera un alineamiento conversacional. La innovación técnica destacable no está en el entrenamiento sino en el empaquetado: los bundles de NPU y TPU están compilados AOT (ahead-of-time) con un único `DISPATCH_OP` por subgrafo y un embedder sin operaciones `DEQUANTIZE`, lo que permite el offload completo de operadores a los aceleradores. El bundle de CPU usa cuantización dinámica int8 con activaciones fp32 y buckets de prefill de 1024 a 1, con KV cache de 2.048.

## Capacidades

- Generación de texto autoregresiva y continuación de texto (modelo base, no instruct).
- Razonamiento y conocimiento general heredado del preentrenamiento, sin alineamiento conversacional.
- Capacidades multilingües en 9 idiomas: inglés, árabe, chino, francés, alemán, japonés, coreano, español y portugués.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad de visión, audio ni modo de pensamiento (thinking).
- Ejecución en dispositivo con aceleración por NPU (Qualcomm Hexagon HTP v81) y TPU (Google Tensor G6), además de CPU portable.

## Casos de uso

- Continuación de texto en el dispositivo: el modelo puede completar prompts de texto sin conexión en Android, Linux y macOS, usando el bundle int8 de CPU con XNNPACK y 4 hilos, adecuado para autocompletado local y procesamiento de texto sin enviar datos a la nube.
- Autocompletado y asistencia de escritura embebida: con 2.048 tokens de contexto y 230 M de parámetros, cabe en el presupuesto de memoria de un movil de gama alta y puede ofrecer sugerencias de texto en tiempo real dentro de aplicaciones de teclado o editores.
- Preprocesamiento y etiquetado de texto en el borde: al ser un modelo base, puede usarse para tareas de clasificación o extracción mediante fine-tuning ligero, ejecutándose en la NPU del Snapdragon SM8850 con offload completo.
- Base para fine-tuning de dominio: al ser un modelo `-Base` de pequeño tamaño, es un punto de partida económico para adaptar a dominios concretos (legal, médico, técnico) y luego reempaquetar con LiteRT-LM para despliegue en dispositivo.
- Aplicaciones multilingües en el borde: con soporte de 9 idiomas, puede emplearse en apps de traducción o procesamiento de texto multilingüe que requieran funcionar sin conexión en dispositivos Pixel 11 o Galaxy S26.
- Investigación en eficiencia de inferencia: los bundles con offload del 100% en NPU y TPU sirven como referencia para estudiar latencia y throughput de modelos pequeños en aceleradores móviles, con artefactos reproducibles y hashes SHA256 publicados.
- Prototipado de asistentes locales: aunque no está ajustado por instrucciones, puede integrarse en pipelines de generación aumentada o como componente de un sistema mayor que envuelva el modelo base con plantillas y lógica externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el bundle de CPU ocupa 251,5 MB en disco (int8, KV 2048); el de Qualcomm SM8850, 313,9 MB; el de Google Tensor G6, 466,0 MB. La memoria en ejecución es del orden del tamaño del bundle más el KV cache de 2.048 tokens.
- GPU recomendadas: no aplica; el modelo está diseñado para CPU, NPU y TPU móviles, no para GPU de escritorio.
- Cabe en hardware de consumo: sí, en moviles de gama alta con Android arm64 (Google Pixel 11 Pro, Samsung Galaxy S26 Ultra, Samsung Galaxy S26 con Exynos 2600) y en Linux/macOS sobre CPU.
- Aceleradores verificados: Qualcomm Snapdragon SM8850 Hexagon HTP v81 NPU (offload 100%, 1 partición, vtcm_size=4) y Google Tensor G6 TPU (offload 100%, 1 partición).
- Opciones de despliegue: LiteRT-LM (`litert_lm_advanced_main` en CLI para Android arm64; `litert-lm` en Python para macOS/Linux). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no se proporcionan cifras concretas de latencia o tokens por segundo en la información disponible; solo se confirma el offload completo de operadores en NPU y TPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| LFM2.5-230M-Base (este) | 230 M | 2.048 | LFM Open License v1.0 | `.litertlm` (LiteRT-LM), CPU/NPU/TPU | Bundle on-device verificado en SM8850 y Tensor G6 |
| LiquidAI/LFM2.5-230M-Base | 230 M | 2.048 | LFM Open License v1.0 | Pesos originales (no especificado) | Modelo base del que deriva este empaquetado |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información sobre benchmarks ni sobre modelos alternativos de la misma categoría en la documentación proporcionada, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Es un modelo `-Base` preentrenado, no ajustado por instrucciones: no debe usarse como asistente conversacional sin fine-tuning o envoltorio adicional. En CLI debe pasarse `--use_session=true --async=false` y en Python `engine.create_session()` en lugar de `create_conversation()`.
- Ventana de contexto limitada a 2.048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Riesgo de alucinación inherente a un modelo base de 230 M, con conocimiento factual limitado por su tamaño.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo base multilingüe, puede reflejar sesgos de sus datos de preentrenamiento.
- Restricciones de licencia: LFM Open License v1.0; deben revisarse los términos para uso comercial, ya que la licencia es "other" con nombre `lfm1.0` y no es una licencia de código abierto estándar.
- Dependencia de hardware específico: los bundles de NPU y TPU solo funcionan en Snapdragon SM8850 y Google Tensor G6 respectivamente; el bundle de CPU es el portable.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica baja validación comunitaria.
- No se documentan capacidades de tool calling, agentes ni visión, por lo que no debe asumirse su disponibilidad en producción.

## Enlaces

- Hugging Face (este empaquetado): https://huggingface.co/litert-community/LFM2.5-230M-Base
- Modelo base original: https://huggingface.co/LiquidAI/LFM2.5-230M-Base
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Licencia LFM Open License v1.0: incluida en el repositorio como `LICENSE`
