# EsraSaglam/OngunOCRv2

## Resumen

OngunOCRv2 es un modelo de OCR para turco desarrollado por el usuario EsraSaglam, especializado en la conversion de documentos (PDF e imagenes) a Markdown. Se trata de un ajuste fino sobre PaddleOCR-VL 1.8, orientado especificamente al reconocimiento de texto, tablas y formulas en documentos en turco. El modelo resuelve el problema del OCR de produccion en turco, un idioma con caracteres diacriticos (ç, ğ, ı, ö, ş, ü) que suelen degradar la precision de los sistemas genericos.

El repositorio incluye tanto los pesos del modelo (bajo el nombre interno de desarrollo `ongunv2-2`) como un paquete Python denominado `ongunocr/` que ejecuta el modelo y aplica una capa de controles posteriores: deteccion de paginas vacias, correccion de bucles, verificacion de tablas y correccion ortografica mediante Tesseract en turco. Este diseno de doble lector (modelo principal mas un segundo modelo de la version anterior) permite mejorar la precision a costa de tiempo de computo adicional.

Es relevante ahora porque la modelacion de documentos turcos con tablas y formulas matematicas tiene pocas alternativas open source especificas, y porque el autor publica resultados comparativos frente a su version anterior (OngunOCR v9.2) en benchmarks propios y publicos como OCRTurk. El repositorio, sin embargo, no tiene descargas ni likes registrados y carece de licencia explicitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ajuste fino de PaddleOCR-VL 1.8 (arquitectura base no detallada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr) |
| Licencia | no disponible |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de PaddleOCR-VL 1.8, tal como indica la model card y la etiqueta `paddleocr-vl`. La model card no proporciona detalles sobre la arquitectura interna del modelo base, el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF, DPO o alguna tecnica de alineacion.

La innovacion principal documentada no esta en el modelo en si, sino en la capa de controles que lo acompana en el paquete `ongunocr/`. Esta capa incorpora un segundo lector modelo (la version anterior, `EsraSaglam/paddleocr-vl-1.8-tr-ongunv2`) que se descarga automaticamente y se emplea en los modos `hizli` y `tam`. Los controles incluyen deteccion de paginas vacias, gestion de bucles cuando una tabla sin filas vacias alcanza el limite de tokens, comparacion de tablas contra Tesseract, correccion de palabras no presentes en el diccionario y limpieza de espaciado en formulas. El autor indica que los controles no estan dentro de los pesos: si el modelo se carga con otro programa, los controles no se ejecutan.

## Capacidades

- Conversion de documentos PDF e imagenes a Markdown, a partir de un PDF, una imagen o una carpeta completa.
- Reconocimiento de texto en turco con manejo de caracteres diacriticos del idioma.
- Extraccion de tablas y comparacion de cifras y filas frente a Tesseract.
- Procesamiento de formulas matematicas, incluyendo numeracion de ecuaciones y limpieza de espaciado.
- Modos de operacion configurables: `hizli` (segundo modelo solo en paginas sospechosas), `tam` (doble lectura de todas las paginas) y `tek` (sin segundo modelo).
- Opciones de filtrado: inclusion o exclusion de numeros de pagina (`sayfa_no`) y de tipos de bloque no deseados (`haric`).
- Reanudacion de trabajos interrumpidos al relanzar con la misma carpeta de salida.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Digitalizacion de archivos turcos historicos o administrativos: el modelo convierte PDFs escaneados a Markdown hasta 25 paginas seleccionadas (por ejemplo, las paginas 113-125 y 169 del ejemplo de la model card) y produce un archivo Markdown combinado mas archivos por pagina.
- Extraccion de tablas de informes financieros o tecnicos turcos: la comparacion con Tesseract en la capa de controles detecta discrepancias numericas y de filas, lo que resulta util en documentos donde las cifras deben ser fiables.
- Conversion de articulos academicos en turco con formulas: el modelo reconoce formulas matematicas y la capa de controles escribe las ecuaciones y su numeracion, facilitando la reutilizacion del contenido en LaTeX o Markdown.
- Auditoria de calidad OCR en pipelines de produccion: el paquete genera `kontrol_raporu.csv`, `sayfa_durumu.csv` y `kelime_skorlari.csv`, que permiten identificar las paginas y palabras con confianza inferior al 98% para revision manual.
- Procesamiento por lotes en entornos GPU alquiladas (Kaggle, RunPod): el autor indica que requiere Linux y NVIDIA GPU y no funciona en Mac, por lo que encaja en flujos de trabajo con GPU remotas.
- Revision de contratos o documentos legales turcos: el filtrado de tipos de bloque (`haric`) permite excluir imagenes o encabezados y conservar solo el texto relevante en Markdown.
- Reanudacion de procesos largos de OCR: si un lote se interrumpe, basta con relanzar con la misma carpeta de salida para continuar desde el punto previo, lo que es practico en colecciones extensas de documentos.

