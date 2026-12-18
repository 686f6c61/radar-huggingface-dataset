# brightertiger/repostal-small

## Resumen

repostal-small es un modelo de etiquetado de tokens (token classification) especializado en el análisis y descomposición de direcciones postales. Lo desarrolla el usuario brightertiger y se distribuye como el modelo por defecto del paquete Python `repostal`, una alternativa ligera a libpostal para extraer componentes estructurados de una dirección (número de portal, calle, código postal, ciudad, provincia, país, etc.) a partir de texto libre.

El modelo parte de `microsoft/Multilingual-MiniLM-L12-H384`, del que conserva las seis primeras capas, y se ha destilado a partir de repostal-large. El vocabulario se ha podado a los fragmentos que aparecen en su texto de entrenamiento y los pesos se han cuantizado a int8 para ejecutarse en CPU mediante ONNX Runtime. El repositorio ocupa unos 0,1 GB y la descarga del bundle es de 82 MB, lo que lo hace viable en entornos sin GPU.

Su relevancia actual radica en que ofrece un rendimiento competitivo frente a libpostal (especialmente en direcciones con ruido de OCR, truncamientos o transliteraciones) con una instalación trivial vía `pip` y sin necesidad de compilar libpostal, un proceso históricamente costoso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (MiniLM de 6 capas, derivado de `microsoft/Multilingual-MiniLM-L12-H384`) |
| Parametros totales | No disponible (repo de 0,1 GB; pesos int8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | Multilingue (entrenado con datos de libpostal, Overture y GeoNames de multiples paises) |
| Licencia | CC-BY-4.0 (pesos); MIT (modelo base y paquete `repostal`) |
| Formato de pesos | ONNX (`model.onnx`, `tokenizer.json`, `repostal.json`), bundle propio de repostal formato 1 (no es un checkpoint de `transformers`) |

## Arquitectura y entrenamiento

repostal-small es un clasificador de tokens basado en un transformer encoder de 6 capas, obtenido de las primeras capas de `microsoft/Multilingual-MiniLM-L12-H384` y destilado desde repostal-large. El vocabulario del tokenizador se ha podado para conservar únicamente los fragmentos presentes en el texto de entrenamiento, y los pesos se han cuantizado a int8 para inferencia en CPU con ONNX Runtime. El modelo predice las 20 etiquetas del conjunto de libpostal: `house`, `category`, `near`, `house_number`, `road`, `unit`, `level`, `staircase`, `entrance`, `po_box`, `postcode`, `suburb`, `city_district`, `city`, `island`, `state_district`, `state`, `country_region`, `country` y `world_region`.

El entrenamiento se realizó sobre los ficheros públicos de entrenamiento de libpostal (Senzing v1.2.0 de 2025 con un 60 % del peso y la release de 2017 con un 15 %) y sobre direcciones generadas a partir de datos de Overture y GeoNames (10 %), con ruido de tecleo que preserva las etiquetas. Las direcciones de validación nunca se usaron en entrenamiento. El checkpoint se seleccionó por precisión de tokens sobre las primeras 2.000 filas del conjunto de test limpio. Las fuentes de datos incluyen OpenStreetMap (ODbL), OpenAddresses (mayoritariamente CC-BY), GeoPlanet y GeoNames (CC-BY).

## Capacidades

- Análisis de direcciones postales: descompone texto libre en componentes etiquetados (número de portal, calle, unidad, código postal, ciudad, provincia, país, etc.).
- Clasificación de tokens multilingüe: cubre direcciones de múltiples países, con especial énfasis en formatos internacionales.
- Robustez ante ruido: entrenado con ruido de tecleo, confusiones de caracteres tipo OCR, transliteraciones, truncamientos e intercambio o unión de palabras.
- Procesamiento por lotes: `parse_batch` ejecuta direcciones en paralelo sobre todos los núcleos disponibles.
- Ejecución en CPU: inferencia con ONNX Runtime sin necesidad de GPU.
- Integración con pandas: tutoriales oficiales para dividir una columna de direcciones en calle, ciudad, código postal y país.
- Deduplicación y emparejamiento de registros por dirección.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo de token classification puro.

## Casos de uso

- Limpieza de bases de datos de clientes: dividir una columna de direcciones en campos estructurados (calle, ciudad, código postal, país) usando pandas y `repostal.Parser().parse`, con 97,20 % de precisión en cuatro campos sobre direcciones limpias.
- Normalización de direcciones de envío en comercio electrónico: el modelo extrae los componentes necesarios para validar o completar direcciones antes de generar etiquetas de envío, con 93,38 % de precisión en datos frescos de regiones no vistas en entrenamiento.
- Deduplicación de registros de clientes: emparejar registros que representan la misma dirección escrita de formas distintas, usando las etiquetas de componentes para comparar campos normalizados.
- Procesamiento de direcciones con ruido de OCR: digitalización de formularios escaneados donde el texto contiene confusiones de caracteres, truncamientos o transliteraciones; el modelo alcanza 75,21 % en el conjunto noisy3 frente al 51,84 % de libpostal con el modelo Senzing.
- Enriquecimiento de datos geográficos: etiquetar direcciones procedentes de OpenStreetMap, Overture o registros internos para alimentar pipelines de geocodificación o análisis territorial.
- Despliegue en entornos sin GPU: servicios de parsing de direcciones en contenedores CPU con latencia mediana de 6,7 ms por dirección a un hilo, adecuado para volúmenes moderados en infraestructura cloud económica.
- Análisis de direcciones internacionales en Python sin compilar libpostal: sustituir la dependencia de libpostal en entornos donde su compilación es problemática (contenedores mínimos, Windows, CI/CD).

## Benchmarks y rendimiento

Precisión de cuatro campos (ciudad, provincia, país y código postal todos correctos), en porcentaje:

| Modelo | clean | noisy3 | fresh | real (strict / lenient) |
|---|---:|---:|---:|---:|
| repostal-small | 97,20 | 75,21 | 93,38 | 81,89 / 83,79 |
| libpostal, modelo Senzing | 98,66 | 51,84 | 81,92 | 73,31 / 74,45 |
| libpostal, modelo por defecto | 89,88 | 49,20 | 78,27 | 72,68 / 73,62 |

Parse completo (todas las palabras etiquetadas correctamente), mismas filas:

| Modelo | clean | noisy3 | fresh |
|---|---:|---:|---:|
| repostal-small | 96,28 | 71,41 | 88,41 |
| libpostal (Senzing) | 97,82 | 40,69 | 71,53 |

Latencia y tamano:

| | mediana | p99 | descarga |
|---|---:|---:|---:|
| repostal-small, un hilo | 6,7 ms | 16,1 ms | 82 MB |
| libpostal (Senzing) | 0,18 ms | 0,43 ms | no disponible |

Medido en un núcleo de una VM cloud de 4 núcleos. Nota: el conjunto clean favorece a libpostal porque su modelo Senzing se entrenó sobre la mayoría de esas fuentes.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está pensado para ejecutarse en CPU con ONNX Runtime.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente.
- Cabe en consumer GPU: sí, aunque no es necesario; el bundle de 82 MB y los pesos int8 permiten ejecución en CPU sin problemas.
- Opciones de despliegue: paquete Python `repostal` (descarga y cachea `model.onnx`, `tokenizer.json` y `repostal.json`); ONNX Runtime directamente. No es un checkpoint de `transformers`, por lo que no se carga con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 6,7 ms y p99 de 16,1 ms por dirección a un hilo en un núcleo de VM cloud de 4 núcleos; `parse_batch` paraleliza sobre todos los núcleos disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento (real strict) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| repostal-small | Token classifier MiniLM 6 capas, int8 ONNX | No disponible | 81,89 % | CC-BY-4.0 (pesos), MIT (paquete) | Hugging Face, `pip install repostal` |
| libpostal (Senzing) | Parser estadístico C | No aplica | 73,31 % | Apache-2.0 (repo; licencia de ficheros de entrenamiento no declarada) | Código abierto, requiere compilación |
| libpostal (default) | Parser estadístico C | No aplica | 72,68 % | Apache-2.0 | Código abierto, requiere compilación |
| repostal-large | Token classifier MiniLM 12 capas | No disponible | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face (`brightertiger/repostal-large`) |

## Limitaciones y advertencias

- Direcciones reales japonesas: 24,9 % strict / 59,9 % lenient, frente al 57,5 % / 68,8 % de libpostal (1.500 direcciones). Es el punto débil más marcado.
- Líneas limpias en formato propio de Senzing: 97,4 % frente al 99,4 % de libpostal (18.360 filas), porque el modelo Senzing se entrenó sobre esos ficheros.
- Países con puntuaciones bajas para todos los parsers comparados: Sudáfrica (36,2 %), Países Bajos (46,3 %), Reino Unido (66,5 %) e Italia (67,0 %).
- El checkpoint se eligió por precisión de tokens en las primeras 2.000 filas del test limpio, que permanecen en la puntuación clean; posible sesgo de selección en esa métrica.
- Licencia de los datos de entrenamiento: los ficheros de entrenamiento de Senzing están enlazados desde un repositorio Apache-2.0 pero sin licencia declarada en los propios ficheros; si los pesos entrenados con datos ODbL conllevan obligaciones adicionales no es derecho asentado.
- Atribución obligatoria por CC-BY-4.0: © OpenStreetMap contributors; OpenAddresses; GeoNames; libpostal; Senzing.
- No es un checkpoint de `transformers`: no se carga con las herramientas habituales de inferencia de LLM; requiere el paquete `repostal` o cargar el ONNX directamente.
- Latencia 37 veces mayor que libpostal en un hilo (6,7 ms frente a 0,18 ms); para volúmenes muy altos puede ser relevante.
- Modelo de token classification: no genera texto, no razona y no soporta tool calling ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/brightertiger/repostal-small
- Repositorio GitHub: https://github.com/brightertiger/repostal
- Modelo base: https://huggingface.co/microsoft/Multilingual-MiniLM-L12-H384
- Modelo del que se destila: https://huggingface.co/brightertiger/repostal-large
- Tutorial: dividir columna de direcciones en pandas: https://brightertiger.github.io/repostal/split-address-column-pandas/
- Notebook del tutorial anterior: https://colab.research.google.com/github/brightertiger/repostal/blob/main/examples/notebooks/split-address-column-pandas.ipynb
- Tutorial: parsear direcciones internacionales en Python: https://brightertiger.github.io/repostal/parse-international-addresses-python/
- Notebook del tutorial anterior: https://colab.research.google.com/github/brightertiger/repostal/blob/main/examples/notebooks/parse-international-addresses-python.ipynb
- Tutorial: emparejar o deduplicar registros por dirección: https://brightertiger.github.io/repostal/match-deduplicate-records-by-address/
- Notebook del tutorial anterior: https://colab.research.google.com/github/brightertiger/repostal/blob/main/examples/notebooks/match-deduplicate-records-by-address.ipynb
