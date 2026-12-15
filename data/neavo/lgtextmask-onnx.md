# neavo/LGTextMask-ONNX

## Resumen

LGTextMask-ONNX es un modelo de segmentación de texto orientado a la eliminación de texto (text mask / inpainting preprocessing) en manga y UI de videojuegos, desarrollado por neavo como componente del proyecto LinguaGacha. Se distribuye como un único archivo ONNX en FP32 de 11,07 MB con 2,90 millones de parámetros, diseñado explícitamente para inferencia en CPU sin GPU.

El modelo resuelve un problema concreto: generar máscaras de píxel precisas de la capa de texto para que un modelo de inpainting posterior (por ejemplo, LaMa) reconstruya el fondo. A diferencia de detectores de texto genéricos, está condicionado por un recorte RGB local más una caja gruesa de OCR como cuarta entrada, lo que le permite separar texto con contornos anchos (1-26 px), halos blancos suaves, texto gris de UI en estado deshabilitado, furigana no detectada por el OCR y tipografías con degradados o efectos metálicos, preservando bordes de botones de 1-2 px y tramas de semitonos.

Su relevancia práctica radica en el coste: 3,85 ms de latencia mediana en CPU para 128×256 y 25,84 ms para 512×512, con un peso de 11 MB, lo que lo hace viable en pipelines de traducción de imagen en escritorio o servidores sin acelerador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3-Large como backbone de cinco etapas + Detail-Skip a resolución 1/1 en dos niveles + decodificador UpFuse de cinco etapas con convolución depthwise separable; BatchNorm plegada estáticamente, Sigmoid integrada |
| Parametros totales | 2,90 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); entrada dinámica con alto y ancho múltiplos de 32 |
| Tipos de cuantizacion | FP32 únicamente en el artefacto publicado; no se publican variantes cuantizadas |
| Idiomas soportados | zh, ja, en, ko (etiquetas declaradas; el modelo opera sobre píxeles, no sobre texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17, IR v8), archivo `model.onnx` de 11.603.587 bytes |

## Arquitectura y entrenamiento

La red emplea un backbone MobileNetV3-Large de cinco etapas como extractor, combinado con conexiones Detail-Skip a resolución completa (1/1) en dos niveles y un decodificador UpFuse de cinco etapas con convoluciones depthwise separable. Las capas BatchNorm están plegadas estáticamente en los pesos convolucionales y la función Sigmoid está incluida dentro del grafo, de modo que la salida ya es una probabilidad en [0,0,1] sin postprocesado adicional.

La entrada es un tensor `float32 [1, 4, height, width]`: tres canales RGB normalizados a [0,0,1] y un cuarto canal binario con la caja gruesa de OCR en {0,0,1}. La salida es `float32 [1, 1, height, width]` con el mapa de probabilidad de texto en primer plano. El autor no publica detalles sobre el conjunto de entrenamiento, el número de tokens o imágenes, la composición del dataset ni si se aplicó algún tipo de ajuste fino por preferencias; esa información no está disponible en la model card.

## Capacidades

- Segmentación binaria de texto en primer plano a nivel de píxel, condicionada por un recorte RGB y una caja gruesa de OCR.
- Manejo de contornos de texto anchos (1-26 px), halos blancos suaves y texto gris de UI en estado deshabilitado.
- Detección de furigana y texto pequeño no incluido en la caja de OCR.
- Separación de tipografías con degradados y efectos metálicos propios de UI de videojuegos.
- Preservación de bordes de botón de 1-2 px y fondos de trama de semitonos adyacentes al texto.
- Inferencia en CPU pura mediante ONNX Runtime, con entrada de tamaño dinámico (alto y ancho múltiplos de 32).
- No incluye generación de texto, razonamiento, tool calling, capacidades de agente ni procesamiento de audio.

## Casos de uso

- Traducción automática de páginas de manga: el modelo genera la máscara de texto que se pasa a un inpainting (LaMa) para borrar el texto original antes de componer la traducción. Su entrenamiento específico en manga en color y blanco y negro, con IoU de 0,8954 y 0,8463 respectivamente en los benchmarks del autor, lo hace adecuado para este flujo.
- Localización de UI de videojuegos: en capturas con botones, degradados y efectos metálicos, el modelo aísla el texto sin dañar los bordes de los botones, algo crítico cuando la UI se reconstruye después.
- Pipeline de LinguaGacha en escritorio: al pesar 11 MB y ejecutarse en CPU con 3,85-25,84 ms por recorte, puede integrarse en la cadena de traducción de imagen del proyecto sin requerir GPU en el equipo del usuario.
- Procesamiento por lotes en servidor sin acelerador: la latencia en CPU permite procesar volúmenes moderados de páginas (el autor reporta 5,4 ms de media en 21 capturas de UI y 8,3 ms en 50 páginas de manga reales) en máquinas convencionales.
- Limpieza de capturas para documentación o accesibilidad: generar máscaras de texto para sustituir rótulos en capturas de juegos o interfaces antes de publicarlas.
- Preprocesado para OCR de segunda pasada: usar la máscara para aislar regiones de texto que el OCR inicial no detectó (furigana, texto pequeño) y reenviarlas a un OCR más fino.
- Evaluación de calidad de inpainting: servir como generador de máscaras de referencia en experimentos comparativos entre modelos de reconstrucción de fondo.

