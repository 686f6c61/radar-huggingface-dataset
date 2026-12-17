# Kalpna-AI/lipi-1

## Resumen

Lipi 1 es un modelo de OCR especializado en texto en hindi (devanagari) e ingles, desarrollado por Kalpna AI. Convierte imagenes de paginas, ya sean fotografias o escaneos, con texto impreso o manuscrito, en texto plano, Markdown y una estructura por lineas que incluye una puntuacion de confianza (0-1) y una marca de escritura manual. El modelo esta disenado para ser ligero (menos de 400 MB) y ejecutarse en CPU, sin necesidad de GPU.

El modelo no se distribuye como pesos abiertos: el acceso se realiza unicamente a traves de la API de Kalpna (`POST https://api.kalpna.ai/v1/ocr/read`), con una clave gratuita que permite 50 paginas al dia y 10 peticiones por minuto. El repositorio de Hugging Face contiene la model card y un notebook de inicio rapido, pero no los pesos. La licencia es propietaria (`kalpna-api`), mientras que el codigo de ejemplo del repositorio es Apache-2.0.

Su relevancia actual radica en cubrir un nicho concreto: la digitalizacion de documentos en hindi, un idioma con menos cobertura en herramientas OCR genericas, con un coste de infraestructura minimo al no requerir GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (tamano del modelo inferior a 400 MB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos) |
| Idiomas soportados | hindi (devanagari) e ingles, incluido texto mixto en una misma linea |
| Licencia | `kalpna-api` (propietaria; pesos no distribuidos) |
| Formato de pesos | no disponible (acceso solo via API) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo, el numero de parametros, los datos de entrenamiento ni si se emplearon tecnicas de ajuste como RLHF o DPO. La model card solo indica que el modelo pesa menos de 400 MB y que funciona en CPU. Tampoco se detalla el pipeline de vision ni el mecanismo de deteccion de lineas y estimacion de confianza.

La unica referencia a evaluacion es que el equipo esta puntuando Lipi 1 sobre la parte hindi del dataset Sarvam Indic OCR Bench, comparandolo con motores OCR abiertos y usando el scorer del propio benchmark. Los resultados y el script de reproduccion quedan pendientes de publicacion.

## Capacidades

- OCR de texto impreso en hindi (devanagari) y en ingles.
- Reconocimiento de escritura manual en devanagari sobre paginas limpias.
- Lectura de lineas mixtas con palabras en hindi e ingles, nombres y numeros.
- Salida en texto plano, Markdown y estructura por lineas con confianza (0-1) y flag de escritura manual.
- Entrada en JPG, PNG, WEBP, TIFF o PDF de una pagina, hasta 20 MB por peticion.
- Procesamiento en CPU sin GPU, con latencia de ejemplo de 4210 ms por pagina.
- Gestion de errores estructurada: `quota_exceeded`, `rate_limited` (429), `file_too_large` (413), `unsupported_file` (415), `busy` (503).
- No soporta tablas como estructura de filas y columnas, ni maquetacion a varias columnas, ni otros alfabetos (urdu, tamil, bengali), ni texto rotado o de menos de ~20 px de altura, ni multiples paginas por peticion.

## Casos de uso

- Digitalizacion de archivos y circulares de oficina: el modelo convierte cartas y documentos administrativos en hindi a texto con confianza por linea, lo que permite priorizar la revision humana en las lineas de menor confianza.
- Procesamiento de formularios y notificaciones gubernamentales: extrae texto de formularios impresos en hindi y de lineas con nombres y numeros en ingles, util para pipelines de indexacion documental.
- Digitalizacion de libros y periodicos: maneja texto impreso en hindi de libros y prensa, incluidos escaneos antiguos o de baja calidad dentro de ciertos limites, para crear corpus buscables.
- Extraccion de texto de notas manuscritas: reconoce escritura manual en devanagari en paginas limpias, adecuado para digitalizar apuntes o registros manuscritos.
- OCR en entornos sin GPU: al ejecutarse en CPU y pesar menos de 400 MB, es viable en servidores modestos o entornos de borde donde no hay acelerador disponible.
- Revision asistida por confianza: el campo `confidence` por linea permite construir flujos donde solo las lineas por debajo de un umbral se envian a revision humana, reduciendo el coste de validacion.
- Integracion en aplicaciones web o moviles: la API REST con ejemplos en curl, Python y JavaScript facilita incorporar OCR de hindi en productos de gestion documental sin infraestructura propia de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que se esta evaluando sobre la parte hindi de Sarvam Indic OCR Bench, pero los resultados aun no aparecen.

## Requisitos de hardware

- El modelo se ejecuta en CPU, sin necesidad de GPU; no se publican requisitos de VRAM porque los pesos no se distribuyen.
- Tamano del modelo inferior a 400 MB, segun la model card.
- No se especifican GPU recomendadas ni opciones de despliegue local (vLLM, llama.cpp, Ollama, TGI no aplican al no haber pesos).
- Despliegue exclusivamente via API HTTP (`POST https://api.kalpna.ai/v1/ocr/read`).
- Latencia de ejemplo en la documentacion: 4210 ms por pagina.
- Limites del plan gratuito: 50 paginas al dia y 10 peticiones por minuto.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada. La model card indica que la comparacion con motores OCR abiertos sobre Sarvam Indic OCR Bench esta pendiente de publicacion, por lo que no es posible ofrecer una tabla con parametros, contexto, rendimiento y licencia frente a alternativas.

## Limitaciones y advertencias

- No reconoce tablas como estructura de filas y columnas: las celdas salen como lineas de texto.
- No maneja maquetacion a varias columnas; una pagina a dos columnas se lee cruzando ambas, por lo que hay que recortar las columnas antes.
- No soporta otros alfabetos distintos del devanagari y el latin (urdu, tamil, bengali, etc.).
- No lee texto rotado ni texto de menos de ~20 px de altura; hay que enderezar la pagina antes.
- Solo una pagina por peticion.
- Puede equivocarse con palabras raras, impresion descolorida y fuentes inusuales, y puede dar respuestas erroneas con alta confianza; se recomienda revisar manualmente cualquier dato que afecte a una persona (nombre, importe, fecha).
- Los pesos no se distribuyen: el uso esta sujeto a los terminos de la API de Kalpna, con licencia propietaria `kalpna-api`; el codigo de ejemplo es Apache-2.0.
- Uso previsto limitado a digitalizacion documental con revision humana; no debe emplearse para identificar personas ni para tomar decisiones sobre personas sin comprobacion humana.
- La API no almacena la imagen, pero registra hora de peticion, numero de paginas y estado para facturacion y proteccion contra abuso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kalpna-AI/lipi-1
- Playground en el navegador: https://huggingface.co/spaces/Kalpna-AI/lipi-1-playground
- Clave de API gratuita: https://kalpna.ai/dashboard/keys
- Documentacion de la API: https://kalpna.ai/developers
- Lista de modelos y limites: https://api.kalpna.ai/v1/models?task=ocr
- Notebook de inicio rapido: examples/quickstart.ipynb (en el repositorio)
- Dataset de evaluacion: https://huggingface.co/datasets/sarvamai/indic-ocr-bench
- Contacto: contact@kalpna.ai
