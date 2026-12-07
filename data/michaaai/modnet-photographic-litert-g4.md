# MichaaAI/modnet-photographic-litert-g4

## Resumen

MODNet Photographic para Tensor G4 es una exportación LiteRT (anteriormente TensorFlow Lite) del modelo MODNet, una red neuronal convolucional diseñada específicamente para *matting* de retratos, es decir, la extracción de la máscara alfa de alta precisión de una persona respecto a su fondo. La publica el usuario MichaaAI como artefacto compilado AOT (ahead-of-time) orientado a los dispositivos Pixel equipados con el SoC Google Tensor G4, con el objetivo de ejecutar la inferencia íntegramente en la TPU del dispositivo.

El modelo no entrena pesos nuevos: reutiliza los pesos fotográficos del port a PyTorch de MODNet (yakhyo/modnet) y los empaqueta en un grafo `.tflite` con entrada FP32 RGB en orden NHWC de forma `[1, 256, 256, 3]` normalizada a [−1, 1] y salida de una única máscara alfa FP32 de forma `[1, 256, 256, 1]`. Su relevancia radica en el rendimiento medido: en un Pixel 9 Pro el grafo se ejecutó completamente en TPU sin operaciones de *fallback* a CPU, con una media de 5,90 ms en 12 invocaciones cronometradas.

