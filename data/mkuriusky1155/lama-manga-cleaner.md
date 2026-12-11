# Mkuriusky1155/Lama-manga-cleaner

## Resumen

Lama-manga-cleaner es un repositorio de pesos en formato ONNX publicado por el usuario Mkuriusky1155, que empaqueta dos modelos utilizados por la aplicacion de escritorio Manga Cleaner Studio: un modelo de inpainting de imagenes basado en LaMa (`lama.onnx`) y un modelo de deteccion de texto OCR (`ocr.onnx`). No se trata de un modelo de lenguaje ni de un modelo generativo de proposito general, sino de un paquete de artefactos de inferencia orientados a un pipeline concreto de limpieza y rotulacion de paginas de manga y webtoon.

El proposito principal es eliminar el texto original de las viñetas (mediante inpainting sobre una mascara seleccionada por el usuario o generada a partir de la deteccion OCR) y detectar regiones de texto para su revision, enmascarado o posterior traduccion. La relevancia es acotada: sirve como fuente de descarga para una aplicacion de escritorio concreta, no como modelo autonomo documentado con fichas de rendimiento o benchmarks.

El repositorio ocupa aproximadamente 0,2 GB, esta etiquetado con licencia MIT y no incluye informacion sobre arquitectura interna, numero de parametros, contexto, idiomas ni resultados de evaluacion. La model card remite al codigo de la aplicacion para el uso practico y advierte de que los terminos de los modelos upstream deben consultarse al redistribuirlos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (LaMa para inpainting y un detector OCR, ambos exportados a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelos de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuyen ficheros ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | MIT (segun metadatos del repositorio; los terminos upstream de cada modelo deben verificarse) |
| Formato de pesos | ONNX (`lama.onnx`, `ocr.onnx`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, el numero de parametros ni el proceso de entrenamiento en la documentacion proporcionada. Por el nombre y la descripcion, `lama.onnx` corresponde a una exportacion ONNX del modelo LaMa (Large Mask Inpainting), una red de inpainting de imagenes basada en convoluciones con percepcion de Fourier, habitual en tareas de eliminacion de objetos y texto. `ocr.onnx` es un modelo de deteccion de regiones de texto cuyo backbone y familia concretos no se especifican.

La model card no indica volumen de datos de entrenamiento, composicion del dataset, ni si hubo ajuste fino sobre manga. Tampoco documenta innovaciones tecnicas adicionales mas alla del empaquetado en ONNX para su uso con ONNX Runtime dentro de la aplicacion. Cualquier afirmacion sobre el entrenamiento original de LaMa o del detector OCR queda fuera de la informacion disponible en este repositorio.

## Capacidades

- Inpainting de imagenes: relleno de regiones enmascaradas para eliminar texto u otros elementos de una pagina de manga.
- Deteccion de regiones de texto mediante el modelo OCR, que marca zonas para revision o enmascarado.
- Integracion con un flujo de limpieza, rotulacion, traduccion y montaje de paginas en Manga Cleaner Studio.
- Ejecucion local mediante ONNX Runtime, sin dependencia de servicios en la nube.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni multilingüismo.
- No se documenta modo de razonamiento, audio ni ninguna capacidad adicional.

## Casos de uso

- Limpieza de texto en paginas de manga: el usuario pinta o selecciona una mascara sobre la viñeta y `lama.onnx` rellena la zona con contenido coherente con el fondo, lo que permite sustituir el texto original por una traduccion.
- Deteccion previa de globos y cartelas: `ocr.onnx` localiza regiones de texto para que el operador las revise antes de enmascararlas, reduciendo el trabajo manual en paginas con muchas viñetas.
- Traduccion y rotulacion de webtoons: tras limpiar el texto con inpainting, el flujo de la aplicacion permite insertar el texto traducido y reensamblar la pagina.
- Digitalizacion y restauracion de scans: eliminacion de ruido textual, sellos de agua o anotaciones sobre paginas escaneadas antes de su archivo o republicacion.
- Preprocesado para OCR posterior: uso del detector para recortar regiones de texto y pasarlas a un motor OCR distinto en un pipeline propio.
- Creacion de plantillas limpias para fan translations: generacion de paginas sin texto que sirvan como base reutilizable para distintos idiomas.
- Automatizacion por lotes en escritorio: procesamiento local de capitulos completos sin enviar imagenes a servicios externos, util cuando la confidencialidad del material es relevante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio completo ocupa 0,2 GB, lo que sugiere que ambos modelos son ligeros, pero no se documenta el consumo en ejecucion.
- GPU recomendadas: no disponible. Al ejecutarse via ONNX Runtime, puede funcionar en CPU y en GPU compatibles con los execution providers de ONNX Runtime.
- Compatibilidad con GPU de consumo: probable en tarjetas consumer por el tamano reducido del paquete, aunque no se confirma en la documentacion.
- Opciones de despliegue: ONNX Runtime a traves de Manga Cleaner Studio; no se documenta soporte directo para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lama-manga-cleaner (este repositorio) | Paquete ONNX de inpainting y deteccion OCR | no disponible | no aplica | MIT (verificar upstream) | Hugging Face |
| LaMa original (saicinpainting) | Inpainting de imagenes | no disponible en esta ficha | no aplica | no disponible en esta ficha | Repositorio upstream |
| Alternativas de inpainting para manga | no disponible | no disponible | no aplica | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no admite prompts de texto ni genera respuestas; cualquier uso esperado en ese sentido es inviable.
- La documentacion no detalla arquitectura, parametros ni entrenamiento, lo que dificulta evaluar su calidad tecnica.
- El inpainting puede producir artefactos en fondos con tramas complejas, degradados o texturas detalladas, algo habitual en este tipo de redes.
- La deteccion OCR puede fallar en texto estilizado, vertical o superpuesto a ilustraciones, y requiere revision manual segun la propia model card.
- No se documentan sesgos, idiomas soportados ni evaluaciones de robustez.
- La licencia del repositorio es MIT, pero la model card advierte de que deben consultarse los terminos upstream de cada modelo al redistribuirlos; el uso comercial del LaMa original y del detector OCR debe verificarse por separado.
- El repositorio esta pensado para una aplicacion concreta; su uso fuera de ella requiere cargar los ficheros ONNX manualmente y conocer las interfaces de entrada y salida, que no se documentan.
- No hay garantias de mantenimiento: el repositorio registra cero descargas y cero likes en el momento de la consulta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Mkuriusky1155/Lama-manga-cleaner
- Codigo de la aplicacion Manga Cleaner Studio: https://github.com/NeTRuNNeRGLiTCH/manga-cleaner
- Repositorio de modelos referenciado por el autor: https://huggingface.co/SVD-MKU-DEV/manga-cleaner-models
