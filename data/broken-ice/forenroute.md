# broken-ice/ForenRoute

## Resumen

ForenRoute es un modelo multimodal especializado en forense de imagenes, desarrollado por el usuario independiente broken-ice. Su tarea principal es determinar si una imagen es real o sintetica (generada por IA) y, en el caso de las sinteticas, describir en lenguaje natural los artefactos visibles y localizarlos mediante una mascara a nivel de pixel. Se trata, por tanto, de un modelo de deteccion y explicabilidad, no de un modelo generativo de proposito general.

Con 7.756.553.795 parametros (aproximadamente 7,76 mil millones) y pesos en formato safetensors, el modelo se apoya en el codificador visual CLIP ViT-L/14 a 336 px, que se descarga por separado en el primer uso. La model card esta redactada integramente en ingles y el unico idioma declarado es el ingles.

El interes actual de ForenRoute reside en su enfoque de "deteccion con justificacion": no se limita a emitir una etiqueta binaria, sino que produce una explicacion textual y una mascara binaria de los artefactos detectados, lo que facilita la auditoria de contenido sintetico en flujos de moderacion y verificacion. El repositorio es de reciente creacion (noviembre de 2026) y cuenta con un volumen de descargas bajo (28), por lo que debe considerarse un modelo emergente y poco validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal que integra CLIP ViT-L/14 a 336 px como codificador visual) |
| Parametros totales | 7.756.553.795 |
| Parametros activos | no aplica (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible (la model card remite a los ficheros LICENSE y NOTICE del repositorio) |
| Formato de pesos | safetensors (pesos particionados en shards) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un modelo multimodal que combina pesos propios (7,76 mil millones de parametros en safetensors) con el codificador visual CLIP ViT-L/14 a 336 px, descargado desde el Hub de OpenAI en el primer uso. El repositorio incluye tokenizer, configuracion y pesos particionados, lo que sugiere un pipeline de vision-lenguaje capaz de generar texto explicativo ademas de la clasificacion y la mascara.

El entrenamiento se apoya en el dataset propio broken-ice/ForenRoute-Data, alojado en Hugging Face. No se especifican en la informacion proporcionada el numero de tokens, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otras fases de alineamiento. Tampoco se documentan innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal.

## Capacidades

- Clasificacion binaria de imagenes: predice si una imagen es real o sintetica.
- Explicacion en lenguaje natural: para imagenes clasificadas como sinteticas, describe los artefactos visibles.
- Localizacion a nivel de pixel: genera una mascara binaria que marca las regiones con artefactos.
- Procesamiento multimodal: integra entrada visual (via CLIP ViT-L/14 a 336 px) y salida textual.
- Inferencia por linea de comandos: el script `scripts/infer.py` guarda la clase predicha, la explicacion y la ruta de la mascara en `predictions.jsonl` y en el directorio `masks/`.
- Ejecucion offline: soporta `--local-files-only` una vez cacheados los dos modelos, y seleccion de revision con `--revision`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (modo thinking, vision, audio): vision e interpretabilidad mediante mascaras; no se declara modo thinking ni audio.

## Casos de uso

- Moderacion de contenido en plataformas: el modelo puede clasificar imagenes subidas por usuarios como reales o sinteticas y adjuntar una mascara de artefactos, lo que permite a los revisores humanos priorizar casos dudosos con evidencia visual concreta.
- Verificacion periodistica: un redactor puede pasar una imagen sospechosa por el script de inferencia y obtener tanto la etiqueta como una descripcion textual de los artefactos, agilizando la decision de publicar o descartar material.
- Auditoria de datasets de entrenamiento: antes de usar un corpus de imagenes, se puede ejecutar ForenRoute para detectar y localizar muestras sinteticas contaminantes, usando las mascaras para inspeccionar las regiones problematicas.
- Analisis forense digital: en investigaciones sobre deepfakes o imagenes manipuladas, la mascara a nivel de pixel sirve como punto de partida para el analisis pericial de las zonas alteradas.
- Control de calidad en pipelines de generacion de imagen: los equipos que generan imagenes sinteticas pueden usar el modelo para comprobar que sus salidas no presentan artefactos evidentes y corregir el pipeline en consecuencia.
- Investigacion en deteccion de contenido sintetico: el modelo y su dataset asociado (broken-ice/ForenRoute-Data) permiten reproducir experimentos de deteccion y localizacion de artefactos, comparando resultados con las guias de evaluacion publicadas en el repositorio.
- Filtrado previo en agregadores de imagenes: integrado como paso de preprocesado, puede marcar automaticamente imagenes sinteticas antes de que lleguen a un clasificador o a un revisor humano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la seccion "Results" del repositorio de GitHub, pero no se incluyen cifras concretas en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 7,76 mil millones de parametros en safetensors, una carga en precision completa (fp16/bf16) requeriria del orden de 15-16 GB de VRAM solo para los pesos, a lo que se suma el codificador CLIP ViT-L/14 a 336 px (varios cientos de millones de parametros adicionales).
- GPU recomendadas: no especificadas por el autor. Por tamano, cabria esperar GPUs de clase profesional (A100, H100) o consumer de gama alta (RTX 4090, RTX 3090) en precision reducida.
- Cabe en consumer GPU: probable en GPUs con 24 GB o mas en fp16/bf16; en GPUs de 16 GB requeriria cuantizacion, cuya disponibilidad no se documenta.
- Opciones de despliegue: el autor proporciona un script de inferencia propio (`scripts/infer.py`) basado en el repositorio de GitHub; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables documentados en la informacion proporcionada. La model card no incluye comparaciones con alternativas de deteccion de imagenes sinteticas. Como referencia de categoria, existen detectores especializados y clasificadores basados en CLIP, pero no se aportan cifras que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ForenRoute | 7.756.553.795 | no disponible | no disponible | Hugging Face (28 descargas) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo muy reciente y poco validado: 28 descargas y 0 likes en el momento de la consulta, sin resultados de benchmarks publicados en la informacion disponible.
- Idioma limitado al ingles: las explicaciones textuales de artefactos se generan en ingles, lo que puede requerir traduccion en flujos en castellano.
- Riesgo de alucinacion en las explicaciones: al ser un modelo de lenguaje, la descripcion de artefactos puede no corresponderse con la mascara o con el contenido real de la imagen.
- Dependencia de un segundo modelo: requiere descargar CLIP ViT-L/14 a 336 px, lo que anade latencia y consumo de memoria en el primer uso y en despliegues sin cache.
- Licencia no disponible: la model card remite a LICENSE y NOTICE del repositorio; es imprescindible revisarlos antes de cualquier uso comercial.
- Sesgos desconocidos: no se documentan sesgos por tipo de imagen, generador, dominio o demografia.
- Ambito restringido: no es un modelo generativo de proposito general ni soporta tool calling, agentes o razonamiento multi-paso; su uso esta acotado a forense de imagenes.
- Posible degradacion fuera de dominio: el dataset de entrenamiento es propio (broken-ice/ForenRoute-Data) y no se documenta su diversidad, por lo que el rendimiento en generadores no representados puede ser inferior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/broken-ice/ForenRoute
- Codigo e instalacion: https://github.com/brokeniceice/ForenRoute
- Dataset in-domain: https://huggingface.co/datasets/broken-ice/ForenRoute-Data
- Resultados: https://github.com/brokeniceice/ForenRoute#results
- Guia de evaluacion (localizacion y explicacion): https://github.com/brokeniceice/ForenRoute/blob/main/docs/evaluation.md
- Codificador visual CLIP ViT-L/14 a 336 px: https://huggingface.co/openai/clip-vit-large-patch14-336
