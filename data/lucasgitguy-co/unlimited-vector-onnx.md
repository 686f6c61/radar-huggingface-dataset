# Lucasgitguy-co/Unlimited-Vector-ONNX

## Resumen

Unlimited-Vector-ONNX es la conversión a formato ONNX del modelo Unlimited-Vector, un sistema de vectorización de imágenes a SVG desarrollado por Lucasgitguy-co. El modelo toma una imagen rasterizada y genera un SVG editable, combinando un codificador visual (SAM-B + CLIP-L con proyector) con un decodificador de mezcla de expertos basado en DeepSeek-V2. Esta variante concreta está pensada para ejecutarse íntegramente en el navegador mediante WebGPU y onnxruntime-web, sin enviar datos a ningún servidor.

El modelo base Unlimited-Vector parte de los pesos de Baidu Unlimited-SVG (codificador y decodificador sin cambios) y añade una cabeza de gráficos ("chart head") que permite detectar y reconstruir diagramas de líneas y barras. La arquitectura del decodificador es un transformer MoE con caché de clave/valor, con expertos enrutados cuantizados a 4 bits y el resto a 8 bits. El codificador opera a 2048 × 2048 píxeles y produce 1057 embeddings visuales.

La relevancia actual de esta ficha radica en su enfoque de despliegue local en navegador: un pipeline de imagen a SVG que corre en el cliente con WebGPU, lo que lo hace adecuado para herramientas de edición vectorial, aplicaciones web de diseño y flujos de trabajo que requieren privacidad de datos. El repositorio ocupa 3,6 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador SAM-B + CLIP-L + proyector; decodificador transformer MoE basado en DeepSeek-V2 con caché KV; cabeza de gráficos adicional |
| Parametros totales | no disponible (repo de 3,6 GB; el decodificador ocupa 1,77 GB en ONNX) |
| Parametros activos | no disponible (MoE con expertos enrutados a 4 bits) |
| Longitud de contexto | no disponible (la secuencia de entrada son 1057 embeddings visuales más tokens de prompt y SVG generado) |
| Tipos de cuantizacion | Expertos enrutados a 4 bits; resto del decodificador a 8 bits; embeddings int8 por fila con escala float32; codificador en fp16 |
| Idiomas soportados | no disponible (la salida es SVG, no texto natural) |
| Licencia | MIT |
| Formato de pesos | ONNX (onnxruntime / onnxruntime-web), con ficheros .data y binarios de embeddings int8 |

## Arquitectura y entrenamiento

El sistema se compone de dos etapas. La primera es un codificador visual que combina SAM-B, CLIP-L y un proyector, y que procesa la imagen a 2048 × 2048 para producir 1057 embeddings de 1280 dimensiones. La segunda es un decodificador de mezcla de expertos basado en DeepSeek-V2 con caché de clave/valor, que genera el SVG de forma autorregresiva y greedy. Los expertos enrutados están cuantizados a 4 bits y el resto del decodificador a 8 bits, lo que reduce el peso del decodificador a 1,77 GB en ONNX. Los embeddings de tokens se almacenan en int8 por fila con una escala float32 (166 MB).

El modelo base Unlimited-Vector conserva sin cambios el codificador y el decodificador de Baidu Unlimited-SVG y añade una cabeza de gráficos que clasifica el layout en 9 clases (la clase 8 indica "no es un gráfico") y dos regresores de bordes de trazo (línea y barra). Para imágenes cuadradas se ejecuta un codificador de gráficos a 512 × 512 que produce las puntuaciones de layout; para cada uno de los tres mejores layouts que sean gráfico, se leen las características de borde, se corrigen con `chart_offset.onnx` y se dibuja el gráfico para compararlo con la imagen a 256 × 256 mediante IoU de píxeles entintados menos el error RGB medio. Un candidato de gráfico sustituye al SVG del decodificador solo si supera su puntuación en más de 0,002. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Vectorización de imagen rasterizada a SVG editable, con salida autorregresiva greedy hasta el cierre de la etiqueta SVG.
- Detección y reconstrucción de gráficos de líneas y barras mediante la cabeza de gráficos, con selección entre el SVG del decodificador y el SVG del gráfico según una puntuación combinada de IoU y error RGB.
- Ejecución local en navegador con WebGPU y onnxruntime-web, sin envío de datos a servidores.
- Procesamiento de imágenes cuadradas para la ruta de gráficos (redimensionado a 512 × 512) y de imágenes de cualquier relación de aspecto para la ruta del decodificador (padding a 2048 × 2048 en gris 127).
- Integración con la herramienta `convert` para la salida "SVG redrawn by AI (Unlimited-Vector, local)".
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, multilingüismo ni modos de pensamiento.

## Casos de uso

