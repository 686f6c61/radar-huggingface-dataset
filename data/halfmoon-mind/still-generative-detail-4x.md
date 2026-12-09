# halfmoon-mind/still-generative-detail-4x

## Resumen

GenerativeDetail4x es una conversión a Core ML del modelo AdcSR (Adversarial Diffusion Compression for Real-World Image Super-Resolution, CVPR 2025), una red de superresolución ×4 de un solo paso basada en difusión destilada. El trabajo original lo desarrollan Bin Chen y colaboradores (Guaishou74851), y esta conversión la publica el usuario halfmoon-mind para su uso en la aplicación iOS *Still (한컷)*, que la descarga bajo demanda y la ejecuta en el Neural Engine del dispositivo.

El modelo resuelve el problema de la superresolución de imágenes reales (no sintéticas) en dispositivos Apple: parte de un parche de 128×128 píxeles en RGB normalizado a [-1, 1] y produce una salida de 512×512, sintetizando textura fotográfica plausible. La conversión fija el tamaño de entrada a parches de 128 px, cuantiza los pesos a 6 bits con una paleta k-means por tensor (327 MiB) y los reparte en cinco fragmentos para que el paquete ML Program cargue por debajo de 80 MiB por shard.

Es relevante ahora porque demuestra un pipeline completo de destilación de difusión a un solo paso, cuantización agresiva y despliegue en Neural Engine con latencias medidas de 0,36–0,40 s por parche en un iPhone 14 Pro (A16, iOS 18.4). La contrapartida es que el detalle generado es una predicción, no evidencia del detalle capturado, y que la licencia OpenRAIL++-M impone restricciones de uso que deben propagarse a cualquier producto derivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de difusión destilada de un solo paso (AdcSR), convertida a Core ML ML Program |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, entrada fija 128×128) |
| Tipos de cuantizacion | Pesos a 6 bits con paleta k-means por tensor (327 MiB); cómputo FP16 |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | CreativeML Open RAIL++-M (derivado de Stable Diffusion 2.1-base); código y pesos AdcSR originales bajo Apache 2.0 |
| Formato de pesos | ML Program (.mlpackage), cinco shards por debajo de 80 MiB; manifiesto JSON con SHA-256 |
| Tamano del repo | 1,3 GB |
| Entrada | float32 [1, 3, 128, 128], RGB en [-1, 1] |
| Salida | float32 [1, 3, 512, 512], RGB en aproximadamente [-1, 1] |
| Plataforma | iOS 17+, Neural Engine (GPU path no recomendado) |

## Arquitectura y entrenamiento

AdcSR es una red de superresolución ×4 basada en difusión adversarial comprimida y destilada a un solo paso de muestreo. El modelo original se destila desde OSEDiff (Apache 2.0) sobre el dataset LSDIR, y OSEDiff a su vez se entrenó con LSDIR y las primeras 10.000 imágenes de FFHQ. La conversión a Core ML mantiene la arquitectura del decodificador VAE con una modificación numérica: multiplica el flujo residual de `up_blocks[2:]` del decodificador VAE por 1/16 para evitar desbordamiento FP16 (66.194 > 65.504) en el último bloque; como todos los lectores de ese flujo son GroupNorm, la salida no cambia (diferencia máxima en FP32 de 1/255).

La cuantización a 6 bits con paleta k-means por tensor reduce el paquete a 327 MiB con una diferencia media de salida de 0,71/255 frente al paquete FP16 en un iPhone 16 Pro. La revisión `519368a6` usaba paleta de 8 bits (436 MiB, 0,15/255) y la revisión `00df558a` usaba pesos int8 por canal, que producía bloques y franjas de color en iPhone 16 Pro (A18 Pro, iOS 26.7.1) y no debe usarse. El pipeline de inferencia oficial iguala la media y desviación típica por canal de la salida a las de la entrada una vez por imagen; la app usa parches de 128 px con solapamiento de 32 px y costura en la escala de salida.

## Capacidades

- Superresolución ×4 de imágenes reales con síntesis de textura fotográfica plausible.
- Restauración de imagen (image restoration) en el sentido de la etiqueta del repo, orientada a fotografía.
- Entrada fija de 128×128 px por parche; la app compone imágenes mayores mediante mosaico con solapamiento de 32 px.
- Procesamiento en dispositivo en el Neural Engine de Apple, sin conexión a servidores.
- Manejo específico de vídeo de baja luminosidad decodificado: desenfoque gaussiano (σ = clamp(1,6 − 0,5 × energía de banda más fina, 0,5, 1,3) px) y promedio 2×2 antes de la red, de modo que la salida ×4 equivale a 2× del recorte observado.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente image-to-image.

## Casos de uso

