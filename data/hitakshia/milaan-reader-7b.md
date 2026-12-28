# hitakshiA/Milaan-Reader-7B

## Resumen

Milaan-Reader-7B es un modelo multimodal de tipo image-text-to-text especializado en la lectura de tablas manuscritas de números y en el reconocimiento de documentos, desarrollado por hitakshiA como ajuste fino (finetune) del modelo base bharatgenai/Patram1.5-7B. Resuelve un problema muy concreto: extraer cifras manuscritas de tablas rayadas —libros de medición de obra, registros, albaranes— y devolverlas como una tabla estructurada en HTML, donde un solo dígito mal leído altera lo que se paga.

El modelo cuenta con 7.760.786.896 parámetros en pesos completos (16 bits, aproximadamente 15,5 GB en disco) y mantiene las capacidades de Patram sobre páginas impresas. Está afinado con un LoRA de rango 32 (unos 85 millones de parámetros, el 1,1 % del total) ya fusionado en los pesos. Soporta inglés, hindi y marati, con dígitos en escritura latina y devanagari, y se distribuye bajo licencia Apache 2.0.

Su relevancia ahora es práctica: el autor publica resultados comparativos frente al modelo base sobre un conjunto de prueba abierto (UoS Data Rescue) y sobre un libro de medición real del Nashik Municipal Corporation, con mejoras notables en números sueltos manuscritos (93,4 % frente a 70,4 % de precisión en número completo). Además ofrece variantes cuantizadas (FP8 de 9 GB y 4 bits de 5,9 GB) y solo LoRA de 341 MB, lo que facilita su despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal image-text-to-text (transformers, custom_code), basada en Patram 1.5 7B |
| Parametros totales | 7.760.786.896 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 16 bits; FP8 (copia de 9 GB); 4 bits W4A16 (copia de 5,9 GB); LoRA (341 MB) |
| Idiomas soportados | Ingles, hindi y marati (dígitos latinos y devanagari) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 15,5 GB), con variantes FP8, W4A16 y LoRA |
| Pipeline | image-text-to-text |
| Modelo base | bharatgenai/Patram1.5-7B |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del transformador ni el número de tokens de entrenamiento del modelo base. Lo que sí se documenta es el procedimiento de ajuste: un LoRA de rango 32 con aproximadamente 85 millones de parámetros (1,1 % del tamaño total) fusionado en los pesos del modelo base Patram 1.5 7B. No se mencionan datos del dataset de ajuste fino, composición de datos ni si se aplicó RLHF o DPO.

Para evaluar el modelo, el autor reservó 41 páginas del conjunto UoS Data Rescue (incluidas dos colecciones completas) antes de la última ejecución de entrenamiento y las puntuó una sola vez después, entregando a ambos modelos las mismas imágenes e instrucciones. El modelo está diseñado para recibir como entrada un fragmento de tabla (de tres a diez filas, según se indica como rango óptimo) o una sola celda, y devolver las filas y celdas en HTML o el número tal como aparece escrito.

## Capacidades

- Lectura de números manuscritos: devuelve el número completo tal como está escrito, reconociendo dígitos latinos y devanagari.
- Extracción de tablas manuscritas: convierte fragmentos de tabla rayada en tablas HTML con filas y celdas estructuradas.
- Reconocimiento de documentos impresos: conserva las capacidades de Patram 1.5 sobre páginas impresas.
- Multilingüe: inglés, hindi y marati.
- Señalización de ilegibilidad: el modelo puede responder con "?" o "unreadable" cuando no puede leer un valor (en el conjunto de prueba lo hizo en 1 de 575 números, frente a 52 del modelo base).
- Procesamiento de páginas completas de facturas y libros de obra con una única instrucción por página (según el apartado de comprobación de olvido de la model card).
- Pipeline image-text-to-text con transformers y código personalizado (custom_code).

## Casos de uso

- Digitalización de libros de medición de obra: se introduce un fragmento de la tabla manuscrita (3-10 filas) y el modelo devuelve los valores en HTML estructurado; está pensado para documentos constructivos donde un error de dígito afecta a un pago.
- Registros y albaranes: extracción de cantidades escritas a mano en registros y notas de entrega de mercancías, convirtiéndolas en filas explícitas de una tabla.
- Archivos históricos meteorológicos: lectura de libros de observaciones manuscritos de los siglos XIX y XX (como los del conjunto UoS Data Rescue) para su digitalización.
- Procesamiento de valores en documentos comerciales en hindi: lectura de cifras en dígitos devanagari (70,9 % de acierto frente a 65,1 % del modelo base) para documentos de contabilidad en ese idioma.
- Extracción celda a celda: cuando la tabla no cabe o es muy irregular, el modelo admite una única celda como entrada y devuelve el número escrito, útil para auditorías manuales asistidas.
- OCR general de documentos mixtos: conserva el rendimiento del modelo base en palabras en inglés (95,9 % en Sarvam Indic OCR Bench) y en páginas impresas ordinarias (88,2 % en OHR-Bench), por lo que puede integrarse en pipelines de OCR de documentos.
- Detección de campos ilegibles: la capacidad de devolver "?" o "unreadable" permite marcar celdas como revisión manual en lugar de inventar valores.

## Benchmarks y rendimiento

Resultados declarados por el autor (verified: false):

### Conjunto abierto UoS Data Rescue (páginas reservadas fuera del entrenamiento)