- Edición vectorial en el navegador: una aplicación web de diseño puede convertir bocetos o imágenes rasterizadas a SVG editable directamente en el cliente con WebGPU, sin subir archivos a un servidor, lo que preserva la privacidad del usuario.
- Digitalización de diagramas de líneas y barras: la cabeza de gráficos detecta layouts de gráfico y reconstruye trazos y barras con corrección de bordes, útil para convertir capturas de informes en gráficos vectoriales editables.
- Herramientas de conversión de imágenes a SVG en producción: el repositorio se integra con `convert` para generar salidas vectoriales locales, adecuado para pipelines de documentación técnica que necesiten SVG escalables.
- Aplicaciones offline o de baja conectividad: al ejecutarse íntegramente en el navegador con los ficheros ONNX descargados, funciona sin conexión una vez cargado el modelo.
- Prototipado de interfaces de diseño asistido: desarrolladores pueden incrustar el pipeline en editores web para ofrecer vectorización instantánea de imágenes de referencia.
- Verificación y pruebas de portabilidad: los ficheros de fixture (`make_fixture.py`) permiten validar ports del readout de gráficos en TypeScript contra la implementación Python, útil para equipos que mantengan implementaciones paralelas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye comprobaciones de fidelidad numérica, no benchmarks de calidad:

| Comprobacion | Resultado |
|---|---|
| `chart_encoder.onnx` frente a PyTorch (fp32, CPU) en 32 imágenes de confirmación | Mismas top-3 clases de layout en las 32; diferencia máxima de logit 0,006 |
| `chart_offset.onnx` | Diferencia máxima 1,2e-6 |
| Extremo a extremo en `convert` (Chrome 156, WebGPU, Apple M4) | `chart-60000` produce exactamente el SVG de PyTorch, carácter por carácter; el SVG del decodificador coincide en estructura con coordenadas desviadas unas unidades por los expertos a 4 bits |
| Port TypeScript del readout de gráficos | Coincide con Python en características de borde, color, SVG dibujado y puntuación |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 3,6 GB en disco y el decodificador 1,77 GB en ONNX, por lo que se requiere memoria suficiente para cargar el codificador (829 MB), el decodificador (1,77 GB) y los embeddings (166 MB).
- GPU recomendadas: no disponibles; la model card valida el funcionamiento en Apple M4 con WebGPU en Chrome 156.
- Cabe en GPU de consumo: no confirmado; el diseño apunta a ejecución en navegador con WebGPU, lo que depende de la GPU del cliente.
- Opciones de despliegue: onnxruntime-web con WebGPU en navegador; onnxruntime en servidor; la model card menciona también formatos GGUF y MLX en repositorios separados.
- Latencia y throughput: no disponibles; solo se documenta que la decodificación es greedy hasta el cierre del SVG.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited-Vector-ONNX | no disponible | no disponible | SVG | MIT | Hugging Face (ONNX, GGUF, MLX, original) |
| baidu/Unlimited-SVG | no disponible | no disponible | SVG | MIT | Hugging Face |
| languel/Unlimited-SVG-WebGPU | no disponible | no disponible | SVG | MIT | Hugging Face |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- La ruta de gráficos solo se ejecuta para imágenes cuadradas; las imágenes no cuadradas usan únicamente el decodificador.
- El decodificador usa expertos a 4 bits, lo que introduce desviaciones de coordenadas de unas pocas unidades respecto a PyTorch, según la model card.
- La decodificación es greedy y se detiene en el primer cierre de etiqueta SVG, sin mecanismos de muestreo o corrección posteriores.
- No se documentan sesgos conocidos ni tasas de alucinación; al generar SVG, el riesgo principal es una reconstrucción geométrica incorrecta más que texto inventado.
- No se especifican idiomas soportados; la salida es SVG, no texto natural multilingüe.
- La licencia MIT permite uso comercial, pero los pesos derivan de baidu/Unlimited-SVG (© 2026 Baidu, MIT) y la conversión de encoder/decoder es de languel (MIT); conviene conservar los avisos de atribución.
- El rendimiento en navegador depende de la disponibilidad de WebGPU y de la GPU del cliente; no se documentan requisitos mínimos de hardware.
- El repositorio tiene 6 descargas y 0 likes en el momento de la consulta, lo que indica poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-ONNX
- Modelo base: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector
- Repositorio GGUF: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-GGUF
- Repositorio MLX: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-MLX
- Modelo original de Baidu: https://huggingface.co/baidu/Unlimited-SVG
- Conversión WebGPU de languel: https://huggingface.co/languel/Unlimited-SVG-WebGPU
- Herramienta convert: https://github.com/Gitguy268/convert
- onnxruntime-web: https://www.npmjs.com/package/onnxruntime-web
