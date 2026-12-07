# litert-community/LFM2.5-VL-450M-Extract

## Resumen

LFM2.5-VL-450M-Extract es un modelo de lenguaje y visión (image-text-to-text) de 450 millones de parámetros desarrollado originalmente por Liquid AI y empaquetado por la comunidad litert-community para su ejecución en dispositivos de borde mediante LiteRT-LM. Está especializado en la extracción de campos estructurados a partir de documentos e imágenes de escenas, devolviendo esquemas JSON limpios directamente al usuario, lo que lo convierte en una herramienta orientada a tareas de parsing visual deterministas más que a conversación general.

El paquete publicado incluye tres variantes precompiladas: una portable para CPU arm64 (Android, macOS, Linux) con decodificador de texto int8, y dos aceleradas por hardware específico, una para la NPU Hexagon HTP v81 del Qualcomm Snapdragon SM8850 (Galaxy S26 Ultra) y otra para la TPU del Google Tensor G6 (familia Pixel 11). La arquitectura combina un codificador visual SigLIP2 de 12 capas que procesa imágenes de 512x512 en 256 tokens visuales, con un decodificador de texto híbrido LFM2.5 de 16 capas que alterna convolución corta y atención global, con un contexto de 2.048 tokens.

Su relevancia actual radica en que demuestra la viabilidad de ejecutar modelos multimodales con offload completo a NPU/TPU en teléfonos de consumo, con un 100% de operadores en una sola partición tanto en prefill como en decode y en el codificador visual. El tamaño reducido de los bundles (entre 479 MB y 825 MB) y la ausencia de operadores personalizados en el codificador visual facilitan el despliegue en producción móvil.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decodificador de texto híbrido LFM2.5 (convolución corta + atención global) con codificador visual SigLIP2 |
| Parámetros totales | 450M (según nombre del modelo) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (KV cache `ekv2048`) |
| Tipos de cuantización | Texto int8 (`dynamic_wi8_afp32` en CPU, `weight_only_wi8_afp32` en NPU/TPU); visión fp16; adaptador MLP fp16; embedder int8 directo |
| Idiomas soportados | inglés (`en`) |
| Licencia | LFM Open License v1.0 (`lfm1.0`, etiquetada como `other`) |
| Formato de pesos | `.litertlm` (LiteRT-LM); no se publican safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura multimodal con dos componentes diferenciados. El codificador visual es un SigLIP2 de 12 capas que recibe imágenes RGB de 512x512 y las proyecta a 256 tokens visuales, usando exclusivamente operadores builtin de LiteRT (0 operadores personalizados o compuestos) y un adaptador MLP en fp16. El decodificador de texto es un transformer híbrido LFM2.5 de 16 capas con dimensión oculta 1024 y vocabulario de 65.536 tokens, que combina capas de convolución corta con capas de atención global, una elección de diseño orientada a reducir el coste computacional en inferencia de borde.

El paquete no documenta el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esa información corresponde al modelo base de Liquid AI y no se reproduce en esta model card. La innovación técnica destacable es el proceso de compilación AOT para NPU/TPU: se generan subgrafos separados para `prefill_128`, `decode` y `vision_encoder`, todos con 100% de offload en una única partición, tanto en la HTP v81 de Qualcomm como en la TPU de Tensor G6. En la variante de Qualcomm se emplea `weight_sharing=true` y `vtcm_size=4`; en la de Tensor G6 se aplica truncamiento a `half` en el decodificador y `bfloat16` en el codificador visual. El repo incluye un directorio `recipe/` con scripts de exportación, cuantización, compilación AOT, empaquetado y verificación, además de tests unitarios.

## Capacidades

- Extracción de campos estructurados de documentos e imágenes de escenas, devolviendo JSON conforme a un esquema solicitado por el usuario.
- Comprensión de imagen y texto conjunta (image-text-to-text) con entrada de una imagen por prompt.
- Generación de texto condicionada a la imagen, orientada a respuestas cortas y estructuradas más que a prosa larga.
- Soporte de conversaciones multi-turno mediante el objeto `conversation` de la API `litert-lm`.
- Ejecución en CPU arm64 (Android, macOS, Linux) mediante XNNPACK, y en NPU Hexagon HTP v81 y TPU Tensor G6 con backend `npu`.
- Capacidad multilingüe limitada al inglés.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, audio ni vídeo en la información disponible.

## Casos de uso