## Benchmarks y rendimiento

Latencia en CPU pura (Windows, `onnxruntime-node 1.31.1`, `intraOpNumThreads: 4`, `allow_spinning: "0"`, carga de sesión ≈ 98,9 ms):

| Tamaño de entrada | Error máximo absoluto PyTorch vs ORT | Latencia mediana en CPU |
|---|---:|---:|
| 128 × 256 | 9,83e-6 | 3,85 ms |
| 256 × 256 | 1,41e-5 | 6,89 ms |
| 192 × 512 | 2,87e-5 | 8,46 ms |
| 256 × 768 | 3,00e-5 | 18,70 ms |
| 512 × 512 | 3,50e-5 | 25,84 ms |

Evaluación end-to-end con `lama-manga` sin ajuste fino, 144 muestras (48 por dominio); entre paréntesis, el límite Oracle con máscara perfecta:

| Dominio | IoU | Recall | Precision | L1 en zona de máscara (vs Oracle) | L1 en anillo exterior de 6 px (vs Oracle) | LPIPS (vs Oracle) |
|---|---:|---:|---:|---:|---:|---:|
| UI de juego con efectos fuertes (`b4_game_ui_fx`) | 0,8885 | 0,9709 | 0,9102 | 8,12 (7,52) | 1,97 (1,10) | 0,0859 (0,0789) |
| Manga en color con efectos fuertes (`b2_manga_color`) | 0,8954 | 0,9821 | 0,9104 | 17,19 (13,16) | 1,76 (0,20) | 0,0571 (0,0467) |
| Manga en blanco y negro con efectos fuertes (`b2_manga_bw`) | 0,8463 | 0,9429 | 0,8904 | 27,53 (24,67) | 4,42 (1,27) | 0,0601 (0,0539) |

En 21 capturas de UI de juego y 50 páginas de manga reales, el tiempo medio de segmentación en CPU fue de 5,4 ms y 8,3 ms respectivamente.

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para ejecución en CPU con ONNX Runtime (`CPUExecutionProvider`).
- GPU recomendadas: no disponibles; el autor no publica variantes ni pruebas con proveedores CUDA, TensorRT o DirectML.
- Cabe en cualquier equipo con CPU moderna; el peso del artefacto es de 11,07 MB y la memoria de trabajo depende del tamaño de entrada (múltiplos de 32 en alto y ancho).
- Opciones de despliegue: ONNX Runtime (Python, Node.js vía `onnxruntime-node`), y cualquier runtime compatible con ONNX opset 17.
- Latencia y throughput: 3,85 ms (128×256), 6,89 ms (256×256), 8,46 ms (192×512), 18,70 ms (256×768) y 25,84 ms (512×512) en CPU con 4 hilos; carga de sesión ≈ 98,9 ms.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos de segmentación de texto en la información disponible. Como referencia de categoría, el propio autor compara su salida frente a una máscara Oracle teórica en la tabla de benchmarks, pero no frente a alternativas como detectores de texto genéricos o modelos de segmentación de UI. No disponible.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado específicamente en manga (color y blanco y negro) y UI de videojuegos; su comportamiento en otros dominios (documentos, fotografía natural, capturas de escritorio) no está documentado.
- Requiere una caja gruesa de OCR como cuarta entrada; sin esa señal, el rendimiento no está caracterizado en la model card.
- Las dimensiones de entrada deben ser múltiplos de 32 en alto y ancho.
- El umbral de binarización recomendado es 0,42 para eliminación de texto end-to-end, con 0,55-0,60 para bordes más compactos; usar otro umbral cambia el equilibrio entre recall y precisión.
- No se publican datos de sesgo, robustez frente a dominios no vistos ni evaluación multilingüe más allá de las etiquetas declaradas (zh, ja, en, ko), que en la práctica describen los idiomas del texto presente en las imágenes de entrenamiento, no una capacidad lingüística del modelo.
- La licencia Apache 2.0 permite uso comercial con las obligaciones habituales de atribución y aviso de cambios; no hay restricciones adicionales declaradas.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- El tamaño del repositorio aparece como 0.0 GB en los metadatos de Hugging Face, aunque el archivo `model.onnx` pesa 11,07 MB; conviene verificar la integridad con el SHA-256 publicado.

## Enlaces

- Hugging Face: https://huggingface.co/neavo/LGTextMask-ONNX
- Proyecto LinguaGacha: https://github.com/neavo/LinguaGacha