- Restauración de fotos en apps iOS: la app captura o carga una imagen, la divide en parches de 128 px con solapamiento de 32 px y ejecuta el modelo en el Neural Engine, obteniendo una salida ×4 con textura sintetizada; es adecuado porque la latencia medida es de 0,36–0,40 s por parche en A16.
- Mejora de recortes de vídeo de baja luminosidad: se aplica el preprocesado de desenfoque y promedio 2×2 descrito en la model card para evitar que los bordes de bloque del códec se conviertan en artefactos tipo grieta, y la salida ×4 resulta en 2× del recorte observado.
- Ampliación de material gráfico para impresión o visualización en pantalla grande: el modelo sintetiza detalle fotográfico plausible en parches de 128 px, útil cuando se necesita una imagen de mayor resolución sin disponer del original.
- Previsualización de restauración en el propio dispositivo antes de subir a un servicio en la nube: al ejecutarse en local con pesos de 327 MiB descargados bajo demanda, permite decidir si merece la pena un procesado posterior más costoso.
- Integración en flujos de fotografía computacional: el paquete Core ML con manifiesto SHA-256 y fragmentos por debajo de 80 MiB facilita la distribución y verificación de integridad en apps de terceros que quieran embeberlo.
- Evaluación de técnicas de cuantización en Neural Engine: sirve como referencia práctica de cuantización a 6 bits con paleta k-means frente a alternativas de 8 bits e int8 por canal, con métricas de diferencia de salida publicadas (0,71/255 y 0,15/255 respectivamente).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta métricas de latencia y de fidelidad de la cuantización:

| Metrica | Valor |
|---|---|
| Latencia por parche (iPhone 14 Pro, A16, iOS 18.4, Neural Engine) | 0,36–0,40 s |
| Tiempo de carga tras primera compilación en caché | 0,16 s (compilación inicial ~30 s) |
| Diferencia media de salida vs FP16 (iPhone 16 Pro, cuantización 6 bits) | 0,71/255 |
| Diferencia media de salida vs FP16 (revisión 8 bits, 519368a6) | 0,15/255 |
| Diferencia máxima FP32 por escalado del flujo residual | 1/255 |

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido de GPU de escritorio; el paquete pesa 327 MiB en pesos cuantizados y el repo completo 1,3 GB.
- Plataforma objetivo: Neural Engine de Apple con iOS 17 o superior; el path de GPU mantiene los pesos en memoria del proceso y no se recomienda.
- Dispositivos medidos: iPhone 14 Pro (A16) y iPhone 16 Pro (A18 Pro); no hay datos publicados para Mac, iPad ni otros SoC.
- Cabe en hardware consumer Apple (iPhone y presumiblemente iPad/Mac con Neural Engine), no se documenta soporte para GPU NVIDIA ni AMD.
- Opciones de despliegue: Core ML / ML Program en apps iOS; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia: 0,36–0,40 s por parche de 128 px en A16; throughput no publicado para otros dispositivos.

## Comparativa con modelos similares

| Modelo | Tipo | Escala | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GenerativeDetail4x (esta ficha) | Difusión destilada 1 paso, Core ML | ×4 | 128×128 fija | OpenRAIL++-M | Hugging Face, repo de 1,3 GB |
| AdcSR original (Guaishou74851/AdcSR) | Difusión destilada 1 paso, PyTorch | ×4 | no disponible en la información | Apache 2.0 (código y pesos) | Hugging Face y GitHub |
| OSEDiff | Difusión destilada 1 paso, PyTorch | ×4 (según el paper citado) | no disponible en la información | Apache 2.0 | GitHub |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada; la comparación se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- El detalle generado es una predicción, no evidencia del detalle capturado: no debe usarse en contextos forenses, médicos o de verificación de hechos.
- La cuantización a 6 bits introduce una diferencia media de 0,71/255 frente a FP16; la revisión int8 por canal (`00df558a`) producía bloques y franjas de color en iPhone 16 Pro y no debe usarse.
- La entrada está fija a 128×128 px; imágenes mayores requieren mosaico con solapamiento de 32 px, lo que puede introducir costuras si no se gestiona bien.
- En vídeo decodificado sin el preprocesado de desenfoque y promedio 2×2, los bordes de bloque del códec se convierten en artefactos tipo grieta.
- La licencia CreativeML Open RAIL++-M incluye restricciones de uso de la Attachment A que deben propagarse como provisión exigible a cualquier redistribución o producto que incluya el modelo, con copia de la licencia al usuario.
- Aviso sobre datos de entrenamiento: LSDIR se describe como de uso para investigación académica y FFHQ incluye licencias con términos no comerciales; no hay garantía de que el uso comercial de los pesos esté libre de reclamaciones derivadas de los datos de entrenamiento.
- No hay datos publicados de sesgos, alucinación semántica ni rendimiento fuera de fotografía; el modelo no está pensado para ilustración, texto en imagen ni otros dominios.
- El repositorio no está afiliado ni respaldado por Stability AI ni por los autores de AdcSR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/halfmoon-mind/still-generative-detail-4x
- Paper AdcSR (arXiv): https://arxiv.org/abs/2411.13383
- Código AdcSR: https://github.com/Guaishou74851/AdcSR
- Pesos AdcSR originales: https://huggingface.co/Guaishou74851/AdcSR
- OSEDiff: https://github.com/cswry/OSEDiff
- Dataset LSDIR: https://data.vision.ee.ethz.ch/yawli/index.html
- Dataset FFHQ: https://github.com/NVlabs/ffhq-dataset
- Licencia del modelo: https://huggingface.co/halfmoon-mind/still-generative-detail-4x/blob/main/LICENSE-MODEL
