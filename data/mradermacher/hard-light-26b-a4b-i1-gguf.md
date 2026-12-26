# mradermacher/Hard-Light-26B-A4B-i1-GGUF

## Resumen

Hard-Light-26B-A4B-i1-GGUF es un repositorio de cuantizaciones GGUF en formato imatrix del modelo Hard-Light-26B-A4B, un modelo fusionado (merge) mediante mergekit a partir de una base de 25.971.339.550 parametros. El repositorio lo mantiene mradermacher, cuantizador conocido en el ecosistema de llama.cpp, y deriva del modelo original Sorihon/Hard-Light-26B-A4B. Su nomenclatura "26B-A4B" indica un modelo de 26 mil millones de parametros totales con aproximadamente 4 mil millones de parametros activos por token, lo que sugiere una arquitectura de mezcla de expertos (MoE).

La relevancia de este repositorio radica en que ofrece 23 variantes de cuantizacion con calibracion imatrix, desde i1-IQ1_S (8,6 GB) hasta i1-Q6_K (23,3 GB), permitiendo ejecutar un modelo de ~26B en hardware de consumo mediante llama.cpp. Ademas, el autor indica que el modelo base es un modelo de vision, con archivos mmproj disponibles en el repositorio de cuantizaciones estaticas. Los metadatos declaran unicamente ingles como idioma soportado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), inferida de la nomenclatura A4B; detalles exactos no disponibles |
| Parametros totales | 25.971.339.550 (~26B) |
| Parametros activos | ~4B (segun la nomenclatura A4B; cifra exacta no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, mas archivo imatrix |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones imatrix); el modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

El modelo base es un merge generado con mergekit, segun los tags del repositorio, a partir de componentes no especificados en la informacion disponible. La nomenclatura A4B indica activacion de aproximadamente 4B parametros de los 25.971.339.550 totales, coherente con una arquitectura MoE. El autor del repositorio de cuantizaciones indica que se trata de un modelo de vision, con archivos mmproj en el repositorio de cuantizaciones estaticas (mradermacher/Hard-Light-26B-A4B-GGUF).

Las cuantizaciones se han generado con calibracion imatrix (indicado por el sufijo i1 y la inclusion de un archivo imatrix de 0,2 GB), una tecnica que usa estadisticas de activacion sobre un corpus para mejorar la calidad de los cuantizados de baja precision en llama.cpp. No hay datos disponibles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto en ingles.
- Conversacion multi-turno (capacidad inferida del formato transformers/GGUF; no detallada en la model card).
- Capacidades de vision: el autor indica que es un modelo de vision, aunque los archivos mmproj estan en el repositorio estatico, no en este.
- Posible razonamiento y codigo: no disponible en la informacion proporcionada.
- Tool calling y function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Despliegue local en hardware de consumo: las variantes i1-Q4_K_S (16,0 GB) e i1-Q4_K_M (17,3 GB) permiten ejecutar un modelo de ~26B parametros en GPU de 24 GB o en sistemas con RAM suficiente mediante llama.cpp, gracias a la activacion de ~4B parametros por token.
- Servidores con poca VRAM: las variantes i1-IQ3_S (12,6 GB) o i1-IQ3_M (12,8 GB) caben en GPUs de 16 GB con cuantizacion agresiva, utiles para prototipado con coste bajo.
- Pipelines de inferencia en CPU o mixta CPU/GPU: los GGUF con imatrix de baja precision (IQ2/IQ3) permiten ejecutar el modelo en servidores sin GPU para tareas de generacion de texto en ingles.
- Integracion en aplicaciones de vision-lenguaje: combinando las cuantizaciones GGUF con los archivos mmproj del repositorio estatico se puede construir una aplicacion multimodal local.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye 23 variantes, lo que permite medir el impacto de la precision en perplejidad y calidad para elegir el compromiso tamano/calidad adecuado.
- Experimentacion con modelos fusionados: investigadores que estudien tecnicas de model merging pueden desplegar esta fusion en formato GGUF para evaluar en entornos de recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (tamano del archivo GGUF mas overhead de contexto y KV cache):
  - i1-IQ1_S: 8,6 GB de pesos, viable en GPUs de 12 GB.
  - i1-IQ2_M: 10,8 GB, viable en GPUs de 12-16 GB.
  - i1-IQ3_S / i1-IQ3_M: 12,6-12,8 GB, viable en GPUs de 16 GB.
  - i1-IQ4_XS: 14,4 GB, viable en GPUs de 16-24 GB.
  - i1-Q4_K_S / i1-Q4_K_M: 16,0-17,3 GB, recomendadas para GPUs de 24 GB (RTX 4090, RTX 3090) o A100 40 GB.
  - i1-Q5_K_M / i1-Q6_K: 19,7-23,3 GB, requieren GPUs de 24-32 GB o superiores (A100, H100).
