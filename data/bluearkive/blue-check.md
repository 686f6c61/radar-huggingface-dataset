# BlueArkive/blue-check

## Resumen

BlueArkive Check es un conjunto de tres modelos pequenos disenados para verificar las decisiones que un modelo de lenguaje ha extraido en un resumen de reunion, comparandolas con lo que realmente se dijo en la transcripcion. Lo desarrolla BlueArkive y se distribuye bajo licencia Apache-2.0. El objetivo es que la verificacion ocurra en el propio ordenador del usuario, sin enviar texto de reuniones a servidores externos.

El paquete combina tres piezas: un "finder" basado en MiniLM que puntua cada turno de la conversacion para detectar donde probablemente hubo un acuerdo; un "small checker" derivado de bge-m3-zeroshot-v2.0-c que clasifica lineas candidatas; y un "whole-meeting judge" basado en Qwen3.5-2B con LoRA fusionado y cuantizado a Q8_0 que lee la transcripcion completa y puntua todas las decisiones candidatas. Los pesos se ofrecen en ONNX y GGUF, con un total de 1.881.825.088 parametros en los metadatos del Hub y un repositorio de 2,6 GB.

Es relevante porque aborda un problema practico de los asistentes de reuniones: los resumenes generados por IA inventan o distorsionan decisiones, y las comprobaciones basadas en listas de palabras tienen una tasa alta de falsos positivos. Estos modelos ofrecen una verificacion local, con metricas medidas sobre corpus publicos (AMI e ICSI).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de tres modelos: clasificador basado en bge-m3-zeroshot-v2.0-c (small checker), encoder MiniLM (finder) y decoder Qwen3.5-2B con LoRA fusionado (whole-meeting judge) |
| Parametros totales | 1.881.825.088 (metadatos del Hub); por componente: small checker v11 568M, finder MiniLM-L12-v2, judge Qwen3.5-2B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (ONNX) para el small checker; Q8_0 (GGUF) para el judge; el finder se distribuye en ONNX |
| Idiomas soportados | ingles y multilingue (el judge solo se ha medido en ingles; el small checker requiere umbral propio para hindi y no resuelve hinglish) |
| Licencia | Apache-2.0 (el small checker incluye ademas aviso MIT de su modelo base) |
| Formato de pesos | ONNX y GGUF |

## Arquitectura y entrenamiento

El sistema es un pipeline de verificacion en tres etapas. El finder, basado en `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`, puntua cada turno de la transcripcion para localizar los momentos donde probablemente se cerro un acuerdo. El small checker, derivado de `MoritzLaurer/bge-m3-zeroshot-v2.0-c` (568M), clasifica si una linea del resumen es una decision respaldada por la reunion. El whole-meeting judge, construido sobre `Qwen/Qwen3.5-2B` con un adaptador LoRA fusionado y cuantizado a Q8_0, lee la transcripcion numerada completa y puntua cada candidata.

Los datos de entrenamiento provienen del AMI Meeting Corpus (103 reuniones de entrenamiento mas 67 copias truncadas antes de la primera decision; 16 reuniones de validacion para elegir modelos y umbrales) y del ICSI Meeting Corpus (20 de 75 reuniones, solo para comprobacion independiente, nunca para entrenamiento), ambos bajo CC BY 4.0. Las etiquetas se generaron con `Qwen/Qwen3.8-27B` (Apache-2.0) como profesor a partir de lineas candidatas redactadas por los escritores locales. No se usaron respuestas de modelos cerrados ni reuniones de usuarios. El small checker se entreno con 8.166 filas, el finder con 37.573 turnos y el judge con 9.082 filas.

## Capacidades

- Deteccion de decisiones acordadas en transcripciones de reuniones.
- Verificacion de lineas de resumen generadas por IA contra la transcripcion original.
- Clasificacion de texto (pipeline `text-classification`).
- Puntuacion por turno para localizar momentos de acuerdo (finder).
- Juicio global sobre la transcripcion completa con puntuacion por candidata (judge).
- Ejecucion en dispositivo local sin enviar texto de reuniones a servicios externos.
- Soporte multilingue parcial (el small checker es multilingue; el judge solo medido en ingles).
- Integracion con la aplicacion BlueArkive, que comprueba tamano y SHA-256 de cada archivo antes de usarlo.

## Casos de uso

- Verificacion de resumenes de reuniones generados por IA: el judge lee la transcripcion numerada y puntua cada linea de decision candidata; las candidatas con puntuacion >= 0,634 se conservan y las >= 0,8 (hasta 8) se muestran al usuario, reduciendo las decisiones erroneas en el resumen.
- Asistentes de actas en local para equipos con requisitos de privacidad: el pipeline completo corre en el ordenador del usuario (el judge necesita unos 3,2 GB de memoria libre y se ejecuta con el escritor descargado), de modo que ninguna transcripcion sale del dispositivo.
- Deteccion de momentos de acuerdo en transcripciones largas: el finder puntua cada turno y permite al escritor volver a consultar los 8 momentos mas probables, mejorando la cobertura de decisiones acordadas.
- Control de calidad en pipelines de generacion de actas: el small checker actua como respaldo cuando el judge no aplica (otro escritor, otro idioma, poca memoria o cualquier fallo), y sin el se usa una lista de palabras.
- Filtrado de falsos positivos en resumenes automaticos: en 16 reuniones de validacion AMI, la version con judge muestra 6,8 lineas por reunion con 0,7 erroneas y el 49% de las decisiones anotadas, frente a 8,8 lineas con 5,5 erroneas y el 35% de la lista de palabras.
- Evaluacion de decisiones en corpus de investigacion (AMI, ICSI): permite medir cobertura y tasa de falsos positivos de un sistema de resumen de reuniones sobre conjuntos publicos con licencia CC BY 4.0.
- Despliegue en portatiles Apple Silicon: en un Apple M4 con 16 GB el judge anadio aproximadamente un minuto por reunion (de 57 s a 122 s en una reunion de 102 turnos).

