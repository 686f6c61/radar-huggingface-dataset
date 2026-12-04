# brightertiger/repostal-small

## Resumen

repostal-small es un modelo de clasificación de tokens (token classification) especializado en el análisis y descomposición de direcciones postales. Lo desarrolla brightertiger como modelo por defecto del paquete `repostal`, una librería de parseo de direcciones que recibe texto libre y devuelve las partes etiquetadas de una dirección (número de portal, calle, código postal, ciudad, estado, país, etc.).

Técnicamente es un MiniLM multilingüe de 6 capas destilado a partir de repostal-large, con el vocabulario podado a los fragmentos que utiliza su corpus de entrenamiento y cuantizado a int8 para ejecutarse en CPU mediante ONNX Runtime. El bundle pesa 82 MB y se distribuye como formato propietario de repostal (formato 1), no como checkpoint de `transformers`.

Su relevancia radica en que ofrece un rendimiento competitivo frente a libpostal, el estándar de facto para parseo de direcciones, con un modelo mucho más ligero que corre en CPU sin dependencias pesadas. En direcciones con ruido (OCR, transliteración, truncamiento) supera claramente a libpostal, aunque pierde en direcciones limpias del formato Senzing y en direcciones reales de Japón.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (MiniLM multilingüe, 6 capas), destilado de repostal-large |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (ONNX Runtime) |
| Idiomas soportados | multilingüe |
| Licencia | CC-BY-4.0 (pesos); modelo base MIT; paquete y código de entrenamiento MIT |
| Formato de pesos | ONNX (`model.onnx`), más `tokenizer.json` y `repostal.json` en bundle formato 1 de repostal |

## Arquitectura y entrenamiento

El modelo es un clasificador de tokens basado en las 6 primeras capas de `microsoft/Multilingual-MiniLM-L12-H384`, un encoder transformer multilingüe. El vocabulario se podó a los fragmentos (subwords) presentes en el texto de entrenamiento, lo que reduce el tamaño del embedding y del bundle final. La salida es una etiqueta por token sobre el conjunto de etiquetas de libpostal: `house`, `category`, `near`, `house_number`, `road`, `unit`, `level`, `staircase`, `entrance`, `po_box`, `postcode`, `suburb`, `city_district`, `city`, `island`, `state_district`, `state`, `country_region`, `country` y `world_region`.

El entrenamiento parte de los ficheros de entrenamiento publicados por libpostal: Senzing v1.2.0 (2025, 60 % del mix por peso) y la release de 2017 (15 %), más direcciones generadas a partir de datos de Overture y GeoNames (10 %), con ruido de tecleo que preserva las etiquetas. Las direcciones de validación nunca se usan en entrenamiento. El checkpoint se eligió por precisión de token sobre las primeras 2.000 filas del conjunto de test limpio. Las fuentes de datos son OpenStreetMap (ODbL), OpenAddresses (mayoritariamente CC-BY), GeoPlanet y GeoNames (CC-BY); los ficheros de Senzing se enlazan desde un repositorio Apache-2.0 sin licencia declarada en los propios ficheros. No se documenta uso de RLHF ni DPO.

## Capacidades

- Parseo de direcciones postales: descompone texto libre en partes etiquetadas según el conjunto de etiquetas de libpostal.
- Clasificación de tokens multilingüe, orientada a direcciones en múltiples países y formatos.
- Ejecución en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Procesamiento por lotes en paralelo con `parse_batch`, usando todos los núcleos disponibles.
- Integración como dependencia del paquete `repostal` (`repostal.Parser().parse(...)`).
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento; es un modelo puramente discriminativo de etiquetado.

## Casos de uso

- Normalización de direcciones en bases de datos: procesar un campo de dirección en texto libre y separarlo en columnas estructuradas (calle, número, código postal, ciudad, país) para deduplicación y geocodificación posterior.
- Limpieza de direcciones con ruido de OCR: en digitalización de documentos escaneados, el modelo mantiene un 75,21 % de precisión de cuatro campos en el conjunto noisy3, frente al 51,84 % de libpostal con modelo Senzing, lo que lo hace adecuado para pipelines de captura documental.
- Validación en formularios de checkout: verificar y estructurar la dirección introducida por el usuario antes de enviarla a un servicio de envíos, con latencia de 6,7 ms de mediana en un solo hilo.
- Enriquecimiento de datos de clientes (CRM): parsear direcciones almacenadas como texto para segmentar por país, región o ciudad y alimentar análisis geográficos.
- Procesamiento por lotes de grandes volúmenes: con `parse_batch` sobre todos los núcleos y un bundle de 82 MB, es viable procesar catálogos completos de direcciones en máquinas sin GPU.
- Preprocesado para geocodificación: separar componentes de la dirección antes de consultar APIs de geocodificación, mejorando la precisión de las consultas al aislar ciudad, código postal y país.
- Despliegue en entornos con recursos limitados: al ejecutarse en CPU con ONNX Runtime y pesar 82 MB, encaja en contenedores pequeños o funciones serverless sin acelerador.

