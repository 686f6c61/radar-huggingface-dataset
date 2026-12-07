# JEMUAI/meikiocr-mnn

## Resumen

meikiocr-mnn es una conversión al formato MNN de los dos modelos que componen el pipeline de OCR japonés meikiocr, desarrollado originalmente por rtr46. El repositorio, publicado por JEMUAI, no introduce ningún cambio en los pesos más allá de la conversión a fp16: incluye un detector de texto (`detector.fp16.mnn`, 7,55 MB) y un lector de texto horizontal (`reader.fp16.mnn`, 9,64 MB). El lector vertical no está incluido.

El objetivo es facilitar el despliegue de este pipeline OCR en entornos que ya utilizan el runtime MNN de Alibaba (3.6.2), habitualmente en aplicaciones móviles y de borde. Los modelos originales se distribuyen en ONNX y este repositorio ofrece una alternativa ligera y verificable, con comprobación de SHA-256 de los ficheros de origen antes de la conversión.

Se trata de un modelo de nicho, sin descargas ni likes en el momento de la consulta, pensado para reconocimiento de texto en japonés con un footprint muy reducido (menos de 20 MB en total). No es un modelo generativo ni un LLM: son dos redes especializadas de detección y reconocimiento de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos redes especializadas: detector de texto y lector de texto horizontal (arquitectura interna no especificada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo OCR, no generativo) |
| Tipos de cuantizacion | Pesos en fp16 (MNN `--fp16`); la inferencia debe ejecutarse en fp32 |
| Idiomas soportados | Japonés (ja) |
| Licencia | LGPL-3.0 (pesos); script de conversión como "fuente" de la modificación |
| Formato de pesos | MNN (`.mnn`), pesos almacenados en fp16 |
| Entrada del detector | `images` float32 [1, 3, 544, 960] (BGR, ÷255, redimensionado y padding inferior/derecho con ceros) + `orig_target_sizes` int32 |
| Salida del detector | `labels`, `boxes` (x1, y1, x2, y2 en píxeles de la imagen original), `scores` |
| Entrada del lector | `images` float32 [N, 3, 32, 960] (cada línea a 32 px de alto, padding a 960) + `orig_target_sizes` [[960, 32]] |
| Salida del lector | `char_codes` (code points Unicode), `boxes`, `scores` |
| Tamano de ficheros | detector 7.554.848 bytes; lector 9.637.484 bytes |

## Arquitectura y entrenamiento

El repositorio contiene dos modelos independientes convertidos desde sus versiones ONNX originales mediante `mnnconvert` de MNN 3.6.2 con la opción `--fp16`. El detector procesa una imagen completa de 544x960 y devuelve cajas delimitadoras con etiquetas y puntuaciones; el lector procesa recortes de línea de texto de 32 px de alto y 960 px de ancho y devuelve los code points Unicode de cada carácter junto con sus cajas y puntuaciones. El pipeline completo (preprocesado y postprocesado) corresponde a `meikiocr/ocr.py` del proyecto original.

No se dispone de información sobre la arquitectura interna de las redes, el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF. La única innovación documentada es la propia conversión a MNN con pesos fp16, que reduce el tamaño de los ficheros, junto con la advertencia de que la aritmética fp16 (`Precision_Low`) corrompe la salida del lector y debe ejecutarse en fp32 (`Precision_High`, o `Normal` en CPU). El cambio de tipo de `orig_target_sizes` de int64 a int32 es la única modificación de interfaz respecto a los ONNX originales.

## Capacidades

- Detección de regiones de texto en imágenes, con cajas, etiquetas y puntuaciones de confianza.
- Reconocimiento de texto horizontal en japonés, devolviendo caracteres como code points Unicode con sus posiciones.
- Procesamiento por líneas: el lector acepta lotes de N líneas, aunque alimentarlo de una en una usa menos memoria y es igual de rápido en CPU.
- Integración con el runtime MNN 3.6.2, orientado a despliegue en dispositivos móviles y de borde.
- No incluye lector de texto vertical.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: son modelos puramente perceptivos.
- No hay capacidades de visión general, audio ni modo de razonamiento.

## Casos de uso

