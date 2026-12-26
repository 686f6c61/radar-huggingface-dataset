# anyMODE/MiniMax-H3-FL2VA-Pruned-AmaFloat

## Resumen

MiniMax-H3-FL2VA-Pruned-AmaFloat es una recodificación sin pérdida de los pesos del checkpoint de difusión MiniMax H3 FL2VA Pruned en formato BF16, publicada por el usuario anyMODE. No es un modelo entrenado desde cero ni un fine-tuning: el repositorio empaqueta los mismos pesos del modelo base MiniMaxAI/MiniMax-H3 (repackaging pruned de Comfy-Org/MiniMax-H3) aplicando compresión Huffman mediante la herramienta AmaFloat, de modo que los patrones de bits originales se preservan y se decodifican en tiempo de ejecución.

El modelo pertenece a la familia de modelos de generación de vídeo a partir de texto e imagen (pipeline image-text-to-video) de MiniMax, empaquetado específicamente para los nodos de ComfyUI de AmaFloat. Su relevancia práctica es de ingeniería: reduce el tamaño del checkpoint de 40,23 GB a 27,86 GB, un 30,75 % menos, manteniendo exactitud bit a bit respecto al BF16 original, lo que facilita el despliegue en flujos de trabajo de ComfyUI con menos presión de memoria y disco.

El repositorio tiene 27,9 GB, cero descargas y cero likes en el momento de la consulta, y se publicó el 26 de diciembre de 2026. No incluye el codificador de texto ni el VAE, solo los pesos del modelo de difusión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para generación de vídeo (image-text-to-video); arquitectura interna detallada no disponible |
| Parametros totales | No disponible (tamaño del checkpoint BF16 original: 40.225.724.176 bytes, ~40,23 GB) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 sin pérdida con compresión Huffman (AmaFloat); no es cuantización con pérdida |
| Idiomas soportados | No disponible |
| Licencia | MiniMax H3 Community License Agreement (license: other) |
| Formato de pesos | safetensors con representación personalizada de AmaFloat (`minimax_h3_fl2va_pruned_bf16.amaf.safetensors`) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna más allá de identificarla como un modelo de difusión MiniMax H3 en la variante FL2VA Pruned, orientada a generación de vídeo condicionada por texto e imagen. Los detalles arquitectónicos, el número de parámetros y el régimen de entrenamiento deben consultarse en las model cards originales de MiniMaxAI/MiniMax-H3 y Comfy-Org/MiniMax-H3, referenciadas por el autor.

La única transformación aplicada es la codificación sin pérdida de los pesos BF16 con AmaFloat: los tensores se comprimen mediante Huffman y se decodifican al cargarse, conservando los bits originales. El checkpoint resultante ocupa 27.856.503.664 bytes frente a los 40.225.724.176 bytes del original (reducción del 30,75 % en GB decimales). Se mantiene la variante "Pruned", es decir, los pesos ya podados del repackage de Comfy-Org.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) y a partir de imagen y texto (image-to-video), según el pipeline image-text-to-video declarado.
- Integración directa con ComfyUI mediante el nodo AmaFloat Load Compressed Model (`AmaFloatLoader`), con parámetros `budget_mb` y `host_streaming`.
- Compatibilidad con LoRA model-only de ComfyUI aplicados después de la carga mediante AmaFloat, según el fork incluido en las instrucciones de instalación.
- Streaming automático desde memoria del host (`host_streaming = auto`) para aliviar la VRAM.
- Decodificación sin pérdida de los pesos BF16: no hay degradación numérica respecto al checkpoint original.
- No se documentan capacidades de tool calling, agentes, visión general, audio ni razonamiento multilingüe; el uso es exclusivamente de generación de vídeo en flujos de ComfyUI.

## Casos de uso

