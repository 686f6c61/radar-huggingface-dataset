# mlboydaisuke/Unlimited-SVG-LiteRT

## Resumen

Unlimited-SVG-LiteRT es una conversión a formato LiteRT-LM del modelo Unlimited-SVG de Baidu, un modelo vision-language que redibuja una imagen de entrada como un SVG vectorial estructurado y editable. El autor de la conversión es mlboydaisuke, y el objetivo es ejecutar el modelo en dispositivos locales (CPU x86-64 y móviles Android) sin necesidad de GPU, mediante un único archivo `unlimited-svg.litertlm` de aproximadamente 3,5 GB y un script de inferencia en Python.

El modelo original está construido sobre DeepSeek-OCR (licencia MIT) y emplea una arquitectura de mezcla de expertos (MoE) en el decodificador junto con un codificador de visión. La conversión cuantiza los expertos enrutados a enteros de 4 bits en bloques de 128, las capas densas del decodificador y la tabla de embeddings a enteros de 8 bits, y mantiene el codificador de visión, el adaptador, las activaciones y la caché KV en float32.

Es relevante porque demuestra la viabilidad de llevar un modelo MoE de visión de varios miles de millones de parámetros a inferencia en CPU y en un teléfono, con resultados verificados frente al modelo original en PyTorch (SSIM ≥ 0,95 en la mayoría de las pruebas). La conversión limita la salida a 8.192 tokens totales (7.132 disponibles para el SVG), lo que restringe las imágenes complejas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language basada en DeepSeek-OCR, con decodificador MoE |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens en total (1.060 para imagen y prompt; hasta 7.132 para el SVG; `run.py` corta en 7.000) |
| Tipos de cuantizacion | Expertos enrutados en int4 (bloques de 128); capas densas del decodificador y embeddings en int8; codificador de visión, adaptador, activaciones y KV cache en float32 |
| Idiomas soportados | no disponible |
| Licencia | MIT (Copyright (c) 2026 Baidu; base DeepSeek-OCR, Copyright (c) 2023 DeepSeek) |
| Formato de pesos | LiteRT-LM (`.litertlm`), 3.458.793.472 bytes |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de DeepSeek-OCR: un codificador de visión que procesa la imagen de entrada (redimensionada a 2048 × 2048 con relleno gris 127,127,127 y fondo blanco para zonas transparentes) y un decodificador con mezcla de expertos que genera el SVG token a token. La conversión a LiteRT-LM mantiene el codificador de visión y el adaptador en float32, cuantiza los expertos enrutados a int4 con bloques de 128 y el resto de capas densas y la tabla de embeddings a int8.

No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. La información proporcionada solo indica que el modelo base es `baidu/Unlimited-SVG` (revisión `cc45db73`) y que este modelo deriva de DeepSeek-OCR. La innovación técnica destacable es la propia conversión a LiteRT-LM para ejecución on-device en CPU, con un pipeline de preprocesamiento que aplica orientación EXIF, fondo blanco y redimensionado bicúbico.

## Capacidades

