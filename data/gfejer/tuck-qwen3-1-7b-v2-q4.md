# gfejer/tuck-qwen3-1.7b-v2-q4

## Resumen

Tuck Qwen3 1.7B v2 Q4 es un ajuste fino con QLoRA de Qwen/Qwen3-1.7B, publicado por el desarrollador gfejer, pensado para clasificar y renombrar documentos descargados a partir de su contenido. El modelo recibe el nombre del fichero, la URL de origen, el tipo de fichero, los metadatos y hasta 2.000 caracteres de texto, y devuelve un objeto JSON con tres campos: `docType`, `title` e `issuer`. Es el componente de inferencia rápida de Tuck, una aplicación de barra de menús para macOS que reorganiza documentos localmente sin enviar datos a la nube.

El modelo se distribuye ya fusionado y cuantizado a 4 bits en formato MLX (0,97 GB), lo que permite ejecutarlo en Macs con 8 GB de memoria. Según el autor, procesa un documento en unos 0,3 segundos de mediana en un M5 Pro con un pico de 1,8 GB. El repositorio está marcado como reemplazado por una versión posterior (tuck-qwen3-1.7b-v7s-q4) y se mantiene por compatibilidad con versiones antiguas de la aplicación. Su relevancia radica en ser un ejemplo de destilación de un modelo grande (DeepSeek V4.1-Flash) a un modelo local de 1.700 millones de parámetros para una tarea estructurada muy acotada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3) con ajuste QLoRA; formato de inferencia MLX |
| Parametros totales | 1.700 millones (modelo base Qwen/Qwen3-1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada limitada a 2.000 caracteres de texto) |
| Tipos de cuantizacion | 4 bits (formato MLX); el modelo se distribuye ya cuantizado |
| Idiomas soportados | Ingles (mejor rendimiento) y hungaro (etiqueta de idioma); otros idiomas apenas probados |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), tamano del repo 1,0 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer denso de 1.700 millones de parametros. Sobre la version cuantizada a 4 bits del modelo base se aplico un ajuste QLoRA con `mlx-lm`: rango 16, todas las 28 capas y todas las proyecciones de atencion y MLP, durante aproximadamente 2 epocas sobre 5.208 ejemplos. La tasa de aprendizaje fue de 1e-4 con decaimiento coseno, 80 pasos de calentamiento, tamano de lote 8, 1.300 pasos y calculo de perdida solo sobre la respuesta.

Los datos de entrenamiento combinan unos 5.200 documentos: PDFs reales del corpus CC-MAIN-2021-31 de Digital Corpora, ficheros de Office de Common Crawl (muchos de sitios escolares y universitarios), documentos sinteticos generados por un modelo profesor (facturas, recibos, extractos, billetes, reservas, cartas, contratos, formularios, material de curso), algunas simulaciones de escaneos y fotos, capturas de paginas web publicas y unas pocas fotos de Wikimedia Commons. Aproximadamente un tercio de los documentos estan en ingles y parte de los datos paso por OCR de Apple Vision, de modo que el modelo ha visto ruido OCR real. Las etiquetas se destilaron de DeepSeek V4.1-Flash. Los ficheros personales del autor solo se usaron para evaluacion.

## Capacidades

- Generacion de texto en un formato muy restringido: responde con un objeto JSON con los campos `docType`, `title` e `issuer`.
- Clasificacion documental en 25 categorias predefinidas (invoice, statement, contract, ticket, booking, certificate, form, letter, guide, lecture, notes, exercise, exam, homework, essay, presentation, book, article, whitepaper, datasheet, manual, spec, spreadsheet, screenshot, photo, image, other).
- Extraccion de titulo y emisor a partir de nombre de fichero, URL de origen, tipo de fichero, metadatos y hasta 2.000 caracteres de texto.
- Tolerancia a ruido OCR, gracias a que parte del entrenamiento incluyo texto pasado por OCR.
- Generacion de titulos en el idioma del documento (segun la model card).
- No es un modelo conversacional general ni soporta tool calling, agentes de multiples pasos, vision nativa ni modo de razonamiento extendido; el bloque de etiquetas think aparece vacio en el formato de prompt entrenado.

## Casos de uso

- Renombrado y archivo automatico de descargas en macOS: Tuck integra este modelo para leer el nombre, la URL, los metadatos y el texto inicial de un fichero y devolver tipo, titulo y emisor; la aplicacion construye despues la ruta y el nombre final con codigo convencional.
- Clasificacion de facturas y recibos: con `docType` igual a invoice y el emisor extraido, un gestor documental puede separar recibos por proveedor y agruparlos en carpetas por ejercicio. La precision es limitada (47 % de acierto completo en el conjunto de evaluacion), por lo que conviene usar el campo como sugerencia.
- Tramitacion de correo con adjuntos administrativos: los campos `issuer` y `title` permiten etiquetar contratos, certificados y formularios recibidos por correo y derivarlos a la bandeja o carpeta correspondiente.
- Organizacion de material academico descargado: el modelo reconoce categorias como lecture, notes, exercise, exam, homework, essay o presentation, adecuadas para ficheros de sitios universitarios, que abundaban en los datos de entrenamiento.
- Digitalizacion con OCR de baja calidad: al haber sido entrenado con ruido de Apple Vision OCR, puede sugerir un titulo razonable a partir de extractos de escaneos parcialmente legibles de hasta 2.000 caracteres.
- Prototipos de indizacion en local: como la inferencia es completamente local y el peso es de 0,97 GB, sirve para etiquetar lotes de documentos en equipos sin GPU dedicada antes de pasar a un modelo de mayor tamano (el autor cita un 4B con 58 % de acierto frente al 47 % de este).
- Enrutado previo a modelos mayores: el JSON de salida (titulo y tipo) puede usarse como entrada resumida para un sistema de busqueda o para decidir si un documento requiere revision humana.

