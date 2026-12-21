# Bharath0209/PP-OCR-GGUF

## Resumen

PP-OCR-GGUF es una coleccion de conversiones a formato GGUF de los modelos de deteccion y reconocimiento de texto de PaddleOCR (PaddlePaddle), preparadas para su uso con la implementacion PP-OCR de [vision.cpp](https://github.com/Acly/vision.cpp) sobre ggml. El repositorio lo publica el usuario Bharath0209 y agrupa un detector PP-OCRv6 small junto con reconocedores PP-OCRv5 mobile y PP-OCRv6 small para distintos sistemas de escritura.

El pipeline completo localiza lineas de texto en una imagen, lee cada linea y devuelve cajas a nivel de palabra a partir de las posiciones de caracteres del reconocedor, de forma equivalente a la opcion `return_word_box` de PaddleOCR. Todos los pesos se distribuyen en float32 sin cuantizacion, lo que facilita la portabilidad en entornos ggml pero incrementa el tamano en disco frente a versiones cuantizadas.

El interes practico del repositorio es que permite ejecutar OCR multilingue (chino, ingles, japones, 46 idiomas latinos, y reconocedores adicionales para devanagari, telugu, arabe, cirilico, coreano, tamil, tailandes y griego) fuera del ecosistema Python de PaddlePaddle, integrarlo en aplicaciones nativas y verificar la salida contra la implementacion de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes de deteccion y reconocimiento de texto de PaddleOCR (PP-OCRv6 small det/rec y PP-OCRv5 mobile rec), convertidas a ggml |
| Parametros totales | 1.976.657 (metadatos del Hub; corresponde al conjunto de pesos del repo, no a un unico modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelos de vision OCR, no de lenguaje) |
| Tipos de cuantizacion | float32 sin cuantizacion (unico formato publicado) |
| Idiomas soportados | Chino, ingles, japones y 46 idiomas de escritura latina (PP-OCRv6 small); devanagari, telugu, arabe, cirilico, coreano, tamil, tailandes y griego (PP-OCRv5 mobile rec) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (ficheros `-f32.gguf`) y diccionarios de caracteres en texto plano (`-dict.txt`) |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: convierte pesos ya entrenados de PaddleOCR a GGUF. El detector PP-OCRv6 small localiza regiones y lineas de texto; los reconocedores (PP-OCRv5 mobile para ocho sistemas de escritura y PP-OCRv6 small para el bloque chino/ingles/japones/latino) transcriben cada linea recortada. La salida combina las cajas del detector con las posiciones de caracteres del reconocedor para producir cajas a nivel de palabra.

Cada fichero fue validado contra la salida Python de PaddleOCR antes de subirse: mismas lineas, mismo texto y cajas de palabra con una diferencia maxima de 2 px. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF/DPO, ya que se trata de pesos preentrenados de terceros. La innovacion tecnica relevante es la propia conversion a ggml/GGUF, que habilita inferencia nativa sin dependencias de PaddlePaddle.

## Capacidades

- Deteccion de lineas de texto en imagenes mediante el detector PP-OCRv6 small.
- Reconocimiento de texto linea a linea con reconocedores especializados por sistema de escritura.
- Generacion de cajas a nivel de palabra a partir de las posiciones de caracteres del reconocedor (equivalente a `return_word_box`).
- Soporte multilingue amplio: chino, ingles, japones y 46 idiomas latinos con PP-OCRv6 small; devanagari, telugu, arabe, cirilico, coreano, tamil, tailandes y griego con los reconocedores PP-OCRv5 mobile.
- Reutilizacion del mismo detector con todos los reconocedores disponibles.
- Ejecucion sobre ggml mediante vision.cpp, sin runtime de PaddlePaddle.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni modo thinking: es un modelo de vision especializado en OCR.

## Casos de uso

- Digitalizacion de documentos administrativos: el pipeline detecta lineas y devuelve cajas de palabra, lo que permite reconstruir tablas y formularios con coordenadas utiles para extraccion estructurada.
- Procesamiento de facturas y tickets en aplicaciones nativas: al ejecutarse sobre ggml con vision.cpp, puede integrarse en binarios de escritorio o moviles sin desplegar un stack Python de PaddleOCR.
- OCR multilingue en entornos sin conectividad: los reconocedores PP-OCRv5 mobile cubren arabe, cirilico, coreano, tailandes, griego, devanagari, telugu y tamil, lo que permite procesar documentos locales en dispositivos con recursos limitados.
- Indexacion de archivos escaneados: la salida a nivel de linea y palabra facilita alimentar motores de busqueda o bases documentales con texto y coordenadas.
- Verificacion y auditoria de pipelines OCR: al haberse validado cada fichero contra la salida Python de PaddleOCR (cajas dentro de 2 px), sirve como referencia para comprobar implementaciones alternativas.
- Extraccion de texto en imagenes de interfaz o capturas: el detector PP-OCRv6 small y el reconocedor v6 cubren chino, japones e idiomas latinos, adecuado para digitalizar capturas de aplicaciones.
- Procesamiento por lotes en CPU: los pesos float32 de entre 7,7 y 13,3 MB por reconocedor permiten ejecutar OCR en servidores sin GPU con un consumo de memoria reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los ficheros GGUF float32 ocupan entre 7,7 MB y 13,3 MB por reconocedor y 9,8 MB el detector, por lo que el consumo de memoria es muy bajo y cabe en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer (por ejemplo, series RTX 30/40) o incluso CPU es suficiente. No hay requisitos de A100 o H100.
- Cabe en GPU consumer: si, con amplio margen, dado el tamano de los pesos.
- Opciones de despliegue: vision.cpp sobre ggml (implementacion de referencia indicada por el autor). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PP-OCR-GGUF (este repo) | 1.976.657 (metadatos Hub) | no aplica (OCR) | no disponible | Apache-2.0 | GGUF en Hugging Face |
| PaddleOCR original (PP-OCRv6 small / v5 mobile) | no disponible | no aplica (OCR) | no disponible en la informacion | Apache-2.0 | Modelos en PaddlePaddle en Hugging Face |
| Tesseract OCR | no disponible | no aplica (OCR) | no disponible en la informacion | Apache-2.0 | Distribucion estandar |
| EasyOCR | no disponible | no aplica (OCR) | no disponible en la informacion | Apache-2.0 | Python / PyTorch |

La comparativa se limita a caracteristicas de disponibilidad y licencia; no se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos se publican unicamente en float32; no hay versiones cuantizadas, lo que aumenta el tamano en disco respecto a alternativas Q4/Q8.
- El repositorio no incluye el detector PP-OCRv5 mobile ni reconocedores PP-OCRv6 para los ocho sistemas de escritura adicionales; la cobertura depende de la combinacion detector v6 small con reconocedores v5 mobile.
- No se documentan sesgos conocidos ni tasas de alucinacion; al ser un modelo discriminativo de OCR, el riesgo principal es la transcripcion erronea de caracteres en imagenes de baja calidad.
- La validacion frente a PaddleOCR se limita a una tolerancia de 2 px en cajas de palabra; no se detallan metricas de exactitud sobre conjuntos publicos.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones de los modelos originales de PaddlePaddle enlazados como origen.
- El uso esta ligado a la implementacion vision.cpp sobre ggml; no se garantiza compatibilidad con otros runtimes GGUF.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Bharath0209/PP-OCR-GGUF
- Implementacion vision.cpp: https://github.com/Acly/vision.cpp
- Detector PP-OCRv6 small: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_det
- Reconocedor PP-OCRv6 small: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec
- Reconocedor arabe PP-OCRv5 mobile: https://huggingface.co/PaddlePaddle/arabic_PP-OCRv5_mobile_rec
- Reconocedor cirilico PP-OCRv5 mobile: https://huggingface.co/PaddlePaddle/cyrillic_PP-OCRv5_mobile_rec
- Reconocedor devanagari PP-OCRv5 mobile: https://huggingface.co/PaddlePaddle/devanagari_PP-OCRv5_mobile_rec
- Reconocedor griego PP-OCRv5 mobile: https://huggingface.co/PaddlePaddle/el_PP-OCRv5_mobile_rec
- Reconocedor coreano PP-OCRv5 mobile: https://huggingface.co/PaddlePaddle/korean_PP-OCRv5_mobile_rec
- Reconocedor tamil PP-OCRv5 mobile: https://huggingface.co/PaddlePaddle/ta_PP-OCRv5_mobile_rec
- Reconocedor telugu PP-OCRv5 mobile: https://huggingface.co/PaddlePaddle/te_PP-OCRv5_mobile_rec
- Reconocedor tailandes PP-OCRv5 mobile: https://huggingface.co/PaddlePaddle/th_PP-OCRv5_mobile_rec