- Producción de vídeo generativo en ComfyUI con VRAM limitada: la reducción de 40,23 GB a 27,86 GB de checkpoint y el streaming desde host permiten cargar el modelo en máquinas donde el BF16 original no encaja en disco o memoria.
- Flujos image-to-video para animar fotografías o ilustraciones: el pipeline image-text-to-video acepta una imagen de referencia más una descripción textual y produce un clip, útil para prototipos de publicidad y contenido.
- Iteración rápida de prompts de texto a vídeo: al decodificar sin pérdida, los resultados coinciden con los del checkpoint BF16 de referencia, de modo que las pruebas con AmaFloat son válidas para el flujo de producción con pesos sin comprimir.
- Aplicación de LoRA estilísticos sobre MiniMax H3: el fork de AmaFloat para ComfyUI permite encadenar cargadores LoRA model-only después del `AmaFloatLoader` para adaptar el estilo sin recodificar pesos.
- Archivado y distribución de checkpoints: la compresión Huffman reduce el almacenamiento un 30,75 % sin pérdida, adecuada para repositorios internos o transferencias entre nodos de un clúster.
- Investigación comparativa de modelos de vídeo: sirve como variante de referencia reproducible para medir el impacto de la compresión sin pérdida frente al almacenamiento BF16 convencional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño en disco: 27,9 GB para el archivo AmaFloat; el BF16 original requiere 40,23 GB.
- VRAM estimada para inferencia: no disponible de forma explícita; el autor recomienda `budget_mb = 0` y `host_streaming = auto`, lo que sugiere que el modelo puede ejecutarse con streaming desde RAM del host para reducir el pico de VRAM.
- GPU recomendadas: no disponibles en la información proporcionada; el tamaño del checkpoint indica que no cabe en GPU de consumo con 24 GB sin streaming o división entre host y GPU.
- Opciones de despliegue: exclusivamente ComfyUI con el nodo `AmaFloatLoader` del fork AmaFloat; el cargador de difusión ordinario de ComfyUI y Diffusers no pueden leer directamente la representación comprimida de AmaFloat.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Tamano del checkpoint | Licencia | Notas |
|---|---|---|---|---|
| MiniMax-H3-FL2VA-Pruned-AmaFloat | AmaFloat safetensors (Huffman sin pérdida) | 27,86 GB | MiniMax H3 Community License | Requiere nodos AmaFloat en ComfyUI |
| Comfy-Org/MiniMax-H3 | safetensors BF16 (pruned) | 40,23 GB | MiniMax H3 Community License | Cargador estándar de ComfyUI |
| MiniMaxAI/MiniMax-H3 | Repositorio oficial | No disponible | MiniMax H3 Community License | Modelo original del autor |

## Limitaciones y advertencias

- Solo contiene los pesos del modelo de difusión: hay que aportar aparte el codificador de texto y el VAE habituales del flujo MiniMax H3.
- No es legible por el cargador de difusión estándar de ComfyUI ni por Diffusers; requiere instalar el paquete AmaFloat y sus nodos, lo que añade dependencia de un fork.
- La licencia MiniMax H3 Community License Agreement puede imponer restricciones al uso comercial; hay que revisar el archivo LICENSE incluido antes de desplegar en producción.
- Al ser una recodificación sin pérdida, hereda todas las limitaciones del modelo base MiniMax H3, que deben consultarse en las model cards originales.
- El repositorio no documenta idiomas soportados, sesgos ni riesgos de alucinación específicos.
- Los datos de idiomas, benchmarks y requisitos de hardware no están disponibles en la información proporcionada.
- El repositorio tiene cero descargas y cero likes, por lo que no hay validación comunitaria reportada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anyMODE/MiniMax-H3-FL2VA-Pruned-AmaFloat
- Modelo base oficial: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Repackaging pruned de Comfy-Org: https://huggingface.co/Comfy-Org/MiniMax-H3
- AmaFloat (repositorio): https://github.com/AmaLS367/AmaFloat
- Nodos AmaFloat para ComfyUI: https://github.com/GavChap/AmaFloat/tree/master/comfyui