## Benchmarks y rendimiento

Precisión de cuatro campos (ciudad, estado, país y código postal correctos), en porcentaje:

| Modelo | clean | noisy3 | fresh | real (strict / lenient) |
|---|---:|---:|---:|---:|
| repostal-small | 97,20 | 75,21 | 93,38 | 81,89 / 83,79 |
| libpostal, modelo Senzing | 98,66 | 51,84 | 81,92 | 73,31 / 74,45 |
| libpostal, modelo por defecto | 89,88 | 49,20 | 78,27 | 72,68 / 73,62 |

Parseo completo (todas las palabras etiquetadas correctamente), mismas filas: repostal-small 96,28 en clean, 71,41 en noisy3 y 88,41 en fresh; libpostal (modelo Senzing) 97,82, 40,69 y 71,53.

Latencia y tamaño:

| | mediana | p99 | descarga |
|---|---:|---:|---:|
| repostal-small, un hilo | 6,7 ms | 16,1 ms | 82 MB |
| libpostal (modelo Senzing) | 0,18 ms | 0,43 ms | no disponible |

Medido en un núcleo de una VM cloud de 4 núcleos sobre 90.000 direcciones.

## Requisitos de hardware

- Inferencia en CPU: el modelo está diseñado para ONNX Runtime en CPU, con un bundle de 82 MB y cuantización int8.
- VRAM: no requiere GPU; no se especifica requisito de VRAM.
- GPU recomendadas: no aplica; el modelo está pensado para CPU.
- Cabe en cualquier equipo consumer: el peso del bundle (82 MB) y el uso de CPU lo permiten en portátiles y contenedores pequeños.
- Opciones de despliegue: paquete `repostal` con ONNX Runtime; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no es un modelo generativo y no se distribuye en GGUF).
- Latencia: 6,7 ms de mediana y 16,1 ms de p99 en un hilo sobre una VM de 4 núcleos; `parse_batch` paraleliza en todos los núcleos disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Precisión real (strict) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| repostal-small | Clasificador de tokens ONNX int8, 6 capas | no disponible | 81,89 | CC-BY-4.0 | Hugging Face, vía paquete `repostal` |
| libpostal (modelo Senzing) | Parser de direcciones estadístico | no disponible | 73,31 | no disponible en la información | Proyecto libpostal |
| libpostal (modelo por defecto) | Parser de direcciones estadístico | no disponible | 72,68 | no disponible en la información | Proyecto libpostal |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Direcciones reales de Japón: 24,9 strict / 59,9 lenient, frente a 57,5 / 68,8 de libpostal sobre 1.500 direcciones; es su punto más débil documentado.
- Líneas limpias en el formato propio de Senzing: 97,4 frente a 99,4 de libpostal, que fue entrenado sobre esos mismos ficheros.
- Países con puntuaciones bajas en direcciones reales para todos los parsers comparados: Sudáfrica (36,2), Países Bajos (46,3), Reino Unido (66,5) e Italia (67,0).
- El checkpoint se eligió por precisión de token sobre las primeras 2.000 filas del test limpio, que permanecen en la puntuación clean; posible sesgo de selección.
- El bundle no es un checkpoint de `transformers`: requiere el paquete `repostal` y su formato propietario (formato 1).
- Licencia CC-BY-4.0 con obligación de atribución (© OpenStreetMap contributors; OpenAddresses; GeoNames; libpostal; Senzing). No está resuelto jurídicamente si los pesos entrenados con datos ODbL conllevan obligaciones adicionales.
- Los ficheros de entrenamiento de Senzing se enlazan desde un repositorio Apache-2.0 pero no declaran licencia propia, lo que añade incertidumbre sobre el uso comercial.
- No es un modelo generativo: no soporta tool calling, agentes, visión ni razonamiento; cualquier uso fuera del etiquetado de direcciones queda fuera de su ámbito.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de etiquetado incorrecto en direcciones fuera de la distribución de entrenamiento o en idiomas con formatos de dirección muy distintos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brightertiger/repostal-small
- Modelo grande del que se destila: https://huggingface.co/brightertiger/repostal-large
- Repositorio del paquete repostal: https://github.com/brightertiger/repostal
- Modelo base: https://huggingface.co/microsoft/Multilingual-MiniLM-L12-H384
