# 1bit-MONSTER/ZAYA1-8B-GGUF

## Resumen

ZAYA1-8B-GGUF es la conversión a formato GGUF del modelo ZAYA1-8B de Zyphra, realizada de forma independiente por el usuario 1bit-MONSTER como parte del proyecto 1bit engine. El modelo base tiene 8.840.233.464 parámetros (aproximadamente 8,84 mil millones) y está orientado a uso conversacional, con licencia Apache 2.0. No existía previamente una versión GGUF de ZAYA1, por lo que esta conversión cubre un hueco de disponibilidad para ejecución local en CPU y GPU mediante llama.cpp y motores compatibles.

El repositorio incluye 18 archivos GGUF con distintos niveles de cuantización, desde f16 (17,74 GB) hasta IQ3_XXS (3,66 GB). El autor advierte explícitamente de que la mayoría de las cuantizaciones publicadas quedan por debajo de su umbral de calidad del 95 % de coincidencia top-1 frente a la referencia f16, y recomienda únicamente el archivo `ZAYA1-8B-ZQ8L0b.gguf` (10,90 GiB, 96,7 % de coincidencia top-1), que sí supera dicho umbral.

La relevancia de esta ficha radica en que permite evaluar rápidamente la calidad real de cada cuantización antes de desplegar el modelo en producción, con datos medidos de KLD y velocidad de inferencia para cada archivo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 8.840.233.464 (8,84 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | f16, ZQ8L0b, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_1, Q4_K_M, Q4_K_S, Q4_0, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, IQ3_M, IQ3_S, IQ3_XXS |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Modelo base | Zyphra/ZAYA1-8B |
| Tamaño del repositorio | 139,7 GB |
| Descargas | 24.520 |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base ZAYA1-8B en la documentación proporcionada. La model card de esta conversión GGUF no describe la arquitectura subyacente ni los datos de entrenamiento del modelo original; únicamente indica que se trata de una conversión desde cero realizada con un script propio (`zaya.py`) dentro del fork de llama.cpp del proyecto 1bit engine, y que el modelo base es Zyphra/ZAYA1-8B.

La innovación técnica destacable de esta conversión es el proceso de cuantización con imatrix (matriz de importancia) generada a partir de texto de calibración disjunto del texto de evaluación, usando una compilación de llama.cpp solo para CPU en el pin `7c4f4885` del motor. Cada archivo se valida con una comprobación de respuesta conocida (la capital de Francia) antes de publicarse. La cuantización `ZQ8L0b` es una receta propia del autor que alcanza 96,7 % de coincidencia top-1 frente a f16, superando el umbral de calidad del 95 % que el resto de cuantizaciones no cumple.

## Capacidades

- Generación de texto conversacional (el repositorio está etiquetado como `conversational`).
- Ejecución local mediante llama.cpp y motores compatibles con GGUF.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Capacidades de razonamiento, código, matemáticas, visión o tool calling: no disponibles en la información proporcionada.
- Soporte multilingüe: no disponible.

## Casos de uso

- Despliegue local en CPU: el archivo `ZAYA1-8B-ZQ8L0b.gguf` (10,90 GiB) permite ejecutar el modelo en equipos sin GPU dedicada mediante llama.cpp, con una velocidad de decodificación de aproximadamente 46,9 tok/s en HRX y 96,25 % de coincidencia top-1 en CPU.
- Evaluación de calidad de cuantizaciones: la tabla de KLD y coincidencia top-1 permite a desarrolladores elegir el compromiso entre tamaño y fidelidad antes de integrar el modelo en producción; por ejemplo, Q4_K_M (5,57 GB) ofrece 69,3 % de coincidencia top-1, adecuado solo para tareas donde la precisión no sea crítica.
- Prototipado de asistentes conversacionales: el modelo está etiquetado como conversacional y puede usarse para generar respuestas en aplicaciones de chat locales sin depender de APIs externas.
- Integración en pipelines de CI/CD para pruebas de regresión de cuantizaciones: los datos de KLD y velocidad por archivo permiten automatizar la selección de la cuantización óptima según los requisitos de latencia y memoria del entorno.
- Investigación sobre cuantización: el repositorio documenta el efecto de cada esquema de cuantización (Q, IQ, ZQ8L0b) sobre la perplejidad y la coincidencia top-1, lo que lo convierte en un caso de estudio reproducible para investigadores.
- Ejecución en GPU de consumo: las cuantizaciones de menor tamaño (Q4_K_S, 5,26 GB; IQ4_XS, 4,96 GB) caben en GPUs con 8 GB de VRAM, aunque con calidad reducida (70,5 % y 69,1 % de coincidencia top-1 respectivamente).
- Servicio de inferencia en hardware HRX: el archivo recomendado sirve bajo colocación estricta HRX con ~46 tok/s de decodificación, adecuado para despliegues en placas como Strix Halo.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de calidad de cuantización (KLD y coincidencia top-1 frente a f16) y velocidad de inferencia en HRX GPU, no benchmarks estándar de tareas (MMLU, HumanEval, GSM8K).

| Archivo | Tamaño (GB) | KLD medio vs f16 | Coincidencia top-1 | Velocidad HRX pp512 / tg128 (tok/s) |
|---|---|---|---|---|
| zaya1-8b-f16.gguf | 17,74 | 0 (referencia) | 100 % | 1.439 / 47 |
| ZAYA1-8B-ZQ8L0b.gguf | 10,90 | 0,0075 | 96,7 % | 553 / 46,9 |
| zaya1-8b-Q8_0.gguf | 9,49 | 0,0320 | 91,6 % | 6.273 / 87 |
| zaya1-8b-Q6_K.gguf | 7,35 | 0,1089 | 85,1 % | 5.376 / 97 |
| zaya1-8b-Q5_K_M.gguf | 6,43 | 0,2186 | 79,2 % | 5.908 / 92 |
| zaya1-8b-Q5_K_S.gguf | 6,26 | 0,2195 | 79,5 % | 6.076 / 91 |
| zaya1-8b-Q4_1.gguf | 5,74 | 0,5073 | 71,4 % | 4.649 / 98 |
| zaya1-8b-Q4_K_M.gguf | 5,57 | 0,5722 | 69,3 % | 5.975 / 134 |
| zaya1-8b-Q4_K_S.gguf | 5,26 | 0,5354 | 70,5 % | 6.013 / 134 |
| zaya1-8b-Q4_0.gguf | 5,24 | 0,6276 | 66,2 % | 5.126 / 99 |
| zaya1-8b-IQ4_NL.gguf | 5,22 | 0,5606 | 69,3 % | 6.323 / 92 |
| zaya1-8b-IQ4_XS.gguf | 4,96 | 0,5776 | 69,1 % | 3.799 / 92 |
| zaya1-8b-Q3_K_L.gguf | 4,84 | 0,8113 | 63,1 % | 4.572 / 94 |
| zaya1-8b-Q3_K_M.gguf | 4,51 | 0,9299 | 60,7 % | 4.682 / 98 |
| zaya1-8b-IQ3_M.gguf | 4,18 | 1,3555 | 54,0 % | 5.372 / 37 |
| zaya1-8b-Q3_K_S.gguf | 4,12 | 1,3416 | 52,4 % | 4.286 / 94 |
| zaya1-8b-IQ3_S.gguf | 4,12 | 1,7818 | 47,3 % | 5.250 / 35 |
| zaya1-8b-IQ3_XXS.gguf | 3,66 | 1,9008 | 45,1 % | 1.203 / 61 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11 GB para el archivo recomendado `ZAYA1-8B-ZQ8L0b.gguf` (10,90 GiB de pesos más overhead de contexto); entre 5 y 7 GB para cuantizaciones Q4/Q5; entre 4 y 5 GB para cuantizaciones Q3/IQ3.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; el autor reporta velocidad en GPU HRX (plataforma Strix Halo) con ~46,9 tok/s de decodificación para el archivo recomendado.
- Cabe en GPU de consumo: las cuantizaciones de 4 a 6 GB (Q4_K_S, IQ4_XS, Q3_K_*) caben en GPUs con 8 GB de VRAM, aunque con calidad reducida (coincidencia top-1 entre 52 % y 70 %). El archivo recomendado de 10,90 GiB requiere al menos 12 GB de VRAM.
- Opciones de despliegue: llama.cpp (compilación pin `7c4f4885` del 1bit engine), motores compatibles con GGUF y endpoints compatibles (etiqueta `endpoints_compatible`).
- Latencia y throughput estimados: para `ZQ8L0b`, ~46,9 tok/s de decodificación en HRX (20,9 tok/s antes de que la cabeza atada de 262.147 filas se ejecutara en GPU); 553 tok/s de prefill (pp512). Para cuantizaciones Q4_K_M y Q4_K_S, hasta 134 tok/s de decodificación en HRX.
- Nota: la columna de velocidad de octubre procede de archivos de una barrida anterior con receta de compilación no registrada y no se volvió a medir sobre los bytes actuales.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (8B conversacionales en GGUF) en la documentación proporcionada. El único punto de comparación disponible es el propio modelo base en formato f16 frente a sus cuantizaciones, detallado en la tabla de benchmarks.

## Limitaciones y advertencias

- La mayoría de las cuantizaciones publicadas quedan por debajo del umbral de calidad del 95 % de coincidencia top-1 frente a f16; solo `ZAYA1-8B-ZQ8L0b.gguf` lo supera (96,7 %). Las cuantizaciones Q8_0, Q6_K, Q5_K_*, Q4_K_M y el conjunto IQ se mantienen publicadas solo por compatibilidad.
- Las cuantizaciones de 2 bits (Q2_K, IQ2_M, IQ2_S, IQ2_XXS, IQ1_M) no se publicaron porque fallaron la comprobación de respuesta conocida con bucles o ruido, coherente con sus valores de KLD (2,7 a 13,9).
- Riesgo de alucinación: no disponible en la información proporcionada.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribución y sin restricciones adicionales significativas; no obstante, el modelo base es de Zyphra y la conversión es de un tercero, por lo que conviene verificar la licencia del modelo base.
- La columna de velocidad de la tabla procede de una barrida de octubre con receta de compilación no registrada y no se volvió a medir sobre los bytes actuales; los datos de KLD y coincidencia top-1 de secciones anteriores quedaron superados por la tabla principal.
- El repositorio ocupa 139,7 GB, lo que puede dificultar la descarga completa en entornos con espacio limitado; se recomienda descargar únicamente el archivo deseado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/ZAYA1-8B-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZAYA1-8B
- Proyecto 1bit engine: https://github.com/1bit-MONSTER/engine
- Issue de revisión de calidad: https://github.com/1bit-MONSTER/engine/issues/3660
- Familias del autor: https://huggingface.co/1bit-MONSTER#families
