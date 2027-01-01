# disgrk1/surya-2.5-LiteRT

## Resumen

Surya 2.5 LiteRT es una conversion no oficial del modelo OCR Surya 2.5 de Datalab (`datalab-to/surya-ocr-2.5`) para ejecutarse en telefonos Android mediante LiteRT. El autor de la conversion es el usuario `disgrk1`, que no cuenta con el aval de Datalab. El modelo original es un sistema de reconocimiento optico de caracteres de extremo a extremo, de tipo imagen-texto, orientado a la extraccion de texto y layout de documentos.

La conversion aplica cambios sustanciales sobre el modelo base: division en partes estaticas, cuantizacion de pesos, reduccion del vocabulario de la capa de salida, limite de 1792 parches de imagen y 1024 tokens por pagina, y compilacion anticipada para aceleradores NPU de distintos SoC (Snapdragon y Dimensity). Se distribuye en un repositorio de 6,7 GB con ficheros `.pack` por chip y un fichero `float.pack` para GPU OpenCL o CPU.

Su relevancia radica en la posibilidad de ejecutar OCR de documentos localmente en dispositivos moviles, sin conexion y aprovechando la NPU, con una licencia Open RAIL-M modificada que impone restricciones de uso. La informacion publicada sobre el modelo base y sobre esta conversion es muy limitada, por lo que numerosas especificaciones figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de tipo imagen-texto, probablemente transformer vision-encoder/decoder; conversion dividida en partes estaticas) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | Limite de 1792 parches de imagen y 1024 tokens por pagina en esta conversion |
| Tipos de cuantizacion | Pesos cuantizados (tipo exacto no disponible); fichero `surya-float.pack` en coma flotante para GPU/CPU; formato de blobs con deflate de fp16 que representa fp32 |
| Idiomas soportados | No disponible |
| Licencia | Open RAIL-M modificada (Modified AI Pubs Open RAIL-M), con restricciones de uso (parrafo 5 y anexo A) |
| Formato de pesos | Pack LiteRT/TFLite propietario de nombre `surya-*.pack` (formato SPK2 con cabecera JSON comprimida con zlib); tambien `float.pack` |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base Surya 2.5 ni sobre sus datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de ajuste como RLHF o DPO. La conversion a LiteRT divide el modelo en partes estaticas, cuantiza los pesos, reduce el vocabulario de la capa de salida y limita la entrada a paginas de 1792 parches de imagen con un maximo de 1024 tokens generados.

Los paquetes estan compilados de forma anticipada para las NPU de varios SoC: Snapdragon 8 Gen 2 (SM8550), 8 Gen 3 (SM8650), 8 Elite (SM8750), SM8845 y 8 Elite Gen 5 (SM8850); y Dimensity 9300 (mt6989), 9400 (mt6991) y 9500 (mt6993). Los ficheros de Snapdragon se generaron con QAIRT 2.53.0. Las librerias de runtime de los fabricantes no se incluyen en el repositorio. Segun el autor, solo el fichero SM8845 se ha ejecutado en un telefono real.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes de documentos en dispositivos Android.
- Extraccion de texto de paginas dentro del limite de 1792 parches de imagen y 1024 tokens por salida.
- Ejecucion acelerada por NPU en los SoC Snapdragon y Dimensity indicados.
- Fallback a GPU OpenCL o CPU mediante el fichero `float.pack`.
- Ejecucion local sin conexion a la nube.
- Soporte de tool calling y agentes: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades de vision adicionales (deteccion de layout, tablas, formulas): no disponibles en la informacion proporcionada.

## Casos de uso

- Digitalizacion de documentos en movil: el modelo procesa imagenes de paginas escaneadas directamente en el dispositivo, permitiendo extraer texto sin enviar datos a servidores externos gracias a la ejecucion local en NPU.
- Aplicaciones de accesibilidad: lectura en voz alta de documentos o carteles fotografados por el usuario, ejecutando un OCR de hasta 1024 tokens por pagina en un telefono compatible.
- Archivado offline de facturas y recibos: se pueden digitalizar documentos en entornos sin conectividad, con la limitacion de que una pagina no puede exceder los 1792 parches de imagen.
- Escaneo para busqueda full-text local: integracion del OCR en apps de notas que indexen texto capturado por camara, aprovechando la aceleracion NPU de los SoC Snapdragon 8 Gen 2/3/Elite o Dimensity 9300 en adelante.
- Procesamiento de formularios en campo: aplicaciones de inspeccion o logistica que captured datos impresos en dispositivos Android con GPU OpenCL mediante `float.pack` cuando no haya NPU compatible.
- Prototipado e investigacion en OCR movil: banco de pruebas para medir rendimiento de OCR en NPU frente a CPU, ya que el repositorio incluye paquetes por chip y un paquete generico en coma flotante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/almacenamiento: el repositorio completo ocupa 6,7 GB; el fichero `.pack` correspondiente a cada chip debe cargarse en el dispositivo, con un tamano individual no disponible.
- NPU compatibles: Snapdragon 8 Gen 2 (SM8550), 8 Gen 3 (SM8650), 8 Elite (SM8750), SM8845 y 8 Elite Gen 5 (SM8850); Dimensity 9300 (mt6989), 9400 (mt6991) y 9500 (mt6993).
- Fallback: GPU con OpenCL o CPU de cualquier telefono mediante `surya-float.pack`.
- Requiere las librerias de runtime del fabricante (QNN/QAIRT para Snapdragon, NeuroPilot para Dimensity), que no estan incluidas.
- Validacion: segun el autor, solo se ha probado en telefono el fichero SM8845.
- Latencia y throughput: no disponibles.
- Opciones de despliegue: LiteRT en Android; vLLM, llama.cpp, Ollama o TGI no son aplicables a este formato.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto/limite | Licencia | Disponibilidad |
|---|---|---|---|---|
| Surya 2.5 LiteRT (este) | OCR imagen-texto convertido a LiteRT | 1792 parches / 1024 tokens por pagina | Open RAIL-M modificada | Hugging Face, ejecucion en Android |
| datalab-to/surya-ocr-2.5 | OCR imagen-texto original | No disponible | No disponible | Hugging Face |
| Otros OCR moviles | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Conversion no oficial: Datalab no avala esta version; puede no replicar fidelidad del modelo base.
- Limites fijos: paginas de 1792 parches de imagen y 1024 tokens de salida; documentos mas largos o con mas texto pueden truncarse o requerir particionado.
- Vocabulario de salida reducido, lo que puede afectar a caracteres o idiomas menos frecuentes.
- Solo el paquete SM8845 se ha verificado en dispositivo; el resto esta compilado pero sin prueba publicada.
- No se incluyen las librerias runtime de los fabricantes, necesarias para ejecutar en NPU.
- Licencia Open RAIL-M modificada con restricciones de uso (parrafo 5 y anexo A) que aplican a toda redistribucion; revisar antes de uso comercial.
- Idiomas soportados no documentados; riesgo de alucinacion en OCR no evaluado.
- Sesgos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/disgrk1/surya-2.5-LiteRT
- Modelo base: https://huggingface.co/datalab-to/surya-ocr-2.5
- Licencia: fichero `LICENSE` del repositorio (Modified AI Pubs Open RAIL-M)
