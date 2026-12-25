# hitakshiA/Milaan-Reader-7B

## Resumen
Milaan-Reader-7B es un modelo multimodal de tipo image-text-to-text derivado por ajuste fino (LoRA fusionado) de BharatGen Patram 1.5 7B, orientado a la lectura de numeros manuscritos en tablas de documentos. Lo desarrolla hitakshiA y su proposito principal es transcribir libros de mediciones de obra de construccion en India, donde un digito mal leido tiene consecuencias economicas directas en la liquidacion de contratistas.

El modelo recibe un fragmento de tabla (de tres a diez filas funciona mejor) o una celda aislada y devuelve las filas y celdas como HTML, o el numero tal y como aparece escrito. Mantiene las capacidades de Patram 1.5 sobre paginas impresas. Tiene 7,76 mil millones de parametros en 16 bits (15,5 GB en disco), y en las pruebas del autor consumio 16,7 GB de memoria grafica.

Es relevante porque combina un caso de uso muy concreto y de alto valor economico (cuadernos de obra manuscritos indios) con una licencia permisiva Apache 2.0 y un incremento medido del 18 al 28 por ciento en precision de numeros sueltos respecto al modelo base, segun los datos declarados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la de Patram 1.5 7B; multimodal image-text-to-text, transformers con custom_code) |
| Parametros totales | 7.760.786.896 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en 16 bits) |
| Idiomas soportados | ingles (en), hindi (hi), marati (mr); digitos latinos y devanagari |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 15,5 GB) |

## Arquitectura y entrenamiento
El modelo parte de BharatGen Patram 1.5 7B, un modelo abierto de BharatGen orientado a comprension de documentos, y se afinó mediante LoRA de rango 32 (85 millones de numeros, aproximadamente el 1,1 por ciento del tamano del modelo), que posteriormente se fusiono en los pesos finales. La entrada es una imagen de un fragmento de tabla o de una celda, junto con una instruccion textual, y la salida es HTML estructurado o el numero literal en la notacion original.

No esta disponible el numero de tokens de entrenamiento, la composicion del dataset de ajuste ni si se emplearon tecnicas de refuerzo como RLHF o DPO; la model card no lo indica. Si se detalla la metodologia de evaluacion: antes de la ultima ejecucion de entrenamiento se reservaron 41 paginas del conjunto UoS Data Rescue (incluyendo dos colecciones completas) que no se usaron en entrenamiento y se evaluaron una unica vez tras el entrenamiento. El ajuste se focaliza en preservar las capacidades previas de Patram sobre paginas impresas, algo que los datos de comparacion del autor corroboran con variaciones de menos de un punto en varios benchmarks de texto impreso.

## Capacidades
- Reconocimiento de numeros manuscritos o impresos en tablas, devolviendo el valor completo con parte decimal.
- Reconocimiento de fragmentos de tabla (3-10 filas) y conversion a HTML con filas y celdas estructuradas.
- Lectura de celdas individuales como numero literal tal y como aparece escrito.
- Comportamiento conversacional multi-turno (tag `conversational` en los metadatos).
- Capacidad de devolver la marca "?" o "unreadable" cuando la lectura no es fiable. El autor reporta una reduccion de 52 a 1 respuestas de este tipo sobre 575 numeros sueltos.
- Reconocimiento de digitos latinos y devanagari.
- Conservacion de capacidades de lectura de texto impreso heredadas de Patram (OHR-Bench 88,2 por ciento en paginas impresas).
- Soporte multilingue en ingles, hindi y marati en el conjunto de pruebas.

## Casos de uso
- Digitalizacion de cuadernos de mediciones de obra: el modelo lee las filas manuscritas de un pequin de obra y devuelve HTML con cantidades y longitudes, reduciendo el trabajo manual antes de facturar.
- Conciliacion de pagos a contratistas: a partir de las tablas transcritas, el equipo de obra puede validar cantidades y longitudes ejecutadas contra el contrato; un misread tiene impacto directo en dinero real.
- Procesamiento de registros historicos: lectura de libros meteorologicos escaneados de los siglos XIX y XX (conjunto UoS Data Rescue) para construir bases de datos historicas; este caso se valido con 93,4 por ciento de precision en numeros sueltos.
- Extraccion de campos en documentos comerciales hindis: transcripcion de valores en digitos devanagari y latinos para digitalizar facturas y albaranes; en hindi con digitos devanagari el modelo reporta 70,9 por ciento frente al 65,1 por ciento del base.
- Integracion con sistemas de gestion documental: la salida HTML permite parsear a JSON con BeautifulSoup/pandas y volcar resultados a un ERP o base de datos.
- Revision asistida de paginas de facturas y recibos: dado que el modelo devuelve "?" cuando no se fia de la lectura, se puede usar como filtro que marca celdas para revision humana.
- Entrenamiento de clasificadores de tablas derivados: los datos de transcripcion producidos pueden usarse como conjunto etiquetado para modelos mas pequenos especializados en tablas manuscritas.

## Benchmarks y rendimiento

Los valores siguientes proceden al pie de la letra de la model-index y de la model card del autor; estan marcados como no verificados (`verified: false`).

Conjunto abierto UoS Data Rescue (41 paginas reservadas antes del ultimo entrenamiento, no usadas para entrenar):