## Benchmarks y rendimiento

El autor publica una evaluacion sobre 290 documentos reales con etiquetas revisadas, de los que 137 forman un conjunto reservado de documentos publicos nunca usado en ajuste. Un documento se considera correcto cuando coinciden el tipo, el titulo (con criterio laxo) y el emisor.

| Modelo | Acierto completo en conjunto reservado |
|---|---|
| tuck-qwen3-1.7b-v2-q4 (este modelo) | 47 % |
| tuck-qwen3-4b-v6-q6g32 | 58 % |
| Modelo profesor (DeepSeek V4.1-Flash) | 64 % |

Latencia y memoria declaradas por el autor: aproximadamente 0,3 s por documento (mediana en un M5 Pro) y 1,8 GB de pico. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada para inferencia: el autor indica 1,8 GB de pico en un Mac con MLX para el formato de 4 bits ya cuantizado.
- GPU recomendadas: el modelo usa la libreria MLX, por lo que el entorno objetivo son chips Apple Silicon (el autor mide en un M5 Pro) y equipos con 8 GB de memoria. Para GPU NVIDIA no se ofrece una via oficial en la informacion disponible.
- Cabe en GPU de consumo: si, en cualquier Mac Apple Silicon con 8 GB o mas de memoria unificada. No hay datos para GPU de consumo NVIDIA.
- Opciones de despliegue: `mlx-lm` (unica libreria declarada, `library_name: mlx`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, aunque al estar los pesos en safetensors con cuantizacion 4 bits de MLX la conversion a otros formatos requeriria un paso adicional no documentado.
- Latencia y throughput: unos 0,3 s por documento en M5 Pro, con decodificacion voraz y salida restringida al esquema JSON en la aplicacion (titulo de 80 caracteres como maximo, emisor de 60).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Acierto en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tuck-qwen3-1.7b-v2-q4 | 1.700 M (4 bits) | Entrada limitada a 2.000 caracteres de texto | 47 % (conjunto reservado, 137 documentos) | Apache 2.0 | Hugging Face, MLX |
| tuck-qwen3-4b-v6-q6g32 | 4.000 M (cuantizado) | No disponible | 58 % | No disponible en la informacion proporcionada | Hugging Face (modelo por defecto de Tuck) |
| tuck-qwen3-1.7b-v7s-q4 | 1.700 M (4 bits) | No disponible | Segun el autor, tan preciso como este | No disponible en la informacion proporcionada | Hugging Face (reemplazo de este repositorio) |
| Qwen/Qwen3-1.7B (base) | 1.700 M | No disponible en la informacion proporcionada | No evaluado en esta tarea | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Disenado exclusivamente para el prompt y el formato de entrada de Tuck; no funciona como modelo conversacional general ni rinde fuera de esa plantilla.
- El rendimiento en ingles es el mejor; otros idiomas apenas estan probados, aunque la etiqueta de idioma incluye hungaro.
- Acierto completo del 47 % en el conjunto reservado: los errores se concentran sobre todo en el emisor, que a veces es el sitio de donde procede el fichero en lugar de la organizacion que lo emitio.
- Los titulos pueden resultar demasiado genericos o demasiado detallados.
- Las categorias screenshot, photo e image siguen en el vocabulario, pero la aplicacion no procesa imagenes.
- El repositorio esta marcado como reemplazado por tuck-qwen3-1.7b-v7s-q4 y solo se mantiene por compatibilidad con versiones anteriores de la aplicacion.
- Licencia Apache 2.0, igual que el modelo base, sin restricciones comerciales adicionales conocidas.
- Los terminos de uso de DeepSeek V4.1-Flash son el marco para la destilacion, segun indica el autor; cualquier despliegue productivo deberia revisar tambien las condiciones del modelo profesor.
- La cuantizacion a 4 bits y la dependencia de MLX restringen el despliegue fuera del ecosistema Apple.
- La evaluacion se basa en 137 documentos reservados mas un conjunto de 290 documentos; no hay cobertura publica de dominios muy especializados ni de otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gfejer/tuck-qwen3-1.7b-v2-q4
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Reemplazo recomendado: https://huggingface.co/gfejer/tuck-qwen3-1.7b-v7s-q4
- Modelo por defecto de Tuck (4B): https://huggingface.co/gfejer/tuck-qwen3-4b-v6-q6g32
- Repositorio de la aplicacion: https://github.com/gfejer/tuck
- Qwen3: https://github.com/QwenLM/Qwen3
- MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Digital Corpora: https://digitalcorpora.org
- Common Crawl: https://commoncrawl.org
- Wikimedia Commons: https://commons.wikimedia.org