## Benchmarks y rendimiento

Resultados publicados por el autor (Kaggle, T4 x2, 31 de diciembre de 2026). En TOB, la flecha hacia arriba indica que un valor mayor es mejor; en OCRTurk y CER, que un valor menor es mejor.

| Metrica | OngunOCRv2 (con controles) | Modelo solo | OngunOCR v9.2 |
|---|---|---|---|
| TOB | 90,8 | 90,0 (90,5 con numeracion de ecuaciones) | 81,2 |
| TOB texto | 91,2 | 90,6 | 78,3 |
| TOB tabla | 83,1 | 82,8 | 69,3 |
| TOB formula | 98,2 | 98,2 | 96,1 |
| OCRTurk texto NED | 0,037 | 0,040 | 0,045 |
| OCRTurk tabla TEDS | 0,781 | 0,779 | 0,727 |
| OCRTurk formula CDM | 0,849 | 0,849 | 0,857 |
| CER sintetico turco | 0,040 | 0,040 | 0,055 |

El autor aclara que la primera columna corresponde a un pipeline, no a un modelo aislado, ya que usa el segundo lector y Tesseract. Senala tambien que aproximadamente la mitad de la ganancia de 0,3 puntos en TOB y casi toda la ganancia en OCRTurk provienen del formato de escritura alrededor de las formulas, y el resto de las correcciones de letras, tablas y bucles. La regla de correccion de letras se desarrollo observando tambien las salidas de TOB y OCRTurk, lo que introduce un posible sesgo de ajuste. Los puntajes se obtuvieron en modo `hizli`: en TOB, 45 de las 488 paginas se leyeron una segunda vez.

## Requisitos de hardware

- Requiere Linux y NVIDIA GPU; el autor indica explicitamente que no funciona en Mac.
- Los resultados se midieron en Kaggle con 2 GPU T4, lo que sugiere que el despliegue esta pensado para GPU de consumo o de gama media en la nube.
- VRAM estimada: no disponible.
- GPU recomendadas: no disponible (solo hay evidencia de ejecucion en T4 x2).
- Capacidad en GPU de consumo: no se documenta, aunque el uso de T4 sugiere que podria caber en GPU de gama media; no hay datos confirmados.
- Opciones de despliegue: paquete `ongunocr` con PaddleOCR 3.8.0 y Tesseract en turco, instalable con `ongunocr.kur()` o `python -m ongunocr kur`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El modo `tam` aproximadamente duplica el tiempo de ejecucion respecto a `hizli`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento TOB | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OngunOCRv2 | no disponible | no disponible | 90,8 con controles / 90,0 solo | no disponible | Hugging Face, 0 descargas, 0 likes |
| OngunOCR v9.2 | no disponible | no disponible | 81,2 | no disponible | version anterior del mismo autor |
| PaddleOCR-VL 1.8 (base) | no disponible | no disponible | no disponible | no disponible | base del ajuste fino |
| `EsraSaglam/paddleocr-vl-1.8-tr-ongunv2` | no disponible | no disponible | no disponible | no disponible | segundo lector usado por el paquete |

No se dispone de comparativas frente a modelos OCR genericos como Tesseract o modelos VLM de proposito general en los datos proporcionados.

## Limitaciones y advertencias

- En escaneos borrosos las cifras de las tablas pueden leerse incorrectamente y los controles no detectan la mayoria de estos errores.
- Pueden producirse errores en formulas complejas; las formulas no se verifican.
- El modelo a veces convierte ortografia antigua turca a la ortografia moderna, lo que puede alterar documentos historicos.
- Los controles dependen de funciones internas de PaddleX 3.8.0; si cambia la version, el control de bucles puede fallar, aunque el paquete muestra un aviso.
- El segundo lector se descarga automaticamente desde `EsraSaglam/paddleocr-vl-1.8-tr-ongunv2`; si ese repositorio se elimina, solo funciona el modo `tek` (sin correcciones de letras ni tablas).
- La licencia no esta disponible: no se puede confirmar el uso comercial sin consultar al autor.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion externa de la comunidad.
- No se documentan parametros, contexto ni formato de pesos, lo que dificulta estimar requisitos de hardware.
- La regla de correccion de letras se desarrollo mirando salidas de los benchmarks, lo que puede inflar los resultados publicados.
- No funciona en Mac; requiere Linux con GPU NVIDIA.

## Enlaces

- Hugging Face: https://huggingface.co/EsraSaglam/OngunOCRv2
- Modelo segundo lector: https://huggingface.co/EsraSaglam/paddleocr-vl-1.8-tr-ongunv2