## Benchmarks y rendimiento

| Modelo / componente | Base | Filas de entrenamiento | Resultado |
|---|---|---|---|
| Small checker v11 | bge-m3-zeroshot-v2.0-c (568M) | 8.166 | Encuentra el 39% de las decisiones acordadas en reuniones AMI reales con 0,45 lineas falsas por reunion (la lista de palabras: 28%) |
| Finder v2 | paraphrase-multilingual-MiniLM-L12-v2 | 37.573 turnos | Sus 8 mejores momentos contienen el 64% de las decisiones acordadas |
| Whole-meeting judge v3 | Qwen3.5-2B + LoRA, fusionado, Q8_0 | 9.082 | Encuentra el 62% de las decisiones acordadas en 20 reuniones ICSI no vistas, con la tasa de falsos de la lista de palabras (15%) |

Resultados visibles para el usuario con la version de reunion completa (16 reuniones de validacion AMI): 6,8 lineas mostradas por reunion, 0,7 erroneas, con el 49% de las decisiones anotadas por personas. La lista de palabras muestra 8,8 lineas, 5,5 erroneas y el 35% de las decisiones.

## Requisitos de hardware

- El whole-meeting judge necesita aproximadamente 3,2 GB de memoria libre y se ejecuta con el escritor descargado.
- En un Apple M4 con 16 GB, el judge anadio unos 57 segundos adicionales por reunion (de 57 s a 122 s en una reunion de 102 turnos).
- El small checker (ONNX int8, 511 MB) y el finder (ONNX, 85 MB) son ligeros y aptos para ejecucion en CPU.
- No se ha medido el sistema en ordenadores de 8 GB, portatiles Windows ni reuniones reales de clientes.
- Opciones de despliegue: runtime ONNX para el small checker y el finder; llama.cpp u otro runtime GGUF para el judge (formato Q8_0).
- Latencia y throughput estimados: no disponible salvo el dato del Apple M4 mencionado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BlueArkive Check (este) | 1.881.825.088 en total; judge Qwen3.5-2B | no disponible | Verificacion de decisiones en resumenes de reuniones, en local | Apache-2.0 | Hugging Face (ONNX y GGUF) |
| Qwen/Qwen3.5-2B | 2B | no disponible | LLM generativo general; es el modelo base del judge | Apache-2.0 | Hugging Face |
| MoritzLaurer/bge-m3-zeroshot-v2.0-c | 568M | no disponible | Clasificacion zero-shot multilingue; base del small checker | MIT | Hugging Face |
| sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 | MiniLM-L12 | no disponible | Embeddings de frases multilingues; base del finder | Apache-2.0 | Hugging Face |

No se dispone de datos publicados para comparar directamente con otros sistemas de verificacion de resumenes de reuniones.

## Limitaciones y advertencias

- El whole-meeting judge solo se ha medido en reuniones en ingles resumidas por Gemma 4 E2B.
- El small checker necesita un umbral propio para hindi; el hinglish no esta resuelto.
- Algunas lineas conservadas son palabras textuales de los hablantes en lugar de frases limpias, y permanecen casi-repeticiones (dos lineas sobre la misma decision redactadas de forma distinta).
- El corpus ICSI se uso una vez para elegir el judge v3 frente al v2, por lo que ya no es un conjunto de prueba intacto.
- No se ha medido en ordenadores de 8 GB, portatiles Windows ni reuniones reales de clientes.
- Riesgo de alucinacion: el sistema verifica decisiones contra la transcripcion, pero el judge puede conservar lineas imprecisas; la tasa de lineas erroneas medida es de 0,7 por reunion en validacion AMI.
- Restricciones de licencia: Apache-2.0 permite uso comercial; el small checker incluye ademas un aviso MIT de su modelo base que debe conservarse.

## Enlaces

- Hugging Face: https://huggingface.co/BlueArkive/blue-check
- Modelo base del small checker: https://huggingface.co/MoritzLaurer/bge-m3-zeroshot-v2.0-c
- Modelo base del finder: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
- Modelo base del judge: https://huggingface.co/Qwen/Qwen3.5-2B
- Profesor de etiquetas: https://huggingface.co/Qwen/Qwen3.8-27B
- AMI Meeting Corpus (CC BY 4.0): no disponible como enlace en la informacion proporcionada
- ICSI Meeting Corpus (CC BY 4.0): no disponible como enlace en la informacion proporcionada
