# dvoineu/sayfolio-qwen3.5-4b-mlx-4bit

## Resumen

Sayfolio Mirror: Qwen3.5-4B-MLX-4bit es una distribucion espejo, bit-exacta, de la cuantizacion 4-bit en formato MLX de Qwen3.5-4B, publicada por el usuario dvoineu bajo el paraguas del proyecto Sayfolio. No se trata de un modelo entrenado desde cero ni de un ajuste fino: es una copia fiel de `mlx-community/Qwen3.5-4B-MLX-4bit` en un commit concreto (`32f3e8ecf65426fc3306969496342d504bfa13f3`), derivada a su vez del modelo base `Qwen/Qwen3.5-4B` de Alibaba Cloud / Qwen Team.

El interes de esta ficha radica en que documenta una variante cuantizada a 4 bits pensada para ejecucion en Apple Silicon mediante la libreria MLX, lo que permite desplegar un modelo de aproximadamente 4.000 millones de parametros en equipos con memoria unificada modesta. El repositorio ocupa 3,1 GB en safetensors y se publica con licencia Apache 2.0, heredada del modelo original.

Al no existir model card tecnica propia (solo atribucion y procedencia), gran parte de los datos de arquitectura, entrenamiento y benchmarks del modelo base no estan disponibles en la informacion proporcionada y se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-4B; familia Qwen3.5) |
| Parametros totales | no disponible (la etiqueta del modelo indica 4B; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX), segun tags del repositorio |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion (RLHF, DPO u otras) en la informacion disponible. Lo unico documentado es la cadena de procedencia: el modelo base es `Qwen/Qwen3.5-4B`, sobre el que `mlx-community` aplico una cuantizacion de 4 bits para MLX, y dvoineu replico esa cuantizacion de forma bit-exacta en un commit fijado.

La innovacion tecnica relevante de esta publicacion no es de modelado sino de distribucion: el espejo garantiza reproducibilidad bit a bit respecto al commit original, lo que resulta util en pipelines que requieren fijar artefactos por hash y evitar cambios silenciosos en el repositorio upstream. La cuantizacion 4-bit reduce el espacio de pesos a 3,1 GB en el repositorio, a costa de una perdida de precision que no se cuantifica en la documentacion disponible.

## Capacidades

- Generacion de texto en el modelo base; no se detallan capacidades especificas en la informacion disponible.
- Razonamiento, codigo y matematicas: no disponible para esta variante concreta.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas del repositorio esta vacio).
- Capacidades especiales (modo de razonamiento con etiquetas think, vision, audio): no disponibles.
- Ejecucion nativa en Apple Silicon mediante MLX, con cuantizacion 4-bit.

## Casos de uso

- Ejecucion local en portatiles Apple Silicon: el formato MLX y la cuantizacion 4-bit permiten cargar el modelo en memoria unificada de equipos Mac con 8-16 GB, usando la pila MLX en lugar de CUDA.
- Prototipado de asistentes conversacionales en estaciones de trabajo macOS: util para desarrolladores que quieren probar un modelo de ~4B sin depender de GPU dedicada ni de servicios en la nube.
- Reproducibilidad de experimentos: al ser un espejo bit-exacto de un commit fijado, sirve para pipelines que necesitan un artefacto inmutable y verificable por hash.
- Evaluacion comparativa de cuantizaciones: permite medir el impacto de la cuantizacion 4-bit MLX frente al modelo base Qwen3.5-4B en tareas de generacion de texto.
- Integracion en aplicaciones de escritorio para macOS: mediante la libreria MLX se puede embeber inferencia local en apps nativas sin servidor externo.
- Educacion y formacion: escenario de bajo coste para demostrar cuantizacion, formatos de pesos y despliegue local en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio ocupa 3,1 GB en safetensors 4-bit; la memoria necesaria para inferencia sera superior por el contexto y los buffers de activacion, pero no se proporciona una cifra concreta.
- GPU recomendadas: no disponible. El formato MLX esta orientado a Apple Silicon (serie M); no se documenta soporte en GPU NVIDIA.
- Cabe en GPU de consumo: previsiblemente si en equipos Apple Silicon con memoria unificada suficiente, aunque no se especifica el minimo exacto.
- Opciones de despliegue: libreria MLX (etiqueta `library_name: mlx`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dvoineu/sayfolio-qwen3.5-4b-mlx-4bit | ~4B (sin verificar) | no disponible | MLX safetensors 4-bit | Apache 2.0 | Hugging Face |
| mlx-community/Qwen3.5-4B-MLX-4bit | ~4B (sin verificar) | no disponible | MLX safetensors 4-bit | Apache 2.0 | Hugging Face (upstream del espejo) |
| Qwen/Qwen3.5-4B | ~4B (sin verificar) | no disponible | safetensors (precisions sin cuantizar) | Apache 2.0 | Hugging Face (modelo base) |

Las tres entradas comparten origen; la diferencia es el nivel de cuantizacion y el caracter de espejo bit-exacto del repositorio de dvoineu. No se dispone de datos de rendimiento para comparar numericamente.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce perdida de precision frente al modelo base; no se cuantifica su impacto en la documentacion disponible.
- No hay model card tecnica propia: faltan datos de arquitectura, contexto, idiomas y entrenamiento, lo que dificulta evaluar su idoneidad en produccion.
- El campo de idiomas del repositorio esta vacio; no se garantiza soporte multilingue verificado.
- Riesgo de alucinacion y sesgos: no documentados para esta variante.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y cumplimiento de sus terminos; debe conservarse el aviso de licencia.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso comunitario ni mantenimiento continuado.
- El espejo depende de un commit fijado del upstream; si el proyecto Sayfolio cesa, la trazabilidad recae en el repositorio original.
- Compatibilidad limitada al ecosistema MLX (Apple Silicon); no se documenta despliegue en CUDA.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dvoineu/sayfolio-qwen3.5-4b-mlx-4bit
- Upstream de la cuantizacion: https://huggingface.co/mlx-community/Qwen3.5-4B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
