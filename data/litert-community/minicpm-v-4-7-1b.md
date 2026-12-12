# litert-community/MiniCPM-V-4.7-1B

## Resumen

MiniCPM-V-4.7-1B es un modelo de visión-lenguaje (VLM) de 1.000 millones de parámetros desarrollado por OpenBMB y publicado el 12 de octubre de 2026. Combina un decodificador de texto híbrido de estilo Qwen3.5 con un codificador visual de 27 capas inspirado en SigLIP, orientado a comprensión de imagen única, múltiples imágenes y vídeo en dispositivos móviles. Esta ficha corresponde a la conversión comunitaria publicada por litert-community al formato LiteRT-LM (`.litertlm`), pensada para ejecutarse en el runtime de Google AI Edge en Android, iOS y macOS.

La relevancia de esta conversión radica en que empaqueta un VLM de 1B en archivos de entre 1,22 GB y 2,21 GB que caben y funcionan en teléfonos de gama alta y media, con cuantización int8 del decodificador de texto y fp16 o int8 del codificador visual. El bundle implementa la ruta `fast_vlm` de LiteRT-LM, que procesa una imagen por mensaje redimensionada a 448×448 y la comprime en 64 tokens visuales, manteniendo el modo "Instruct" (respuestas directas, sin modo de razonamiento).

El modelo base mantiene licencia Apache 2.0, lo que facilita su uso comercial, y la conversión conserva esa licencia. Es una opción interesante para desarrolladores que necesiten capacidades multimodales ligeras en el borde sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM: decodificador de texto híbrido (18 capas GatedDeltaNet de atención lineal + 6 capas de atención completa) + codificador visual SigLIP de 27 capas con window-attention merger |
| Parametros totales | 1B (aproximado, según nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinámica por canal (decodificador de texto, con proyecciones decay/gate de GatedDeltaNet en float), int8 para embeddings, fp16 o int8 para codificador visual, fp32 para activaciones en GPU |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); tres variantes: `MiniCPM-V-4.7-1B-VL_int8.litertlm` (2,21 GB), `MiniCPM-V-4.7-1B-VL_int8vis.litertlm` (1,70 GB), `MiniCPM-V-4.7-1B_int8.litertlm` (1,22 GB, solo texto) |

## Arquitectura y entrenamiento

El modelo base MiniCPM-V-4.7-1B emplea un decodificador de texto híbrido de estilo Qwen3.5 con 18 capas de atención lineal GatedDeltaNet y 6 capas de atención completa, dimensión oculta de 1024 y vocabulario de 248.094 tokens. Sobre él se sitúa un codificador visual de 27 capas inspirado en SigLIP que comprime los tokens visuales de forma temprana dentro del propio codificador: aplica un merger de atención de ventana 2×2 tras la capa 6 y un segundo merger 2×2 posterior, logrando una compresión de 16× en tokens visuales.

La conversión a LiteRT-LM reescribe el codificador visual en PyTorch plano y adapta la plantilla de chat para que el segundo turno coincida token a token con el modelo original. El bundle implementa únicamente la ruta de imagen única en modo "Instruct" (sin modo de razonamiento). No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada.

## Capacidades

- Comprensión de imagen única: descripción, colores, localización de objetos y lectura de texto en la imagen (OCR básico).
- Generación de texto y conversación multi-turno en modo Instruct (respuestas directas, sin etiquetas think).
- Procesamiento de imagen a 448×448 con compresión a 64 tokens visuales por imagen.
- Una imagen por mensaje en la ruta `fast_vlm`; no soporta múltiples imágenes ni vídeo en este bundle.
- No incluye el modo "finer detail" (4×) del modelo original.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Ejecución en dispositivo (on-device) en Android, iOS y macOS mediante LiteRT-LM.

## Casos de uso

- Asistencia visual en aplicaciones móviles: el modelo puede describir una foto tomada con la cámara del teléfono y responder preguntas sobre ella, gracias a su tamaño de 1B y a los bundles de 1,70-2,21 GB que caben en dispositivos de 8-12 GB de RAM.
- Accesibilidad para personas con discapacidad visual: descripción de escenas, lectura de texto en imágenes y localización de objetos, ejecutándose localmente sin enviar imágenes a la nube.
- Digitalización ligera de documentos: extracción de texto impreso en fotos de facturas, carteles o etiquetas mediante el OCR implícito del modelo, con la ventaja de la privacidad del procesamiento local.
- Chat de texto en el borde: la variante `MiniCPM-V-4.7-1B_int8.litertlm` (1,22 GB) permite conversación de texto sin visión en dispositivos con recursos limitados, útil para asistentes offline.
- Moderación y etiquetado de imágenes en el dispositivo: clasificación y descripción automática de contenido visual en aplicaciones de galería o redes sociales sin coste de inferencia en servidor.
- Prototipado rápido de aplicaciones multimodales: integración en Google AI Edge Gallery y en el runtime LiteRT-LM para validar experiencias de visión-lenguaje antes de invertir en infraestructura cloud.
- Demos educativas y de investigación: experimentación con VLMs en hardware móvil real (Galaxy S26, Pixel 8a, iPhone 18 Pro según la model card) para estudiar latencia y calidad en el borde.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card proporciona métricas de correctitud y latencia de la conversión:

