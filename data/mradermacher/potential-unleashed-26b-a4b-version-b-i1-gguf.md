# mradermacher/Potential-Unleashed-26B-A4B-Version-B-i1-GGUF

## Resumen

Potential-Unleashed-26B-A4B-Version-B-i1-GGUF es un repositorio de cuantizaciones GGUF publicadas por mradermacher a partir del modelo fusionado Sorihon/Potential-Unleashed-26B-A4B-Version-B. El autor del repositorio no entrena el modelo: aplica cuantizacion con calibracion imatrix y pesos ponderados sobre el checkpoint de origen, que a su vez procede de un proceso de merge con mergekit.

El checkpoint de origen cuenta con 25.233.142.046 parametros totales (aproximadamente 25,2 B) y la denominacion "A4B" sugiere una arquitectura de mezcla de expertos con unos 4 B de parametros activos por token, aunque la informacion disponible no detalla ni la arquitectura exacta ni la longitud de contexto. El repositorio incluye 23 variantes de cuantizacion entre 10,5 GB y 22,7 GB, mas un fichero imatrix de 0,2 GB para generar cuantizaciones propias.

Su relevancia practica reside en que permite ejecutar un modelo fusionado de ~25 B en hardware de消費量 reducido mediante llama.cpp u Ollama, con calidad controlable segun el tipo de cuantizacion elegido. La model card lo describe como modelo de vision, con ficheros mmproj alojados en el repositorio estatico hermano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (nombre "26B-A4B" sugiere mezcla de expertos con ~4 B activos; fusionado con mergekit) |
| Parametros totales | 25.233.142.046 (~25,2 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_M, i1-Q3_K_M, i1-IQ4_XS, i1-Q4_K_S, i1-Q4_K_M, i1-Q6_K (ademas de imatrix; las cuantizaciones estaticas estan en el repo -GGUF) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado); origen en transformers |

## Arquitectura y entrenamiento

El modelo base es un merge generado con mergekit sobre checkpoints no especificados en el repositorio; no hay informacion publicada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. La convencion de nombres "26B-A4B" es habitual en modelos de mezcla de expertos con aproximadamente 26 B de parametros totales y 4 B activos, pero no se detalla el numero de expertos, la estrategia de enrutamiento ni la arquitectura interna del bloque transformer.

Las cuantizaciones se producen con el metodo i1 de mradermacher, que emplea un fichero imatrix (matriz de importancia) para ponderar los tensores antes de cuantizar, con el objetivo de reducir la perdida de calidad en precisiones bajas. El repositorio no aporta detalles sobre decodificacion especulativa, atencion lineal ni otras optimizaciones tecnicas del modelo de origen.

## Capacidades

- Generacion de texto en ingles, incluido razonamiento de multiples pasos, segun la etiqueta de modelo base fusionado (sin evaluacion publicada).
- Capacidades de vision: la model card indica que se trata de un modelo de vision y que los ficheros mmproj, si los hay, estan en el repositorio estatico hermano.
- Cuantizacion flexible: 23 variantes GGUF permiten intercambiar calidad por requisitos de memoria, desde 10,5 GB hasta 22,7 GB.
- Generacion de cuantizaciones propias mediante el fichero imatrix incluido.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- No hay informacion publicada sobre tool calling, function calling, uso agente ni capacidades multilingues distintas del ingles.

## Casos de uso

- Despliegue local en estaciones de trabajo: las variantes i1-Q4_K_M (16,9 GB) y i1-Q4_K_S (15,6 GB) permiten ejecutar el modelo en una GPU de consumo de 24 GB o en CPU con RAM suficiente, algo inviable con el checkpoint original en precision completa.
- Inferencia en servidores sin GPU: las variantes i1-Q2_K e i1-IQ2_M, de unos 10,5-10,7 GB, caben en equipos con 16 GB de RAM y habilitan el modelo en hardware modesto para pruebas y prototipos.
- Evaluacion de modelos fusionados: investigadores que quieran comparar merges pueden probar el modelo con cuantizacion de alta calidad (i1-Q6_K, 22,7 GB) antes de descargar el checkpoint completo.
- Generacion de cuantizaciones a medida: el fichero imatrix incluido permite al usuario crear sus propias variantes con el nivel de calidad y tamano que necesite.
- Procesamiento de imagenes en local, si se descargan los ficheros mmproj del repositorio estatico, con la advertencia de que esta capacidad no esta verificada en la informacion disponible.
- Integracion via endpoints compatibles: la etiqueta endpoints_compatible indica que puede servirse en infraestructuras de inferencia que consumen GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre ~10,5 GB (IQ2_M) y ~22,7 GB (Q6_K) solo para pesos; hay que anadir el espacio de contexto KV y, en su caso, los ficheros mmproj.
- GPU recomendadas: no hay datos especificos; por tamano, una RTX 4090 o RTX 3090 (24 GB) admite hasta i1-Q6_K con margen limitado para contexto, y i1-Q4_K_M con holgura.
- GPU de consumo: si cabe en GPUs de 16 GB con las variantes Q2 y IQ3, y en GPUs de 24 GB con Q4_K_M o Q4_K_S; por debajo de 12 GB solo caben cuantizaciones de muy baja precision.
- Opciones de despliegue: llama.cpp, Ollama y otros runtimes que consuman GGUF; el repositorio tambien indica endpoints_compatible.
- Latencia y throughput: no disponibles; con ~4 B de parametros activos por token (si se confirma la arquitectura MoE) el coste por token seria el de un modelo de 4 B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Potential-Unleashed-26B-A4B-Version-B-i1-GGUF (este) | ~25,2 B | no disponible | no disponible | GGUF i1, repo de 261,1 GB |
| Potential-Unleashed-26B-A4B-Version-B (origen) | ~25,2 B | no disponible | no disponible | checkpoint transformers |
| Potential-Unleashed-26B-A4B-Version-B-GGUF (estatico) | ~25,2 B | no disponible | no disponible | GGUF estatico y mmproj |

No se dispone de datos comparativos de rendimiento ni de modelos alternativos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial sin revisar la licencia del modelo de origen Sorihon/Potential-Unleashed-26B-A4B-Version-B.
- Modelo fusionado sin evaluacion publicada: el riesgo de alucinacion y la calidad real no estan medidos.
- Solo ingles: la etiqueta de idioma es en; el rendimiento en castellano no esta verificado.
- Cuantizaciones muy bajas (i1-Q2_K_S, i1-IQ3_XXS) degradan la calidad de forma apreciable, segun las notas del propio autor.
- La capacidad de vision depende de los ficheros mmproj del repositorio estatico y no esta documentada en detalle.
- El repositorio ocupa 261,1 GB, aunque cada cuantizacion individual es mucho menor.
- No hay informacion sobre contexto maximo, tool calling ni uso en agentes, por lo que no deben asumirse en produccion sin pruebas.
- Etiquetas de razonamiento (etiquetas think): no consta que el modelo las use; no hay informacion al respecto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mradermacher/Potential-Unleashed-26B-A4B-Version-B-i1-GGUF
- Modelo base: https://huggingface.co/Sorihon/Potential-Unleashed-26B-A4B-Version-B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Potential-Unleashed-26B-A4B-Version-B-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Potential-Unleashed-26B-A4B-Version-B-i1-GGUF
- Guia de uso de GGUF (referencia de README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y peticiones de modelo: https://huggingface.co/mradermacher/model_requests