| Tarea | Patram 1.5 | Milaan Reader 7B |
|---|---:|---:|
| 575 numeros sueltos, numero completo correcto | 70,4 % | 93,4 % |
| de ellos, 132 de las dos colecciones reservadas completas | 65,9 % | 94,7 % |
| digitos correctos (punto decimal ignorado) | 87,8 % | 95,7 % |
| respuestas "?" o "unreadable" | 52 | 1 |
| 260 fragmentos de tabla, 3.054 cifras: cifras encontradas | 90,5 % | 94,0 % |
| cifras erroneas o ausentes | 452 | 199 |
| fragmentos devueltos como tabla con filas | 39 | 260 |

Libros de obra reales (proyecto de construccion indio privado, nunca usado en entrenamiento, aunque fue inspeccionado durante seleccion de ajustes):

| 1.040 celdas cada uno | Patram 1.5 | Milaan Reader 7B |
|---|---:|---:|
| Longitudes correctas | 74,8 % | 86,9 % |
| Cantidades correctas | 66,3 % | 80,8 % |
| Numeros de tuberia correctos | 89,0 % | 87,5 % |

Regresion / capacidades heredadas:

| Tarea | Patram 1.5 | Milaan Reader 7B |
|---|---:|---:|
| Palabras en ingles, Sarvam Indic OCR Bench (299 imagenes) | 95,3 % | 95,9 % |
| Palabras en hindi, mismo benchmark (228 imagenes) | 75,6 % | 74,2 % |
| Palabras en marati, mismo benchmark (300 imagenes) | 74,0 % | 73,3 % |
| Documentos comerciales en hindi, valores en digitos devanagari (842) | 65,1 % | 70,9 % |
| Documentos comerciales en hindi, valores en digitos latinos (1.455) | 84,4 % | 81,5 % |
| Paginas impresas, palabras, OHR-Bench (199 paginas) | 88,0 % | 88,2 % |
| Paginas completas de facturas y libros de obra reales, una instruccion (2.263 cifras) | 83,0 % | 81,1 % |

Nota del autor: aproximadamente dos tercios de la mejora en numeros sueltos se achaca a la coma decimal (Patram a menudo la omite o escribe "?"); el resto a los digitos.

## Requisitos de hardware
- VRAM estimada para inferencia: en la prueba del autor, 16,7 GB en 16 bits (15,5 GB de pesos en disco). No se publican medidas para cuantizaciones de 8, 4 o inferiores.
- GPU recomendadas: el repositorio no aporta una tabla de GPU; por los requisitos de memoria observados, se necesitan al menos 20 GB de VRAM para ejecutar en 16 bits con holgura (por ejemplo A100, H100, o GPUs consumer de la serie RTX 4090 con 24 GB).
- Cabe en GPU consumer solo en tarjetas de 24 GB o superiores en 16 bits; para tarjetas de 12-16 GB seria necesaria cuantizacion, y el autor no publica pesos cuantizados.
- Opciones de despliegue: transformers con `trust_remote_code=True` (el modelo lleva `custom_code` y `library_name: transformers`, por lo que hay que permitir codigo personalizado al cargarlo). No se documentan opciones como vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Notas de rendimiento |
|---|---:|---|---|---|---|
| Milaan-Reader-7B | 7,76 B | no disponible | Tablas manuscritas, documentos indios | apache-2.0 | 93,4 % numeros sueltos (UoS Data Rescue, datos del autor) |
| BharatGen Patram 1.5 7B | ~7 B (heredado) | no disponible | Documentos impresos y manuscritos en general | no disponible | 70,4 % numeros sueltos, 83,0 % facturas completas |
| Milaan-Reader-7B-LoRA | LoRA rango 32 (341 MB) | no disponible | Adaptador de bajo rango sobre Patram 1.5 7B | apache-2.0 (mismo que el base) | Mismos pesos efectivos, cargado via adaptador |

No se dispone de datos de modelos de OCR de terceros comparables en la informacion proporcionada; la unica referencia directa es el modelo base Patram 1.5 7B.

## Limitaciones y advertencias
- Los resultados de benchmarks estan marcados como no verificados por el autor (`verified: false`); hay que tratarlos como declaraciones del propio publicador.
- Las cifras de libros de obra reales son privadas y, segun la model card, las paginas se inspeccionaron durante la eleccion de ajustes, por lo que no constituyen una prueba ciega.
- Se observa una caida de aproximadamente un punto en palabras en hindi y marati y de mas de dos puntos en valores latinos de documentos comerciales en hindi (84,4 a 81,5 por ciento).
- No se documentan sesgos, contexto maximo ni capacidad de lectura de otros idiomas fuera de ingles, hindi y marati.
- La carga requiere `trust_remote_code=True` por tratarse de codigo personalizado; conviene revisar el codigo antes de desplegar en produccion.
- Aunque la licencia es Apache 2.0, el uso comercial queda sujeto a la verificacion independiente del rendimiento y a las limitaciones de exactitud en tablas manuscritas, donde el autor solo recomienda fragmentos de 3 a 10 filas.
- No se han publicado pesos cuantizados ni recetas de despliegue optimizado (vLLM, TGI, llama.cpp), lo que recae sobre el integrador.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/hitakshiA/Milaan-Reader-7B
- Adaptador LoRA: https://huggingface.co/hitakshiA/Milaan-Reader-7B-LoRA
- Modelo base Patram 1.5 7B: https://huggingface.co/bharatgenai/Patram1.5-7B
- Demo (Milaan Finder): https://huggingface.co/hitakshiA/Milaan-Finder
- Aplicacion web del autor: https://milanpatram.vercel.app/
- Metodologia de investigacion: https://milanpatram.vercel.app/#/research
- Dataset UoS Data Rescue: https://zenodo.org/records/15730546
- Benchmark Sarvam Indic OCR Bench: https://huggingface.co/datasets/sarvamai/indic-ocr-bench