- Digitalización de documentos en aplicaciones móviles: el modelo recibe la foto de un documento y devuelve un JSON con los campos definidos en el prompt (título, resumen, etc.), lo que permite integrarlo en flujos de captura sin enviar la imagen a la nube.
- Extracción de datos de tickets y facturas en el dispositivo: con su ventana de 2.048 tokens y su salida JSON, puede procesar una imagen por invocación y rellenar formularios de gastos directamente en el teléfono, reduciendo la exposición de datos sensibles.
- Procesamiento de formularios en kioscos o terminales de punto de venta: el bundle de CPU (479,8 MB) se ejecuta en Android arm64 y Linux sin acelerador dedicado, lo que permite desplegarlo en hardware de gama media.
- Asistencia en campo con gafas o dispositivos de mano: la variante para Tensor G6 (825,3 MB) permite reconocer y estructurar información de escenas capturadas por la cámara en la familia Pixel 11 con offload completo a TPU.
- Automatización de inventario visual: dado que el modelo devuelve esquemas definidos por el usuario, se puede usar para extraer atributos de productos a partir de fotografías en aplicaciones de logística o comercio.
- Preprocesado local de imágenes antes de enviar datos a un LLM mayor: el modelo actúa como extractor ligero en el borde, generando JSON compacto que después se procesa en servidor, lo que reduce el ancho de banda y la latencia percibida.
- Aplicaciones de accesibilidad: descripción estructurada de escenas mediante esquemas JSON predefinidos, ejecutada íntegramente en el dispositivo sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el bundle de CPU ocupa 479,8 MB en disco; el de Qualcomm SM8850, 565,5 MB; el de Google Tensor G6, 825,3 MB. El consumo en memoria durante la ejecución no se detalla en la model card.
- GPU recomendadas: no aplica; el modelo está empaquetado para CPU arm64 (XNNPACK), NPU Hexagon HTP v81 y TPU Tensor G6, no para GPU de escritorio.
- Compatibilidad con GPU de consumo: no disponible; no se publican variantes para CUDA, ROCm ni Metal.
- Plataformas objetivo: Android arm64 (Pixel, Galaxy S26 Ultra, Galaxy S26 Exynos 2600), macOS y Linux para CPU; Qualcomm Snapdragon SM8850 (Galaxy S26 Ultra) para NPU; Google Tensor G6 (familia Pixel 11) para TPU.
- Opciones de despliegue: CLI `litert_lm_advanced_main` (desktop y Android vía `adb`), API Python `litert-lm`, y compilación AOT con los scripts del directorio `recipe/`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-VL-450M-Extract (este) | 450M | 2.048 tokens | Imagen + texto, salida JSON | LFM Open License v1.0 | LiteRT-LM (CPU, NPU Qualcomm, TPU Tensor) |
| LiquidAI/LFM2.5-VL-450M-Extract (base) | 450M | no disponible | Imagen + texto | LFM Open License v1.0 | Pesos originales en Hugging Face |
| Alternativas de 450M multimodales para borde | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no se ha validado su comportamiento en castellano ni en otros idiomas.
- La ventana de contexto es de 2.048 tokens, insuficiente para documentos extensos o conversaciones largas; está pensada para una imagen y un prompt corto por invocación.
- El modelo está especializado en extracción de campos con salida JSON; no es adecuado para generación abierta, razonamiento complejo ni tareas de agente.
- No se documentan mitigaciones de sesgo ni evaluaciones de robustez; al ser un modelo de 450M parámetros, cabe esperar errores en documentos con ruido, baja resolución o esquemas complejos.
- Riesgo de alucinación en campos no presentes en la imagen: al forzar una salida JSON, el modelo podría rellenar valores inventados si el esquema lo permite.
- La licencia LFM Open License v1.0 impone condiciones específicas para uso comercial; es necesario revisar el archivo `LICENSE` antes de desplegar en producción.
- Las variantes para NPU y TPU están compiladas para silicios concretos (SM8850 y Tensor G6); no son portables a otros chips sin recompilación AOT.
- El modelo base pertenece a Liquid AI; este repo es un empaquetado de la comunidad y no incluye garantías de soporte del autor original.
- No se publican safetensors ni GGUF, por lo que no es posible cargarlo con vLLM, llama.cpp, Ollama o TGI; el único runtime soportado es LiteRT-LM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/LFM2.5-VL-450M-Extract
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-450M-Extract
- Licencia (LFM Open License v1.0): incluida en el repositorio como `LICENSE`
- Scripts de exportación y compilación: directorio `recipe/` del repositorio
- Manifiesto del bundle: `litertlm_manifest.json` (esquema 0.1.3)