- Digitalización de documentos japoneses en aplicaciones móviles: el tamaño reducido de ambos modelos (menos de 20 MB) y el runtime MNN permiten ejecutar el pipeline OCR íntegramente en el dispositivo, sin enviar imágenes a un servidor.
- Extracción de texto de capturas de pantalla o fotos en apps Android/iOS: el detector localiza las líneas y el lector las transcribe, con la ventaja de que MNN está optimizado para CPU y GPU móviles.
- Procesamiento por lotes de imágenes escaneadas en servidores con CPU: al ejecutar el lector línea a línea se reduce el consumo de memoria y se mantiene el rendimiento en CPU, lo que facilita el escalado horizontal.
- Indexación de contenido japonés para motores de búsqueda: el pipeline extrae texto y coordenadas, lo que permite construir índices con referencias a la posición en la imagen original.
- Preprocesado en pipelines de traducción o análisis documental: la salida en code points Unicode y cajas delimitadoras se integra fácilmente con etapas posteriores de NLP.
- Aplicaciones de accesibilidad: lectura en voz alta de texto japonés presente en imágenes capturadas por la cámara, con latencia adecuada gracias al reducido coste computacional de las dos redes.
- Verificación y sustitución de modelos: al incluir el script de conversión y los SHA-256 de origen, un equipo puede reconstruir los ficheros o sustituirlos por sus propios pesos manteniendo el mismo pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión, latencia ni throughput, más allá de la observación cualitativa de que procesar el lector línea a línea es igual de rápido en CPU que en lotes.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; por el tamaño de los ficheros (7,55 MB y 9,64 MB) el modelo cabe holgadamente en cualquier GPU consumer, incluso en tarjetas con 2-4 GB.
- GPU recomendadas: cualquier GPU compatible con MNN; no se especifican modelos concretos. Para CPU, cualquier procesador moderno es suficiente.
- Cabe en GPU consumer: sí, con amplio margen; también en dispositivos móviles.
- Opciones de despliegue: runtime MNN 3.6.2 (Python vía `pip install MNN==3.6.2`, así como las integraciones nativas de MNN para Android/iOS). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelos.
- Precisión de ejecución: obligatorio fp32 (`Precision_High`, o `Normal` en CPU); fp16 en aritmética (`Precision_Low`) corrompe la salida del lector.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| meikiocr-mnn (este repo) | Detector + lector horizontal | Japonés | MNN fp16 | LGPL-3.0 | Hugging Face (JEMUAI) |
| meikiocr original (rtr46) | Detector + lector horizontal + lector vertical | Japonés | ONNX | LGPL-3.0 | Hugging Face (rtr46) |
| Manga OCR | OCR especializado en manga | Japonés | PyTorch | no disponible en la información | Repositorio público |

La comparación principal es con los modelos originales de rtr46: este repositorio ofrece solo el detector y el lector horizontal, mientras que el proyecto original incluye además el lector vertical. Frente a alternativas como Manga OCR, la diferencia clave es el runtime (MNN frente a PyTorch) y el enfoque en despliegue ligero. No se dispone de datos de benchmarks que permitan comparar precisión entre estas opciones.

## Limitaciones y advertencias

- Solo reconoce texto horizontal; el lector vertical no está incluido en este repositorio.
- Idioma limitado al japonés; no se documenta soporte para otros idiomas.
- La aritmética fp16 en inferencia corrompe la salida del lector: es imprescindible ejecutar en fp32, lo que anula parte del ahorro de memoria de los pesos fp16.
- Licencia LGPL-3.0: el uso comercial es posible, pero implica obligaciones de copyleft sobre la biblioteca modificada; conviene revisar el cumplimiento antes de distribuir productos derivados.
- No se han publicado métricas de precisión, sesgos ni tasas de error; no hay evidencia cuantitativa sobre alucinación o robustez ante imágenes degradadas.
- Repositorio sin descargas ni validación de la comunidad en el momento de la consulta; el mantenimiento depende de un único autor.
- El pipeline de preprocesado y postprocesado debe tomarse de `meikiocr/ocr.py`; una implementación incorrecta del redimensionado o del padding produce resultados erróneos.
- El cambio de tipo de `orig_target_sizes` a int32 respecto a los ONNX originales exige adaptar el código de integración.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JEMUAI/meikiocr-mnn
- Proyecto meikiocr (código, Apache-2.0): https://github.com/rtr46/meikiocr
- Modelo detector original: https://huggingface.co/rtr46/meiki.text.detect.v0
- Modelo lector original: https://huggingface.co/rtr46/meiki.txt.recognition.v0
- Runtime MNN: https://github.com/alibaba/MNN
