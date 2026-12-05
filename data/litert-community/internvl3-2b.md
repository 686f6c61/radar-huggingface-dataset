# litert-community/InternVL3-2B

## Resumen
InternVL3-2B es un modelo de lenguaje y visión (VLM) compacto desarrollado originalmente por OpenGVLab, que combina un codificador visual InternViT-300M con un decodificador de lenguaje Qwen2.5-1.5B. Esta versión concreta, publicada por litert-community, es una conversión al formato LiteRT-LM (`.litertlm`) optimizada para inferencia totalmente local en dispositivos móviles y de borde mediante el runtime LiteRT-LM de Google AI Edge. El archivo pesa aproximadamente 1,43 GB y emplea cuantización int8 para el codificador visual e int4 para el decodificador.

El modelo resuelve el problema de ejecutar comprensión imagen-texto en hardware de consumo sin conexión a la nube, manteniendo latencias interactivas. En un Galaxy S26 con GPU alcanza 46,9 tokens/s en decodificación y 711 tokens/s en prefill (LiteRT-LM v0.19.0), lo que lo hace viable para aplicaciones de asistencia visual en tiempo real, accesibilidad o procesamiento de documentos en el propio dispositivo.

Su relevancia actual radica en que demuestra que un VLM de 2B parámetros puede ejecutarse íntegramente en un teléfono con aceleración GPU, con todas las operaciones delegadas al delegado GPU (1243 ops en la medición previa), abriendo la puerta a despliegues de visión artificial sin dependencia de servidores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM: InternViT-300M (encoder visual) + pixel-shuffle + proyector MLP + Qwen2.5-1.5B (decoder de lenguaje) |
| Parametros totales | ~2B (300M vision + 1.5B lenguaje) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (cache KV) |
| Tipos de cuantizacion | Vision: int8; decoder: int4 (simetrica, blockwise-32 + OCTAV optimal-clipping); embedding de entrada: INT8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); modelo base en safetensors |
| Tamano del archivo | ~1,43 GB (`InternVL3-2B.litertlm`) |
| Entrada de imagen | redimensionada a 448x448, normalizacion ImageNet integrada en el encoder; 256 tokens de imagen por imagen |
| Computo | entero (integer) |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura InternVL3: un codificador visual InternViT de 300M parámetros procesa una única imagen de 448x448 píxeles, que tras pixel-shuffle y un proyector MLP se comprime a 256 tokens visuales. Estos tokens se concatenan con el texto de entrada y alimentan un decodificador Qwen2.5-1.5B. La conversión a LiteRT-LM reescribe los grafos de prefill y decode para GPU sin modificar ningún peso (actualización del 15-11-2026), y externaliza la sección de embedding de entrada en INT8.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en la información proporcionada. La innovación técnica destacable de esta ficha es la cuantización mixta (int8 vision, int4 decoder con blockwise-32 y OCTAV) y la integración en la ruta multimodal `fast_vlm` del runtime LiteRT-LM, que permite delegar todas las operaciones a la GPU del dispositivo.

## Capacidades
- Comprensión imagen-texto: describe, responde preguntas y razona sobre una imagen de entrada.
- Generación de texto condicionada a imagen (image-text-to-text).
- Inferencia totalmente on-device, sin conexión a red.
- Ejecución con backend CPU o GPU (el encoder visual tiene limitaciones conocidas en GPU en algunas plataformas).
- Decodificación greedy mediante `--top-k 1`.
- Soporte de etiquetas think según la model card del modelo base (no verificado en esta conversión).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: no disponible en la información proporcionada.

## Casos de uso
- Asistencia visual para accesibilidad: el modelo puede describir una foto capturada por la cámara del teléfono en una frase ("Two cats are sleeping on a pink blanket"), útil para aplicaciones de lectura de escenas para personas con discapacidad visual, con latencia de 380 ms hasta el primer token en GPU.
- Procesamiento de documentos en el dispositivo: digitalización y extracción de información de recibos o formularios sin enviar imágenes a la nube, gracias a los 2048 tokens de contexto y a la inferencia local.
- Clasificación y moderación de imágenes en el borde: análisis de contenido visual en tiempo real en aplicaciones móviles, evitando costes de servidor y problemas de privacidad.
- Asistentes de cámara en tiempo real: integración en apps de fotografía que sugieren descripciones o etiquetas automáticas, aprovechando los 46,9 tokens/s de decodificación en un Galaxy S26.
- Educación y aprendizaje interactivo: un tutor móvil que responde preguntas sobre diagramas o figuras en libros de texto, funcionando sin conexión en entornos con conectividad limitada.
- Automatización de inventario o control de calidad: identificación y descripción de productos u objetos en fotografías tomadas por operarios en almacén, con despliegue en dispositivos de borde.
- Prototipado de investigación en VLMs: evaluación de modelos compactos en hardware móvil sin necesidad de infraestructura GPU dedicada, usando `pip install litert-lm` y un solo comando.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K, etc.). Los únicos datos de rendimiento medidos son los de inferencia en dispositivo:

| Plataforma | Backend | Decode (tok/s) | Prefill (tok/s) | TTFT | Version |
|---|---|---|---|---|---|
| Galaxy S26 | GPU | 46,9 | 711 (1024 tokens) | no disponible | LiteRT-LM v0.19.0 |
| Galaxy S26 | GPU | 34,4 | 573 | 380 ms | LiteRT-LM 0.16.0 (archivo anterior) |
| Galaxy S26 | CPU | 43,7 | 208 | 1,17 s | LiteRT-LM 0.16.0 (archivo anterior) |

## Requisitos de hardware
- VRAM/RAM estimada: el archivo pesa ~1,43 GB; se necesita al menos esa cantidad de memoria libre más el overhead del runtime y la cache KV (2048 tokens).
- GPU recomendadas: GPU integrada de smartphones de gama alta (Galaxy S26, Pixel 11 Pro); en escritorio funciona con GPU de Apple (con limitaciones) y CPU.
- Cabe en GPU de consumo: sí, en móviles de gama alta y en cualquier PC con al menos 2-3 GB de RAM disponible.
- Opciones de despliegue: runtime LiteRT-LM (`pip install litert-lm`), con backends CPU y GPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 380 ms de TTFT y 46,9 tok/s en Galaxy S26 GPU; 1,17 s de TTFT y 43,7 tok/s en CPU (mediciones del archivo anterior).
- Limitación conocida: con `--backend gpu --vision-backend gpu` el modelo no responde a imágenes en Mac (errores en operaciones BROADCAST_TO y GATHER_ND del encoder visual); el encoder debe ejecutarse en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| InternVL3-2B (esta ficha) | ~2B | 2048 | `.litertlm` | Apache 2.0 | VLM on-device con cuantización mixta int8/int4 |
| FastVLM-0.5B (litert-community) | 0,5B | no disponible | `.litertlm` | no disponible | VLM más pequeño del mismo runtime LiteRT-LM |
| OpenGVLab/InternVL3-2B (base) | ~2B | no disponible | safetensors | Apache 2.0 | Modelo original sin conversión on-device |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias
- Contexto limitado a 2048 tokens (cache KV), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Una sola imagen de entrada por inferencia, redimensionada a 448x448; no admite múltiples imágenes ni vídeo.
- El encoder visual no funciona en GPU en macOS con las versiones probadas (0.19.0 a 0.19.2); requiere backend CPU para la visión en esos entornos.
- Error conocido en GPU con vocabulario no múltiplo de 4: el vocabulario tiene 151.674 tokens y los ids 151672/151673 son `<box>` y `</box>`, lo que puede producir decodificación incorrecta en esos tokens.
- Posible corrupción de descargas: el CLI puede conservar archivos incompletos en la cache sin verificar su tamaño, provocando fallos (bus error, exit 138) en ejecuciones posteriores.
- Riesgo de alucinación inherente a los VLMs compactos, especialmente en imágenes ambiguas o texto pequeño.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; el modelo base Qwen2.5 es multilingüe pero no se confirma el soporte en esta conversión.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base OpenGVLab/InternVL3-2B.
- La respuesta a imágenes con `--backend gpu` y `--vision-backend` sin definir puede variar según la configuración del CLI.

## Enlaces
- Hugging Face (esta conversión): https://huggingface.co/litert-community/InternVL3-2B
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3-2B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Informe de compatibilidad en dispositivo: https://github.com/john-rocky/edge-compat/blob/main/cards/internvl3-2b/CARD.md
- Imagen de ejemplo COCO: http://images.cocodataset.org/val2017/000000039769.jpg