- Generación de SVG vectorial estructurado y editable a partir de una imagen de entrada.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`).
- Redibujado de fotografías, ilustraciones, logotipos, líneas y diagramas de flujo (según las seis imágenes de prueba del autor: cámara, flor, taza, logotipo, línea y flujo).
- Ejecución on-device en CPU x86-64 (Linux) y en móvil Android (probado en Galaxy S26).
- Generación determinista en CPU: en el Xeon, tres procesos distintos produjeron los mismos tokens por imagen.
- No se documenta soporte de tool calling, agentes, modo thinking, audio ni otras capacidades multilingües.

## Casos de uso

- Vectorización de logotipos y marcas: el modelo convierte una imagen de logotipo en un SVG editable que puede abrirse en Inkscape o Illustrator y ajustarse sin pérdida de calidad. Es adecuado porque genera SVG directamente y no mapas de bits.
- Digitalización de diagramas de flujo y esquemas: a partir de una captura o foto de un diagrama, produce un SVG con elementos vectoriales que se pueden editar y versionar en un repositorio.
- Procesamiento local de documentos con privacidad: al ejecutarse en CPU sin GPU, permite vectorizar ilustraciones o gráficos en equipos de escritorio o portátiles sin enviar imágenes a servicios externos.
- Aplicaciones móviles Android de edición gráfica: el modelo cabe en un teléfono (memoria disponible > 3,0 GB durante la ejecución en Galaxy S26) y puede integrarse en apps que conviertan fotos en vectores sin conexión.
- Automatización de pipelines de diseño: un script puede procesar lotes de imágenes (el `run.py` del repo sirve de base) y generar SVGs para catálogos, iconos o ilustraciones, validando que el XML sea correcto.
- Prototipado de herramientas de accesibilidad: convertir iconos o pictogramas en SVG escalables para interfaces de alto contraste o tamaños grandes, manteniendo la fidelidad mediante SSIM ≥ 0,95 frente al original.
- Investigación en cuantización on-device: el repositorio sirve como referencia reproducible para evaluar conversiones LiteRT-LM de modelos MoE de visión, con métricas de SSIM y comparación frente a PyTorch float32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor reporta pruebas de fidelidad frente al modelo original en PyTorch (float32, CPU, decodificación greedy, vista 2048 × 2048, revisión `cc45db73`) sobre seis imágenes propias:

| Máquina | Ejecuciones | Aprobadas | SSIM, imagen de cámara |
|---|---|---|---|
| Linux x86-64 (Intel Xeon Platinum 8488C) | tres procesos nuevos | 18 de 18 (SSIM mínimo 0,9525, flor) | 0,954 |
| Linux x86-64 (Intel Core Ultra 9 386H, WSL) | `run.py`, una por imagen | 5 de 6 por XML y SSIM (cámara por debajo de 0,95; token de fin no registrado) | 0,922 |
| Galaxy S26 | una ejecución, solo cámara | 1 de 1 | 0,956 |

Criterio de aprobación: la respuesta termina con el token de fin de secuencia, el SVG parsea como XML y el SVG renderizado a 512 × 512 sobre blanco alcanza SSIM en escala de grises ≥ 0,95 frente al SVG del modelo original renderizado igual. Todas las ejecuciones usaron 4 hilos de CPU. Las respuestas del modelo original a esas imágenes tienen entre 337 y 919 tokens.

## Requisitos de hardware

- VRAM: no aplica; la inferencia se ejecuta en CPU. En el Core Ultra 9 386H, el pico de memoria residente del proceso fue de 7,2 a 7,5 GB por imagen, más una caché de pesos de unos 3,2 GB en una carpeta temporal que se elimina al final.
- En Galaxy S26, la memoria disponible del teléfono se mantuvo por encima de 3,0 GB durante la ejecución.
- GPU y NPU: no se probaron con este archivo.
- Despliegue: LiteRT-LM 0.20.1 (única versión probada) mediante `litert-lm-api==0.20.1` y Pillow; el repositorio incluye `run.py` para Linux x86-64.
- Latencia y throughput: no se proporcionan cifras de latencia ni tokens por segundo; solo se indica que la velocidad "sigue ajustándose".
- No cabe en GPU consumer como formato nativo; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited-SVG-LiteRT (este) | no disponible (MoE, int4/int8) | 8.192 tokens totales | LiteRT-LM | MIT | Hugging Face, 3,5 GB |
| baidu/Unlimited-SVG (original) | no disponible | mayor que 8.192 (el original permite más) | PyTorch | MIT | Hugging Face |
| DeepSeek-OCR (base) | no disponible | no disponible | no disponible | MIT | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Límite de salida: la conversión admite 8.192 tokens en total (1.060 para imagen y prompt, 7.132 para el SVG); `run.py` corta en 7.000. Imágenes complejas cuyo SVG supere ese límite se truncan y el script termina con error sin escribir archivo.
- El texto del SVG varía entre procesadores: en una de las dos máquinas Linux, una de las seis imágenes de prueba falló el criterio (cámara, SSIM 0,922; el token de fin no se registró).
- Los tokens generados no coinciden con los del modelo original: la primera diferencia aparece entre el token 32 y el 73 según la imagen.
- No se probaron GPU ni NPU; solo se ejecutó LiteRT-LM 0.20.1 y, en móvil, solo el Galaxy S26.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no documentado; al ser un modelo de vectorización, los errores se manifiestan como SVG incompletos o con fidelidad reducida (SSIM por debajo de 0,95).
- Idiomas soportados: no disponibles.
- Licencia MIT: permite uso comercial, pero debe conservarse el aviso de copyright de Baidu y de DeepSeek.
- En producción, conviene validar que el SVG parsea como XML y comparar SSIM frente a una referencia, dado que la salida puede variar según la CPU.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/Unlimited-SVG-LiteRT
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Modelo base de DeepSeek-OCR: https://huggingface.co/deepseek-ai/DeepSeek-OCR
- Licencia en el repositorio: https://huggingface.co/mlboydaisuke/Unlimited-SVG-LiteRT/blob/main/LICENSE
