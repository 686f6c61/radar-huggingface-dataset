# HeOCR/heocr-reader-fullypointed

## Resumen

HeOCR heocr-reader-fullypointed es un modelo ONNX de reconocimiento óptico de caracteres (OCR) especializado en lineas impresas de hebreo completamente vocalizadas (con niqqud en todas las palabras). Lo desarrolla HeOCR como componente opcional de su motor de extraccion de texto, que lo invoca linea a linea para transcribir escaneos de libros y hojas donde cada palabra lleva marcas vocálicas.

El modelo se construye adaptando el lector de lineas impresas base de HeOCR (heocr-reader-print) mediante un ajuste final centrado en la prediccion de marcas y el token blank de CTC, manteniendo congelada la red de reconocimiento subyacente. Incluye un indice de convention que permite seleccionar entre los convenios moderno, biblico y liturgico, y devuelve logits CTC en orden visual.

Es relevante porque cubre un nicho poco atendido: el OCR de hebreo vocalizado integralmente ha de distinguir una gran cantidad de diacriticos de alta densidad unicode, algo que los lectores genericos suelen omitir. Su licencia Apache 2.0 y su formato ONNX facilitan su integracion en producción con cualquier runtime compatible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal CTC para reconocimiento de lineas (image-to-text); adaptada del lector de lineas impresas de HeOCR |
| Parametros totales | no disponible (tamano del repo: 0.0 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; procesa una linea de imagen a la vez con altura fija de 48 px y ancho variable |
| Tipos de cuantizacion | no disponible; pesos distribuidos en formato ONNX |
| Idiomas soportados | he (hebreo) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es un reconocedor de lineas de imagen a texto basado en CTC. Recibe una imagen en escala de grises float32 de forma `[1, 1, 48, width]`, reescalada a 48 pixeles de alto con interpolacion bilineal, junto con un indice entero int64 de forma `[1]` que selecciona el convenio de escritura (0 moderno, 1 biblico, 2 liturgico). La salida son logits CTC en orden visual; el recorte de lineas, la seleccion de convenio, la decodificacion y el reordenado para la lectura hebrea son gestionados por HeOCR.

El entrenamiento parte del lector de lineas impresas de HeOCR, adaptado con escaneos y fotografias de hebreo impreso junto con lineas generadas en distintas tipografias. El paso final de entrenamiento ajusto las predicciones de las marcas y del blank CTC manteniendo fija la red de impresion subyacente. La lista exacta de entrenamiento del lector original ya no estaba disponible. El niqqud de parte del texto sintetico se genero con DictaBERT-large-char-menaked de Dicta (CC BY 4.0). Los metadatos del modelo registran el alfabeto y el umbral de confianza.

## Capacidades

- Reconocimiento OCR de lineas impresas de hebreo completamente vocalizado (niqqud en todas las palabras).
- Prompts sobre este nicho, con finalidad de reducir agresión en la generación de texto.
- Soporte de tres convenciones de escritura: moderno, biblico y liturgico, seleccionables mediante el indice de entrada.
- Salida de logits CTC que permiten calculo de confianza por trascripcion.
- Integracion con HeOCR 0.4.30 como lector opcional seleccionable por pagina o documento completo.
- No incluye soporte de tool calling, agentes ni vision general.

## Casos de uso

- Digitalizacion de libros y hojas escaneadas completamente vocalizadas: el modelo transcribe linea a linea el hebreo con todos sus diacriticos, permitiendo recuperar ediciones vocalizadas sin correccion manual masiva.
- Archivado de textos biblicos con niqqud: usando el indice de convenio 1 (biblico) se obtiene la transcripcion respetando las marcas del ejemplar escaneado.
- Tareas de estudio religioso y liturgico: el convenio 2 (liturgico) cubre ediciones de siddur y libros de oracion, donde la vocalizacion es sistematica.
- Creacion de corpus linguisticos de hebreo vocalizado: la salida directa a texto permite construir datasets para estudios foneticos o morfologicos sin intermedio manual.
- Integracion en pipelines de edicion y publicacion: mediante la CLI (`heocr book.pdf --ocr-pointed fullypointed`) o la API de Python (`heocr.extract(..., ocr_pointed="fullypointed")`) se automatiza el extracto de texto para edicion no nativa.
- Reconoce lineas escaneadas de calidad variable siempre que sean impresas y vocalizadas integralmente; no debe usarse para paginas parcialmente vocalizadas ni para fotos de movil, donde el lector por defecto rinde mejor.
- Indexacion de bibliotecas digitales: el modelo permite generar transcripciones con marcas para buscadores que distinguen vocalizacion, algo que los OCR genericos no ofrecen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio tiene tamano 0.0 GB y los pesos ONNX son ligeros, por lo que la inferencia MPC ya opera en CPU.
- GPU recomendadas: no especificadas por el autor; cualquier GPU compatible con ONNX Runtime puede emplearse, aunque no es necesaria.
- Cabe en cualquier consumer GPU y en CPU gracias a su tamano reducido (0.0 GB de repo).
- Opciones de despliegue: ONNX Runtime (libreria declarada del modelo) y el motor HeOCR 0.4.30 que lo invoca; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Vocalizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| heocr-reader-fullypointed | OCR ONNX CTC | he | niqqud completo | Apache 2.0 | Hugging Face |
| heocr-reader-pointed v2.0 | OCR ONNX CTC | he | vocalizacion parcial | Apache 2.0 | Hugging Face (enlazado en la model card) |
| heocr-reader-print | OCR ONNX CTC | he | impresion sin vocalizacion | no disponible | Hugging Face (enlazado en la model card) |

## Limitaciones y advertencias

- Los puntos tenues o danados pueden omitirse durante el reconocimiento, produciendo transcripciones incompletas.
- No distingue qamats qatan de qamats, ni transcribe cantilacion (tropo) ni meteg.
- No debe usarse con paginas parcialmente vocalizadas (puede omitir marcas); para esos casos y para fotos de movil se recomienda el lector por defecto.
- No apto para escritura manuscrita: requiere un lector de caligrafia.
- Procesa una linea a la vez con altura fija de 48 px; el recorte, la seleccion de convenio y la decodificacion deben ser gestionados por HeOCR o por el usuario si se usa el ONNX directamente.
- Aplica exclusivamente a hebreo impreso vocalizado; no soporta otros idiomas ni tareas generales de vision.
- Los creditos y licencias de las fuentes de entrenamiento estan en NOTICE y CREDITS.heocr_lines_print.txt; no se incluyen paginas, transcripciones ni fuentes tipograficas.
- 0 descargas y 0 likes en el repositorio en el momento de la consulta, por lo que no hay evidencia publica de validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HeOCR/heocr-reader-fullypointed
- Lector vocalizado por defecto (heocr-reader-pointed v2.0): https://huggingface.co/HeOCR/heocr-reader-pointed
- Lector de lineas impresas (base): https://huggingface.co/HeOCR/heocr-reader-print
- Repositorio y CLI de HeOCR: https://github.com/HeOCR/heocr
- DictaBERT-large-char-menaked (credito de datos, CC BY 4.0): no disponible en los enlaces proporcionados
