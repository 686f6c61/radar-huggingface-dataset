# brightertiger/repostal-large

## Resumen

repostal-large es un modelo de clasificación de tokens (token classification) especializado en el análisis y descomposición de direcciones postales. Lo desarrolla brightertiger como parte del proyecto repostal, una alternativa ligera y sin dependencias nativas a libpostal. El modelo recibe texto libre con una dirección y devuelve las partes etiquetadas: número de portal, vía, código postal, ciudad, provincia, país, etc.

Se trata de un fine-tuning de `microsoft/mdeberta-v3-base` (arquitectura transformer encoder, ~278 millones de parámetros en el modelo base) cuantizado a int8 con las capas feed-forward en punto flotante, y distribuido en formato ONNX para ejecutarse en CPU mediante ONNX Runtime. Es la variante "accuracy-first" del proyecto: más precisa que repostal-small en texto ruidoso y generado, pero aproximadamente 12 veces más lenta y 6 veces más grande.

Su relevancia radica en que ofrece un rendimiento competitivo frente a libpostal (especialmente en direcciones con ruido OCR, transliteraciones y truncamientos) sin necesidad de compilar libpostal, con un paquete Python puro y un bundle ONNX de 524 MB que se descarga y cachea automáticamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (mDeBERTa-v3-base), clasificacion de tokens |
| Parametros totales | No disponible (modelo base mdeberta-v3-base, ~278M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (capas feed-forward en float) |
| Idiomas soportados | Multilingue |
| Licencia | CC-BY-4.0 (pesos); modelo base MIT |
| Formato de pesos | ONNX (`model.onnx`, `tokenizer.json`, `repostal.json`; bundle repostal formato 1, no es checkpoint de `transformers`) |

## Arquitectura y entrenamiento

El modelo es un token classifier basado en mDeBERTa-v3-base, el encoder multilingüe de Microsoft. Se ha cuantizado a int8 manteniendo las capas feed-forward en precisión float, y se ejecuta en CPU a través de ONNX Runtime. El bundle incluye `model.onnx`, `tokenizer.json` y `repostal.json`, y se consume mediante el paquete `repostal` (`repostal.Parser("large").parse(...)`).

El entrenamiento se realizó mediante fine-tuning sobre los ficheros de entrenamiento publicados de libpostal: Senzing v1.2.0 (2025, 60 % del mix por peso) y la release de 2017 (15 %), más direcciones generadas a partir de datos de Overture y GeoNames (10 %), con ruido de tecleo que preserva las etiquetas. Las direcciones de validación nunca se usaron en entrenamiento. Las fuentes subyacentes incluyen OpenStreetMap (ODbL), OpenAddresses (mayoritariamente CC-BY), GeoPlanet y GeoNames (CC-BY). El checkpoint se seleccionó por precisión de token sobre las primeras 2.000 filas del conjunto de test limpio.

## Capacidades

- Análisis y etiquetado de direcciones postales multilingües en 20 etiquetas: `house`, `category`, `near`, `house_number`, `road`, `unit`, `level`, `staircase`, `entrance`, `po_box`, `postcode`, `suburb`, `city_district`, `city`, `island`, `state_district`, `state`, `country_region`, `country`, `world_region` (conjunto de etiquetas de libpostal).
- Robustez ante ruido: confusiones de caracteres tipo OCR, transliteraciones, truncamientos y palabras intercambiadas o unidas.
- Procesamiento por lotes en paralelo con `parse_batch` aprovechando todos los núcleos disponibles.
- Salida estructurada (`to_dict()`) lista para integrar en pipelines de datos.
- No es un modelo generativo: no hace razonamiento, generación de texto, código ni tool calling. Es exclusivamente un etiquetador de tokens.

## Casos de uso

- Limpieza y normalización de bases de datos de clientes: dividir una columna de direcciones en calle, ciudad, código postal y país dentro de un DataFrame de pandas, usando el bundle ONNX en CPU sin infraestructura GPU.
- Deduplicación y matching de registros: comparar direcciones de distintos sistemas (CRM, ERP, logística) etiquetando sus componentes y detectando duplicados por coincidencia de campos normalizados.
- Enriquecimiento de direcciones de envío en comercio electrónico: parsear direcciones introducidas por usuarios en formularios multilingües para validar y estructurar los campos antes de pasarlos al transportista.
- Procesamiento de direcciones con ruido OCR: digitalización de documentos escaneados donde el texto contiene errores de reconocimiento; el modelo mantiene 79,86 % de precisión en cuatro campos bajo ruido `noisy3`, frente al 51,92 % de libpostal con modelo Senzing.
- Geocodificación previa: extraer ciudad, provincia, código postal y país de direcciones en texto libre para alimentar un geocodificador o un servicio de mapas.
- Análisis de datos geográficos en investigación: normalizar direcciones de fuentes heterogéneas (OpenStreetMap, OpenAddresses, registros públicos) antes de agregaciones por región.
- Integración en pipelines de datos sin dependencias nativas: sustituir libpostal (que requiere compilación C) por un paquete Python con ONNX Runtime en entornos restringidos o contenedores ligeros.

## Benchmarks y rendimiento

Precisión de cuatro campos (ciudad, provincia, país y código postal correctos simultáneamente, en %), comparada con libpostal en las mismas filas:

| Modelo | clean | noisy3 | fresh | real (strict / lenient) |
|---|---:|---:|---:|---:|
| repostal-large | 97,94 | 79,86 | 94,34 | 84,19 / 85,77 |
| libpostal, modelo Senzing | 98,70 | 51,92 | 81,24 | 73,31 / 74,45 |
| libpostal, modelo por defecto | 90,64 | 49,00 | 77,52 | 72,68 / 73,62 |

Parse completo (todas las palabras etiquetadas correctamente), mismas filas: repostal-large 97,18 en clean, 75,76 en noisy3 y 89,58 en fresh; libpostal (Senzing) 97,98, 41,04 y 70,92 respectivamente.

Conjuntos: `clean` son líneas reservadas de los ficheros de entrenamiento de libpostal; `noisy3` añade uno a tres tipos de ruido no vistos en entrenamiento; `fresh` son direcciones generadas de regiones excluidas del entrenamiento; `real` son 5.000 lugares reales de Overture en 20 países y seis formatos de texto. Con 5.000 filas por conjunto, el intervalo de muestreo al 95 % es de ±0,4 puntos en clean y ±1,1 en noisy3.

Rendimiento y tamaño (45.000 direcciones, un núcleo de una VM cloud compartida de 4 núcleos):

| | mediana | p99 | descarga |
|---|---:|---:|---:|
| repostal-large, un hilo | 78,2 ms | 198,0 ms | 524 MB |
| libpostal (modelo Senzing) | 0,18 ms | 0,43 ms | |

## Requisitos de hardware

- Inferencia en CPU: el modelo está diseñado para ejecutarse en CPU con ONNX Runtime; no requiere GPU.
- VRAM: no aplica en el modo previsto (CPU). No se han publicado requisitos de VRAM para ejecución en GPU.
- GPU recomendadas: no disponible; el bundle ONNX está orientado a CPU.
- Cabe en consumer GPU: no disponible (no es el escenario de despliegue documentado).
- Despliegue: paquete `repostal` con ONNX Runtime (`repostal.Parser("large").parse(...)` y `parse_batch` para paralelizar en todos los núcleos). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia: mediana de 78,2 ms y p99 de 198,0 ms por dirección en un hilo; el tamaño de descarga del bundle es de 524 MB.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño / descarga | Precisión 4 campos (noisy3) | Precisión 4 campos (real strict) | Licencia |
|---|---|---:|---:|---:|---|
| repostal-large | Token classifier ONNX (mDeBERTa-v3-base, int8) | 524 MB | 79,86 | 84,19 | CC-BY-4.0 |
| repostal-small | Token classifier ONNX (destilado de large) | No disponible (~1/6 de large según la model card) | No disponible | No disponible | No disponible |
| libpostal (Senzing) | Parser C con modelos estadísticos | No disponible | 51,92 | 73,31 | No disponible |
| libpostal (default) | Parser C con modelos estadísticos | No disponible | 49,00 | 72,68 | No disponible |

## Limitaciones y advertencias

- Direcciones reales japonesas: 49,0 % strict frente al 57,5 % de libpostal (1.500 direcciones); en modo lenient, que acepta un barrio como ciudad, 77,5 % frente a 68,8 %.
- Líneas limpias en el formato propio de Senzing: 98,1 % frente al 99,5 % de libpostal, cuyo modelo Senzing se entrenó sobre esos mismos ficheros.
- Países con puntuaciones bajas en direcciones reales para todos los parsers comparados: Sudáfrica (45,1), Países Bajos (48,3), Reino Unido (68,3), Italia (68,3) y España (70,1).
- El checkpoint se eligió por precisión de token en las primeras 2.000 filas del test limpio, que permanecen en la puntuación `clean` (posible sesgo de selección).
- Latencia muy superior a libpostal: mediana de 78,2 ms frente a 0,18 ms por dirección, unas 12 veces más lento según la model card (y 6 veces más grande).
- El bundle no es un checkpoint de `transformers`: solo se consume a través del paquete `repostal`.
- Licencia CC-BY-4.0 con obligación de atribución a OpenStreetMap contributors, OpenAddresses, GeoNames, libpostal y Senzing.
- Los ficheros de entrenamiento de Senzing están enlazados desde un repositorio Apache-2.0, pero sin licencia declarada en los propios ficheros, lo que introduce incertidumbre sobre la procedencia de los datos de entrenamiento.
- No es un modelo generativo: no admite tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/brightertiger/repostal-large
- Modelo base: https://huggingface.co/microsoft/mdeberta-v3-base
- Repositorio del proyecto: https://github.com/brightertiger/repostal
- Modelo destilado: https://huggingface.co/brightertiger/repostal-small
- Tutorial (pandas): https://brightertiger.github.io/repostal/split-address-column-pandas/
- Notebook (pandas): https://colab.research.google.com/github/brightertiger/repostal/blob/main/examples/notebooks/split-address-column-pandas.ipynb
- Tutorial (Python internacional): https://brightertiger.github.io/repostal/parse-international-addresses-python/
- Notebook (Python internacional): https://colab.research.google.com/github/brightertiger/repostal/blob/main/examples/notebooks/parse-international-addresses-python.ipynb
- Tutorial (deduplicación): https://brightertiger.github.io/repostal/match-deduplicate-records-by-address/
- Notebook (deduplicación): https://colab.research.google.com/github/brightertiger/repostal/blob/main/examples/notebooks/match-deduplicate-records-by-address.ipynb
