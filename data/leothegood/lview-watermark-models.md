# LeoTheGood/lview-watermark-models

## Resumen

Repositorio de dos modelos ONNX que implementan TrustMark, la marca de agua invisible de Adobe Research, en su variante Q. El encoder oculta 100 bits en una imagen de 256×256 píxeles sin alterarla de forma perceptible, y el decoder los recupera tras redimensionados, compresión y otras transformaciones habituales. El desarrollo original corresponde a Tu Bui, Shruti Agarwal y John Collomosse (Adobe Research), con paper publicado en arXiv (2311.18297) y código bajo licencia MIT en el repositorio adobe/trustmark.

A diferencia de los modelos de lenguaje, no se trata de un modelo generativo sino de un par encoder/decoder de watermarking pensado para ejecutarse en cualquier entorno compatible con ONNX, incluidos navegadores mediante onnxruntime-web. El repositorio pesa 0,1 GB y contiene dos ficheros: `encoder_Q.onnx` (17,3 MB) y `decoder_Q.onnx` (47,4 MB), sin modificar respecto a la ubicación de descarga de Adobe, con hashes SHA-256 publicados para verificación.

Su relevancia actual radica en que permite marcar y verificar procedencia de imágenes generadas por IA o contenido digital en el propio cliente (navegador, dispositivo), sin depender de un servicio centralizado, y con un esquema de corrección de errores BCH que aporta robustez frente a manipulaciones comunes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder/decoder neuronal para watermarking invisible (TrustMark, variante Q) |
| Parametros totales | No disponible (tamaño de fichero: encoder 17.312.208 bytes; decoder 47.401.222 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada de imagen 1×3×256×256) |
| Tipos de cuantizacion | No disponible (ONNX, precisión no especificada) |
| Idiomas soportados | No disponible (no es un modelo de texto) |
| Licencia | MIT (© 2023 Adobe) |
| Formato de pesos | ONNX (`encoder_Q.onnx`, `decoder_Q.onnx`) |

## Arquitectura y entrenamiento

El repositorio empaqueta en formato ONNX el modelo TrustMark de Adobe Research, descrito en el paper "TrustMark: Universal Watermarking for Arbitrary Resolution Images". La variante Q consta de dos redes: un encoder que recibe una imagen RGB normalizada en el rango [−1, 1] de tamaño 1×3×256×256 junto con un vector de 100 bits (valores 0 o 1) y produce una imagen marcada del mismo tamaño; y un decoder que recibe una imagen (redimensionada a 1×3×256×256) y devuelve 100 valores, donde un valor mayor o igual que 0 se interpreta como bit 1.

Los 100 bits no son todos datos de usuario: el esquema de codificación de TrustMark incluye corrección de errores BCH y un código de versión; en el esquema BCH_SUPER, el payload útil son 40 bits. Para imágenes de mayor resolución que 256×256, el procedimiento indicado es calcular la diferencia entre la salida y la entrada del encoder, escalarla al tamaño de la imagen original y sumarla. No se detallan en la información disponible el número de tokens, la composición del dataset de entrenamiento ni si se empleó RLHF/DPO, por tratarse de un modelo de watermarking y no de un modelo de lenguaje.

## Capacidades

- Inserción de marca de agua invisible de 100 bits en imágenes RGB de 256×256 píxeles.
- Extracción de los 100 bits tras redimensionado, compresión y otras transformaciones comunes.
- Corrección de errores mediante BCH y código de versión integrados en el payload.
- Aplicación a imágenes de resolución arbitraria mediante escalado de la diferencia encoder–entrada.
- Ejecución en cualquier runtime ONNX, incluidos navegadores con onnxruntime-web.
- No dispone de generación de texto, razonamiento, código, visión semántica, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Marcado de imágenes generadas por IA en el cliente: el encoder puede ejecutarse en el navegador con onnxruntime-web para incrustar un identificador de procedencia de 40 bits útiles antes de que la imagen salga del dispositivo, sin enviar contenido a un servidor.
- Verificación de procedencia en plataformas de contenido: el decoder permite comprobar si una imagen subida contiene una marca TrustMark y recuperar el payload, incluso si la plataforma ha recomprimido o redimensionado la imagen.
- Detección de manipulación en prensa y fotografía: la robustez frente a redimensionado y compresión permite rastrear la cadena de custodia de una fotografía a través de distintas publicaciones.
- Trazabilidad en pipelines de difusión de modelos generativos: integración del encoder como paso posterior a la generación para asociar cada salida a un identificador de usuario o de modelo.
- Marcado de material de archivo y patrimonio digital: incrustación de identificadores de institución o licencia en reproducciones digitales para su posterior auditoría.
- Sistemas de gestión de derechos digitales (DRM) ligeros: uso del payload de 40 bits para codificar identificadores de licencia o de titular y verificar su presencia tras la distribución.
- Pruebas de robustez y evaluación de watermarking: el par ONNX sirve como referencia para medir la tasa de recuperación de bits bajo distintas transformaciones (JPEG, escalado, recorte).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para el par encoder/decoder en precisión estándar; los ficheros ocupan 17,3 MB y 47,4 MB respectivamente.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime es suficiente. El modelo está pensado para ejecutarse también en CPU y en navegador.
- Cabe en cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) y en dispositivos móviles o entornos sin GPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web en navegador, y cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Payload | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TrustMark variante Q (este repo) | Encoder/decoder ONNX | 100 bits (40 útiles en BCH_SUPER) | 256×256 RGB | MIT | Hugging Face, ONNX |
| TrustMark variante original (adobe/trustmark) | Modelos originales | No disponible en esta información | No disponible | MIT | GitHub adobe/trustmark |
| Alternativas de watermarking invisible (por ejemplo, esquemas basados en DCT/DWT) | Algoritmos clásicos | Variable | Resolución arbitraria | Variable | No disponible |

No se dispone de datos comparativos de rendimiento (PSNR, tasa de recuperación de bits) en la información proporcionada.

## Limitaciones y advertencias

- El payload útil es de 40 bits en el esquema BCH_SUPER; no debe asumirse que los 100 bits sean íntegramente datos de usuario.
- El encoder y el decoder operan sobre entradas de 256×256; para imágenes mayores es necesario aplicar el procedimiento de escalado de la diferencia, que puede introducir artefactos si no se controla.
- La robustez está documentada frente a redimensionado y compresión, pero no se detallan en la información disponible los límites frente a recortes agresivos, rotaciones o ataques adversarios.
- No es un modelo de lenguaje: no debe esperarse ninguna capacidad de generación de texto, razonamiento o visión semántica.
- La licencia MIT permite uso comercial, pero se recomienda conservar el aviso de copyright de Adobe y verificar los SHA-256 antes de usar los ficheros.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- La fecha de creación del repositorio (2026-12-17) es posterior a la fecha actual en algunos contextos; conviene verificar la integridad y procedencia de los ficheros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LeoTheGood/lview-watermark-models
- Paper TrustMark: https://arxiv.org/abs/2311.18297
- Código y modelos originales de Adobe: https://github.com/adobe/trustmark
- Ubicación de descarga original de Adobe: https://cai-watermark.adobe.net/watermarking/trustmark-models/