- Al ser un MoE con ~4B parametros activos, la velocidad de generacion es superior a la de un modelo denso de 26B, aunque el uso de memoria es proporcional al total de parametros.
- Opciones de despliegue: llama.cpp, Ollama y otros motores compatibles con GGUF; los endpoints son compatibles segun los tags del Hub. No se menciona soporte directo en vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Hard-Light-26B-A4B-i1-GGUF (este) | ~26B totales, ~4B activos | No disponible | No disponible | GGUF (imatrix) | 23 cuantizaciones, enlarge de fusion con mergekit |
| Hard-Light-26B-A4B (base, Sorihon) | ~26B totales, ~4B activos | No disponible | No disponible | Transformers/safetensors | Modelo original fusionado, modelo de vision |
| Hard-Light-26B-A4B-GGUF (mradermacher) | ~26B totales, ~4B activos | No disponible | No disponible | GGUF estaticas + mmproj | Cuantizaciones sin calibracion imatrix, incluye proyectores de vision |
| Otros MoE de ~26B (p. ej. familiae tipo Mixtral/DeepSeek MoE) | No disponible | No disponible | No disponible | No disponible | No hay datos comparativos publicados en la informacion |

## Limitaciones y advertencias

- La licencia no esta declarada en la informacion disponible; antes de un uso comercial hay que verificar la licencia del modelo base Sorihon/Hard-Light-26B-A4B.
- Solo ingles declarado como idioma; no hay garantias de calidad en castellano ni otros idiomas.
- Al ser una fusion con mergekit, el comportamiento puede ser menos predecible que el de un modelo entrenado de forma end-to-end; no hay benchmarks publicados en este repositorio.
- Las cuantizaciones i1-Q2_K_S (11,0 GB) e i1-Q2_K / i1-IQ2_* tienen calidad reducida segun las notas del autor; las i1-IQ1_* estan etiquetadas como "for the desperate".
- El modelo tiene capacidad de vision pero los archivos mmproj no estan en este repositorio; hay que descargarlos del repositorio estatico para usarla.
- Longitud de contexto no disponible: no se puede planificar un uso con contexto largo sin consultar el modelo base.
- El repositorio ocupa 309 GB por incluir todas las cuantizaciones; hay que descargar solo el archivo necesario.
- Riesgo de alucinacion no cuantificado al no haber benchmarks ni evaluaciones de seguridad publicadas.

## Enlaces

- Repositorio GGUF imatrix: https://huggingface.co/mradermacher/Hard-Light-26B-A4B-i1-GGUF
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Hard-Light-26B-A4B-GGUF
- Modelo base: https://huggingface.co/Sorihon/Hard-Light-26B-A4B
- Pagina de descarga del autor: https://hf.tst.eu/model#Hard-Light-26B-A4B-i1-GGUF
- Guia de uso de GGUF (referencia): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
- Perfil de nicoboss: https://huggingface.co/nicoboss