| Metrica | Resultado |
|---|---|
| Logits del decodificador de texto (48 posiciones, export float vs fp32) | top-1 idéntico en todas las posiciones, Pearson 1.0000, max abs delta logit 5,3e-5 |
| Logits del decodificador int8 vs fp32 (48 posiciones) | 47 de 48 top-1 idénticos (un empate cercano) |
| Correlación del codificador visual reescrito vs original (4 entradas 448×448, fp32) | 0,99999999997 |
| Correlación codificador fp16 + adaptador fp16 extremo a extremo | 1,000000 |
| Correlación codificador int8 (`_int8vis`) | 0,9954 (peor coseno por token 0,911) |
| Latencia primer token (Galaxy S26, GPU, imagen 448×448) | 0,93 s |
| Throughput de decodificación de texto (Galaxy S26, CPU) | 36,5 tokens/s |

## Requisitos de hardware

- VRAM/RAM estimada: el bundle completo con visión ocupa 2,21 GB (fp16 en visión) o 1,70 GB (int8 en visión); el bundle solo texto ocupa 1,22 GB. Se recomienda al menos 8 GB de RAM en Android para la variante `_int8vis` y 12 GB para la variante `VL_int8`.
- GPU recomendadas: Arm Mali en Android (la variante `_int8vis` está pensada para teléfonos de 8 GB con Mali), GPU integradas en Apple Silicon (Mac M4 Max probado), GPU de iPhone 18 Pro y Galaxy S26.
- Cabe en GPU de consumo: sí, en teléfonos de gama alta y media; no está pensado para GPU de escritorio dedicadas.
- Opciones de despliegue: runtime LiteRT-LM (versión 0.18.0 probada), Google AI Edge Gallery 1.0.24 o superior en Android.
- Latencia y throughput: 0,93 s hasta el primer token sobre imagen 448×448 en GPU de Galaxy S26; 36,5 tokens/s en CPU del mismo dispositivo (medición del 2026-10-13).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato/despliegue |
|---|---|---|---|---|---|
| MiniCPM-V-4.7-1B (este bundle) | 1B | no disponible | Imagen única, 448×448, 64 tokens | Apache 2.0 | `.litertlm`, LiteRT-LM, on-device |
| MiniCPM-V-4.7-1B original (openbmb) | 1B | no disponible | Imagen única, multi-imagen y vídeo, modo 4× | Apache 2.0 | Transformers/safetensors |
| Alternativas de VLM on-device de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El bundle solo admite una imagen por mensaje y redimensiona a 448×448; las imágenes mayores pierden detalle frente al pipeline original con mosaico (parafraseo en 9 de 9 casos según la model card).
- No incluye vídeo, multi-imagen ni el modo 4× de "detalle fino" del modelo original.
- El modo de razonamiento (thinking) está desactivado: solo respuestas directas en modo Instruct.
- Las posiciones M-RoPE del canvas colapsan a RoPE ordinario en tokens de imagen, lo que produce paráfrasis (no errores) frente a la ejecución original.
- La variante solo texto toma token ids en lugar de embeddings, lo que afecta a prompts que contengan el carácter `!` (según los problemas conocidos del runtime).
- Riesgo de alucinación inherente a los VLM de 1B; no se han publicado evaluaciones de sesgo en la información disponible.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe equilibrado.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del runtime LiteRT-LM.
- Requiere LiteRT-LM 0.18.0 o compatible; el soporte de GPU en Android depende del fabricante (Mali frente a otros).
- En teléfonos de 8 GB con Mali, el codificador fp16 ha provocado reinicios en conversiones anteriores, de ahí la variante int8.

## Enlaces

- [Hugging Face: litert-community/MiniCPM-V-4.7-1B](https://huggingface.co/litert-community/MiniCPM-V-4.7-1B)
- [Modelo base: openbmb/MiniCPM-V-4.7-1B](https://huggingface.co/openbmb/MiniCPM-V-4.7-1B)
- [Runtime LiteRT-LM (Google AI Edge)](https://github.com/google-ai-edge/LiteRT-LM)
- [Reproducción de la conversión (REPRODUCE.md)](https://github.com/john-rocky/hf-to-litertlm/blob/main/REPRODUCE.md)
- [Manifiesto legible por máquina (litertlm_manifest.json)](https://huggingface.co/litert-community/MiniCPM-V-4.7-1B/blob/main/litertlm_manifest.json)
- [Abrir en Google AI Edge Gallery](https://developers.google.com/edge/gallery/open?url=https://huggingface.co/litert-community/MiniCPM-V-4.7-1B&task=ask-image)