Se trata, por tanto, de un artefacto de despliegue en el borde (edge) más que de un modelo fundacional: no es un modelo de lenguaje, no procesa texto y su ámbito es exclusivamente la segmentación de retratos en tiempo real sobre hardware móvil con acelerador dedicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MODNet (CNN para matting de retratos), exportada a LiteRT/TFLite |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (el grafo declarado usa FP32 en entrada y salida) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.tflite` (LiteRT); SHA-256 de `artist-portrait-g4.tflite`: `fb96e24211cee7bef073bae1df3ef5b9338aa4dd395730261eb56fa888bcf7f7` |
| Entrada | FP32 RGB, NHWC, `[1, 256, 256, 3]`, normalizada a [−1, 1] |
| Salida | FP32 alpha matte, `[1, 256, 256, 1]` |
| Hardware objetivo | Google Tensor G4 (Pixel 9 / 9 Pro) |
| Tamano del repo | 0.0 GB (segun Hugging Face) |

## Arquitectura y entrenamiento

MODNet es una red convolucional diseñada para *portrait matting* que combina una rama de bajo nivel (baja resolución, captura de estructura global), una rama de alto nivel (alta resolución, refinamiento de detalles finos) y una rama de fusión que integra ambas para producir la máscara alfa final. El modelo original se entrena con una combinación de pérdidas supervisadas sobre datasets de matting (incluyendo anotaciones de alpha y trimap) y pérdidas de consistencia auto-supervisadas que permiten refinar los bordes sin necesidad de trimap en inferencia.

Esta exportación concreta no aporta información sobre el proceso de entrenamiento ni sobre el dataset utilizado; se limita a reutilizar los pesos fotográficos del port a PyTorch de MODNet y a compilar el grafo para LiteRT con destino al acelerador TPU del Tensor G4. La innovación técnica relevante es la compilación AOT que logra que la totalidad del grafo se ejecute en la TPU sin operaciones delegadas a CPU, lo que se traduce en la latencia medida de 5,90 ms por inferencia en un Pixel 9 Pro.

## Capacidades

- Extracción de máscara alfa (*alpha matte*) de retratos a partir de una imagen RGB de 256×256 píxeles.
- Segmentación de primer plano y fondo con bordes suaves, apta para composición y sustitución de fondos.
- Inferencia acelerada en TPU del Tensor G4, con cero operaciones de *fallback* a CPU según la model card.
- Baja latencia: 5,90 ms de media en 12 invocaciones cronometradas en Pixel 9 Pro.
- No soporta *tool calling*, agentes, razonamiento multi-paso ni procesamiento de texto.
- No dispone de capacidades multilingües ni de modo *thinking*.
- No procesa audio, vídeo de forma nativa ni secuencias temporales; opera sobre imágenes individuales.

## Casos de uso

- Efecto de desenfoque de fondo en la cámara de un Pixel 9: el modelo genera la máscara alfa en ~6 ms por fotograma, lo que permite aplicar el desenfoque en tiempo real sobre el *preview* de la cámara sin penalizar la tasa de fotogramas.
- Sustitución de fondo en aplicaciones de videollamada: la máscara alfa de 256×256 se reescala y se compone con un fondo virtual, aprovechando la aceleración TPU para mantener la batería y evitar calentamiento.
- Edición fotográfica en el dispositivo: recorte automático de retratos para stickers, avatares o collages sin enviar la imagen a la nube, lo que preserva la privacidad del usuario.
- Generación de miniaturas y avatares en apps de mensajería: el modelo produce la máscara alfa necesaria para aislar al sujeto y aplicar marcos o efectos personalizados.
- Preprocesado en pipelines de visión por computador: la máscara alfa puede alimentar etapas posteriores de segmentación semántica, estimación de pose o reidentificación de personas en el dispositivo.
- Prototipado de funciones de realidad aumentada: superposición de elementos virtuales entre el sujeto y el fondo usando la máscara alfa como buffer de profundidad aproximado.
- Evaluación comparativa de aceleradores: dado que la model card documenta latencia y ausencia de *fallback*, el artefacto sirve como referencia para medir el rendimiento de la TPU del Tensor G4 frente a otros SoCs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica aportada por la model card es la latencia de inferencia: 5,90 ms de media en 12 invocaciones cronometradas en un Pixel 9 Pro, con el grafo ejecutándose íntegramente en TPU y cero operaciones de *fallback* a CPU.

| Metrica | Valor | Dispositivo |
|---|---|---|
| Latencia media de inferencia | 5,90 ms (12 invocaciones) | Pixel 9 Pro (Tensor G4) |
| Fallback a CPU | 0 operaciones | Pixel 9 Pro (Tensor G4) |

## Requisitos de hardware

- Hardware objetivo: dispositivos Pixel con SoC Google Tensor G4 (Pixel 9, Pixel 9 Pro). No se documenta compatibilidad con otros SoCs.
- Memoria: no disponible; el modelo opera sobre tensores de 256×256×3 en FP32, por lo que el consumo es reducido, pero no se especifica la huella exacta.
- GPU de escritorio: no aplica; el artefacto está compilado para la TPU del Tensor G4.
- Opciones de despliegue: LiteRT (intérprete TFLite con delegado TPU) en Android; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que son irrelevantes para este tipo de modelo.
- Latencia: 5,90 ms por inferencia en Pixel 9 Pro según la model card.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MODNet Photographic (este) | CNN matting, export LiteRT | 256×256×3 FP32 | Alpha matte 256×256×1 | Apache 2.0 | Hugging Face (`MichaaAI/modnet-photographic-litert-g4`) |
| MODNet original (ZHKKKe) | CNN matting, PyTorch | Resolución variable | Alpha matte | Apache 2.0 (según repo original) | GitHub |
| Port PyTorch de yakhyo | CNN matting, PyTorch | Resolución variable | Alpha matte | no disponible | GitHub |
| Otros modelos de matting (p. ej. RVM, BackgroundMattingV2) | CNN / recurrente | Resolución variable | Alpha matte | no disponible | Repositorios académicos |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en retratos: no está diseñado para matting de objetos genéricos, animales o escenas sin personas.
- Resolución de entrada fija de 256×256: la máscara alfa resultante debe reescalarse para imágenes de mayor resolución, lo que puede degradar la precisión en los bordes.
- Dependencia de hardware: el artefacto está compilado para la TPU del Tensor G4; en otros dispositivos el rendimiento puede degradarse o requerir *fallback* a CPU.
- No se documentan sesgos demográficos ni de otro tipo; al ser un modelo de segmentación, los sesgos potenciales provendrían de los datos de entrenamiento originales de MODNet, no especificados en esta ficha.
- Riesgo de alucinación no aplica (no genera texto), pero sí puede producir máscaras incorrectas en casos de oclusión, pelo fino, transparencias o fondos con colores similares al sujeto.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero conviene verificar las licencias de los pesos originales de MODNet y del port a PyTorch.
- El repositorio tiene 0 descargas y 0 *likes* en el momento de la consulta, y un tamaño declarado de 0.0 GB, lo que sugiere que el artefacto podría no estar subido o ser de tamaño despreciable; conviene verificar la integridad mediante el SHA-256 indicado.
- No se proporcionan datos sobre el proceso de entrenamiento, dataset ni métricas de calidad (IoU, MSE, MAD) del modelo exportado.

## Enlaces

- Hugging Face: https://huggingface.co/MichaaAI/modnet-photographic-litert-g4
- Repositorio original de MODNet: https://github.com/ZHKKKe/MODNet
- Port a PyTorch de yakhyo: https://github.com/yakhyo/modnet/tree/35198d10c55804c519b2a7a182a3050228018735
