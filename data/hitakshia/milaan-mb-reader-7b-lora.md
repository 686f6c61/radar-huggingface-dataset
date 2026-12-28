# hitakshiA/milaan-mb-reader-7b-lora

## Resumen

Milaan MB Reader 7B LoRA es un adaptador LoRA de rango 32 publicado por hitakshiA sobre el modelo multimodal BharatGen Patram 1.5 7B, orientado a la lectura de tablas pautadas rellenadas a mano (libros de medidas, registros de obra) y a OCR de documentos manuscritos e impresos. El repositorio no contiene los pesos base: almacena únicamente los adaptadores de cuatro ejecuciones de entrenamiento (`r1` a `r4`) que se aplican sobre el modelo original, disponible en la página de Patram 1.5 7B.

El problema que aborda es la extracción fiable de cifras manuscritas en celdas de tablas (longitudes, cantidades y números de tubería), una tarea donde los modelos generalistas cometen errores de lectura con impacto económico directo. Sobre un conjunto de prueba privado de un emplazamiento real, la ejecución recomendada (`r4`) mejora la precisión del modelo base en longitudes (86,9% frente a 74,8%) y cantidades (80,8% frente a 66,3%), a cambio de un ligero retroceso en números de tubería (87,5% frente a 89,0%).

Es relevante ahora porque demuestra un patrón de adaptación eficiente (LoRA sobre modelo multimodal con torre de visión congelada o parcialmente entrenada) para dominios muy verticales, con datos sintéticos y de dominio público, y porque preserva el rendimiento del modelo base en páginas impresas ordinarias (88,2% frente a 88,0% en OHR-Bench) y en inglés, hindi y maratí.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 32) sobre modelo multimodal base BharatGen Patram 1.5 7B; el adaptador cubre el modelo de texto y la torre de visión |
| Parametros totales | 7B en el modelo base (el repositorio solo contiene los adaptadores LoRA, 1,5 GB) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (al ser safetensors de PEFT, admite las cuantizaciones del modelo base, no documentadas aqui) |
| Idiomas soportados | Ingles, hindi y marati (en, hi, mr) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors con adaptadores PEFT/LoRA (libreria `peft`); requiere cargar los pesos base de `bharatgenai/Patram1.5-7B` |

## Arquitectura y entrenamiento

El repositorio contiene un LoRA de rango 32 aplicado simultaneamente al modelo de texto y a la torre de visión de Patram 1.5 7B. Se publican cuatro ejecuciones encadenadas, cada una partiendo de la anterior: `r1` (primera ejecucion), `r2` (paginas mas dificiles, paso 800), `r3` (paginas completas sin lineas de fila, 2.600 pasos) y `r4` (manuscrito antiguo real, marati e hindi, 3.000 pasos), que es la version recomendada. Los pesos base no se incluyen en el repositorio.

Los datos de entrenamiento son mayoritariamente sinteticos: tablas de libros de medidas generadas con digitos NIST SD 19 (dominio publico), UCI pen digits (CC BY 4.0) y fuentes tipograficas manuscritas abiertas; 262 paginas impresas ordinarias de DocLayNet (CDLA-Permissive 1.0) para evitar degradacion en lectura general; y, a partir de `r4`, tablas manuscritas de libros meteorologicos de los siglos XIX y XX de UoS Data Rescue (CC BY 4.0), junto con paginas y articulos ficticios en marati e hindi elaborados con digitos devanagari de UCI (CC BY 4.0) y frases de Common Voice (CC0). No se empleo ningun libro de medidas real ni paginas de test de benchmarks en el entrenamiento. No se documenta el uso de RLHF o DPO.

## Capacidades

