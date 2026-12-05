# goodmai/PaddleOCR-VL-1.5-8bit

## Resumen

PaddleOCR-VL-1.5-8bit es una cuantizacion en 8 bits del modelo PaddleOCR-VL-1.5, un sistema de vision-lenguaje especializado en extraccion de contenido estructurado a partir de imagenes de documentos. Lo desarrolla el autor independiente goodmai sobre el modelo base baidu/ERNIE-4.5-0.3B-Paddle de Baidu, y se distribuye bajo licencia Apache 2.0. Su proposito es convertir imagenes de documentos en texto estructurado: reconocimiento de texto (OCR), analisis de maquetacion, tablas, formulas, graficos y sellos.

El modelo combina un backbone de lenguaje ERNIE-4.5 de 0,3 mil millones de parametros con capacidad de procesamiento de imagen, dando un total de unos 905 millones de parametros en el checkpoint publicado. Esta disenado para tareas de document parsing y spotting, es decir, no solo transcribir texto sino localizarlo y preservar la estructura del documento. Es relevante ahora porque ofrece una alternativa compacta y de licencia permisiva para pipelines de digitalizacion de documentos, ejecutable en hardware modesto.

La variante aqui descrita es una conversion a 8 bits orientada al ecosistema MLX de Apple Silicon, derivada del modelo de la comunidad mlx-community/PaddleOCR-VL-1.5-8bit. El repositorio ocupa aproximadamente 1,1 GB y esta pensado para inferencia local en macOS con chips Apple Silicon, sin dependencia de Python en el flujo de la aplicacion Basalt que lo empaqueta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en ERNIE-4.5 (backbone de lenguaje) con procesamiento de imagen; pipeline image-text-to-text |
| Parametros totales | 905.601.648 (segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (esta variante); existen formatos adicionales en el modelo base |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), custom_code |

## Arquitectura y entrenamiento

El modelo es un sistema multimodal de tipo vision-lenguaje construido sobre el backbone de lenguaje ERNIE-4.5-0.3B de Baidu, adaptado para tareas de OCR y analisis de documentos. La libreria declarada es PaddleOCR y el modelo base es baidu/ERNIE-4.5-0.3B-Paddle, lo que indica que el componente linguistico proviene de la familia ERNIE 4.5 y que el entrenamiento original se realizo en el ecosistema PaddlePaddle. El checkpoint publicado aqui es una conversion a MLX realizada con mlx-vlm version 0.3.10 a partir de PaddlePaddle/PaddleOCR-VL-1.5, y posteriormente cuantizado a 8 bits.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La model card remite a la model card original del modelo base para obtener mas detalles sobre el entrenamiento.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes de documentos.
- Analisis de maquetacion (layout) para identificar regiones y estructura del documento.
- Extraccion de tablas, preservando su estructura.
- Reconocimiento de formulas matematicas.
- Interpretacion de graficos (chart).
- Deteccion y lectura de sellos (seal).
- Spotting: localizacion de texto dentro de la imagen ademas de su transcripcion.
- Generacion de texto a partir de imagen en modo conversacional (image-text-to-text).
- Soporte multilingue limitado a ingles, chino y otros idiomas no especificados.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades especiales (modo thinking, audio): no disponibles en la informacion.

## Casos de uso

- Digitalizacion de facturas y recibos: el modelo puede extraer texto, tablas de importes y sellos de imagenes de documentos financieros, aprovechando sus capacidades de OCR, tabla y seal para reconstruir la estructura del documento.
- Procesamiento de articulos academicos: la deteccion de formulas y tablas permite convertir PDFs escaneados o imagenes de papers en contenido estructurado reutilizable.
- Extraccion de datos de formularios: el analisis de maquetacion ayuda a identificar campos y sus valores en documentos administrativos escaneados.
- Archivado documental con busqueda: al transcribir y localizar texto (spotting), permite generar indices de texto completo sobre repositorios de documentos escaneados.
- Conversion de tablas a formatos estructurados: la capacidad de tabla facilita pasar de imagenes de tablas a CSV o JSON para su carga en bases de datos.
- Procesamiento local en macOS: al estar empaquetado para MLX y Apple Silicon, es adecuado para flujos de OCR en local sin enviar documentos sensibles a servicios en la nube.
- Preprocesado en pipelines RAG: la extraccion de texto estructurado de documentos sirve como paso previo para alimentar sistemas de recuperacion aumentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 905 millones de parametros en 8 bits, el peso ronda 1,1 GB, por lo que la memoria necesaria para los pesos es de aproximadamente 1 GB; el consumo total dependera del runtime y del procesamiento de imagen.
- GPU recomendadas: no se especifican en la informacion. El formato MLX esta orientado a Apple Silicon (memoria unificada).
- Cabe en GPU de consumo: si, por el tamano del modelo (menos de 1000 millones de parametros) es viable en GPUs de consumo, aunque la variante publicada esta pensada para Apple Silicon.
- Opciones de despliegue: mlx-vlm (comando `python -m mlx_vlm.generate`) y la aplicacion Basalt v0.11.0 para macOS con Apple Silicon; tambien el ecosistema PaddleOCR del modelo base.
- Latencia y throughput: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PaddleOCR-VL-1.5-8bit (esta ficha) | 905.601.648 | no disponible | Apache 2.0 | Hugging Face, formato MLX |
| PaddlePaddle/PaddleOCR-VL-1.5 (base) | no disponible | no disponible | no disponible | Hugging Face |
| mlx-community/PaddleOCR-VL-1.5-8bit (origen de la conversion) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparado con otros modelos de OCR en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al tratarse de un modelo derivado de ERNIE 4.5 y entrenado principalmente con datos en ingles y chino, puede presentar sesgos hacia esos idiomas.
- Riesgo de alucinacion: como modelo generativo de vision-lenguaje, puede producir texto que no aparece en la imagen, especialmente en documentos de baja calidad o con ruido.
- Limitaciones de contexto e idioma: los idiomas declarados son ingles, chino y multilingue sin especificar; el rendimiento en otros idiomas no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del checkpoint original.
- Es una cuantizacion a 8 bits: puede haber una ligera perdida de precision respecto al modelo en precision completa.
- El formato esta orientado a MLX/Apple Silicon; su uso en otros entornos requiere conversion.
- No se documentan limites de contexto ni de resolucion de imagen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/goodmai/PaddleOCR-VL-1.5-8bit
- Modelo base: https://huggingface.co/baidu/ERNIE-4.5-0.3B-Paddle
- Modelo original: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.5
- Conversion MLX de origen: https://huggingface.co/mlx-community/PaddleOCR-VL-1.5-8bit
- Aplicacion Basalt: https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Sitio web de Basalt: https://bas-alt.vercel.app
- Demo de ejecucion: https://goodmai-run-with-basalt.static.hf.space/?model=goodmai%2FPaddleOCR-VL-1.5-8bit&role=ocr