| Metrica | Patram 1.5 | Milaan Reader 7B |
|---|---:|---:|
| 575 numeros sueltos, numero completo correcto | 70,4 % (66,6-74,0) | **93,4 %** (91,1-95,1) |
| de ellos, 132 de las dos colecciones reservadas completas | 65,9 % | **94,7 %** |
| digitos correctos (ignorando el punto decimal) | 87,8 % | **95,7 %** |
| respuestas con "?" o "unreadable" | 52 | **1** |
| 260 fragmentos de tabla (3.054 cifras): cifras encontradas | 90,5 % | **94,0 %** |
| cifras erroneas o ausentes de la pagina | 452 | **199** |
| fragmentos devueltos como tabla con filas | 39 | **260** |

El autor indica que la mejora en números sueltos es de 18 a 28 puntos al remuestrear páginas completas, y que cerca de dos tercios de esa mejora proviene de puntos decimales que Patram omite o marca con "?", y el resto de los dígitos. La coma decimal cuenta como correcta para ambos modelos.

### Libro de medición real (42 páginas manuscritas del Nashik Municipal Corporation, 1.040 celdas cada una)

| Metrica | Patram 1.5 | Milaan Reader 7B |
|---|---:|---:|
| Longitudes correctas | 74,8 % (72,1-77,4) | **86,9 %** (84,7-88,8) |
| Cantidades correctas | 66,3 % (63,4-69,2) | **80,8 %** (78,3-83,0) |
| Números de tubo correctos | **89,0 %** (87,0-90,8) | 87,5 % (85,4-89,4) |

Nota del autor: este conjunto no es ciego, ya que se inspeccionaron las páginas para elegir ajustes.

### Comprobación de olvido de capacidades

| Metrica | Patram 1.5 | Milaan Reader 7B |
|---|---:|---:|
| Palabras en ingles, Sarvam Indic OCR Bench (299 imagenes) | 95,3 % | **95,9 %** |
| Palabras en hindi, mismo benchmark (228 imagenes) | **75,6 %** | 74,2 % |
| Palabras en marati, mismo benchmark (300 imagenes) | **74,0 %** | 73,3 % |
| Documentos comerciales en hindi, valores en digitos devanagari (842) | 65,1 % | **70,9 %** |
| Documentos comerciales en hindi, valores en digitos latinos (1.455) | **84,4 %** | 81,5 % |
| Paginas impresas ordinarias, palabras, OHR-Bench (199 paginas) | 88,0 % | 88,2 % |

## Requisitos de hardware

- VRAM estimada: unos 16,7 GB de memoria gráfica en la prueba del autor para los pesos en 16 bits; alrededor de 9 GB para la copia FP8 y de 5,9 GB para la copia 4 bits W4A16.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; por tamaño, una GPU con 24 GB o más (por ejemplo, clase RTX 4090) puede alojar los pesos de 16 bits, mientras que las variantes FP8 y 4 bits caben en GPUs de gama inferior.
- Uso en GPU de consumo: la variante de 4 bits (5,9 GB) es la opción indicada para hardware con recursos limitados; no se dan detalles de pruebas en GPU concretas.
- Opciones de despliegue: transformers (con custom_code); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Existe además una variante solo LoRA de 341 MB, útil para aplicar el ajuste sobre el modelo base sin almacenar los pesos completos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Datos de rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Milaan-Reader-7B | 7.760.786.896 | No disponible | 93,4 % números sueltos; 94,0 % cifras de tabla | Apache 2.0 | Hugging Face, 147 descargas |
| bharatgenai/Patram1.5-7B | No disponible en la informacion | No disponible | 70,4 % números sueltos; 90,5 % cifras de tabla | No disponible en la informacion | Hugging Face (modelo base) |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El conjunto de prueba del libro de medición real no es ciego: las páginas se inspeccionaron para elegir ajustes de inferencia.
- Los resultados de benchmarks están marcados como no verificados en la model card.
- El autor recomienda fragmentos de tabla de tres a diez filas; el comportamiento fuera de ese rango no está documentado.
- Ligera pérdida de rendimiento frente al modelo base en algunos idiomas y tipologías: palabras en hindi (74,2 % frente a 75,6 %), marati (73,3 % frente a 74,0 %) y valores en hindi con dígitos latinos (81,5 % frente a 84,4 %).
- El número de tubo en el libro de medición real empeora ligeramente (87,5 % frente a 89,0 %).
- No se documentan sesgos conocidos ni riesgos de alucinación específicos.
- La longitud de contexto y la composición del entrenamiento no están disponibles, lo que limita la evaluación de usos fuera del OCR de tablas.
- Licencia Apache 2.0: permite uso comercial, pero el conjunto de prueba del Nashik Municipal Corporation procede de una web con restricciones de uso no comercial con atribución, por lo que su uso como datos de entrenamiento o evaluación comercial debería revisarse.
- Requiere procesamiento de imágenes y custom_code, lo que añade complejidad de integración frente a modelos solo de texto.

## Enlaces

- Hugging Face: https://huggingface.co/hitakshiA/Milaan-Reader-7B
- Demo: https://milanpatram.vercel.app/
- Metodología: https://milanpatram.vercel.app/#/research
- Copia FP8 (9 GB): https://huggingface.co/hitakshiA/Milaan-Reader-7B-FP8
- Copia 4 bits (5,9 GB): https://huggingface.co/hitakshiA/Milaan-Reader-7B-W4A16
- Solo LoRA (341 MB): https://huggingface.co/hitakshiA/Milaan-Reader-7B-LoRA
- Milaan Finder: https://huggingface.co/hitakshiA/Milaan-Finder
- Modelo base: https://huggingface.co/bharatgenai/Patram1.5-7B
- Conjunto UoS Data Rescue: https://zenodo.org/records/15730546
- Sarvam Indic OCR Bench: https://huggingface.co/datasets/sarvamai/indic-ocr-bench
- Nashik Municipal Corporation: https://nmc.gov.in/