- Extraccion de campos numericos (longitudes, cantidades, numeros de tuberia) de celdas manuscritas en tablas pautadas.
- OCR de documentos impresos ordinarios y de documentos manuscritos historicos (libros meteorologicos de los siglos XIX y XX).
- Capacidad multimodal: el adaptador modifica tambien la torre de vision para procesar imagenes de paginas.
- Soporte multilingue en ingles, hindi y marati, incluyendo digitos devanagari.
- Lectura de paginas completas sin lineas de fila (entrenado en `r3` y `r4`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento extendido.

## Casos de uso

- Digitalizacion de libros de medidas en obra civil: el adaptador permite extraer longitudes y cantidades de tablas manuscritas con una fiabilidad del 86,9% y 80,8% respectivamente, reduciendo la revision manual a las celdas de menor confianza.
- Procesado de registros y actas manuscritas de instalaciones (numeros de tuberia y trazabilidad): util para pasar al digital registros de campo donde los numeros de tuberia son el campo critico (87,5% de acierto).
- Archivo historico de libros meteorologicos: los modelos `r4` incorporan entrenamiento con tablas manuscritas de los siglos XIX y XX de UoS Data Rescue, lo que permite transcribir series climaticas antiguas a formatos estructurados.
- Extraccion de formularios en marati e hindi: soporte de digitos devanagari y frases reales de Common Voice, adecuado para administraciones y organismos que digitalizan registros en esas lenguas.
- Digitalizacion documental general con preprocesado OCR: al conservar el 88,2% de palabras correctas en OHR-Bench frente al 88,0% del base, el adaptador puede integrarse en pipelines de OCR sin degradar la lectura de texto impreso.
- Automatizacion con verificacion humana en lazo: el autor recomienda explicitamente no tomar decisiones economicas basadas solo en la lectura, por lo que encaja en flujos de borrador con revision posterior (comprobacion de sumas o validacion por una persona).

## Benchmarks y rendimiento

Resultados del autor sobre celdas manuscritas reales (paginas de test privadas de un emplazamiento; no son una prueba ciega):

| Version | Longitudes correctas | Cantidades correctas | Numeros de tuberia correctos |
|---|---|---|---|
| Patram 1.5 sin ajustar | 74,8% | 66,3% | 89,0% |
| r1 | 81,0% | 73,3% | 88,4% |
| r2 | 87,2% | 79,1% | 83,3% |
| r3 | 88,4% | 80,1% | 83,9% |
| r4 | 86,9% | 80,8% | 87,5% |

Paginas impresas ordinarias (OHR-Bench, 199 paginas, palabras correctas): base 88,0%, r3 88,5%, r4 88,2%.

Otras lenguas (Sarvam Indic OCR Bench, palabras correctas):

| Version | Ingles | Hindi | Marati |
|---|---|---|---|
| Patram 1.5 sin ajustar | 95,3% | 75,6% | 74,0% |
| r3 | 95,3% | 72,4% | 70,7% |
| r4 | 95,9% | 74,2% | 73,3% |

## Requisitos de hardware

- El repositorio contiene solo adaptadores LoRA (1,5 GB); el peso real de inferencia corresponde a Patram 1.5 7B (aproximadamente 14 GB en fp16/bf16, no confirmado en la informacion disponible).
- VRAM estimada para el modelo base: no disponible en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: carga mediante la libreria `peft` (adaptador PEFT sobre los pesos base de BharatGen); no se documentan soportes para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| hitakshiA/milaan-mb-reader-7b-lora (este) | 7B base + LoRA rango 32 | No disponible | Apache 2.0 | Solo adaptadores, cuatro ejecuciones (`r1`-`r4`) |
| bharatgenai/Patram1.5-7B | 7B | No disponible | No disponible | Modelo base multimodal; 74,8% en longitudes y 66,3% en cantidades frente a 86,9% y 80,8% de `r4` |
| hitakshiA/Milaan-Reader-7B | 7B | No disponible | No disponible | Version fusionada (run 4); el autor la recomienda para uso directo |
| hitakshiA/Milaan-Reader-7B-LoRA | 7B base + LoRA | No disponible | No disponible | LoRA aislado del run 4 |

No se dispone de comparativa frente a otros modelos de OCR manuscrito (como Donut o modelos OCR generalistas) en la informacion proporcionada.

## Limitaciones y advertencias

- Todas las versiones ajustadas leen numeros de tuberia un poco peor que el modelo base (87,5% frente a 89,0% en `r4`).
- Persiste el error de confundir algunos 7 con 1.
- Los resultados provienen de paginas vistas mientras se elegian configuraciones: no es una prueba ciega y las paginas de test no se comparten.
- No se uso ningun libro de medidas real en el entrenamiento; la generalizacion a otros emplazamientos o formatos no esta verificada.
- El autor advierte de que no deben tomarse decisiones economicas basadas solo en la lectura: hay que comprobar las sumas o consultar a una persona.
- `r3` degrada significativamente el hindi (72,4% frente a 75,6% del base) y el marati (70,7% frente a 74,0%); no debe usarse si estos idiomas importan.
- El adaptador no ha sido revisado ni respaldado por BharatGen; es una version propia del autor.
- Descargas y likes en el momento del analisis: 0 y 0, lo que indica un proyecto muy reciente (creado el 24 de diciembre de 2026) y sin validacion de la comunidad.
- El repositorio no incluye los pesos base: es necesario descargar `bharatgenai/Patram1.5-7B` por separado.
- No hay informacion sobre sesgos, longitud de contexto ni restricciones adicionales de uso comercial mas alla de la licencia Apache 2.0.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/hitakshiA/milaan-mb-reader-7b-lora
- Modelo fusionado recomendado: https://huggingface.co/hitakshiA/Milaan-Reader-7B
- LoRA aislado del run 4: https://huggingface.co/hitakshiA/Milaan-Reader-7B-LoRA
- Modelo base: https://huggingface.co/bharatgenai/Patram1.5-7B
- Conjunto NIST SD 19: no disponible en la informacion proporcionada
- Conjunto UCI Pen Digits: no disponible en la informacion proporcionada
- DocLayNet: no disponible en la informacion proporcionada
- UoS Data Rescue: no disponible en la informacion proporcionada
- OHR-Bench y Sarvam Indic OCR Bench: no disponible en la informacion proporcionada
