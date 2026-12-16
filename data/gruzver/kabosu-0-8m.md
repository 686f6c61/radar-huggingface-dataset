# Gruzver/Kabosu-0.8M

## Resumen

Kabosu-0.8M es un codificador congelado de pequeno tamano (0,81 millones de parametros entrenados) desarrollado por Gruzver dentro del proyecto PhysFM, orientado a la extraccion de caracteristicas de grabaciones de sistemas fisicos. El modelo procesa series temporales multicanal de 254 valores por canal y produce representaciones vectoriales de 762 dimensiones. No es un modelo generativo de lenguaje: su tarea es transformar senales fisicas en embeddings utiles para tareas posteriores.

El modelo se distribuye bajo licencia Apache 2.0 y se publica en formato safetensors, con un pipeline declarado de feature-extraction. Su relevancia radica en que, con menos de un millon de parametros entrenados, alcanza resultados en el benchmark CAFE comparables a los de un modelo de 20,78 millones de parametros (Saturn-20M), lo que lo hace atractivo para entornos con recursos muy limitados o para procesar grandes volumenes de series temporales.

La ficha se basa unicamente en la informacion publicada en el Hub y en la model card; los datos no presentes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador congelado para series temporales multicanal (tipo exacto no disponible) |
| Parametros totales | 813.680 (0,81M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 254 valores por canal (ventana de entrada); 512 en el ejemplo de uso |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Kabosu-0.8M es un codificador congelado disenado para grabaciones de sistemas fisicos, con una entrada de 254 valores por canal y una salida de embeddings de 762 dimensiones. La model card no detalla el tipo de bloque (transformer, convolucional, SSM u otro), la composicion del dataset de entrenamiento ni el numero de tokens o muestras utilizadas. Tampoco se documenta el uso de tecnicas como RLHF o DPO, que no aplican a un modelo de extraccion de caracteristicas.

Un detalle tecnico relevante es que estos codificadores anaden estadisticas fijas a la salida, lo que segun la propia model card impide que cumplan las reglas de "single-pass" del leaderboard de CAFE a fecha de 16 de diciembre de 2026. El proyecto incluye una version sin entrenamiento (Kabosu-0M) que sirve como linea base para medir la contribucion del entrenamiento.

## Capacidades

- Extraccion de caracteristicas de series temporales multicanal de sistemas fisicos.
- Generacion de embeddings de 762 dimensiones a partir de entradas con forma (grabaciones, canales, tiempo).
- Procesamiento por lotes de grabaciones (el ejemplo de uso maneja lotes de 8).
- No dispone de generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues no disponibles (no es un modelo de lenguaje).
- Capacidad especial: incorpora estadisticas fijas en la salida, lo que condiciona su evaluacion en benchmarks.

## Casos de uso

- Clasificacion de senales fisicas: usar los embeddings de 762 dimensiones como entrada para un clasificador ligero que distinga regimenes de funcionamiento (por ejemplo, estado normal frente a fallo) en sensores industriales, aprovechando que el codificador ya esta entrenado y solo hay que entrenar la cabeza.
- Deteccion de anomalias en maquinaria: comparar los embeddings de grabaciones nuevas con la distribucion de referencia para senalar desviaciones, con un coste de inferencia minimo al tener solo 0,81M de parametros.
- Recuperacion y busqueda de series temporales: indexar los embeddings de un archivo historico de grabaciones y recuperar las mas similares a una consulta mediante busqueda por vecinos cercanos.
- Preentrenamiento de modelos aguas abajo: emplear Kabosu-0.8M como extractor congelado en pipelines de aprendizaje supervisado con pocos datos etiquetados, reduciendo el coste de entrenamiento.
- Monitorizacion en dispositivos con recursos limitados: al ocupar un espacio de pesos muy reducido y usar safetensors, puede desplegarse en entornos embebidos o de borde para procesar lecturas de sensores en local.
- Investigacion en sistemas fisicos: servir como linea base reproducible (junto a Kabosu-0M) para comparar metodos de representacion de series temporales en el benchmark CAFE.

## Benchmarks y rendimiento

| Modelo | Parametros entrenados | CAFE |
|---|---:|---:|
| Kabosu-0.8M | 0,81M | 74,71 |
| Saturn-20M | 20,78M | 74,33 |
| Kabosu-0M (sin entrenamiento) | 0 | 73,41 |

Los resultados son autodeclarados y calculados con el codigo de CAFE. La model card indica que Kabosu-0.8M esta a la par de Saturn-20M, pero no demuestra ser mejor. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 813.680 parametros en float32 el peso ocupa aproximadamente 3,3 MB, por lo que la huella es minima.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU, e incluso en CPU.
- Opciones de despliegue: el paquete `kabosu` instalado desde el repositorio PhysFM (`pip install git+https://github.com/Gruzver/PhysFM`), cargando los pesos con `snapshot_download` de `huggingface_hub`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros entrenados | Contexto / entrada | CAFE | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Kabosu-0.8M | 0,81M | 254 valores por canal | 74,71 | Apache 2.0 | Hugging Face |
| Saturn-20M | 20,78M | No disponible | 74,33 | No disponible | No disponible |
| Kabosu-0M (sin entrenamiento) | 0 | 254 valores por canal | 73,41 | Apache 2.0 | Hugging Face |

No se dispone de informacion sobre otros modelos comparables en la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no aplica directamente al ser un extractor de caracteristicas, aunque los embeddings pueden reflejar sesgos del dataset de entrenamiento, que no se documenta.
- Limitaciones de contexto o idioma: la entrada esta pensada para 254 valores por canal; el ejemplo de uso emplea 512, pero no se especifica como se gestionan longitudes distintas. No es un modelo de lenguaje, por lo que no hay soporte idiomatico.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; no se identifican restricciones adicionales en la informacion disponible.
- Caveats para produccion: los resultados de CAFE son autodeclarados y no se han enviado al leaderboard; los codificadores anaden estadisticas fijas y no cumplen las reglas "single-pass" de CAFE a fecha de 16 de diciembre de 2026. El modelo tiene 0 descargas y 0 likes en el Hub, y el tamano del repositorio figura como 0.0 GB, lo que sugiere una publicacion muy reciente o incompleta. No se documentan cuantizaciones ni despliegue en servidores de inferencia estandar.

## Enlaces

- Hugging Face: https://huggingface.co/Gruzver/Kabosu-0.8M
- Repositorio del proyecto PhysFM: https://github.com/Gruzver/PhysFM
- Banner del modelo: https://huggingface.co/Gruzver/Kabosu-0.8M/resolve/main/kabosu-banner.jpg
