# CheezOne/pixel-art-sprite-generator-16x16

## Resumen

Pixel Sprite Generator 16×16 es un modelo de texto a imagen desarrollado por CheezOne, especializado en la generación de sprites e iconos de pixel art nativos de 16×16 píxeles. A diferencia de los modelos de difusión convencionales que generan imágenes de alta resolución y luego las reducen, este modelo produce directamente los 256 píxeles del sprite sobre una paleta fija de 4097 colores (con el índice 0 reservado para transparencia). Con 36,33 millones de parámetros, está diseñado para ejecutarse íntegramente en el navegador mediante ONNX Runtime y transformers.js, sin necesidad de servidor ni de enviar los prompts fuera del dispositivo.

La versión v2 preview corrige dos limitaciones importantes de la v1: la compresión del prompt en un único vector de frase y el entrenamiento exclusivo con leyendas largas en inglés. Ahora el generador atiende a cada token del prompt como tokens de prefijo y el entrenamiento mezcla leyendas completas en inglés, palabras de sujeto aisladas y traducciones al chino, japonés y coreano, lo que permite que prompts cortos ("cat", "宝箱", "카메라") funcionen razonablemente bien. El modelo se apoya en un codificador de texto multilingüe MiniLM congelado de 384 dimensiones y en un decodificador MaskGIT iterativo.

El modelo es relevante para el desarrollo de videojuegos y la creación de assets rápidos, ya que ofrece generación de sprites nativos con transparencia, multilingüe y ejecutable en el cliente. Su calidad es de vista previa: los objetos simples se acercan a los datos de entrenamiento, pero los detalles finos (cámaras, engranajes, notas musicales, robots) todavía quedan por debajo de los sprites reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional para generación de píxeles con decodificación MaskGIT |
| Parametros totales | 36.333.185 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Prompt de hasta 32 tokens de texto; 256 tokens de píxel |
| Tipos de cuantizacion | int8 (generador de 37 MB), fp32 (generador de 145 MB); codificador de texto int8 de 47 MB |
| Idiomas soportados | en, zh, ja, ko, multilingual |
| Licencia | Krea 2 Community License (licencia "other") |
| Formato de pesos | ONNX (model_quantized.onnx, model.onnx), safetensors, config.json, palette.npy/json |

## Arquitectura y entrenamiento

El modelo consta de dos componentes. Un codificador de texto congelado, el modelo multilingüe paraphrase-multilingual-MiniLM-L12-v2 adaptado por CheezOne (384 dimensiones), que produce estados de token para un máximo de 32 tokens de prompt. Estos estados se introducen como tokens de prefijo en un generador consistente en un transformer bidireccional con dimensión d=512, 10 capas y 8 cabezas de atención, que opera sobre los 256 tokens de píxel más los tokens del prompt. La salida son logits sobre una paleta de 4097 colores, donde el índice 0 representa transparencia.

La decodificación sigue el esquema MaskGIT: se parte de todos los píxeles enmascarados, se predicen todos a la vez, se conservan los más confiables y se vuelven a enmascarar el resto siguiendo un calendario coseno de 16 pasos, con classifier-free guidance de valor 3. El entrenamiento se realizó sobre el dataset Angais/pixel-art-atlas-1.4m, compuesto por 1.409.404 sprites nativos de 16×16 con 6.194 sujetos y licencia CC0. La ejecución consistió en 18.833 pasos con batch de 512, learning rate 5e-4 con calendario coseno, precisión bf16, sobre una única NVIDIA L40, con un tiempo de 0,6372 s por paso y 3,4 horas totales. La pérdida de validación final fue de 1,9798 con leyendas completas y 2,0799 con prompts de solo sujeto. La mezcla de prompts durante el entrenamiento incluyó un 35% de leyendas completas en inglés, un 20% de solo la palabra del sujeto en inglés, aproximadamente un 20% de traducciones al chino, japonés y coreano de la leyenda, el resto de traducciones del sujeto y un 10% incondicional para CFG. Las traducciones se generaron con Qwen2.5-7B-Instruct y se filtraron mediante comprobaciones de escritura e idioma. La paridad ONNX con PyTorch sobre las mismas entradas es del 100% de coincidencia en argmax para fp32 y del 94,1% para int8.

## Capacidades

- Generación de sprites e iconos de pixel art nativos de 16×16 píxeles a partir de descripciones textuales.
- Soporte de transparencia mediante el índice de paleta 0, lo que permite integrar los sprites directamente en motores de juego.
- Comprensión de prompts cortos de una sola palabra en inglés, chino, japonés y coreano ("cat", "宝箱", "카메라").
- Atención a nivel de token sobre el prompt completo, no solo a un vector pooled.
- Generación por lotes (el demo genera lotes de 4 sprites) y control de semilla para reproducibilidad.
- Ejecución en navegador con ONNX Runtime y transformers.js, con soporte de WebGPU y WASM multihilo.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- No genera animaciones ni secuencias de fotogramas; cada salida es un único objeto o personaje estático.

## Casos de uso

- Prototipado rápido de assets en desarrollo de videojuegos: un diseñador puede escribir "poción roja" o "golden key" y obtener sprites de 16×16 con transparencia listos para importar en un motor como Godot o Unity, sin salir del navegador.
- Generación de iconos para interfaces de juego: objetos simples como corazones, monedas, espadas o árboles se generan de forma consistente y se pueden usar como iconos de inventario o HUD.
- Herramientas de creación integradas en el navegador: gracias a su tamaño reducido (37 MB int8) y a la ejecución local, se puede incrustar en un editor web de assets sin enviar prompts a un servidor, preservando la privacidad del usuario.
- Generación de variaciones controladas por semilla: con el parámetro de semilla y el control de variedad del demo, un artista puede explorar distintas interpretaciones de un mismo sujeto para elegir la que mejor encaje.
- Soporte multilingüe en flujos de trabajo internacionales: equipos que trabajan en chino, japonés o coreano pueden describir sujetos en su idioma sin necesidad de traducir manualmente al inglés.
- Educación y demostraciones de IA generativa en el cliente: sirve como ejemplo didáctico de modelos MaskGIT, cuantización int8 y despliegue ONNX en navegador con WebGPU.
- Previsualización de conceptos en game jams: en entornos con tiempo limitado, permite generar rápidamente un conjunto de sprites placeholder con estética coherente antes de encargar el arte final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento proporcionados son de inferencia: en Chromium headless sobre una máquina de 4 vCPU sin GPU (WASM, 4 hilos, 16 pasos), aproximadamente 8 segundos por sprite. Con WebGPU se genera el lote completo de 4 a la vez y con mucha mayor velocidad. La pérdida de validación final fue de 1,9798 con leyendas completas y 2,0799 con prompts de solo sujeto.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso de ejecución en navegador; el modelo corre en CPU (WASM) o en GPU integrada/discreta mediante WebGPU. El generador int8 ocupa 37 MB y el codificador de texto int8 47 MB, con una descarga total de aproximadamente 84 MB.
- GPU recomendadas: cualquier GPU compatible con WebGPU para aceleración; en el servidor, una NVIDIA L40 fue suficiente para el entrenamiento. Para inferencia local en Python, una GPU consumer moderna (RTX 3060 o superior) es más que suficiente dado el tamaño del modelo.
- Cabe en cualquier GPU consumer e incluso en CPU: el modelo completo en int8 ocupa menos de 100 MB.
- Opciones de despliegue: ONNX Runtime en navegador (transformers.js, WebGPU o WASM multihilo), Python con el script `scripts/pix2_train.py` incluido en el repositorio, y cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: aproximadamente 8 segundos por sprite en WASM de 4 hilos sin GPU; con WebGPU se generan lotes de 4 de forma simultánea y mucho más rápida (sin cifra exacta publicada).

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Este modelo es un caso específico de texto a pixel art nativo de 16×16 con ejecución en navegador, una categoría poco cubierta por modelos de propósito general. Los modelos de difusión de texto a imagen convencionales (Stable Diffusion, Flux, etc.) generan imágenes de alta resolución que requerirían un postprocesado de reducción y paletización, con pérdida de control sobre la transparencia y la rejilla de píxeles, por lo que no son comparables directamente en la tarea.

| Modelo | Parametros | Contexto | Tarea | Licencia | Ejecución en navegador |
|---|---|---|---|---|---|
| Pixel Sprite Generator 16×16 | 36,33 M | Prompt de 32 tokens, 256 píxeles | Texto a sprite 16×16 | Krea 2 Community License | Sí (ONNX, WebGPU/WASM) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Calidad de vista previa: los objetos simples (pociones, tazas, manzanas, corazones, árboles, espadas, gatos) se acercan a los datos de entrenamiento, pero los objetos con detalle fino (cámaras, engranajes, iconos de nota musical, robots) quedan claramente por debajo de los sprites reales.
- Baja variedad para un mismo prompt con el guidance por defecto; se recomienda bajar el guidance o subir la variedad en el demo.
- Solo genera 16×16 píxeles, un único objeto o personaje por salida, y no produce fotogramas de animación.
- Algunas traducciones de sujetos son incorrectas (por ejemplo, "slime" se traduce como "浆糊"), por lo que ciertos prompts en chino, japonés o coreano pueden fallar; en ese caso conviene probar la palabra en inglés.
- Riesgo de alucinación y de generación de sprites incoherentes en sujetos poco representados en el dataset.
- Licencia Krea 2 Community License: uso gratuito para investigación y uso personal; uso comercial gratuito para individuos y organizaciones con ingresos anuales inferiores a 1 millón de dólares; por encima de esa cifra es necesario contactar con Krea. Los sprites de entrenamiento se generaron con Krea 2 y se dedicaron a dominio público (CC0) por el autor del dataset, pero la licencia considera derivados los modelos destilados de salidas de Krea 2.
- No dispone de tool calling, agentes, visión ni otras capacidades más allá de la generación de sprites.
- El modelo está pensado para ejecución en cliente; para uso en producción a gran escala conviene validar la calidad caso por caso dado su estado de preview.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CheezOne/pixel-art-sprite-generator-16x16
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/CheezOne/pixel-art-sprite-generator-demo
- Codificador de texto: https://huggingface.co/CheezOne/paraphrase-multilingual-MiniLM-L12-v2-zh-ja-ko-en
- Dataset de entrenamiento: https://huggingface.co/datasets/Angais/pixel-art-atlas-1.4m
